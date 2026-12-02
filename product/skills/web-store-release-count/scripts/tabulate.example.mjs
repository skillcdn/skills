#!/usr/bin/env node
// Turns what count.example.mjs read into the snapshot of web-store-release-count: counts by
// period, list-price bands, the spread and the sum of the sign, the head, the announced list, the
// whole store, overlaps and the checks, in the shape of assets/store-count.example.json, and
// copies the rows beside it. Needs Node.js 22 or newer.
//
//   node tabulate.example.mjs <work folder> <snapshot.json>
//
// Reads count-plan.json, rows.csv, positions.json and totals.json in the work folder. Prints the
// checks; a check that fails is redone within the cap or written into the plan's limits.
import { copyFileSync, existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";

const [workArg, outArg] = process.argv.slice(2);
if (!workArg || !outArg) {
  console.error("usage: node tabulate.example.mjs <work folder> <snapshot.json>");
  process.exit(1);
}
const work = resolve(workArg);
const read = (f, d) => (existsSync(join(work, f)) ? JSON.parse(readFileSync(join(work, f), "utf8")) : d);
const plan = read("count-plan.json");
const positions = read("positions.json", {});
const totals = read("totals.json", {});
const loads = read("loads.json", { used: 0 });

function csv(text) {
  const out = [];
  let row = [], s = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') { s += '"'; i++; }
      else if (c === '"') q = false;
      else s += c;
    } else if (c === '"') q = true;
    else if (c === ",") { row.push(s); s = ""; }
    else if (c === "\n") { row.push(s); out.push(row); row = []; s = ""; }
    else s += c;
  }
  if (s || row.length) { row.push(s); out.push(row); }
  const [head, ...body] = out;
  return body.map((r) => Object.fromEntries(head.map((h, i) => [h, r[i] ?? ""])));
}
const num = (v) => (v === "" || v === undefined ? null : Number(v));
const rows = existsSync(join(work, "rows.csv"))
  ? csv(readFileSync(join(work, "rows.csv"), "utf8")).map((r) => ({
      ...r, position: Number(r.position), announced: r.announced === "true",
      price_list: num(r.price_list), price_now: num(r.price_now), sign: num(r.sign),
      pay_elsewhere: r.pay_elsewhere === "true" ? true : r.pay_elsewhere === "false" ? false : null,
      categories: r.categories ? r.categories.split(" ") : [],
    }))
  : [];

const nextDay = (d) => new Date(Date.parse(d + "T00:00:00Z") + 86400000).toISOString().slice(0, 10);
const days = (a, b) => Math.round((Date.parse(b) - Date.parse(a)) / 86400000);
const inPeriod = (r, p) => r.released && !r.announced && r.released >= p.from && r.released <= p.to;
const hidden = plan.sign?.hidden_below ?? null;
const signOf = (r) => (r.sign === null ? (hidden === null ? null : 0) : r.sign);
const round = (x, n = 3) => (x === null ? null : Math.round(x * 10 ** n) / 10 ** n);

function quantile(pairs, q) {
  if (!pairs.length) return null;
  const s = [...pairs].sort((a, b) => a[0] - b[0]);
  const total = s.reduce((t, [, w]) => t + w, 0);
  let acc = 0;
  for (const [v, w] of s) { acc += w; if (acc >= q * total) return v; }
  return s.at(-1)[0];
}

function unique(list) {
  const seen = new Set();
  return list.filter((r) => (seen.has(r.id) ? false : seen.add(r.id)));
}

function checks(list) {
  let inversions = 0, repeated = 0;
  for (const part of ["whole", "sample"]) {
    // rows.csv keeps the order the pages were read in: neighbours on one page have neighbouring positions
    const s = list.filter((r) => r.part === part && r.released && !r.announced);
    for (let i = 1; i < s.length; i++) if (s[i].position === s[i - 1].position + 1 && s[i].released > s[i - 1].released) inversions++;
    const ids = s.map((r) => r.id);
    repeated += ids.length - new Set(ids).size;
  }
  const redated = unique(list).filter((r) => r.first_listed && r.released && days(r.first_listed, r.released) > 365).length;
  return {
    date_inversions: inversions,
    repeated_dropped: repeated,
    undated: unique(list.filter((r) => r.part !== "head" && r.part !== "announced" && !r.released)).length,
    redated_flagged: redated,
    scopes: [...new Set(list.map((r) => r.scope).filter(Boolean))],
  };
}

