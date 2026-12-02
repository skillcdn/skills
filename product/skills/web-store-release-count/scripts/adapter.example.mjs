// The shape of one store's adapter for count.example.mjs: the address of one page of the listing,
// and the rows and the total read from its reply. Written for each store from store-map.md, saved
// as adapter.mjs in the run's work folder. Every value below is a placeholder: the store's own
// address, parameters and field names come from its documentation or from the request its own
// listing page makes, found on the day of the run.

// The host the pace is kept on, and the largest page the route accepts.
export const host = "<store host>";
export const pageSize = 25;

// Optional headers, sent with every load: a language, and a storefront where the store takes one.
export const headers = { "Accept-Language": "en" };

// One page of the listing. category: the store's id, or "" for the whole store. sort: "released"
// (newest first), "head" (by sales or by sign) or "announced" (coming soon). start: the index of
// the page's first row. from and to: set only where the route filters by release date
// (method "totals" in count-plan.json), both days included.
export function pageUrl({ category, sort, start, from, to }) {
  const sorts = { released: "<release-date sort key>", head: "<sales or sign sort key>", announced: "<coming-soon key>" };
  // A route that pages by number, from 1, takes the number in place of the offset:
  // page: String(Math.floor(start / pageSize) + 1).
  const p = new URLSearchParams({ sort: sorts[sort], offset: String(start), limit: String(pageSize) });
  // The kind of product asked, the storefront and the language, on every page, the whole store's too.
  p.set("<product-type parameter>", "<the kind of product asked>");
  p.set("<storefront parameter>", "<storefront code>");
  p.set("<language parameter>", "<one language for every page>");
  if (category) p.set("<category parameter>", category);
  if (from) p.set("<released-after parameter>", from);
  if (to) p.set("<released-before parameter>", to);
  return `https://${host}/<listing path>?${p}`;
}

// One reply, as text, to { total, rows }. Throw when the reply is not the listing (an error page,
// a sign-in page, a check): count.example.mjs then stops as at the store's pause.
export function parse(text) {
  const data = JSON.parse(text);
  if (!Array.isArray(data.items)) throw new Error("not the listing");
  return {
    total: data.total,
    rows: data.items.map((x) => ({
      id: String(x.id),
      name: x.name,
      // The day the product was first available in the store: its release date, else the day it was
      // created or listed; never a last-updated date. A timestamp is cut to its UTC day; a date with
      // no day, or a phrase in place of one, gives "" and announced: true.
      released: x.release_date ?? "",   // YYYY-MM-DD, or ""
      announced: Boolean(x.coming_soon), // listed, not yet released
      first_listed: x.created ?? "",     // only where a row shows an earlier listing date beside a release date
      price_list: x.price?.list ?? null, // in the storefront's currency; 0 for free; null where none is shown
      price_now: x.price?.now ?? null,   // the day's price where it differs from the list price
      pay_elsewhere: x.needs_payment ?? null, // a flag that the product needs a payment outside the store
      sign: x.reviews?.count ?? null,    // the sign as a number; null where the store hides it
      scope: x.reviews?.scope ?? "<what the row says the count covers>", // read per row, not a constant
      categories: (x.tags ?? []).map(String),
    })),
  };
}

// Optional: export async function load(url) { ... return { status, text }; } for a store that
// answers only a browser engine, loading the page in a headless browser (headless.md). Without
// it, count.example.mjs loads each address with fetch.
