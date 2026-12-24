# Sizing inside a store, or where a few products take most of the sales

Read by the market branch with [sizing.md](sizing.md), only where the idea sells inside a store or a marketplace, or a source says a few products hold most of the sales: how the store's count stands in for the statistics no one keeps, and how the base case is read from what recent entrants reached.
Elsewhere this page is not read.

## A market inside one store

Where the product would sell inside a store or a marketplace (an app store, a store of e-books, courses or plugins) whose buyers and their spend no statistic counts, the size is read from the store's own listing, from the side of what is sold.
Where it would sell in several, the store phase 1 named is counted, and the others are named as not counted.

- **The count:** made from the session, before the market and competition branches start, by [web-store-release-count](/product/skills/web-store-release-count/SKILL.md), one run for each storefront of the buyers' main countries where the store has one for each, each with its own cap:
  the store, the idea's category in the user's words, which that run's plan fixes in the store's (where no category holds the idea's kind, the nearest, and the idea's kind picked from the rows by the words of their names, summaries and tags, from the whole store where the count reads it whole:
  a selection, said to be one with what its words may miss), its default periods (the quarters of the last two full years and this year to date) and its default cap.
  Phase 1 stated those plans, so only that skill's terms stop, and a load past its cap, wait for the user.
  Each snapshot, `snapshots/<YYYY-MM-DD>-store-<store>-<storefront>.json` in the market folder with its rows beside it, goes by its path into the briefs of both branches, with the path of that skill's `references/data-file.md`, whose "What a reader takes" and "The rows" name its fields and its columns.
  This branch takes from each its periods' `released`, the `price` band, the `sign` spread and `sum` with its `sum_basis`, and the rows of the last two full years, each product once by its `id`: a head row for itself, any other row for (its period's `released` less the head rows released in it) ÷ its period's sampled rows not in the head.
  A period with `stretch_of` repeats days of an earlier quarter for comparison and enters no sum and no weight: a row is weighed in its own quarter only.
  The competition branch takes the periods for its entry over time.
  The counts are `measured`, what is worked out from them `computed`.
  A `sum_basis` of `sample` is low, a period whose `floor` is true a floor, and the snapshot's `limits` go into "what could not be sized".
- **No count:** where the user stopped it at its terms, the host cannot reach the store, or the store dates only updates (its `limits` say so), no entrants' outcomes are read from it, and a count of updates names a direction of the field, never its entry (verdict.md).
  The market inside the store is then sized only as far as a published source allows, "what could not be sized" says why, and the competition section's entry is a floor.
- **The multiplier:** a sign becomes sales, in buyers or copies, by a multiplier chosen by the sign's `scope` in the snapshot: a total since release (reviews, ratings, downloads) by sales per review or per download; a band of current users by the share of them who pay.
  It is a row of the assumptions table graded `estimate` with its source and given as a range; with no source it is an assumption with a wide range, said so.
  A total since release is read as it stands on the day of the count: a product's sales a year are that total over its years on sale where it has been on sale a year or more, which understates a new product and overstates an old one's latest year, and a younger product's total is read at its age, never as a year.
  Current users give this year's paying buyers already: users × the paying share.
  The price is applied once, after ("The price").
- **The price:** a product's price is the range from its price on the day of the count to its list price, where the two differ (its row carries both), so that a store's frequent discount is not read as the price paid; a subscription's is the price for a year, a monthly price twelve times.
  Where the store shows no price (the snapshot's `currency` is null), a product gets a price only where its own pages, read by the competition branch, show a paid plan of its seller's: a row's `pay_elsewhere` marks where to look, and its payment may go to another party, such as the user's own provider.
  That price is the product's own where its pages show it, else the band the competition branch read on the competitors' price pages (competitors.md "Prices"), which the market section takes from that note in phase 3, the market note leaving it a row to fill.
  The rest enter at 0, and how many did is said.
  The idea's own price prices no product of the whole market: it is the base case's ("An outcome").
- **The sizes:** the whole market is the sales a year of the products counted (the head's rows, older ones included, and the window's other rows by the same weights) at their prices, less the cut, `computed`.
  A product whose total since release covers under a year enters at its total so far, part of a year, and products older than the window and not in the head are missed, so the whole market is a floor, said so.
  The base case is read from the products that came in recently, as the next section says.

## Where a few products take most of the sales

In a market inside a store, and in any other where a few products hold most of the sales or their sign (in a count, the largest tenth of the window's products by sign, from its rows weighted as "The count" says, holding more than half of the window's signs, as an illustration;
or a source that says so), the base case is read from the outcomes of the products that came in recently, and the 1, 3 and 5 percent working values are not used: a share of the whole says nothing of what a new product can expect, and a store counts no buyers for a share to apply to.

- **The entrants:** the products released in the last two full calendar years of the count (its default periods), or in the last one where the listing reaches back no further.
- **An outcome:** what reached the seller in a year from one entrant a year or more on sale: its sales a year, by "The multiplier", times its price, less its cut.
  Where most entrants charge nothing (a store with no prices), their outcomes are mostly 0 and say nothing of a product that charges: the outcomes are then also read at the idea's own price and cut, as what an entrant of that reach would earn if it charged so, said so beside them.
  The younger entrants are set out by period apart, with their median age and their signs so far.
- **The three rows:** low, middle and high at the median, the upper quartile and the 90th percentile of the outcomes, each weighted by what its product stands for ("The count"), with the part of the entrants whose outcome passed a line that matters to the idea (what the first version costs to make, for instance;
  where the research cannot set it, the part past a few round lines, said to be illustrations, and the line one of the things the user decides), and the median of each period of release beside them with its median age.
- **At a like age:** a period's age is its median age on the day of the count (`median_age_days`).
  Two periods' outcomes compare at a like age where both are a year or more on sale and their ages differ by about a quarter of a year at most, as neighbouring quarters' do and neighbouring years' of one count never do: a total since release as sales a year, current users as they stand, an approximation said so.
  Or exactly, at any age, against an earlier snapshot of the same store, storefront, category and sign taken when the older period was as old as the newer one is now.
  Other periods are set side by side with their ages and compared with nothing: a younger one's signs have had less time to gather, current users included, and an older one holds only what survived.

The outcomes come from the store's count, or from a published distribution graded `estimate` with its address, on the basis it states.
Where neither can be had, the base case is not written, and "what could not be sized" says so.
