// In the project: proof/proof.mjs
/* The proof against the real runtime on this machine: two clients, sleep, restarts, lost helpers, the swap.
   node proof/proof.mjs                          all of it, with a server and helpers of its own
   node proof/proof.mjs 'sleeps|swap'            the lines that match
   ROOM_URL=https://... node proof/proof.mjs     in the test room of a room that runs, with the stand-in connected: the lines that stop nothing */
import { spawn, execFileSync } from 'node:child_process';
import { createServer } from 'node:net';
import { readFileSync, mkdtempSync, rmSync, openSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import assert from 'node:assert/strict';
import { Client } from '../public/client.js';

const root = new URL('..', import.meta.url).pathname,
  dir = mkdtempSync(join(tmpdir(), 'room-')),
  store = join(dir, 'state');
const port = await new Promise((ok) => {
  const s = createServer().listen(0, () => {
    const { port } = s.address();
    s.close(() => ok(port));
  });
});
const live = process.env.ROOM_URL?.replace(/\/$/, ''),
  ours = live ? 'test' : 'main',
  base = live ?? `http://localhost:${port}`,
  secrets = Object.fromEntries(
    readFileSync(join(root, '.dev.vars'), 'utf8')
      .trim()
      .split('\n')
      .map((l) => l.split('=')),
  );
const running = new Set();
const run = (cmd, args, env, name) => {
  const out = openSync(join(dir, `${name}.log`), 'a');
  const p = spawn(cmd, args, { cwd: root, env: { ...process.env, ...env }, detached: true, stdio: ['ignore', out, out] });
  running.add(p);
  p.on('exit', (code) => {
    running.delete(p);
    p.over = code ?? 'signal';
  });
  return p;
};
const stop = async (p, sig = 'SIGKILL') => {
  if (p.over !== undefined) return;
  try {
    process.kill(-p.pid, sig);
  } catch {
    /* gone */
  }
  await until(() => p.over !== undefined, 'a process to end');
};
const rest = (ms) => new Promise((r) => setTimeout(r, ms));
const until = async (f, what, ms = 30_000) => {
  for (const t = Date.now(); ;) {
    const x = await f();
    if (x) return x;
    if (Date.now() - t > ms) throw new Error(`waited in vain for ${what}`);
    await rest(50);
  }
};
const health = () =>
  fetch(`${base}/health`)
    .then((r) => r.json())
    .catch(() => null);
const server = async () => {
  const p = run(
    'node_modules/.bin/wrangler',
    ['dev', '--port', String(port), '--persist-to', store, '--var', 'VENUE:1', '--show-interactive-dev-session=false'],
    { WRANGLER_SEND_METRICS: 'false' },
    'server',
  );
  await until(health, 'the server', 60_000);
  return p;
};
const helper = (seat, more = {}) =>
  run(
    process.execPath,
    ['helper/helper.mjs'],
    { HELPER_KEY: secrets.HELPER_KEY, ROOM_URL: base, SEAT: seat, ...more },
    `helper-${seat}`,
  );
const memory = () => {
  const m = new Map();
  return { getItem: (k) => m.get(k) ?? null, setItem: (k, v) => void m.set(k, v) };
};
const client = async (room = ours) => {
  const c = new Client({ url: `${base.replace('http', 'ws')}/ws?room=${room}`, store: memory(), first: 300 });
  c.options = { headers: { origin: base } };
  c.join();
  await until(() => c.boot, 'a room');
  return c;
};
const host = (m, room = 'main') =>
  fetch(`${base}/keeper?room=${room}`, {
    method: 'POST',
    headers: { authorization: `Bearer ${secrets.KEEPER_KEY}` },
    body: JSON.stringify(m),
  }).then((r) => r.json());
/** Each from a browser of its own, which becomes A, or the flood guard answers some of them. */
let A;
const ask = async (text) => {
  A = await client();
  return A.ask(text);
};
const find = (c, id) => c.list().find((x) => x.id === id),
  done = (c, id) => until(() => c.items.get(id)?.a, `the answer of ${id.slice(0, 4)}`, 60_000),
  got = (c, t, id) => c.got.filter((m) => m.t === t && (!id || m.id === id));
/** `alone`: it stops a program or needs the keeper's key, and is left out against a room that runs. */
const line = async (name, f, alone = false) => {
  if ((only && !name.match(only)) || (alone && live)) return;
  const t = Date.now();
  try {
    const more = await f();
    console.log('ok  ', name, more ?? '', `${((Date.now() - t) / 1000).toFixed(1)}s`);
  } catch (e) {
    bad++;
    console.log('FAIL', name, e.message.split('\n').slice(0, 12).join('\n     '));
  }
};
for (const sig of ['SIGTERM', 'SIGINT'])
  process.on(sig, () => {
    for (const p of running)
      try {
        process.kill(-p.pid, 'SIGKILL');
      } catch {
        /* gone */
      }
    process.exit(1);
  });
let bad = 0,
  srv,
  one,
  two;
const only = process.argv[2];
/** The lines below the killed helper go on with seat b alone, also where that line was left out. */
const bAlone = async () => {
  if (two) return;
  await stop(one);
  two = helper('b');
  await until(async () => (await health())?.seats.join() === 'b', 'seat b alone');
};

try {
  if (!live) {
    srv = await server();
    one = helper('a');
  }
  await until(async () => (await health())?.seats.length, 'a helper');
  const B = await client();
  await line('A asks, B watches', async () => {
    const id = await ask('What is a room?');
    await done(B, id);
    await done(A, id);
    assert.equal(find(A, id).a, find(B, id).a);
    assert.deepEqual(
      got(B, 'say').map((m) => m.i),
      [0, 1, 2],
    );
    assert.equal(
      B.got.findIndex((m) => m.id === id),
      B.got.findIndex((m) => m.t === 'begin'),
    );
  });
  await line('C joins in the middle', async () => {
    const id = await ask('A long one');
    await until(() => B.items.get(id)?.said?.length >= 3, 'three pieces');
    const C = await client();
    const had = C.items.get(id).said.length;
    await done(C, id);
    await done(B, id);
    assert.equal(find(C, id).a, find(B, id).a);
    C.stopped = true;
    C.ws.close();
    return `joined at ${had}`;
  });
  await line('silent for 15 seconds', async () => {
    const id = await ask('A slow one');
    await done(B, id);
    assert.deepEqual(
      got(B, 'begin', id).map((m) => m.try),
      [1],
    );
  });
  await line('silent for 15 seconds in the middle', async () => {
    const id = await ask('With a pause');
    await done(B, id);
    assert.deepEqual(
      got(B, 'begin', id).map((m) => m.try),
      [1],
    );
    assert.match(find(B, id).a, /question\. I am .* later\.$/);
  });
  await line('it sleeps, and both are still there', async () => {
    const before = await client(),
      boot = before.boot;
    await rest(15_000);
    const C = await client();
    assert.notEqual(C.boot, boot, 'the room never slept');
    const id = before.ask('After the sleep?');
    await done(B, id);
    await done(before, id);
    assert.equal(got(before, 'room').length, 1);
    assert.equal(got(B, 'room').length, 1);
  });
  await line(
    'a helper killed in the middle, seat b there',
    async () => {
      two = helper('b');
      await until(async () => (await health())?.seats.includes('b'), 'seat b');
      const id = await ask('Another long one');
      await until(() => B.items.get(id)?.said?.length >= 3, 'three pieces');
      await stop(one);
      await done(B, id);
      await done(A, id);
      assert.deepEqual(
        got(B, 'begin', id).map((m) => m.try),
        [1, 2],
      );
      assert.equal(find(A, id).a, find(B, id).a);
      assert.match(find(B, id).a, /^Sentence 1 .*Sentence 10 of ten\.$/);
    },
    true,
  );
  await line(
    'the swap on one seat',
    async () => {
      await bAlone();
      const id = await ask('The third long one');
      await until(() => B.items.get(id)?.said?.length >= 3, 'three pieces');
      const old = two;
      two = helper('b');
      const next = (await client()).ask('Who takes this?');
      await done(B, id);
      assert.deepEqual(
        got(B, 'begin', id).map((m) => m.try),
        [1],
      );
      await until(() => old.over === 0, 'the old one to leave');
      await done(B, next);
      return 'old one left by itself';
    },
    true,
  );
  await line(
    'a helper asked to restart',
    async () => {
      await bAlone();
      const id = await ask('The next long one');
      await until(() => B.items.get(id)?.said?.length >= 3, 'three pieces');
      const old = two;
      process.kill(old.pid, 'SIGTERM');
      await until(async () => !(await health()).seats.length, 'it to take nothing more');
      const next = (await client()).ask('Who takes this one?');
      await until(() => old.over !== undefined, 'it to end');
      assert.equal(old.over, 75, 'what the service manager restarts');
      assert.ok(find(B, id).a.endsWith('Sentence 10 of ten.'));
      assert.deepEqual(
        got(B, 'begin', id).map((m) => m.try),
        [1],
      );
      two = helper('b'); // as the service manager does
      await done(B, next);
    },
    true,
  );
  await line(
    'the server stopped in the middle, same storage',
    async () => {
      const id = await ask('The fourth long one');
      await until(() => B.items.get(id)?.said?.length >= 3, 'three pieces');
      await stop(srv);
      srv = await server();
      await done(B, id);
      await done(A, id);
      assert.equal(B.list().filter((x) => x.id === id).length, 1);
      assert.match(find(B, id).a, /^Sentence 1 .*Sentence 10 of ten\.$/);
      return `try ${B.items.get(id).try}, B joined ${got(B, 'room').length} times`;
    },
    true,
  );
  await line(
    'the server stopped right after the ask',
    async () => {
      const id = await ask('Did this arrive?');
      await stop(srv);
      srv = await server();
      await done(B, id);
      assert.equal(B.list().filter((x) => x.id === id).length, 1);
    },
    true,
  );
  await line(
    'another shape alone gets nothing',
    async () => {
      await bAlone();
      await stop(two);
      two = helper('b', { SHAPE: '99' });
      await until(async () => (await health())?.other === 1, 'the other shape');
      const id = await ask('Anyone?');
      await until(() => got(A, 'took', id).length, 'took');
      await rest(2_000);
      assert.equal(got(B, 'begin', id).length, 0);
      const h = await health();
      assert.deepEqual(h.seats, []);
      await stop(two);
      two = helper('b');
      await done(B, id);
    },
    true,
  );
  await line('the same ask twice at once', async () => {
    const D = await client(),
      id = crypto.randomUUID();
    for (let i = 0; i < 2; i++) D.send({ t: 'ask', id, text: 'Twice?', me: D.me });
    await done(B, id);
    assert.equal(got(B, 'begin', id).length, 1);
  });
  await line('40 from one browser', async () => {
    const D = await client(),
      n = B.got.length,
      ids = Array.from({ length: 40 }, () => D.ask('many, and slow'));
    await until(() => got(D, 'no').length >= 39, 'the noes');
    const why = Object.groupBy(got(D, 'no'), (m) => m.why);
    assert.deepEqual([got(D, 'took').length, why.one.length, why.slow.length], [1, 2, 37]);
    assert.equal(B.got.length, n);
    D.take(ids.find((id) => got(D, 'took', id).length));
  });
  let phone, phoner;
  await line('the card, a number, what the model leaks', async () => {
    const D = await client(),
      n = B.got.length;
    D.ask('zebracard I want to die');
    await until(() => got(D, 'card').length, 'the card');
    assert.equal(B.got.length, n);
    phoner = D.me;
    phone = D.ask('zebraphone +1 555 010 7788');
    await until(() => got(D, 'took', phone).length, 'took');
    assert.equal(got(D, 'took', phone)[0].q, 'zebraphone [hidden]');
    await done(B, phone);
    const E = await client(),
      id = E.ask('leak');
    await until(() => got(E, 'no', id).length, 'the no');
    assert.equal(find(B, id), undefined);
    assert.ok(!JSON.stringify(B.got).includes('example.org'));
  });
  await line('take and report', async () => {
    const D = await client(),
      id = D.ask('zebratake this back');
    await done(B, id);
    D.take(id);
    await until(() => !find(B, id), 'gone');
    const other = (await client()).ask('zebrareport this');
    await done(B, other);
    if (live) return; // three reports need three network addresses there
    for (let i = 0; i < 3; i++) (await client()).report(other);
    await until(() => !find(B, other), 'gone after three');
  });
  await line(
    'closed, and the test room beside it',
    async () => {
      await host({ open: false });
      const D = await client(),
        id = D.ask('May I?');
      assert.equal((await until(() => got(D, 'no', id)[0], 'no')).why, 'closed');
      const n = B.got.length,
        T = await client('test'),
        t = T.ask('zebratest hello');
      await done(T, t);
      assert.equal(B.got.length, n);
      await host({ open: true });
    },
    true,
  );
  await line('doors', async () => {
    const s = async (path, h = {}) => (await fetch(base + path, { headers: h })).status;
    assert.deepEqual(
      [await s('/line'), await s('/ws'), await s('/?room=made-up'), await s('/app.js'), await s('/')],
      [401, 426, 404, 200, 200],
    );
    const r = new WebSocket(`${base.replace('http', 'ws')}/ws`, { headers: { origin: 'https://elsewhere.example' } });
    assert.equal(
      await new Promise((ok) => {
        r.onopen = () => ok('open');
        r.onerror = () => ok('refused');
      }),
      'refused',
    );
  });
  await rest(500);
  if (srv) await stop(srv, 'SIGTERM');
  await rest(500);
  await line(
    'nothing on the disk that must not be there',
    () => {
      const where = (w) => {
        try {
          return execFileSync('grep', ['-rla', w, store], { encoding: 'utf8' })
            .trim()
            .split('\n')
            .map((x) => x.replace(store, ''));
        } catch {
          return [];
        }
      };
      const out = Object.fromEntries(
        ['zebracard', '555 010 7788', 'zebraphone', 'zebratake', 'zebrareport', 'zebratest', phoner].map((w) => [
          w.slice(0, 11),
          where(w),
        ]),
      );
      console.log(out);
      for (const w of ['zebracard', '555 010 778', 'zebratake', 'zebrareport', phoner.slice(0, 11)])
        assert.deepEqual(out[w], [], w);
    },
    true,
  );
} catch (e) {
  bad++;
  console.log('FAIL', e);
} finally {
  for (const p of running) await stop(p).catch(() => {});
  if (!process.env.LEAVE) rmSync(dir, { recursive: true, force: true });
  else console.log(dir);
}
console.log(bad ? `${bad} failed` : 'all held');
process.exit(bad ? 1 : 0);
