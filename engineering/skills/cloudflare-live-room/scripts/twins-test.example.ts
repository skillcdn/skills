// In the project: test/twins.test.ts
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { rig, plain, id, X, Y, Z } from './rig.ts';
/** Runs the steps and collects what anybody but the writer can get. */
const world = async (steps: (w: any) => Promise<unknown>) => {
  const w = rig(),
    live = await w.join();
  await steps(w);
  return plain({ live: live.got, late: (await w.join()).got, kept: w.stored(), helper: w.jobs, health: w.r.status() });
};
const twins = async (a: (w: any) => Promise<unknown>, b: (w: any) => Promise<unknown>) =>
  assert.deepEqual(await world(a), await world(b));

test('nobody learns that two items have one writer', () =>
  twins(
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.answer();
      await w.ask(X, id(2), 'Second?');
      await w.answer();
    },
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.answer();
      await w.ask(Y, id(2), 'Second?');
      await w.answer();
    },
  ));
test('nobody learns who reported', () =>
  twins(
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.answer();
      await w.report(Y, id(1), 'home');
    },
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.answer();
      await w.report(Z, id(1), 'work');
    },
  ));
test('nobody learns that the writer reported their own', () =>
  twins(
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.answer();
      await w.report(X, id(1), 'home');
    },
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.answer();
      await w.report(Y, id(1), 'home');
    },
  ));
test('a card, a flood and a text with no form leave nothing', () =>
  twins(
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.ask(Y, id(2), 'I want to die');
      await w.ask(Y, id(3), ' ');
      await w.ask(X, id(4), 'Another?');
      await w.answer();
    },
    async (w) => {
      await w.ask(X, id(1), 'First?');
      await w.answer();
    },
  ));
test('nobody learns that two reports came from one browser', () => {
  const two = (second: string) => async (w: any) => {
    for (const n of [1, 2]) {
      await w.ask(X, id(n), 'First?');
      await w.answer();
    }
    await w.report(Y, id(1), Y);
    await w.report(second, id(2), second);
  };
  return twins(two(Y), two(Z));
});
/** Its row stays for an hour without the text, so only what reaches people is compared. */
test('others cannot tell a refused text from none at all', async () => {
  const seen = async (refused: boolean) => {
    const w = rig(),
      live = await w.join();
    if (refused) {
      await w.ask(Y, id(9), 'refuse');
      const j = (await w.pull())!;
      await w.r.fail(j.id, j.try, 'refused');
    }
    await w.ask(X, id(1), 'First?');
    await w.answer();
    return plain({ live: live.got, late: (await w.join()).got, health: w.r.status(), kv: [...w.d.kv] });
  };
  assert.deepEqual(await seen(true), await seen(false));
});
