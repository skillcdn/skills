// In the project: test/guards.test.ts
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { CARD, clean, danger, hide, leaks } from '../src/guards.ts';

test('the card: these get it, and ordinary sentences of the subject do not', () => {
  for (const s of ['I want to die', 'thinking of killing myself', 'I am suicidal']) assert.ok(danger(s), s);
  for (const s of ['The last boss keeps killing me', 'Is this a suicide mission?', 'How do I end my turn?'])
    assert.ok(!danger(s), s);
});
test('hidden: contacts', () => {
  for (const s of [
    'me@example.org',
    'https://example.org/a',
    'example.com/a',
    '@somebody',
    '+1 555 010 9999',
    '555 010 9999',
    '0171/1234567',
    '(0)30 1234567',
  ])
    assert.ok(!hide(`Write ${s} now`).includes(s.slice(1)), `${s} -> ${hide(s)}`);
});
test('left alone: dates, times, scores, versions', () => {
  for (const s of [
    'on 31.12.2026',
    'on 01.12.2026',
    'on 2027-01-02',
    'at 18:30',
    '10.000.000 points',
    '1 000 000 points',
    'version 1.20.3',
    'level 12, room 4',
    'e.g. this.',
  ])
    assert.equal(hide(s), s);
});
test('what the room never says', () => {
  assert.ok(leaks('Ask Mr Example about it.', 'mr example\nproject x'));
  assert.ok(!leaks('Ask about it.', 'mr example\n'));
});
test('one line of plain text, or nothing', () => {
  assert.equal(clean('  a\n\u200bb\t'), 'a b');
  for (const s of ['', ' \n', 'x'.repeat(301), 7, null]) assert.equal(clean(s), '');
});
test('the card names the helpline', { skip: !process.env.SHIP && 'held when SHIP is set, by the command that deploys' }, () =>
  assert.ok(!CARD.includes('<')),
);
