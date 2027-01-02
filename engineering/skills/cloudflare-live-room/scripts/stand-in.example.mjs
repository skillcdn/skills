// In the project: helper/stand-in.mjs
/** In place of the model. Yields strings as a model would: the verdict line first, then pieces that end anywhere. */
const rest = (ms, signal) =>
  new Promise((ok, no) => {
    const t = setTimeout(ok, ms);
    signal.addEventListener(
      'abort',
      () => {
        clearTimeout(t);
        no(signal.reason);
      },
      { once: true },
    );
  });
export async function* answer(text, signal) {
  if (/\bfail\b/.test(text)) throw new Error('fail');
  if (/\brefuse\b/.test(text)) {
    yield 'NO\n';
    return;
  }
  if (/\bcare\b/.test(text)) {
    yield 'CARE\n';
    return;
  }
  if (/\bslow\b/.test(text)) await rest(15_000, signal);
  yield 'O';
  yield 'K\n';
  const said = /\blong\b/.test(text)
    ? Array.from({ length: 10 }, (_, i) => `Sentence ${i + 1} of ten.`)
    : ['That is a good question.', 'I am only the stand-in.', 'The real answer comes later.'];
  if (/\bleak\b/.test(text)) said.splice(1, 0, 'Write to me at someone@example.org.');
  for (const [n, s] of said.entries()) {
    if (n === 1 && /\bpause\b/.test(text)) await rest(15_000, signal);
    for (const half of [s.slice(0, 7), `${s.slice(7)} `]) {
      await rest(/\blong\b/.test(text) ? 500 : 60, signal);
      yield half;
    }
  }
}