function released(cat, p) {
  const key = cat.id;
  if (cat.method === "totals") return { n: totals[key]?.[p.id] ?? null, basis: "store total" };
  if (cat.method === "positions") {
    const pos = positions[key] ?? {};
    const a = pos[p.from], b = pos[nextDay(p.to)];
    return a === undefined || b === undefined ? { n: null, basis: "positions missing" } : { n: a - b, basis: "positions" };
  }
  const list = rows.filter((r) => r.category === key && r.part === "whole");
  const oldest = list.filter((r) => r.released && !r.announced).map((r) => r.released).sort()[0];
  return { n: unique(list.filter((r) => inPeriod(r, p))).length, basis: "whole", floor: !oldest || oldest > p.from };
}

const lines = plan.lines ?? [10, 100, 1000];
const baselineKey = "store";

function period(cat, p) {
  const key = cat.id;
  const c = released(cat, p);
  const part = cat.method === "whole" ? "whole" : "sample";
  const spread = unique(rows.filter((r) => r.category === key && r.part === part && inPeriod(r, p)));
  // a sample that holds every product of its period is a whole read
  const whole = cat.method === "whole" || (c.n !== null && c.n > 0 && spread.length >= c.n);
  const w = c.n && spread.length ? c.n / spread.length : 1;
  const head = unique(rows.filter((r) => r.category === key && r.part === "head" && inPeriod(r, p)));
  const headIds = new Set(head.map((r) => r.id));
  // the rest of the period, beside the head read whole: each sampled row not in the head stands for
  // the period's count less the head's rows, over the sampled rows not in the head
  const tail = spread.filter((r) => !headIds.has(r.id));
  const wTail = c.n && tail.length ? Math.max(0, c.n - head.length) / tail.length : 0;
  const priced = spread.filter((r) => r.price_list !== null);
  const paid = priced.filter((r) => r.price_list > 0).map((r) => [r.price_list, w]);
  const signs = spread.map((r) => [signOf(r), w]).filter(([v]) => v !== null);
  const sum = whole
    ? signs.reduce((t, [v]) => t + v, 0)
    : head.reduce((t, r) => t + (signOf(r) ?? 0), 0) + tail.reduce((t, r) => t + (signOf(r) ?? 0) * wTail, 0);
  const ages = spread.map((r) => [days(r.released, plan.measured_on), 1]);
  return {
    id: p.id,
    released: c.n,
    count_basis: c.basis,
    floor: Boolean(c.floor || c.n === null),
    rows: spread.length,
    weight: round(w, 2),
    price: {
      free: Math.round(priced.filter((r) => r.price_list === 0).length * w),
      paid: Math.round(paid.length * w),
      none_shown: Math.round((spread.length - priced.length) * w),
      band: paid.length ? { min: quantile(paid, 0), p25: quantile(paid, 0.25), median: quantile(paid, 0.5), p75: quantile(paid, 0.75), max: quantile(paid, 1) } : null,
      discounted_on_day: Math.round(priced.filter((r) => r.price_now !== null && r.price_now < r.price_list).length * w),
      pay_elsewhere: Math.round(spread.filter((r) => r.pay_elsewhere === true).length * w),
    },
    sign: {
      shown: signs.length,
      p25: quantile(signs, 0.25),
      median: quantile(signs, 0.5),
      p75: quantile(signs, 0.75),
      p90: quantile(signs, 0.9),
      at_least: Object.fromEntries(lines.map((l) => [String(l), signs.length ? round(signs.filter(([v]) => v >= l).length / signs.length) : null])),
      sum: Math.round(sum),
      sum_basis: whole ? "whole" : head.length ? "head+sample" : "sample",
    },
    median_age_days: quantile(ages, 0.5),
  };
}

const baseline = {};
for (const p of plan.periods) {
  const pos = positions[baselineKey] ?? {};
  const a = pos[p.from], b = pos[nextDay(p.to)];
  baseline[p.id] = totals[baselineKey]?.[p.id] ?? (a !== undefined && b !== undefined ? a - b : null);
}

