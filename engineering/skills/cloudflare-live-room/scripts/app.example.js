// In the project: public/app.js
/* A plain page over client.js, to see the room work. The project draws its own. */
import { Client } from '/client.js';
const $ = (id) => document.getElementById(id),
  name = new URLSearchParams(location.search).get('room') ?? 'main';
const WHY = {
  slow: 'One moment, please. Try again in a minute.',
  one: 'Your first question is still waiting.',
  full: 'Many are waiting. Try again soon.',
  closed: 'The wall is closed for writing.',
  form: 'That could not be sent.',
  busy: 'That did not arrive. Trying again.',
  refused: 'This one is not answered here.',
  late: 'No answer came. Ask again if you like.',
  rest: 'That was enough for today. The wall answers again tomorrow.',
};
const say = (s) => {
  $('state').textContent = s;
};
const cards = new Map();

const room = new Client({
  url: `${location.origin.replace(/^http/, 'ws')}/ws?room=${encodeURIComponent(name)}`,
  store: localStorage,
  typing: () => $('text').value !== '',
  reload: () => location.reload(),
  on(what, x) {
    if (what === 'wall') draw();
    if (what === 'took') say(x.state === 'waiting' ? `Asked: “${x.q ?? ''}”. The answer comes up for everyone.` : '');
    if (what === 'away') say('Your question waits. Nobody is answering just now.');
    if (what === 'no') {
      say(WHY[x.why] ?? WHY.form);
      if (x.text && ['slow', 'one', 'full', 'closed', 'late'].includes(x.why) && !$('text').value) $('text').value = x.text;
    }
    if (what === 'card') say(x.text);
    if (what === 'line') say(x ? '' : 'Connecting …');
  },
});
function draw() {
  const end = innerHeight + scrollY > document.documentElement.scrollHeight - 80,
    seen = new Set();
  for (const it of room.list()) {
    seen.add(it.id);
    let c = cards.get(it.id);
    if (!c) {
      const el = document.createElement('article'),
        q = document.createElement('h2'),
        a = document.createElement('p'),
        b = document.createElement('button');
      b.type = 'button';
      el.append(q, a, b);
      c = { el, q, a, b };
      cards.set(it.id, c);
      b.onclick = () =>
        room.mine(it.id) ? room.take(it.id) : (room.report(it.id), (b.textContent = 'Reported'), (b.disabled = true));
      $('wall').append(el);
    }
    if (c.q.textContent !== it.q) c.q.textContent = it.q;
    const a = it.a || '…';
    if (c.a.textContent !== a) c.a.textContent = a;
    if (!c.b.disabled) c.b.textContent = room.mine(it.id) ? 'Take back' : 'Report';
  }
  for (const [id, c] of cards)
    if (!seen.has(id)) {
      c.el.remove();
      cards.delete(id);
    }
  if (end) scrollTo({ top: document.documentElement.scrollHeight });
}
setInterval(() => {
  const b = room.bringBack(20_000);
  for (const [id, c] of cards) c.el.classList.toggle('back', id === b);
}, 1_000);
$('send').addEventListener('mousedown', (e) => e.preventDefault());
$('form').addEventListener('submit', (e) => {
  e.preventDefault();
  const t = $('text').value.trim();
  if (!t) return;
  say('Sending …');
  room.ask(t);
  $('text').value = '';
});
document.addEventListener('visibilitychange', () => {
  if (!document.hidden) room.check();
});
addEventListener('online', () => room.check());
room.join();
