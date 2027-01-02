// In the project: src/worker.ts
import { ROOMS } from './limits.ts';
import { same } from './guards.ts';
import type { Room } from './room.ts';
import type { Line } from './line.ts';
export { Room } from './room.ts';
export { Line } from './line.ts';

/** The same four as public/_headers gives the files that never run the Worker. A site that may show the room in a frame is named in frame-ancestors, in both. */
export const GUARD: Record<string, string> = {
  'x-content-type-options': 'nosniff',
  'referrer-policy': 'no-referrer',
  'strict-transport-security': 'max-age=31536000',
  'content-security-policy': "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'",
};
const answer = (body: BodyInit | null, init: ResponseInit = {}) => {
  const r = new Response(body, init);
  for (const [k, v] of Object.entries(GUARD)) r.headers.set(k, v);
  return r;
};

export default {
  async fetch(req, env): Promise<Response> {
    const url = new URL(req.url),
      name = url.searchParams.get('room') ?? 'main';
    const room = (n: string) => env.ROOM.get(env.ROOM.idFromName(n)) as unknown as DurableObjectStub<Room>,
      line = env.LINE.get(env.LINE.idFromName('line')) as unknown as DurableObjectStub<Line>;
    if (url.pathname === '/line') return line.fetch(req);
    if (url.pathname === '/health') {
      const [l, r] = await Promise.all([line.status(), room('main').status()]);
      const well = l.away < 120 && r.oldest < 180 && r.missed < 3;
      return answer(
        JSON.stringify({
          well,
          seats: l.seats,
          other: l.other,
          away: l.away,
          today: l.today,
          oldest: r.oldest,
          missed: r.missed,
          open: r.open,
          versions: [l.version, r.version],
        }),
        { status: well || !r.open ? 200 : 503, headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } },
      );
    }
    if (!ROOMS.includes(name)) return answer('not here', { status: 404 });
    if (url.pathname === '/keeper' && req.method === 'POST') {
      if (!(await same(req.headers.get('authorization') ?? '', `Bearer ${env.KEEPER_KEY}`)))
        return answer('no', { status: 401 });
      return answer(JSON.stringify(await room(name).operate(await req.json())), {
        headers: { 'content-type': 'application/json' },
      });
    }
    if (url.pathname === '/ws') {
      if (req.headers.get('upgrade') !== 'websocket') return answer('a socket, please', { status: 426 });
      const from = req.headers.get('origin');
      if (!from || !URL.canParse(from) || new URL(from).host !== url.host)
        // a sandboxed frame says "null"
        return answer('no', { status: 403 });
      const to = new Request(req);
      to.headers.set('x-net', req.headers.get('cf-connecting-ip') ?? '');
      return room(name).fetch(to);
    }
    if (url.pathname !== '/') {
      const file = await env.ASSETS.fetch(req); // a kind of file that run_worker_first does not name, or a 404
      return answer(file.body, file);
    }
    const page = await env.ASSETS.fetch(new Request(new URL('/', url)));
    const r = answer(page.body, page);
    r.headers.set('cache-control', 'no-cache, no-transform');
    if (name !== 'main') r.headers.set('x-robots-tag', 'noindex');
    return r;
  },
} satisfies ExportedHandler<Env>;
