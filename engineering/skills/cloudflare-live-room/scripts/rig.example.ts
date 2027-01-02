// In the project: test/rig.ts
import { after } from 'node:test';
import { registerHooks } from 'node:module';
import { DatabaseSync } from 'node:sqlite';
registerHooks({
  resolve: (s, c, next) =>
    s === 'cloudflare:workers'
      ? { url: 'data:text/javascript,export class DurableObject{constructor(c,e){this.ctx=c;this.env=e}}', shortCircuit: true }
      : next(s, c),
});
Object.assign(globalThis, { WebSocketRequestResponsePair: class {} });
const { Room } = await import('../src/room.ts');
const { Line } = await import('../src/line.ts');
const { SHAPE } = await import('../src/limits.ts');
type Any = any;
const made: Any[] = [];
after(() => {
  for (const r of made) for (const x of [...(r.live ?? r.jobs).values()]) clearTimeout(x.timer);
}); // or Node.js waits for the deadline of every answer left open
export const X = 'a'.repeat(32),
  Y = 'b'.repeat(32),
  Z = 'c'.repeat(32),
  id = (n: number) => `${String(n).padStart(8, '0')}-0000-4000-8000-000000000000`;

/** What outlives the object: its storage and KV. The same one in a second rig is a deploy. */
export const disk = () => ({
  db: new DatabaseSync(':memory:'),
  kv: new Map<string, string>(),
  alarm: null as number | null,
  puts: 0,
  bad: '',
});
const store = (db: DatabaseSync) => ({
  exec: (q: string, ...p: Any[]) => {
    const s = db.prepare(q);
    const all = /^\s*SELECT/i.test(q) ? s.all(...p) : (s.run(...p), []);
    return { toArray: () => all.map((r) => ({ ...r })), one: () => ({ ...all[0] }) };
  },
});
const sock = (a: Any) => {
  const s = {
    got: [] as Any[],
    readyState: 1,
    code: 0,
    broken: false,
    send: (m: string) => {
      if (s.readyState !== 1) throw new Error('closed');
      s.got.push(JSON.parse(m));
    },
    close: (c: number) => {
      s.readyState = 3;
      s.code = c;
    },
    serializeAttachment: (x: Any) => {
      a = structuredClone(x);
    },
    deserializeAttachment: () => a,
  };
  return s;
};
export function rig(d = disk(), name = 'main', more = {}) {
  const socks: Any[] = [],
    jobs: Any[] = [];
  const sql = store(d.db);
  const ctx = {
    id: { name },
    storage: {
      sql,
      setAlarm: async (t: number) => {
        d.alarm = t;
      },
    },
    setWebSocketAutoResponse() {},
    getWebSockets: () => socks.filter((s) => s.readyState === 1),
    waitUntil() {},
  };
  const TEXTS = {
    get: async (k: string) => {
      await 0;
      if (d.bad === 'get') throw new Error('KV');
      return JSON.parse(d.kv.get(k) ?? 'null');
    },
    put: async (k: string, v: string) => {
      await new Promise((ok) => setTimeout(ok, 5)); // as slow as the real one is beside a message, or a race never shows
      if (d.bad === 'put') throw new Error('KV');
      d.puts++;
      d.kv.set(k, v);
    },
    delete: async (k: string) => {
      if (d.bad === 'delete') throw new Error('KV');
      d.kv.delete(k);
    },
  };
  const line = { up: true, rest: false, pokes: 0, poke: async () => (line.pokes++, { up: line.up, rest: line.rest }) };
  const r = new (Room as Any)(ctx, {
    TEXTS,
    MARK_KEY: 'k',
    VERSION: { id: 'v1' },
    LINE: { idFromName: () => '', get: () => line },
    ...more,
  });
  made.push(r);
  const w = {
    r,
    d,
    line,
    jobs,
    /** Each from an address of its own, unless one is named. */
    join: async (net = `net${socks.length}`) => {
      await r.load();
      const s = sock({ net, who: '', ids: [] });
      socks.push(s);
      s.send(JSON.stringify(r.snapshot()));
      return s;
    },
    tell: (s: Any, m: object) => r.webSocketMessage(s, JSON.stringify(m)) as Promise<void>,
    ask: async (me: string, i: string, text: string) => {
      const s = await w.join();
      await w.tell(s, { t: 'ask', id: i, me, text });
      return s;
    },
    report: async (me: string, i: string, net?: string) => {
      const s = await w.join(net);
      await w.tell(s, { t: 'report', id: i, me });
      return s;
    },
    /** A line and a helper in two lines: pull, then the pieces. */
    pull: async (boot = 'line') => {
      const j = await r.next(boot);
      if (j) jobs.push({ text: j.text, try: j.try });
      return j;
    },
    answer: async (said = ['One.', 'Two.']) => {
      const j = await w.pull();
      if (!j) return;
      for (const [i, s] of said.entries()) if (!(await r.piece(j.id, j.try, i, s))) return j;
      await r.end(j.id, j.try);
      return j;
    },
    later: async (ms: number) => {
      d.db.prepare('UPDATE item SET due = due - ?, at = at - ?').run(ms, ms);
      await r.alarm();
    },
    stored: () => ({
      item: d.db
        .prepare('SELECT * FROM item ORDER BY n')
        .all()
        .map((x) => ({ ...x })),
      report: d.db
        .prepare('SELECT * FROM report ORDER BY rowid')
        .all()
        .map((x) => ({ ...x })),
      kv: [...d.kv],
    }),
  };
  return w;
}
/** The real line over rooms whose calls the test plays. Each `sit` is a helper that connected. */
export function lineRig(db = new DatabaseSync(':memory:')) {
  const socks: Any[] = [],
    calls: Any[] = [],
    texts: Any[] = [];
  const rooms = (name: string) => ({
    next: async () => (w.before(), name === 'main' ? (texts.shift() ?? null) : null),
    piece: async (...a: Any[]) => (calls.push(['piece', ...a]), w.piece()),
    end: async (...a: Any[]) => void calls.push(['end', ...a]),
    fail: async (...a: Any[]) => void calls.push(['fail', ...a]),
    rest: async () => void calls.push(['rest']),
  });
  const ctx = {
    storage: { sql: store(db) },
    setWebSocketAutoResponse() {},
    getWebSockets: () => socks.filter((s) => s.readyState === 1),
    waitUntil() {},
  };
  const l = new (Line as Any)(ctx, { VERSION: { id: 'v1' }, ROOM: { idFromName: (n: string) => n, get: rooms } });
  made.push(l);
  const w = {
    l,
    db,
    calls,
    texts,
    before: () => {},
    piece: async (): Promise<boolean> => true,
    sit: async (more = {}) => {
      const s = sock(null);
      socks.push(s);
      const a = {
        sid: `sid${socks.length}`,
        seat: 'a',
        process: `p${socks.length}`,
        shape: SHAPE,
        width: 1,
        old: false,
        ...more,
      };
      await l.sit(s, a);
      await l.pull();
      return s;
    },
    say: (s: Any, m: object) => l.webSocketMessage(s, JSON.stringify(m)) as Promise<void>,
    close: async (s: Any) => {
      s.readyState = 3;
      await l.webSocketClose(s, 1006);
    },
  };
  return w;
}

/** Random and timed values by the order of their first appearance in the whole: two equal marks become one name. */
export const plain = (x: unknown) => {
  const names = new Map<string, string>();
  const name = (k: string, v: unknown) => {
    const key = `${k}=${v}`;
    if (!names.has(key)) names.set(key, `${k}${names.size}`);
    return names.get(key);
  };
  return JSON.parse(JSON.stringify(x), (k, v) =>
    k === 'mark' && v ? name('mark', v) : ['at', 'now', 'due', 'boot'].includes(k) ? '' : v,
  );
};
