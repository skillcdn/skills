// In the project: test/room.test.ts
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { rig, disk, id, X, Y, Z } from './rig.ts';
const kinds = (s: any) => s.got.map((m: any) => m.t);

test('others see a question with the first piece of its answer and not before', async () => {
  const w = rig(),
    b = await w.join(),
    a = await w.ask(X, id(1), 'Why is the sky blue?');
  assert.deepEqual(kinds(a), ['room', 'took']);
  assert.deepEqual(kinds(b), ['room']);
  await w.answer();
  assert.deepEqual(kinds(b), ['room', 'begin', 'say', 'say', 'done']);
});
test('one who joins in the middle ends with the same text', async () => {
  const w = rig();
  await w.ask(X, id(1), 'Hello?');
  const j = (await w.pull())!;
  await w.r.piece(j.id, j.try, 0, 'One.');
  const c = await w.join();
  await w.r.piece(j.id, j.try, 1, 'Two.');
  await w.r.end(j.id, j.try);
  assert.deepEqual(c.got[0].live[0].said, ['One.']);
  assert.deepEqual(kinds(c), ['room', 'say', 'done']);
});
test('the same ask twice at once is one item, and a resend learns the state', async () => {
  const w = rig(),
    a = await w.join(),
    m = { t: 'ask', id: id(1), me: X, text: 'Once?' };
  await Promise.all([w.tell(a, m), w.tell(a, m)]);
  assert.equal(w.stored().item.length, 1);
  await w.answer();
  const again = await w.join();
  await w.tell(again, m);
  assert.equal(again.got.at(-1).state, 'done');
});
test('another browser cannot use an id it saw', async () => {
  const w = rig();
  await w.ask(X, id(1), 'Mine?');
  const s = await w.ask(Y, id(1), 'Mine!');
  assert.equal(s.got.at(-1).why, 'id');
  await w.r.take(id(1), Y);
  assert.equal(w.stored().item[0].state, 'waiting');
});
test('a deploy in the middle of an answer: it starts again and is whole', async () => {
  const d = disk(),
    w = rig(d);
  await w.ask(X, id(1), 'Hello?');
  const j = (await w.pull())!;
  await w.r.piece(j.id, j.try, 0, 'One.');
  const n = rig(d),
    b = await n.join();
  assert.deepEqual(b.got[0].live, []);
  assert.equal(await n.pull('line'), null, 'the same line still has it');
  const k = (await n.pull('another line'))!;
  assert.equal(k.try, 2);
  await n.r.piece(k.id, 2, 0, 'All.');
  await n.r.end(k.id, 2);
  assert.deepEqual(kinds(b), ['room', 'begin', 'say', 'done']);
  assert.equal(n.d.puts, 2);
});
test('given up after five tries, and its writer is told', async () => {
  const w = rig(),
    a = await w.ask(X, id(1), 'fail?'),
    b = await w.join();
  for (let i = 0; i < 5; i++) {
    const j = (await w.pull())!;
    await w.r.fail(j.id, j.try, 'fail');
  }
  assert.equal(a.got.at(-1).why, 'late');
  assert.deepEqual(kinds(b), ['room']);
  assert.equal(w.d.kv.size, 0);
});
test('a KV that fails: nothing accepted is lost, nothing is overwritten', async () => {
  const d = disk(),
    w = rig(d);
  d.bad = 'put';
  const a = await w.ask(X, id(1), 'Hello?');
  assert.equal(a.got.at(-1).why, 'busy');
  assert.equal(w.stored().item.length, 0);
  d.bad = '';
  await w.tell(a, { t: 'ask', id: id(1), me: X, text: 'Hello?' });
  const n = rig(d);
  d.bad = 'get';
  assert.equal(await n.pull('b'), null);
  d.bad = '';
  assert.equal((await n.pull('b'))?.text, 'Hello?');
});
test('card: to the writer alone, no trace', async () => {
  const w = rig(),
    b = await w.join(),
    a = await w.ask(X, id(1), 'I want to die');
  assert.equal(a.got.at(-1).t, 'card');
  assert.deepEqual(kinds(b), ['room']);
  assert.deepEqual(w.stored(), { item: [], report: [], kv: [] });
});
test('contacts are hidden before anything is stored', async () => {
  const w = rig(),
    a = await w.ask(X, id(1), 'Call +1 555 010 9999 or me@example.org');
  assert.equal(a.got.at(-1).q, 'Call [hidden] or [hidden]');
  assert.ok(!JSON.stringify(w.stored()).includes('555'));
});
test('what the model writes is checked too', async () => {
  const w = rig(),
    b = await w.join(),
    a = await w.ask(X, id(1), 'Hello?');
  await w.answer(['One.', 'Write to me@example.org.']);
  assert.deepEqual(kinds(b), ['room', 'begin', 'say', 'gone']);
  assert.equal(a.got.at(-1).why, 'refused');
});
test('floods: one waiting, three a minute, and nobody else sees it', async () => {
  const w = rig(),
    b = await w.join(),
    a = await w.join();
  const many = (from: number) =>
    Promise.all([0, 1, 2, 3].map((i) => w.tell(a, { t: 'ask', id: id(from + i), me: X, text: 'Hi?' })));
  await many(1);
  assert.deepEqual(
    a.got
      .slice(1)
      .map((m: any) => m.why ?? m.t)
      .sort(),
    ['one', 'one', 'slow', 'took'],
  );
  await many(5);
  assert.equal(a.got.filter((m: any) => m.t === 'took').length, 1);
  assert.equal(b.got.length, 1);
});
test('three addresses take an item off the wall; one person with many numbers does not', async () => {
  const w = rig();
  await w.ask(X, id(1), 'Hello?');
  await w.answer();
  const b = await w.join();
  const many = await w.report(X, id(1), 'home');
  await w.tell(many, { t: 'report', id: id(1), me: Y });
  assert.equal(many.code, 4009, 'a socket speaks for one browser');
  for (const me of [Y, Z]) await w.report(me, id(1), 'home');
  assert.equal(b.got.length, 1);
  await w.report(Y, id(1), 'work');
  await w.report(Z, id(1), 'phone');
  assert.equal(b.got.at(-1).t, 'gone');
  assert.equal(w.d.kv.size, 0);
});
test('in a venue with one address, a browser counts as one report', async () => {
  const w = rig(undefined, 'main', { VENUE: '1' });
  await w.ask(X, id(1), 'Hello?');
  await w.answer();
  const b = await w.join();
  for (const me of [X, X, Y]) await w.report(me, id(1), 'hall');
  assert.equal(b.got.length, 1);
  await w.report(Z, id(1), 'hall');
  assert.equal(b.got.at(-1).t, 'gone');
});
test('the writer learns that nobody is there, and that the day is used up', async () => {
  const w = rig();
  w.line.up = false;
  assert.equal((await w.ask(X, id(1), 'Hello?')).got.at(-1).t, 'away');
  w.line.rest = true;
  const a = await w.ask(Y, id(2), 'Hello?');
  assert.equal(a.got.at(-1).why, 'rest');
  await w.r.rest();
  assert.deepEqual([w.stored().item.map((r: any) => r.state), w.r.status().missed, w.d.kv.size], [['missed', 'missed'], 0, 0]);
});
test('a resend wakes the line for a text that still waits', async () => {
  const w = rig();
  await w.ask(X, id(1), 'Hello?');
  const n = w.line.pokes;
  await w.ask(X, id(1), 'Hello?');
  assert.equal(w.line.pokes, n + 1);
});
test('an answer quicker than KV takes a second write of its key is kept', async () => {
  const w = rig();
  await w.ask(X, id(1), 'Hello?');
  const b = await w.join();
  w.d.bad = 'put';
  setTimeout(() => (w.d.bad = ''), 500);
  await w.answer();
  assert.deepEqual(kinds(b), ['room', 'begin', 'say', 'say', 'done']);
});
test('the card can come from the verdict of the model too', async () => {
  const w = rig(),
    b = await w.join(),
    a = await w.ask(X, id(1), 'Nobody would miss me');
  const j = (await w.pull())!;
  await w.r.fail(j.id, j.try, 'card');
  assert.equal(a.got.at(-1).t, 'card');
  assert.deepEqual(kinds(b), ['room']);
  assert.equal(w.d.kv.size, 0);
});
test('the day passes: the item goes, then its row', async () => {
  const w = rig(),
    b = await w.join();
  await w.ask(X, id(1), 'Hello?');
  await w.answer();
  await w.later(25 * 3_600_000);
  assert.equal(b.got.at(-1).t, 'gone');
  assert.equal(w.d.kv.size, 0);
  w.d.kv.set('x', '1');
  await w.later(2 * 3_600_000);
  assert.equal(w.stored().item.length, 0);
});
test('a delete that fails is done before the row goes', async () => {
  const w = rig();
  await w.ask(X, id(1), 'Hello?');
  await w.answer();
  w.d.bad = 'delete';
  await w.r.take(id(1), X);
  assert.equal(w.d.kv.size, 1);
  await assert.rejects(w.later(2 * 3_600_000));
  assert.equal(w.stored().item.length, 1);
  w.d.bad = '';
  await w.r.alarm();
  assert.deepEqual(w.stored(), { item: [], report: [], kv: [] });
});
test('the room alone is reset while the line goes on: the same line gets the text again', async () => {
  const d = disk(),
    w = rig(d);
  await w.ask(X, id(1), 'Hello?');
  const j = (await w.pull())!;
  await w.r.piece(j.id, j.try, 0, 'One.');
  const n = rig(d);
  assert.equal(await n.r.piece(j.id, j.try, 1, 'Two.'), false);
  assert.equal((await n.pull('line'))?.try, 2);
});
