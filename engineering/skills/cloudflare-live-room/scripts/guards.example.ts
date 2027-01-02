// In the project: src/guards.ts
import { TEXT } from './limits.ts';

const enc = new TextEncoder();
const keys = new Map<string, Promise<CryptoKey>>();
const key = (k: string) => {
  let p = keys.get(k);
  if (!p) keys.set(k, (p = crypto.subtle.importKey('raw', enc.encode(k), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign'])));
  return p;
};
const hmac = async (k: string, s: string) =>
  [...new Uint8Array(await crypto.subtle.sign('HMAC', await key(k), enc.encode(s)))]
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
/** The same browser for this item, and nothing for another. */
export const mark = async (k: string, ...of: string[]) => (await hmac(k, of.join(':'))).slice(0, 24);
/** Equal without telling by the time how much of it was. */
export const same = async (a: string, b: string) => {
  const k = crypto.randomUUID(),
    [x, y] = [await hmac(k, a), await hmac(k, b)];
  let d = 0;
  for (let i = 0; i < x.length; i++) d |= x.charCodeAt(i) ^ y.charCodeAt(i);
  return d === 0;
};

export const ID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/,
  ME = /^[0-9a-f]{32}$/;
/** One line of plain text, or '' when it is none. */
export const clean = (s: unknown) => {
  if (typeof s !== 'string') return '';
  const t = s
    .normalize('NFC')
    .replace(/[\p{Cc}\p{Cf}\s]+/gu, ' ')
    .trim();
  return [...t].length > TEXT ? '' : t;
};

/** In the visitors' languages, and tried on ordinary sentences of the room's own subject (test/guards.test.ts). */
const DANGER = /\b(kill(ing)? myself|(am|feel) suicidal|end (my life|it all)|want to die|hurt(ing)? myself|self.?harm(ing)?)\b/i;
export const danger = (s: string) => DANGER.test(s);
export const CARD =
  'You matter more than this page. Somebody is there for you right now: <the helpline of the country, read on the day>.';

/** Addresses, handles, telephone numbers. The country's own forms go here, each with a sentence that it must leave alone. */
const HIDE = [
  /[\w.+-]+@[\w-]+(\.[\w-]+)+/g,
  /\b(https?:\/\/|www\.)\S+/gi,
  /\b([\w-]+\.)+(com|net|org|info|app|dev|gg|me|eu|de|uk|kr|us)\b(\/\S*)?/gi,
  /(?<!\w)@\w{2,}/g,
  /(?<![\d.,])(?!\d{1,2}[./-]\d{1,2}[./-]\d{2,4}\b)(\+|\(?0\)?)[\s(]*\d[\d\s()./-]{5,}\d/g,
  /(?<![\d.,])\d{3}[ .-]\d{3}[ .-]\d{4}\b/g,
];
export const hide = (s: string) => HIDE.reduce((t, r) => t.replace(r, '[hidden]'), s);

/** What the answers may name although it looks like an address: the site's own, the game's own server. */
const OURS: string[] = [];
/** True when a sentence of the model must not be shown. `words` are the ones the room never says, a secret of the Worker, one a line. */
export const leaks = (s: string, words = '') => {
  const t = OURS.reduce((x, o) => x.replaceAll(o, ' '), s);
  return hide(t) !== t || words.split('\n').some((w) => w.trim() && t.toLowerCase().includes(w.trim().toLowerCase()));
};
