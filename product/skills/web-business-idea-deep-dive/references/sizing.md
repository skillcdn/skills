# Sizing: how big the market is and when it buys

How the market branch counts who could buy and what they spend, or reads what a store sells from its count where no statistic counts its buyers, keeps every assumption in a table, sizes the consumer and the business cases apart, and finds the weeks of the year when demand gathers.
Read by the market branch and before the review's market section is written.

## The shape of a size

A size is a product of factors, and each factor is a row:

`base` (how many people or organizations could buy) × `share` (the part that buys) × `spend` (what one pays in a year)

- **Base** comes from official statistics: a population count, a register of businesses or institutions, a licence count.
  The public sources by country, with how each is read, are in the set's [sources.md](/docs/market-research/sources.md).
  Where the product sells inside a store that no statistic counts apart, the store's own listing stands in for them ("A market inside one store").
- **Spend** comes from an official survey of spending, an industry's reported sales divided by its buyers, or the competitors' price bands.
  A band stays a band: the size is then a range.
  Where a store or a platform the product sells through takes a cut, the cut is a row of its own, its percentage read on the platform's terms for sellers, and the base case is what reaches the seller, net of it.
  Where the cut differs by route, plan or price band, the base case takes the one of the route and the price the idea would sell at, and the whole market the range from the lowest to the highest that apply, said so.
- **Share** is the factor most often invented.
  It is taken from a measured figure (a survey, a competitor's reported users over the base) or it is an assumption, graded `estimate` and given as a range.
  A share with no source and no range is not multiplied in.
  Where nothing measured is found, a new entrant's share is taken at 1, 3 and 5 percent, working values marked as the assumption they are, except in a market inside a store or where a few products take most of the sales (below).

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

## The assumptions table

Every factor of every size is a row; a size whose factors are not all in the table is not written.

| Column | Holds |
|---|---|
| Factor | What it counts, in plain words |
| Value | The figure or the range, with its unit and its period |
| Grade | `official`, `filing`, `announced`, `estimate`, `press`, `measured` or `computed` |
| Source | The address of the page the sentence was read on, or "assumption" |
| Note | The limit of the source: an old year, a wider category than the idea's, a sample |

## Three sizes, kept apart

1. **The whole market:** everyone who has the problem, at what they spend on it today, on their other ways (competitors.md "Who counts") included.
2. **The base case:** the part the idea as given can reach where it sells (the pilot's country; for a store with a storefront for each country, the storefronts of the buyers' main countries, counted each in its own rows;
   for a store with one storefront for every country, one market, with the buyers' main countries as rows where a source gives their shares) through the channel it would sell in, at the share's range, or from the entrants' outcomes in a market inside one store or where a few products take most of the sales.
   Low, middle and high are three rows, not one number.
3. **The business case:** organizations that could pay for many users at once (how many there are, what a contract is worth), sized by itself whenever a business or an institution could be the payer.

The consumer and the business sizes are alternatives of who pays and are never summed.
A size computed here is graded `computed`, with its formula beside it.

## The calendar

Demand for most products gathers at a few points of the year.
Find them, since they date the pilot:

- What triggers the purchase: a season, a deadline, an enrolment, an exam, a fiscal year, a holiday.
  The official schedule that fixes it is the first source.
- Search interest by month for the buyer's words, graded `measured`, over at least two years so that one year's event is not read as a season.
- The start dates of competitors' ads, where they cluster.

Write the result as twelve months in a row, the peaks marked, with how many times a year demand gathers and for how long.
The pilot's window is then stated from it: the peak it aims at, and how many weeks before it the pilot must be selling.

## What the section holds

The market section of the review, in this order: who buys and who pays, in two sentences; the three sizes, each a sentence with its range; the assumptions table; the calendar row with the pilot's window; and what could not be sized, with what was looked for.