const report = [];
const categories = plan.categories.map((cat) => {
  const mine = rows.filter((r) => r.category === cat.id);
  const ps = plan.periods.map((p) => period(cat, p));
  const window = plan.periods.filter((p) => !p.stretch_of);
  const inWindow = (r) => window.some((p) => inPeriod(r, p));
  const head = unique(mine.filter((r) => r.part === "head"));
  const headSum = head.filter(inWindow).reduce((t, r) => t + (signOf(r) ?? 0), 0);
  const allSum = ps.filter((p) => !plan.periods.find((x) => x.id === p.id).stretch_of).reduce((t, p) => t + p.sign.sum, 0);
  const ann = unique(mine.filter((r) => r.part === "announced"));
  const chk = checks(mine);
  report.push([cat.id, chk]);
  return {
    id: cat.id,
    label: cat.label,
    query: cat.query,
    total_listed: totals[cat.id]?.listed ?? null,
    method: cat.method,
    periods: ps,
    share_of_store: Object.fromEntries(ps.map((p) => [p.id, p.released && baseline[p.id] ? round(p.released / baseline[p.id], 4) : null])),
    head: {
      sort: plan.route?.head_sort ?? null,
      read: head.length,
      in_window: head.filter(inWindow).length,
      sign_share_of_window: allSum ? round(headSum / allSum) : null,
      top: [...head].sort((a, b) => (signOf(b) ?? 0) - (signOf(a) ?? 0)).slice(0, 10)
        .map((r) => ({ id: r.id, name: r.name, released: r.released, price_list: r.price_list, sign: r.sign })),
    },
    announced: plan.route?.announced_sort === null ? { none_in_store: true } : {
      total_listed: totals[cat.id]?.announced ?? null,
      read: ann.length,
      dated_by_quarter: ann.filter((r) => /^\d{4}-(0[1-9]|1[0-2])/.test(r.released)).reduce((q, r) => {
        const k = `${r.released.slice(0, 4)}Q${Math.floor((Number(r.released.slice(5, 7)) - 1) / 3) + 1}`;
        q[k] = (q[k] ?? 0) + 1;
        return q;
      }, {}),
      undated: ann.filter((r) => !/^\d{4}-(0[1-9]|1[0-2])/.test(r.released)).length,
    },
    checks: chk,
  };
});

const whole = plan.categories.filter((c) => c.method === "whole");
const overlaps = [];
for (let i = 0; i < whole.length; i++)
  for (let j = i + 1; j < whole.length; j++) {
    const [a, b] = [whole[i], whole[j]];
    const n = unique(rows.filter((r) => r.category === a.id && r.part === "whole" && r.categories.includes(b.id) && plan.periods.some((p) => !p.stretch_of && inPeriod(r, p)))).length;
    overlaps.push({ categories: [a.id, b.id], released: n });
  }

const rowsFile = outArg.replace(/\.json$/, "") + ".rows.csv";
const snapshot = {
  schema: "store-count/1",
  store: plan.store,
  storefront: plan.storefront,
  currency: plan.currency ?? null,
  measured_on: plan.measured_on,
  counted_to: plan.counted_to,
  grade: "measured",
  route: plan.route,
  terms: plan.terms,
  sign: plan.sign,
  lines,
  loads: { used: loads.used, cap: plan.cap ?? 300, gap_seconds: plan.gap_seconds ?? 3, paused: Boolean(plan.paused || loads.paused) },
  periods: plan.periods,
  categories,
  store_baseline: { query: plan.baseline?.query ?? null, periods: baseline },
  overlaps,
  limits: plan.limits ?? [],
  rows_file: rowsFile.split(/[\\/]/).pop(),
};
mkdirSync(dirname(resolve(outArg)), { recursive: true });
writeFileSync(resolve(outArg), JSON.stringify(snapshot, null, 1) + "\n");
if (existsSync(join(work, "rows.csv"))) copyFileSync(join(work, "rows.csv"), resolve(rowsFile));

for (const [id, c] of report) {
  const cat = categories.find((x) => x.id === id);
  const missing = cat.periods.filter((p) => p.released === null).map((p) => p.id);
  const stretch = new Set(plan.periods.filter((p) => p.stretch_of).map((p) => p.id));
  const small = cat.periods.filter((p) => !stretch.has(p.id) && p.sign.sum_basis !== "whole" && p.rows < (plan.sample_floor ?? 100)).map((p) => p.id);
  const bad = [
    c.date_inversions > 3 && "dates out of order",
    c.scopes.length > 1 && "two sign scopes",
    missing.length && `no count for ${missing.join(" ")}`,
    small.length && `fewer than ${plan.sample_floor ?? 100} sampled rows in ${small.join(" ")}: sample <id> <pages> <period>`,
    c.redated_flagged > 3 && "re-dated rows: say so in limits",
  ].filter(Boolean);
  console.log(`${id}: inversions ${c.date_inversions}, repeated rows dropped ${c.repeated_dropped}, undated ${c.undated}, re-dated ${c.redated_flagged}, scopes ${c.scopes.join(" | ") || "-"}${bad.length ? "  CHECK: " + bad.join(", ") : ""}`);
}
for (const cat of categories)
  for (const p of cat.periods)
    console.log(`${cat.id} ${p.id}: released ${p.released ?? "?"}${p.floor ? " (floor)" : ""} by ${p.count_basis}, rows ${p.rows}, median sign ${p.sign.median ?? "-"}, paid median ${p.price.band?.median ?? "-"}`);
console.log(`wrote ${outArg} and ${rowsFile}`);
