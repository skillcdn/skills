# Store map: the terms, the route, the test page

How phase 2 reads a store before it counts and writes `route.md`: what its terms and `robots.txt` say about reading it by script, which route into its listing to take, how a route is found, what a page and a row must carry, and how the test page is read.
What one store did is never written here as that store's: what stores did, by topic, is in [tool-notes.md](tool-notes.md).

## The terms and robots.txt

Read before any page of the listing, with a fetch tool or curl; neither is a load of the listing.

- **The terms:** the store's terms of use or service for visitors and buyers, linked from its footer; where the route is an API, the API's own terms, linked from its documentation.
  Search each for scripts, bots, robots, crawling, scraping, data mining, automated, automation, and for a limit on calls.
  A store may keep its visitors' terms, its buyers' agreement and its sellers' agreement apart: read the ones a visitor and a buyer accept, and the sellers' one where the user sells there.
- **robots.txt:** at the root of every host the run will load: the store's own host first, and the route's host once the route is found, before its first load (a store's pages and its API may sit on two hosts).
  Read the group for every agent (`User-agent: *`): a `Disallow` whose path begins the route's path covers it; an `Allow` that is longer wins over it.
- **What to write in `route.md`:** each page's address, the day it was read, and the clause quoted where one bears on the route, else "no clause on reading by script" and "robots.txt allows <path>".

| What was found | Then |
|---|---|
| No clause on reading by script, and `robots.txt` allows the route | Go on; the plan says so in a line. |
| A clause that forbids reading the store or its pages by script, bots or automated means, or a `Disallow` that covers the route | The terms checkpoint (SKILL.md, phase 2). Nothing of the listing is loaded until the user answers. |
| A limit on calls (a number a day or a minute) | The cap and the pace stay under it, said at the plan. |
| A clause that names a key, a sign-in or an agreement for the API | The route needs the user's own key or agreement: take the next route, and say at the plan that a key of theirs, set in the environment, would open this one. A key is never asked for in chat. |
| The terms cannot be found or read | Say so at the plan, with where they were looked for. |

## The routes, in order

1. **The store's documented catalog API.**
   Its documentation names the address, the filters, the sorts, the page size and the total.
   It changes least and says its own limits.
   Look for "API", "developers" or "documentation" in the store's footer, and search the web for the store's name with "catalog API".
2. **The request the store's own listing page makes.**
   Open the store's browse or search page for the category in a browser the agent drives, sort it by release date, and scroll or press "more": the request that brings the next rows (in the browser's list of network requests, or a link "next page" in the page) is the route, usually an address with a start or page parameter that answers JSON, or HTML rows inside JSON.
   [driven-browser.md](/docs/browser/driven-browser.md) says how a page's requests are read.
3. **The HTML listing pages.**
   The browse page itself with a page parameter, read in full and parsed by its row elements ([reading-pages.md](/docs/browser/reading-pages.md)).
4. **The store's search, term by term.**
   Where the store lists no category sorted by release date: several narrow terms, each to the end of its results, the products kept by their category and their date.
   Its count is a floor, since a product no term finds is missing; say so at the plan.

Take the first route the store has and the host reaches.
A route that fails on the test page falls to the next, said so.

## What a route must give

| Part | Look for | When it is missing |
|---|---|---|
| A sort by release date | A sort key named for release, newest or created; never one by last update | A count by period is a whole read of another order, or route 4; say which |
| A filter to one category | A category, tag or genre parameter, with its id from the store's own list of categories or from the address the page sets when the category is opened | The category is read from each row's labels: a whole read |
| A filter to the kind of product asked | The store's own type filter: the products asked, not extras or bundles | Rows of other kinds are dropped by their type field, said so |
| A filter by date | A parameter for released after or before a day | Positions (counting.md) |
| The total | A field of the reply, or a line of the page ("1,234 results") | The count is a whole read; a sample cannot be weighted by the store's total |
| A page size and a start | `start`, `offset`, `page`, `count`, `page_size`; the largest page the route accepts | The page the store gives |
| A sort by sales or by sign | "Top sellers", "most popular", "most reviewed", "users", "downloads" | The head is not read; the sum of signs is the sample's alone, said to be low |
| A list of announced products | "Coming soon", "upcoming", "pre-order", or rows with no release date | `announced` says the store lists none |
| A storefront, a platform and a language | A country or currency parameter, a platform parameter, a language parameter. Take the storefront asked, else the country of the request's language where the store has one per country; the platform asked, else the store's main one; the storefront's default language, one for every page | The store's default, said so |

## What a row must carry

The product's id in the store, its name, the day it was released (the release date where the store shows one, else the day it was created or listed, never a last-updated date;
with the format the store writes it in, and how it writes "coming soon"), its list price and its price on the day where they differ, a flag that it needs a payment outside the store where the store shows one, the sign as a number with its scope as the row states it, its other categories where shown, and `first_listed` only where a row shows an earlier listing date beside a release date.
A row names the product, never a person: no author's or seller's name is kept.
A field the listing lacks may come from a batch detail route that returns many products a call; a page a product is the last resort, since it costs a load each.
Where a store shows only a last-updated date, the count is of products updated in each period, not released: `route.md`, the plan and `limits` say so.

## The test page

Load the first page of the category sorted by release date (`test <id>` with the script, which records the category's listed total), and read it before planning; the three product pages below are loads too:

- The dates fall in order, newest first; a few out of place are the store's, many are another sort.
- The total is there and plausible against what the store's own page shows.
- The sign: what it counts, and its scope.
  Open three products of the page on their own pages and compare: a row's count can cover only part of the reviews (a country, a language, a recent span), or be hidden below a threshold, and the product page says which.
- The price: a discounted row shows two prices; take the list price as the price and keep the day's beside it.
- Rows with no date: what they are (announced, or a date the store hides).
- What the listing hides from a signed-out visitor: products hidden by default (behind a content setting or a sign-in), products of another storefront or platform.
  They are not counted, and `limits` says so.
- What it has lost: products removed since their release are in no count, so an older period's count is of what is still listed; `limits` says so.

## Walls

- **A store that answers only a browser engine** (a plain request gets a check script, a browser gets the page): read through [headless.md](/docs/browser/headless.md), the adapter's `load()` loading each page in the headless browser at the same pace.
- **A store the host cannot reach** (its first page fails from where the agent runs while other sites load): a wall of the host ([walls.md](/docs/browser/walls.md)).
  Say so at once, and offer, in this order: a browser of the user's own that the host drives, page by page within 40 loads (a sample or a floor, said so); then the same run on a machine of theirs.
  Nothing else publishes a store's own listing, so where neither can be had the count is not made.

## The pace and the cap

One load at a time, 3 s apart on the store's host to start; a store's API on another host may take less where its documentation says so.
The cap is 300 loads unless the user or a calling skill sets another.
Before the plan, estimate the loads of each category by counting.md and say the minutes.
