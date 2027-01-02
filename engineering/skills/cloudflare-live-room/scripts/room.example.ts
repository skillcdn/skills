// In the project: src/room.ts
import { DurableObject } from 'cloudflare:workers';
import { ANSWER, A_MINUTE, KEEP, MESSAGE, OPEN_SOCKETS, REPORTS, STONE, TRIES, WAIT, WAITING, WALL } from './limits.ts';
import { CARD, ID, ME, clean, danger, hide, leaks, mark } from './guards.ts';
import { inKV, inObject, type Text, type Texts } from './texts.ts';
import type { Line } from './line.ts';

type Row = {
  id: string;
  n: number | null;
  at: number;
  state: 'waiting' | 'given' | 'done' | 'missed' | 'gone';
  mark: string;
  try: number;
  boot: string;
  due: number;
};
type Live = { q: string; n: number; at: number; try: number; said: string[]; timer: ReturnType<typeof setTimeout> };
/** What a visitor's socket carries: a mark of its network address, the marks of the one browser it speaks for, the last texts asked on it. */
type Seat = { net: string; who: string; ids: string[] };
type Msg = Record<string, unknown>;

const minute = (at: number) => Math.floor(at / 60_000) * 60_000;

export class Room extends DurableObject<Env> {
  boot = crypto.randomUUID().slice(0, 8);
  live = new Map<string, Live>();
  cache = new Map<string, Text>();
  counts = new Map<string, number>();
  /** Texts on their way into the storage: which browser, which item. It lives no longer than the event that stores it. */
  taking = new Map<string, string>();
  sql: SqlStorage;
  texts: Texts;

