// In the project: helper/helper.mjs
/* Connects out to the room, takes a text, sends back an answer in whole sentences. Logs times and lengths, never a word. */
import { randomUUID } from 'node:crypto';
import { SHAPE as OWN } from '../src/limits.ts';
const env = (k, d) => {
  const v = process.env[k] ?? d;
  delete process.env[k];
  return v;
};
const KEY = env('HELPER_KEY'),
  BASE = env('ROOM_URL', 'http://localhost:8787'),
  SEAT = env('SEAT', 'a'),
  WIDTH = Number(env('WIDTH', '2')),
  SHAPE = Number(env('SHAPE', String(OWN)));
const { answer } = await import(env('ADAPTER', './stand-in.mjs'));
const ONE = randomUUID(),
  LIMIT = 110_000,
  LONGEST = 1_500,
  jobs = new Map();
const log = (...a) => console.log(new Date().toISOString(), SEAT, ONE.slice(0, 4), ...a);
if (!KEY) {
  log('no key');
  process.exit(1);
}

let ws,
  leaving = false,
  wait = 1_000;
const send = (m) => {
  if (ws?.readyState === WebSocket.OPEN) ws.send(JSON.stringify(m));
};

async function work({ key, text }) {
  const stop = new AbortController(),
    t0 = Date.now(),
    end = setTimeout(() => stop.abort(new Error('time')), LIMIT);
  jobs.set(key, stop);
  let held = '',
    ok = false,
    i = 0,
    long = 0,
    why = '',
    verdict = '';
  const out = (all) => {
    for (;;) {
      const m = held.match(/^[\s\S]*?[.!?\u2026\u3002\uff01\uff1f]+(?=\s)/) ?? (all && held.trim() ? [held] : null);
      if (!m) return;
      held = held.slice(m[0].length);
      const s = m[0].trim();
      if (!s) return;
      send({ t: 'say', key, i: i++, text: s });
      long += s.length;
    }
  };
  try {
    for await (const s of answer(text.replace(/[<>]/g, ' '), stop.signal)) {
      held += s;
      if (!ok) {
        const at = held.indexOf('\n');
        if (at < 0) {
          if (held.length > 20) break;
          continue;
        }
        verdict = held.slice(0, at).trim();
        if (verdict !== 'OK') break;
        held = held.slice(at + 1);
        ok = true;
        send({ t: 'ok', key });
      }
      out(false);
      if (long > LONGEST) {
        held = '';
        break;
      }
    }
    if (ok) out(true);
    else why = verdict === 'CARE' ? 'card' : 'refused';
    if (ok && !i) why = 'fail';
  } catch (e) {
    why = stop.signal.aborted ? 'stopped' : 'fail';
  }
  clearTimeout(end);
  jobs.delete(key);
  if (why !== 'stopped' || Date.now() - t0 >= LIMIT) send(why ? { t: 'no', key, why } : { t: 'done', key });
  log(why || 'done', `${Date.now() - t0}ms`, `${i} sentences`, `${long} letters`);
  if (leaving && !jobs.size) quit();
}

/** 0 when a newer process has the seat, which a service manager that restarts on failure leaves alone; 75 when it was asked to restart. */
let code = 0;
const quit = () => {
  if (ws?.readyState !== WebSocket.OPEN) {
    log('left', code);
    process.exit(code);
  }
  ws.close(); // and not exit here: the last words may still be on their way out
  setTimeout(() => process.exit(code), 3_000);
};
function leave(n) {
  if (leaving) return;
  leaving = true;
  code = n;
  log('leaving', jobs.size);
  if (!jobs.size) quit();
}
process.on('SIGTERM', () => {
  send({ t: 'leave' });
  setTimeout(() => leave(75), 200); // a text may be on its way
});

function join() {
  ws = new WebSocket(new URL('/line', BASE.replace(/^http/, 'ws')), {
    headers: {
      'authorization': `Bearer ${KEY}`,
      'x-helper-seat': SEAT,
      'x-helper-process': ONE,
      'x-helper-shape': String(SHAPE),
      'x-helper-width': String(WIDTH),
    },
  });
  const mine = ws;
  let heard = Date.now(),
    beat;
  ws.onopen = () => {
    log('joined');
    wait = 1_000;
    beat = setInterval(() => {
      if (Date.now() - heard > 70_000) mine.close();
      else mine.send('ping');
    }, 25_000);
  };
  ws.onmessage = ({ data }) => {
    heard = Date.now();
    if (data === 'pong') return;
    const m = JSON.parse(data);
    if (m.t === 'job') void work(m);
    if (m.t === 'drop') jobs.get(m.key)?.abort(new Error('drop'));
    if (m.t === 'leave') leave(0);
  };
  ws.onclose = ({ code }) => {
    clearInterval(beat);
    log('closed', code);
    for (const j of jobs.values()) j.abort(new Error('lost'));
    if (leaving) quit();
    setTimeout(join, wait * (0.5 + Math.random()));
    wait = Math.min(30_000, wait * 2);
  };
  ws.onerror = () => {};
}
join();
