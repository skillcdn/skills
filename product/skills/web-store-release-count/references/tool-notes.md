# Tool notes: what stores' listings can do

What stores' listings can do that the workflow does not say, by topic, in the order a run meets them.
Each is a sign of what to check on the store at hand, not a rule for every store.

## Terms and robots.txt

- A store's visitors' terms, its buyers' agreement and its sellers' agreement can say different things about scripts: quote each clause that bears on the route at the terms checkpoint, as written.

## Finding the route

- The address a browse page calls for more rows usually takes the filters and sorts the page itself offers (its category, type, region and language filters; its sorts): read them from the page's own controls and from the address it calls.
- The reply may be JSON, HTML, or HTML rows inside JSON: read each field from the row, and check them against three products' own pages.
- A store may have a batch detail route that returns many products a call, with their categories, sign and release date, where a page each would cost a load each.
- A listing served from a search index can stop paging after a window of results (tens of thousands) while its total says more; a position past the window cannot be read.
  A store's API documentation says where its window is.

## Pace and pauses

- A route closed to a signed-out visitor (a redirect away from the address asked, or to a sign-in page) is not used, and is not the store's pause: take the field from another open route.
- A store's product pages can answer a plain request with a challenge page (a 200 with a check script in place of the product) while its listing or API answers.
  A headless browser may pass it once the page's scripts have time to run (the bare browser's dump with a virtual time budget, [headless.md](/docs/browser/headless.md)), else it is read in a browser where the check can be carried through.
  Each try is a load, failed or not: keep the three product pages of the test within a few.

## Dates

- Dates come as text in the store's format and language ("<Mon> <D>, <YYYY>", "<D>.<M>.<YYYY>"), or as timestamps; a date with no day, or a phrase in place of one, marks an announced product, never a release day.
- The release date shown can be the latest one: a product that left a preview or beta stage, or was released again, may show its later date, which puts it in a recent period.
  Where a store numbers its products in the order they were listed, a low id among new releases is a sign of one.
- A store of extensions, plugins or packages may show a created date and a last-updated date and no release date: the created date is the release, and a sort by "updated" is never the release-date sort.
- A listing read newest first gains products at the top while it is read: rows of one page come again on the next, and positions found an hour apart differ by what was added meanwhile.
- Today's listing holds only what is still listed: a product removed since its release is in no count, so an older period's count is of what survived.

## The sign

- A row's count may cover part of the reviews (one country, one language, a recent span) for some products and all of them for others, and the listing's settings can change which.
  Check three products' own pages before the count, and keep one scope on every row.
- A store may show no count below a threshold of reviews: such a row says "below <n>", which `hidden_below` records.
- A count of reviews is since release; a count of users or downloads may be of the last day, week or month: the scope is read on the product's page or in the API's documentation.

## Prices

- A discounted row shows the list price struck through and the day's price beside it; a free product shows a word in place of a price.
  The list price is the price; the day's price is kept beside it.
- A store that sells nothing for money shows no price, or a flag that a product needs a payment elsewhere: `currency` is `null`, `none_shown` counts the rows, the flag goes in `pay_elsewhere` and is counted by period, and the delivery says that the store shows no prices in place of a band.

## What a signed-out listing leaves out

- Products a store hides from a signed-out visitor by default (behind a content setting or a sign-in), or lists only in another storefront or for another platform, are not counted, and `limits` says so.
