// In the project: src/line.ts
import { DurableObject } from 'cloudflare:workers';
import { ANSWER, A_DAY, ROOMS, SHAPE } from './limits.ts';
import { same } from './guards.ts';
import type { Room } from './room.ts';

type Seat = { sid: string; seat: string; process: string; shape: number; width: number; old: boolean };
type Job = {
  key: string;
  room: string;
  id: string;
  try: number;
  sid: string;
  timer: ReturnType<typeof setTimeout>;
  tail: Promise<unknown>;
};

export class Line extends DurableObject<Env> {
  boot = crypto.randomUUID().slice(0, 8);
  jobs = new Map<string, Job>();
  tail: Promise<unknown> = Promise.resolve();

  constructor(ctx: DurableObjectState, env: Env) {
    super(ctx, env);
    ctx.storage.sql.exec('CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT)');
    ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('ping', 'pong'));
  }
  meta(k: string, v?: string | null) {
    const sql = this.ctx.storage.sql;
    if (v === null) sql.exec('DELETE FROM meta WHERE k = ?', k);
    else if (v !== undefined) sql.exec('INSERT OR REPLACE INTO meta VALUES (?, ?)', k, v);
    return sql.exec('SELECT v FROM meta WHERE k = ?', k).toArray()[0]?.v as string | undefined;
  }
  room(name: string) {
    return this.env.ROOM.get(this.env.ROOM.idFromName(name)) as unknown as DurableObjectStub<Room>;
  }
  seats() {
    return this.ctx
      .getWebSockets()
      .filter((w) => w.readyState === 1)
      .map((ws) => ({ ws, a: ws.deserializeAttachment() as Seat }));
  }
  /** Those of one seat that may take work: `b` only while there is no `a`. */
  able() {
    const all = this.seats()
      .filter(({ a }) => !a.old && a.shape === SHAPE)
      .sort((x, y) => x.a.seat.localeCompare(y.a.seat));
    return all.filter((s) => s.a.seat === all[0].a.seat);
  }
  /** Seconds without a helper. Written down, since a field would begin again at every sleep; a reset tells nobody, so the first look counts. */
  away() {
    if (this.able().length) this.meta('left', null);
    else if (!this.meta('left')) this.meta('left', String(Date.now()));
    return this.meta('left') ? Math.round((Date.now() - Number(this.meta('left'))) / 1000) : 0;
  }

  async fetch(req: Request): Promise<Response> {
    if (!(await same(req.headers.get('authorization') ?? '', `Bearer ${this.env.HELPER_KEY}`)))
      return new Response('no', { status: 401 });
    if (req.headers.get('upgrade') !== 'websocket') return Response.json({ shape: SHAPE, version: this.env.VERSION.id || 'dev' });
    const h = (k: string) => req.headers.get(k) ?? '';
    const a: Seat = {
      sid: crypto.randomUUID(),
      seat: h('x-helper-seat') === 'b' ? 'b' : 'a',
      process: h('x-helper-process'),
      shape: Number(h('x-helper-shape')),
      width: Math.min(8, Math.max(1, Number(h('x-helper-width')) || 1)),
      old: false,
    };
    const [theirs, ws] = Object.values(new WebSocketPair());
    this.ctx.acceptWebSocket(ws);
    await this.sit(ws, a);
    return new Response(null, { status: 101, webSocket: theirs });
  }
  async sit(ws: WebSocket, a: Seat) {
    const before = this.seats().filter((s) => s.ws !== ws && s.a?.seat === a.seat);
    ws.serializeAttachment(a);
    const leave = (s: { ws: WebSocket; a: Seat }) => {
      s.ws.serializeAttachment({ ...s.a, old: true });
      s.ws.send(JSON.stringify({ t: 'leave' }));
    };
    for (const s of before) {
      if (s.a.process === a.process) {
        s.ws.close(4001, 'again');
        await this.lost(s.a.sid);
      } else if (!s.a.old && a.shape === SHAPE) leave(s);
    }
    // one from before the last change, back after the deploy: its seat is taken by the new one
    if (a.shape < SHAPE && before.some((s) => s.a.shape === SHAPE && !s.a.old)) leave({ ws, a });
    this.away();
    this.ctx.waitUntil(this.pull());
  }

  /** One pull at a time, or two would count the same free place. */
  pull() {
    return (this.tail = this.tail.then(() => this.fill()).catch((e) => console.error('pull', (e as Error).name)));
  }
  async fill() {
    for (;;) {
      const free = () => this.able().find(({ a }) => [...this.jobs.values()].filter((j) => j.sid === a.sid).length < a.width);
      if (!free()) return;
      let got: { name: string; job: { id: string; try: number; text: string } } | undefined;
      for (const name of ROOMS) {
        const job = this.rests(name) ? null : await this.room(name).next(this.boot);
        if (job) {
          got = { name, job };
          break;
        }
      }
      if (!got) return;
      const { name, job } = got,
        key = `${name}:${job.id}:${job.try}`,
        best = free(); // again: the one from before the await may have gone
      if (!best) return void (await this.room(name).fail(job.id, job.try, 'lost'));
      const timer = setTimeout(() => void this.over(key, 'late').then(() => this.pull()), ANSWER);
      this.jobs.set(key, { key, room: name, id: job.id, try: job.try, sid: best.a.sid, timer, tail: Promise.resolve() });
      this.count(name);
      best.ws.send(JSON.stringify({ t: 'job', key, text: job.text }));
      if (this.rests(name)) await this.room(name).rest();
    }
  }
  /** Every text given to the model counts, in the test room too. */
  today(name: string) {
    const [d, n] = (this.meta(`day:${name}`) ?? ':0').split(':');
    return d === new Date().toISOString().slice(0, 10) ? Number(n) : 0;
  }
  count(name: string) {
    this.meta(`day:${name}`, `${new Date().toISOString().slice(0, 10)}:${this.today(name) + 1}`);
  }
  rests(name: string) {
    return this.today(name) >= (A_DAY[name] ?? 0);
  }

  /** A room has a text. `up`: somebody is there, or was within the last 40 seconds. */
  async poke(name = 'main') {
    this.ctx.waitUntil(this.pull());
    return { up: this.away() < 40, rest: this.rests(name) };
  }

  async webSocketMessage(ws: WebSocket, raw: string | ArrayBuffer) {
    const m = JSON.parse(String(raw)) as { t: string; key: string; i: number; text: string; why: string };
    if (m.t === 'leave') {
      // the service manager restarts it: it ends what runs and takes nothing more
      ws.serializeAttachment({ ...(ws.deserializeAttachment() as Seat), old: true });
      this.away();
      return this.pull();
    }
    const j = this.jobs.get(m.key),
      drop = () => ws.send(JSON.stringify({ t: 'drop', key: m.key }));
    if (!j) return m.t === 'say' || m.t === 'ok' ? drop() : undefined;
    if (m.t === 'say') {
      // one after the other; a room that is reset in the middle throws, and the text goes back
      j.tail = j.tail.then(async () => {
        if (!this.jobs.has(m.key)) return;
        const wanted = await this.room(j.room)
          .piece(j.id, j.try, m.i, m.text)
          .catch(() => null);
        if (wanted) return;
        if (wanted === null) await this.over(m.key, 'lost');
        this.forget(m.key);
        drop();
      });
      await j.tail;
    }
    if (m.t === 'done') {
      await j.tail;
      if (this.forget(m.key))
        await this.room(j.room)
          .end(j.id, j.try)
          .catch(() => this.give(j, 'lost'));
    }
    if (m.t === 'no') {
      await j.tail;
      await this.over(m.key, ['refused', 'card'].includes(m.why) ? m.why : 'fail');
    }
    if (!this.jobs.has(m.key)) await this.pull();
  }
  forget(key: string) {
    const j = this.jobs.get(key);
    if (j) {
      clearTimeout(j.timer);
      this.jobs.delete(key);
    }
    return j;
  }
  /** Back to its room. When the room cannot hear it either, the row's own `due` brings it back. Never waits for a pull: a pull may be what called it. */
  async give(j: Job, why: string) {
    await this.room(j.room)
      .fail(j.id, j.try, why)
      .catch(() => {});
  }
  async over(key: string, why: string) {
    const j = this.forget(key);
    if (j) await this.give(j, why);
  }
  async lost(sid: string) {
    for (const j of [...this.jobs.values()]) if (j.sid === sid) await this.over(j.key, 'lost');
  }
  async webSocketClose(ws: WebSocket, code: number) {
    try {
      ws.close(code === 1005 || code === 1006 ? 1000 : code);
    } catch {
      /* closed */
    }
    await this.lost((ws.deserializeAttachment() as Seat).sid);
    this.away();
    await this.pull();
  }

  status() {
    return {
      version: this.env.VERSION.id || 'dev',
      seats: this.seats()
        .filter(({ a }) => !a.old && a.shape === SHAPE)
        .map(({ a }) => a.seat)
        .sort(),
      other: this.seats().filter(({ a }) => a.shape !== SHAPE).length,
      away: this.away(),
      today: this.today('main'),
      rest: this.rests('main'),
    };
  }
}
