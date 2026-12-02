#!/usr/bin/env node
// Loads one store's listing for web-store-release-count: one load at a time, gap_seconds apart,
// every reply the adapter can read cached by its address, within the cap of count-plan.json; a
// 401, 403, 429 or 5xx, or a reply the adapter cannot read, stops it as the store's pause and is
// not cached, so that a resume loads that page again. Needs Node.js 22 or newer.
//
//   node count.example.mjs <work folder> test <category>
//   node count.example.mjs <work folder> whole <category>
//   node count.example.mjs <work folder> positions <category> [YYYY-MM-DD ...]
//   node count.example.mjs <work folder> totals <category>
//   node count.example.mjs <work folder> sample <category> <pages>
//   node count.example.mjs <work folder> head <category> [rows]
//   node count.example.mjs <work folder> announced <category> [rows]
//
// The work folder holds count-plan.json (the plan, references/data-file.md) and adapter.mjs (the
// store's adapter, adapter.example.mjs). <category> is the store's id, or "store" for the whole
// store. test loads the first page sorted by release date, records the category's listed total
// and prints its first rows. positions with no days finds every period boundary of the plan.
// Writes rows.csv, positions.json, totals.json, loads.json and cache/ in the work folder.
// Order: test, then positions (or totals) for every category and for the store, then whole or
// sample, head and announced; one command at a time, never two side by side.
// Exit codes: 1 a usage or an order error, 3 the store's pause, 4 an address the store does not
// serve (another 4xx: fix the adapter), 5 the cap reached, 6 a window: the listing returns no rows
// at a start below its own total, as one served from a search index does past the results it
// lets a visitor page through.
import { createHash } from "node:crypto";
import { appendFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const [workArg, command, catArg, ...rest] = process.argv.slice(2);
if (!workArg || !command) {
  console.error("usage: node count.example.mjs <work folder> <test|whole|positions|totals|sample|head|announced> <category> [...]");
  process.exit(1);
}
const work = resolve(workArg);
const plan = JSON.parse(readFileSync(join(work, "count-plan.json"), "utf8"));
const adapter = await import(pathToFileURL(join(work, "adapter.mjs")).href);
const P = adapter.pageSize;
const category = catArg === "store" ? "" : catArg ?? "";
const key = catArg ?? "store";
const CAP = plan.cap ?? 300;
const GAP = (plan.gap_seconds ?? 3) * 1000;
const cacheDir = join(work, "cache");
mkdirSync(cacheDir, { recursive: true });

const readJson = (f, d) => (existsSync(join(work, f)) ? JSON.parse(readFileSync(join(work, f), "utf8")) : d);
const writeJson = (f, v) => writeFileSync(join(work, f), JSON.stringify(v, null, 1));
const loads = readJson("loads.json", { used: 0, last: 0 });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const today = plan.counted_to;
const measuredOn = plan.measured_on;
const nextDay = (d) => new Date(Date.parse(d + "T00:00:00Z") + 86400000).toISOString().slice(0, 10);

function stop(code, message) {
  if (code === 3) { loads.paused = true; writeJson("loads.json", loads); }
  console.error(message);
  console.error(`loads used: ${loads.used} of ${CAP}`);
  process.exit(code);
}

async function get(url) {
  const file = join(cacheDir, createHash("sha1").update(url).digest("hex") + ".json");
  if (existsSync(file)) return JSON.parse(readFileSync(file, "utf8")).text;
  if (loads.used >= CAP) stop(5, `CAP: ${CAP} loads used; the count so far stands, more loads are the user's to allow`);
  const wait = GAP - (Date.now() - loads.last);
  if (wait > 0) await sleep(wait);
  loads.used += 1;
  loads.last = Date.now();
  writeJson("loads.json", loads);
  let status, text;
  try {
    ({ status, text } = adapter.load
      ? await adapter.load(url)
      : await fetch(url, { headers: adapter.headers ?? {} }).then(async (r) => ({ status: r.status, text: await r.text() })));
  } catch (e) {
    stop(3, `PAUSE: no reply from ${url} (${e.message})`);
  }
  if ([401, 403, 429].includes(status) || status >= 500) stop(3, `PAUSE: HTTP ${status} on ${url}`);
  if (status >= 400) stop(4, `NOT SERVED: HTTP ${status} on ${url}: the address is wrong, fix the adapter`);
  try {
    adapter.parse(text);
  } catch (e) {
    stop(3, `PAUSE: the reply of ${url} is not the listing (${e.message})`);
  }
  writeFileSync(file, JSON.stringify({ url, t: new Date().toISOString(), status, text }));
  return text;
}

function windowAt(start, rows, total) {
  if (!rows.length && start < total) stop(6, `WINDOW: no rows at ${start} though the listing counts ${total}: positions past ${start} cannot be read`);
}

async function page(sort, start, extra = {}) {
  const url = adapter.pageUrl({ category, sort, start, ...extra });
  const text = await get(url);
  const parsed = adapter.parse(text);
  if (sort === "released") {
    for (const r of parsed.rows) if (r.released && r.released > measuredOn) r.announced = true;
  }
  return { url, total: parsed.total, rows: parsed.rows };
}

const COLS = ["category", "part", "position", "id", "name", "released", "first_listed", "announced", "price_list", "price_now", "sign", "scope", "categories"];
const cell = (v) => {
  const s = v === null || v === undefined ? "" : Array.isArray(v) ? v.join(" ") : String(v);
  return /[",\n]/.test(s) ? `"${s.replaceAll('"', '""')}"` : s;
};
function keep(part, start, rows) {
  const file = join(work, "rows.csv");
  if (!existsSync(file)) writeFileSync(file, COLS.join(",") + "\n");
  const lines = rows.map((r, i) => COLS.map((c) => cell(c === "category" ? key : c === "part" ? part : c === "position" ? start + i : r[c])).join(","));
  if (lines.length) appendFileSync(file, lines.join("\n") + "\n");
}

const dated = (r) => r.released && !r.announced;
const first = plan.periods.map((p) => p.from).sort()[0];

function listed(total) {
  const t = readJson("totals.json", {});
  (t[key] ??= {}).listed = total;
  writeJson("totals.json", t);
}

async function test() {
  const { url, total, rows } = await page("released", 0);
  listed(total);
  console.log(`${key} test ${url}\nlisted total ${total}, ${rows.length} rows on the page`);
  for (const r of rows.slice(0, 8)) console.log(`  ${r.released || "(no date)"}${r.announced ? " announced" : ""}  ${r.id}  price ${r.price_list ?? "-"}/${r.price_now ?? "-"}  sign ${r.sign ?? "-"} (${r.scope ?? "?"})`);
}

async function whole() {
  let start = 0;
  for (;;) {
    const { total, rows } = await page("released", start);
    if (start === 0) listed(total);
    windowAt(start, rows, total);
    keep("whole", start, rows);
    const ds = rows.filter(dated).map((r) => r.released);
    console.log(`${key} whole start=${start} rows=${rows.length} total=${total} last=${ds.at(-1) ?? "-"} loads=${loads.used}`);
    if (!rows.length || start + rows.length >= total || (ds.length && ds.at(-1) < first)) break;
    start += rows.length;
  }
}

// The index of the first row released before day, searched between lo (every row before it is on
// or after day) and hi (an index at or past the answer).
async function position(day, lo, hi) {
  const align = (x) => Math.floor(x / P) * P;
  let below = Infinity; // a page whose rows before the change were all undated: look below it
  for (;;) {
    if (hi <= lo) return lo;
    let start = align(Math.floor((lo + hi) / 2));
    if (start >= below) start = below - P;
    if (start < align(lo)) start = align(lo);
    const { rows, total } = await page("released", start);
    windowAt(start, rows, total);
    if (!rows.length) { hi = Math.min(hi, start); continue; }
    const i = rows.findIndex((r) => dated(r) && r.released < day);
    if (i < 0) {
      if (start + rows.length <= lo) return lo;
      lo = start + rows.length;
      continue;
    }
    if (start <= lo || rows.slice(0, i).some((r) => dated(r) && r.released >= day)) return Math.max(lo, start + i);
    hi = Math.min(hi, start + i);
    below = start;
  }
}

async function positions(days) {
  const all = readJson("positions.json", {});
  const mine = (all[key] ??= {});
  const { total } = await page("released", 0);
  listed(total);
  let lo = 0, gap = P;
  for (const day of [...new Set(days)].sort().reverse()) {
    if (mine[day] !== undefined) { gap = Math.max(P, mine[day] - lo); lo = mine[day]; continue; }
    // gallop from the last boundary, then halve
    let hi = lo + gap;
    for (;;) {
      if (hi >= total) { hi = total; break; }
      const at = Math.floor(hi / P) * P;
      const { rows } = await page("released", at);
      windowAt(at, rows, total);
      if (rows.some((r) => dated(r) && r.released < day)) break;
      hi += gap; gap *= 2;
    }
    const pos = await position(day, lo, Math.min(hi + P, total));
    mine[day] = pos;
    writeJson("positions.json", all);
    console.log(`${key} position ${day} = ${pos} loads=${loads.used}`);
    gap = Math.max(P, pos - lo);
    lo = pos;
  }
}

async function totals() {
  const t = readJson("totals.json", {});
  const mine = (t[key] ??= {});
  for (const p of plan.periods) {
    const { total } = await page("released", 0, { from: p.from, to: p.to });
    mine[p.id] = total;
    writeJson("totals.json", t);
    console.log(`${key} ${p.id} ${total} loads=${loads.used}`);
  }
}

async function sample(k) {
  const cat = plan.categories.find((c) => c.id === key) ?? {};
  if (cat.method === "totals") {
    const t = readJson("totals.json", {})[key] ?? {};
    const sum = plan.periods.reduce((s, p) => s + (p.stretch_of ? 0 : t[p.id] ?? 0), 0);
    for (const p of plan.periods.filter((x) => !x.stretch_of)) {
      const n = t[p.id] ?? 0;
      const pages = Math.max(1, Math.round((k * n) / Math.max(1, sum)));
      for (let j = 0; j < pages && n; j++) {
        const at = pages === 1 ? (n - 1) / 2 : ((n - 1) * j) / (pages - 1);
        const start = Math.floor(at / P) * P;
        const { rows } = await page("released", start, { from: p.from, to: p.to });
        keep("sample", start, rows);
      }
    }
    return;
  }
  const pos = readJson("positions.json", {})[key] ?? {};
  const a = pos[nextDay(today)], z = pos[first];
  if (a === undefined || z === undefined) stop(1, `find the positions of ${nextDay(today)} and ${first} first`);
  const starts = new Set();
  for (let j = 0; j < k; j++) starts.add(Math.floor((a + ((z - 1 - a) * j) / Math.max(1, k - 1)) / P) * P);
  for (const start of starts) {
    const { rows, total } = await page("released", start);
    windowAt(start, rows, total);
    keep("sample", start, rows);
    console.log(`${key} sample start=${start} rows=${rows.length} loads=${loads.used}`);
  }
}

async function list(sort, part, want) {
  let start = 0, got = 0, total = 0;
  while (got < want) {
    const r = await page(sort, start);
    total = r.total;
    keep(part, start, r.rows);
    got += r.rows.length;
    if (!r.rows.length || start + r.rows.length >= total) break;
    start += r.rows.length;
  }
  const t = readJson("totals.json", {});
  (t[key] ??= {})[part] = total;
  writeJson("totals.json", t);
  console.log(`${key} ${part} read=${got} total=${total} loads=${loads.used}`);
}

const boundaries = () => plan.periods.flatMap((p) => [p.from, nextDay(p.to)]);
if (command === "test") await test();
else if (command === "whole") await whole();
else if (command === "positions") await positions(rest.length ? rest : boundaries());
else if (command === "totals") await totals();
else if (command === "sample") await sample(Number(rest[0] ?? 20));
else if (command === "head") await list("head", "head", Number(rest[0] ?? 100));
else if (command === "announced") await list("announced", "announced", Number(rest[0] ?? 100));
else stop(1, `unknown command ${command}`);
console.log(`loads used: ${loads.used} of ${CAP}`);
