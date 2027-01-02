// In the project: test/headers.test.ts
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import './rig.ts';
test('files past the Worker carry the same headers', async () => {
  const { GUARD } = await import('../src/worker.ts');
  const file = Object.fromEntries(
    readFileSync(new URL('../public/_headers', import.meta.url), 'utf8')
      .split('\n')
      .filter((l) => /^\s+\S/.test(l))
      .map((l) => {
        const i = l.indexOf(':');
        return [l.slice(0, i).trim().toLowerCase(), l.slice(i + 1).trim()];
      }),
  );
  assert.deepEqual(file, GUARD);
});