  constructor(ctx: DurableObjectState, env: Env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec(
      `CREATE TABLE IF NOT EXISTS item (id TEXT PRIMARY KEY, n INTEGER, at INTEGER, state TEXT, mark TEXT, try INTEGER DEFAULT 0, boot TEXT DEFAULT '', due INTEGER)`,
    );
    this.sql.exec('CREATE TABLE IF NOT EXISTS report (id TEXT, mark TEXT, PRIMARY KEY (id, mark))');
    this.sql.exec('CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT)');
    this.texts = ctx.id.name === 'main' ? inKV(env.TEXTS) : inObject(this.sql);
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('ping', 'pong'));
  }

  /* ---- rows ---- */
  rows(where: string, ...p: (string | number)[]) {
    return this.sql.exec(`SELECT * FROM item WHERE ${where}`, ...p).toArray() as unknown as Row[];
  }
  row(id: string): Row | undefined {
    return this.rows('id = ?', id)[0];
  }
  set(id: string, state: Row['state'], due: number) {
    this.sql.exec('UPDATE item SET state = ?, due = ? WHERE id = ?', state, due, id);
  }
  meta(k: string, v?: string) {
    if (v !== undefined) this.sql.exec('INSERT OR REPLACE INTO meta VALUES (?, ?)', k, v);
    return this.sql.exec('SELECT v FROM meta WHERE k = ?', k).toArray()[0]?.v as string | undefined;
  }
  get open() {
    return this.meta('open') !== '0';
  }
  get line() {
    return this.env.LINE.get(this.env.LINE.idFromName('line')) as unknown as DurableObjectStub<Line>;
  }
  /** One alarm, at the earliest thing due. */
  async plan() {
    const due = this.sql.exec('SELECT min(due) AS due FROM item').toArray()[0]?.due as number | null;
    if (due !== null) await this.ctx.storage.setAlarm(Math.max(due, Date.now() + 1));
  }

  /* ---- the only ways out ---- */
  tell(ws: WebSocket, m: Msg) {
    try {
      ws.send(JSON.stringify(m));
    } catch {
      /* it is closing */
    }
  }
  all(m: Msg) {
    const s = JSON.stringify(m);
    for (const ws of this.ctx.getWebSockets())
      try {
        ws.send(s);
      } catch {
        /* it is closing */
      }
  }
  writer(id: string, m: Msg) {
    for (const ws of this.ctx.getWebSockets()) if ((ws.deserializeAttachment() as Seat).ids.includes(id)) this.tell(ws, m);
  }

  /* ---- joining ---- */
  async fetch(req: Request): Promise<Response> {
    const net = (await mark(this.env.MARK_KEY, req.headers.get('x-net') ?? '', 'net')).slice(0, 8);
    const many =
      this.hit(`join:${net}`, A_MINUTE.join) ||
      this.ctx.getWebSockets().filter((w) => (w.deserializeAttachment() as Seat).net === net).length >= OPEN_SOCKETS;
    await this.load();
    // no await from here on: what changes after the snapshot reaches this socket too
    const [theirs, ws] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(ws);
    ws.serializeAttachment({ net, who: '', ids: [] } satisfies Seat);
    if (many) ws.close(4008, 'many');
    else this.tell(ws, this.snapshot());
    return new Response(null, { status: 101, webSocket: theirs });
  }
  wall() {
    return this.rows(`state = 'done' ORDER BY n DESC LIMIT ${WALL}`).reverse();
  }
  async load() {
    await Promise.all(
      this.wall()
        .filter((r) => !this.cache.has(r.id))
        .map(async (r) => {
          const t = await this.texts.get(r.id).catch(() => null);
          if (t?.a !== undefined) this.cache.set(r.id, t);
        }),
    );
  }
  snapshot(): Msg {
    return {
      t: 'room',
      boot: this.boot,
      ver: this.env.VERSION.id || 'dev',
      now: Date.now(),
      open: this.open,
      items: this.wall().flatMap((r) => {
        const t = this.cache.get(r.id);
        return t ? [{ id: r.id, n: r.n, at: minute(r.at), q: t.q, a: t.a }] : [];
      }),
      live: [...this.live].map(([id, l]) => ({ id, n: l.n, at: minute(l.at), q: l.q, try: l.try, said: l.said })),
    };
  }

  /* ---- what a browser says ---- */
  async webSocketMessage(ws: WebSocket, raw: string | ArrayBuffer) {
    if (typeof raw !== 'string' || raw.length > MESSAGE) return ws.close(4009, 'form');
    let m: Msg;
    try {
      m = JSON.parse(raw);
    } catch {
      return ws.close(4009, 'form');
    }
    const { t, id, me } = m ?? {};
    if (typeof id !== 'string' || !ID.test(id) || typeof me !== 'string' || !ME.test(me)) return ws.close(4009, 'form');
    // one socket speaks for one browser, or a single one could report under as many numbers as it likes
    const a = ws.deserializeAttachment() as Seat,
      who = await mark(this.env.MARK_KEY, me, 'who');
    if (!a.who) ws.serializeAttachment({ ...(ws.deserializeAttachment() as Seat), who });
    else if (a.who !== who) return ws.close(4009, 'form');
    if (t === 'ask') return this.ask(ws, id, me, m.text);
    if (t === 'take') return this.take(id, me);
    if (t === 'report') return this.report(ws, id, me);
  }
  webSocketClose(ws: WebSocket, code: number) {
    try {
      ws.close(code === 1005 || code === 1006 ? 1000 : code);
    } catch {
      /* closed */
    }
  }

  /** True when this is one too many within the minute. */
  hit(key: string, max: number) {
    const now = Math.floor(Date.now() / 60_000);
    for (const k of this.counts.keys()) if (!k.endsWith(`@${now}`)) this.counts.delete(k);
    const k = `${key}@${now}`,
      n = (this.counts.get(k) ?? 0) + 1;
    this.counts.set(k, n);
    return n > max;
  }

  async ask(ws: WebSocket, id: string, me: string, raw: unknown): Promise<void> {
    const mine = await mark(this.env.MARK_KEY, me, id),
      had = this.row(id),
      no = (why: string) => this.tell(ws, { t: 'no', id, why });
    if (had) {
      if (had.mark !== mine) return no('id');
      this.seat(ws, id);
      this.tell(ws, { t: 'took', id, state: had.state });
      if (had.state === 'waiting') await this.line.poke(); // the first ask may have ended before its poke
      return;
    }
    const text = clean(raw);
    if (!text) return no('form');
    if (danger(text)) return this.tell(ws, { t: 'card', id, text: CARD });
    if (!this.open) return no('closed');
    if (this.taking.get(me) === id) return this.seat(ws, id); // the same ask twice at once: the first one answers
    const { net, who } = ws.deserializeAttachment() as Seat;
    if (this.hit(`text:${who}`, A_MINUTE.text) || this.hit(`net:${net}`, A_MINUTE.net)) return no('slow');
    if (this.taking.has(me)) return no('one');
    this.taking.set(me, id); // no await since the check: two texts sent together do not both pass
    try {
      const waiting = this.rows(`state IN ('waiting', 'given')`);
      if (waiting.length + this.taking.size > WAITING) return no('full');
      for (const r of waiting) if (r.mark === (await mark(this.env.MARK_KEY, me, r.id))) return no('one');
      const q = hide(text),
        now = Date.now();
      try {
        await this.texts.put(id, { q });
      } catch {
        return no('busy');
      }
      this.cache.set(id, { q }); // never read back what was just written
      this.sql.exec(`INSERT INTO item (id, at, state, mark, due) VALUES (?, ?, 'waiting', ?, ?)`, id, now, mine, now + WAIT);
      this.seat(ws, id);
      this.writer(id, { t: 'took', id, state: 'waiting', q });
    } finally {
      this.taking.delete(me);
    }
    await this.plan();
    const { up, rest } = await this.line.poke(this.ctx.id.name);
    if (rest) return this.miss(id, 'rest');
    if (!up) this.writer(id, { t: 'away', id });
  }
  /** What was asked on this socket, so that its writer is found when it is missed. */
  seat(ws: WebSocket, id: string) {
    const a = ws.deserializeAttachment() as Seat;
    ws.serializeAttachment({ ...a, ids: [...a.ids.filter((x) => x !== id), id].slice(-5) });
  }

  async take(id: string, me: string) {
    const r = this.row(id);
    if (r && r.state !== 'gone' && r.mark === (await mark(this.env.MARK_KEY, me, id))) await this.remove(id);
  }
  async report(ws: WebSocket, id: string, me: string) {
    const r = this.row(id);
    if (r?.state !== 'done') return;
    const { net, who } = ws.deserializeAttachment() as Seat;
    if (this.hit(`report:${who}`, A_MINUTE.report)) return;
    // one network address counts once; in a venue, where everybody has the same one, one browser does
    const by = await mark(this.env.MARK_KEY, (this.env as { VENUE?: string }).VENUE === '1' ? me : net, id, 'report');
    this.sql.exec('INSERT OR IGNORE INTO report VALUES (?, ?)', id, by);
    if ((this.sql.exec('SELECT count(*) AS c FROM report WHERE id = ?', id).one().c as number) >= REPORTS) await this.remove(id);
  }

  /** Off the wall for everybody, then its text. */
  async remove(id: string) {
    const r = this.row(id);
    if (!r) return;
    const shown = r.state === 'done' || this.live.has(id);
    this.stop(id);
    this.cache.delete(id);
    this.set(id, 'gone', Date.now() + STONE);
    this.sql.exec('DELETE FROM report WHERE id = ?', id);
    if (shown) this.all({ t: 'gone', id });
    await this.texts.drop(id).catch(() => {}); // the alarm tries again before the row goes
    await this.plan();
  }
  async miss(id: string, why: string) {
    const shown = this.live.has(id);
    this.stop(id);
    this.cache.delete(id);
    this.set(id, 'missed', Date.now() + STONE);
    if (why === 'late') this.meta('missed', JSON.stringify([...this.lately(), Date.now()].slice(-20)));
    if (shown) this.all({ t: 'gone', id });
    this.writer(id, why === 'card' ? { t: 'card', id, text: CARD } : { t: 'no', id, why });
    await this.texts.drop(id).catch(() => {});
    await this.plan();
  }
  /** The day's answers are used up: whoever waits is told now. */
  async rest() {
    for (const r of this.rows(`state = 'waiting'`)) await this.miss(r.id, 'rest');
  }
  lately() {
    return (JSON.parse(this.meta('missed') ?? '[]') as number[]).filter((t) => t > Date.now() - 3_600_000);
  }
  stop(id: string) {
    const l = this.live.get(id);
    if (l) {
      clearTimeout(l.timer);
      this.live.delete(id);
    }
  }

  /* ---- what the line calls ---- */
  /** The next text, or one whose job died with an earlier line. */
  async next(boot: string): Promise<{ id: string; try: number; text: string } | null> {
    const r = this.rows(`state = 'waiting' OR (state = 'given' AND boot <> ?) ORDER BY at, rowid LIMIT 1`, boot)[0];
    if (!r) return null;
    if (r.try >= TRIES) {
      await this.miss(r.id, 'late');
      return this.next(boot);
    }
    this.sql.exec(
      `UPDATE item SET state = 'given', try = try + 1, boot = ?, due = ? WHERE id = ?`,
      boot,
      Date.now() + ANSWER + 30_000,
      r.id,
    );
    await this.plan();
    const t = this.cache.get(r.id) ?? (await this.texts.get(r.id).catch(() => null));
    if (!t) {
      this.sql.exec(`UPDATE item SET state = 'given', boot = '', due = ? WHERE id = ?`, Date.now() + 30_000, r.id);
      await this.plan();
      return null;
    }
    this.cache.set(r.id, t);
    return { id: r.id, try: r.try + 1, text: t.q };
  }
  now(id: string, n: number) {
    const r = this.row(id);
    return r?.state === 'given' && r.try === n ? r : undefined;
  }
  /** False when nobody waits for it any more. */
  async piece(id: string, n: number, i: number, text: string): Promise<boolean> {
    const r = this.now(id, n),
      q = this.cache.get(id)?.q ?? (await this.texts.get(id).catch(() => null))?.q;
    if (!r || !q || !this.now(id, n)) return false;
    if (leaks(text, (this.env as { WORDS?: string }).WORDS)) {
      await this.miss(id, 'refused');
      return false;
    }
    let l = this.live.get(id);
    if (!l || l.try !== n) {
      if (i !== 0) {
        await this.fail(id, n, 'lost');
        return false;
      } // this object was reset while the line went on: from the beginning, with the next try
      this.stop(id);
      // its place on the wall is where people first saw it: a number given earlier would leave a gap for each refused one
      const place = r.n ?? (this.sql.exec('SELECT coalesce(max(n), 0) + 1 AS n FROM item').one().n as number);
      this.sql.exec('UPDATE item SET n = ? WHERE id = ?', place, id);
      l = { q, n: place, at: r.at, try: n, said: [], timer: setTimeout(() => void this.fail(id, n, 'late'), ANSWER + 10_000) };
      this.live.set(id, l);
      this.all({ t: 'begin', id, n: place, at: minute(r.at), q, try: n });
    }
    if (i !== l.said.length) return i < l.said.length;
    l.said.push(text);
    this.all({ t: 'say', id, try: n, i, text });
    return true;
  }
  async end(id: string, n: number) {
    const l = this.live.get(id);
    if (!l || !this.now(id, n)) return this.fail(id, n, 'fail');
    const t = { q: l.q, a: l.said.join(' ') };
    if (!(await this.keep(id, t))) return this.fail(id, n, 'fail');
    if (!this.now(id, n)) return void (await this.texts.drop(id).catch(() => {})); // taken back during the await
    this.cache.set(id, t);
    this.stop(id);
    this.set(id, 'done', Date.now() + KEEP);
    this.all({ t: 'done', id });
    await this.plan();
  }
  /** KV refuses a second write of one key within a second: an answer can be quicker than that. */
  async keep(id: string, t: Text) {
    for (let i = 0; i < 3; i++) {
      try {
        await this.texts.put(id, t);
        return true;
      } catch {
        await new Promise((ok) => setTimeout(ok, 1_100));
      }
    }
    return false;
  }
  async fail(id: string, n: number, why: string) {
    const r = this.now(id, n);
    if (!r) return;
    if (why === 'refused' || why === 'card') return this.miss(id, why);
    if (r.try >= TRIES || Date.now() > r.at + WAIT) return this.miss(id, 'late');
    this.set(id, 'waiting', r.at + WAIT);
    await this.plan();
  }
  status() {
    const r = this.rows(`state IN ('waiting', 'given') ORDER BY at LIMIT 1`)[0];
    return {
      boot: this.boot,
      version: this.env.VERSION.id || 'dev',
      oldest: r ? Math.round((Date.now() - r.at) / 1000) : 0,
      missed: this.lately().length,
      open: this.open,
    };
  }
  async operate(m: { open?: boolean; remove?: string }) {
    if (typeof m.open === 'boolean') {
      this.meta('open', m.open ? '1' : '0');
      this.all({ t: 'open', open: m.open });
    }
    if (typeof m.remove === 'string') await this.remove(m.remove);
    return this.status();
  }

  async alarm() {
    const now = Date.now();
    let poke = false;
    for (const r of this.rows('due <= ?', now)) {
      if (r.state === 'done') await this.remove(r.id);
      else if (r.state === 'waiting') await this.miss(r.id, 'late');
      else if (r.state === 'given') {
        await this.fail(r.id, r.try, 'late');
        poke = true;
      } else {
        await this.texts.drop(r.id);
        this.sql.exec('DELETE FROM item WHERE id = ?', r.id);
      }
    }
    await this.plan();
    if (poke) await this.line.poke();
  }
}
