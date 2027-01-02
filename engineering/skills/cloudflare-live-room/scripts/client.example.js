// In the project: public/client.js
/* What the page knows and how it stays connected. No DOM here, so that the same file is the client of the tests. */
const hex = () => [...crypto.getRandomValues(new Uint8Array(16))].map((b) => b.toString(16).padStart(2, '0')).join('');
const YOUNG = 30 * 60_000;
export class Client {
  constructor({ url, store, on = () => {}, typing = () => false, reload = () => {}, Socket = WebSocket, first = 1_000 }) {
    Object.assign(this, { url, store, on, typing, reload, Socket, first, wait: first, items: new Map(), skew: 0, got: [] });
    this.me = store.getItem('me') ?? hex();
    store.setItem('me', this.me);
  }
  own() {
    return JSON.parse(this.store.getItem('own') ?? '{}');
  }
  keep(f) {
    const o = this.own();
    f(o);
    for (const k of Object.keys(o)) if (Date.now() - o[k].at > 2 * 86_400_000) delete o[k];
    this.store.setItem('own', JSON.stringify(o));
  }
  mine(id) {
    return id in this.own();
  }
  send(m) {
    if (this.ws?.readyState === 1) this.ws.send(JSON.stringify(m));
  }
  ask(text) {
    const id = crypto.randomUUID();
    this.keep((o) => {
      o[id] = { text, at: Date.now() };
    });
    this.send({ t: 'ask', id, text, me: this.me });
    return id;
  }
  resend(id) {
    const o = this.own()[id];
    if (o && !o.end) this.send({ t: 'ask', id, text: o.text, me: this.me });
  }
  take(id) {
    this.send({ t: 'take', id, me: this.me });
  }
  report(id) {
    this.send({ t: 'report', id, me: this.me });
  }
  list() {
    return [...this.items.values()].sort((a, b) => a.n - b.n).map((x) => ({ ...x, a: x.a ?? x.said.join(' ') }));
  }
  /** The same older item for everybody at the same moment, by the clock alone; null while an answer runs. */
  bringBack(period) {
    const l = this.list();
    if (!l.length || [...this.items.values()].some((x) => x.a === undefined)) return null;
    return l[Math.floor((Date.now() + this.skew) / period) % l.length].id;
  }

  join() {
    const ws = (this.ws = new this.Socket(this.url, this.options));
    let held;
    ws.onopen = () => {
      held = setTimeout(() => {
        this.wait = this.first;
      }, 10_000);
      this.beat = setInterval(() => this.check(), 30_000);
    };
    ws.onmessage = ({ data }) => {
      if (ws !== this.ws) return;
      if (data === 'pong') {
        clearTimeout(this.pong);
        this.pong = null;
        return;
      }
      const m = JSON.parse(data);
      this.got.push(m);
      this.hear(m);
    };
    ws.onclose = ({ code }) => {
      clearTimeout(held);
      if (ws !== this.ws) return;
      this.away(code);
    };
    ws.onerror = () => {};
  }
  away(code) {
    clearInterval(this.beat);
    clearTimeout(this.pong);
    this.pong = null;
    this.ws = null;
    this.on('line', false);
    if (this.stopped || code >= 4000) return this.on('no', { why: 'slow' });
    setTimeout(() => this.join(), this.wait * (0.5 + Math.random()));
    this.wait = Math.min(30_000, this.wait * 2);
  }
  /** A connection that looks open may be dead: no pong in five seconds, and it joins again. */
  check() {
    const ws = this.ws;
    if (ws?.readyState !== 1 || this.pong) return;
    ws.send('ping');
    this.pong = setTimeout(() => {
      if (ws === this.ws) {
        this.ws = null;
        ws.close();
        this.away(1006);
      }
    }, 5_000);
  }
  again() {
    const ws = this.ws;
    this.ws = null;
    ws?.close();
    this.away(1000);
  }

  hear(m) {
    const it = this.items.get(m.id);
    if (m.t === 'room') {
      this.boot = m.boot;
      this.skew = m.now - Date.now();
      this.open = m.open;
      this.items = new Map([...m.items, ...m.live].map((x) => [x.id, x]));
      this.on('line', true);
      this.on('wall');
      if (this.ver && this.ver !== m.ver) this.renew();
      this.ver ??= m.ver;
      for (const [id, o] of Object.entries(this.own()))
        if (!o.end && Date.now() - o.at < YOUNG) this.send({ t: 'ask', id, text: o.text, me: this.me });
    }
    if (m.t === 'begin') {
      this.items.set(m.id, { id: m.id, n: m.n, at: m.at, q: m.q, try: m.try, said: [] });
      this.on('wall');
    }
    if (m.t === 'say' && it && m.try === it.try) {
      if (m.i > it.said.length) return this.again();
      if (m.i === it.said.length) {
        it.said.push(m.text);
        this.on('wall');
      }
    }
    if (m.t === 'done' && it) {
      it.a = it.said.join(' ');
      this.end(m.id);
      this.on('wall');
    }
    if (m.t === 'gone') {
      this.items.delete(m.id);
      this.end(m.id);
      this.on('wall');
    }
    if (m.t === 'took' && ['done', 'missed', 'gone'].includes(m.state)) this.end(m.id);
    const o = this.own()[m.id];
    if (m.t === 'no') m.text = o?.text; // for the page to put back into the field
    if (m.t === 'no' && m.why === 'busy' && o?.text) setTimeout(() => this.resend(m.id), 3_000 + Math.random() * 3_000);
    if ((m.t === 'no' && m.why !== 'busy') || m.t === 'card') this.end(m.id);
    if (m.t === 'open') this.open = m.open;
    if (['took', 'no', 'card', 'away'].includes(m.t)) this.on(m.t, m);
  }
  /** No more resends of this one. */
  end(id) {
    if (this.mine(id))
      this.keep((o) => {
        o[id] = { at: o[id].at, end: true };
      });
  }
  renew() {
    const last = Number(this.store.getItem('renewed') ?? 0);
    if (this.typing() || Date.now() - last < 30_000) return void setTimeout(() => this.renew(), 30_000);
    this.store.setItem('renewed', String(Date.now()));
    this.reload();
  }
}
