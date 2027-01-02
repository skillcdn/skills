// In the project: test/line.test.ts
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { lineRig } from './rig.ts';
import { A_DAY, SHAPE } from '../src/limits.ts';

const text = (n: number) => ({ id: `id${n}`, try: 1, text: `Text ${n}?` }),
  key = (n: number) => `main:id${n}:1`,
  heard = (s: any) => s.got.map((m: any) => (m.t === 'job' ? m.text : m.t));
const soon = <T>(p: Promise<T>) =>
  Promise.race([p, new Promise<never>((_, no) => setTimeout(() => no(new Error('it waits for itself')), 1_000).unref())]);

test('a helper gets the next text when it has ended the last', async () => {
  const w = lineRig();
  w.texts.push(text(1), text(2));
  const a = await w.sit();
  assert.deepEqual(heard(a), ['Text 1?']);
  await w.say(a, { t: 'say', key: key(1), i: 0, text: 'One.' });
  await w.say(a, { t: 'done', key: key(1) });
  assert.deepEqual(heard(a), ['Text 1?', 'Text 2?']);
  assert.deepEqual(w.calls, [
    ['piece', 'id1', 1, 0, 'One.'],
    ['end', 'id1', 1],
  ]);
});
test('the helper comes back while a text is being fetched: the line does not wait for itself', async () => {
  const w = lineRig();
  const a = await w.sit();
  w.texts.push(text(1), text(2));
  w.before = () => void (a.readyState = 3); // the socket goes during the await on the room
  await soon(w.l.pull());
  assert.deepEqual(w.calls, [['fail', 'id1', 1, 'lost']]);
  w.before = () => {};
  const again = await soon(w.sit());
  assert.deepEqual(heard(again), ['Text 2?']);
});
test('a room that is reset in the middle: the text goes back, the place is free', async () => {
  const w = lineRig();
  w.texts.push(text(1), text(2));
  const a = await w.sit();
  w.piece = async () => {
    throw new Error('reset');
  };
  await soon(w.say(a, { t: 'say', key: key(1), i: 0, text: 'One.' }));
  assert.deepEqual(w.calls.at(-1), ['fail', 'id1', 1, 'lost']);
  assert.deepEqual(heard(a), ['Text 1?', 'drop', 'Text 2?']);
});
test('a lost helper: its text goes back, and b works only while a is away', async () => {
  const w = lineRig();
  const a = await w.sit(),
    b = await w.sit({ seat: 'b' });
  w.texts.push(text(1), text(2));
  await w.l.pull();
  assert.deepEqual([heard(a), heard(b)], [['Text 1?'], []]);
  await w.close(a);
  assert.deepEqual(w.calls, [['fail', 'id1', 1, 'lost']]);
  assert.deepEqual(heard(b), ['Text 2?']);
});
test('a newer process takes the seat and the old one ends its answer', async () => {
  const w = lineRig();
  w.texts.push(text(1), text(2));
  const a = await w.sit(),
    n = await w.sit();
  assert.deepEqual([heard(a), heard(n)], [['Text 1?', 'leave'], ['Text 2?']]);
  await w.say(a, { t: 'done', key: key(1) });
  assert.deepEqual(w.calls, [['end', 'id1', 1]]);
});
test('asked to restart, it takes nothing more', async () => {
  const w = lineRig(),
    a = await w.sit();
  await w.say(a, { t: 'leave' });
  w.texts.push(text(1));
  await w.l.pull();
  assert.deepEqual(heard(a), []);
});
test('another shape gets nothing: the newer one waits beside the old, the older one leaves', async () => {
  const w = lineRig(),
    a = await w.sit(),
    newer = await w.sit({ shape: SHAPE + 1 }),
    older = await w.sit({ shape: SHAPE - 1 });
  w.texts.push(text(1));
  await w.l.pull();
  assert.deepEqual([heard(a), heard(newer), heard(older)], [['Text 1?'], [], ['leave']]);
});
test('nobody there is said after 40 seconds, and a sleep does not begin them again', async () => {
  const w = lineRig();
  assert.equal((await w.l.poke()).up, true, 'not known yet');
  w.db.prepare('UPDATE meta SET v = v - 41000 WHERE k = ?').run('left');
  const slept = lineRig(w.db);
  assert.equal((await slept.l.poke()).up, false);
  await slept.sit();
  assert.equal((await slept.l.poke()).up, true);
});
test('the day is used up: nothing is given, and whoever waits is told', async () => {
  const w = lineRig(),
    a = await w.sit();
  for (let i = 0; i < A_DAY.main - 1; i++) w.l.count('main');
  w.texts.push(text(1), text(2));
  await w.l.pull();
  assert.deepEqual([heard(a), w.calls], [['Text 1?'], [['rest']]]);
  await w.say(a, { t: 'done', key: key(1) });
  assert.equal((await w.l.poke()).rest, true);
  assert.equal(heard(a).length, 1);
});
