# Sizing: how big the market is and when it buys

How the market branch counts who could buy and what they spend, or what a store sells where no statistic counts its buyers, keeps every assumption in a table, sizes the consumer and the business cases apart, and finds the weeks of the year when demand gathers. Read by the market branch and before the review's market section is written.

## The shape of a size

A size is a product of factors, and each factor is a row:

`base` (how many people or organizations could buy) × `share` (the part that buys) × `spend` (what one pays in a year)

- **Base** comes from official statistics: a population count, a register of businesses or institutions, a licence count. The public sources by country, with how each is read, are in the set's [sources.md](/docs/market-research/sources.md). Where the product sells inside one store that no statistic counts apart, the store's own listing stands in for them ("A market inside one store").
- **Spend** comes from an official survey of spending, an industry's reported sales divided by its buyers, or the competitors' price bands. A band stays a band: the size is then a range. Where a store or a platform the product sells through takes a cut, the cut is a row of its own, its percentage read on the platform's terms for sellers, and the base case is what reaches the seller, net of it.
- **Share** is the factor most often invented. It is taken from a measured figure (a survey, a competitor's reported users over the base) or it is an assumption, graded `estimate` and given as a range. A share with no source and no range is not multiplied in. Where nothing measured is found, a new entrant's share is taken at 1, 3 and 5 percent, working values marked as the assumption they are, except in a market inside one store or where a few products take most of the sales (below).

## A market inside one store

Where the product would sell inside one store or marketplace (an app store, a store of e-books, courses or plugins) whose buyers and their spend no statistic counts, the size is read from the store's own listing, from the side of what is sold:

- **The count:** the products of the idea's category, each with its release date, its price and the sign of sales the store shows (reviews, ratings, a band of downloads), counted through the store's search or its published listing, and set out by period of release (a quarter, or a year where they are few), with the products announced and not yet out where the store lists them. This branch counts for both: the competition section takes its entry over time from these periods. Where the search filters only by fixed windows (the last 30 or 90 days), page through the listing sorted by release date and read each date; where it can do neither, the count covers what it reached and says so. A period not yet over is marked with the day it was counted to, and compared only with the same stretch of the periods before. The count is graded `measured`, with the store, the query and the day, so that it can be counted again. It is loaded within branch-note.md "Budgets", one page at a time, and stops only at the store's pause, as that section says.
- **A sample:** a count that stops short of the whole is a sample and says how it was drawn. It is scaled to the whole by the store's own total for the query where the store shows one, said so; where it shows none, its sums are a floor.
- **The multiplier:** a sign of sales becomes sales by a multiplier (sales per review, for instance), a row of the assumptions table graded `estimate` with its source and given as a range; with no source it is an assumption with a wide range, said so. A sign the store shows is a total since release: sales a year are that total over the product's years on sale, one at least, said so, which understates a new product and overstates an old one's latest year.
- **The sizes:** the whole market is the counted products' sales a year at their prices, less the cut, `computed`; the base case is read from the products that came in recently, as the next section says.

## Where a few products take most of the sales

In a market inside one store, and in any other where a few products hold most of the sales or their sign (in a count, the largest tenth holding more than half of the reviews, as an illustration; or a source that says so), the base case is read from the outcomes of the products that came in recently, and the 1, 3 and 5 percent working values are not used: a share of the whole says nothing of what a new product can expect, and a store counts no buyers for a share to apply to.

- **The entrants:** the products released in the last two full years of the count, or in the last one where the listing reaches back no further.
- **An outcome:** what reached the seller in a year from one entrant: its sales a year, by "The multiplier", times its price, less the cut.
- **The three rows:** low, middle and high at the median, the upper quartile and the 90th percentile of the outcomes, with the part of the entrants whose outcome passed a line that matters to the idea (what the first version costs to make, for instance).

The outcomes come from the run's own count, or from a published distribution graded `estimate` with its address, on the basis it states. Where neither can be had, the base case is not written, and "what could not be sized" says so.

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

1. **The whole market:** everyone who has the problem, at what they spend on it today, substitutes included.
2. **The base case:** the part the idea as given can reach where it sells (the pilot's country; for a store with a storefront for each country, the storefronts of the buyers' main countries, counted each in its own rows; for a store with one storefront for every country, one market, with the buyers' main countries as rows where a source gives their shares) through the channel it would sell in, at the share's range, or from the entrants' outcomes in a market inside one store or where a few products take most of the sales. Low, middle and high are three rows, not one number.
3. **The business case:** organizations that could pay for many users at once (how many there are, what a contract is worth), sized by itself whenever a business or an institution could be the payer.

The consumer and the business sizes are alternatives of who pays and are never summed. A size computed here is graded `computed`, with its formula beside it.

## The calendar

Demand for most products gathers at a few points of the year. Find them, since they date the pilot:

- What triggers the purchase: a season, a deadline, an enrolment, an exam, a fiscal year, a holiday. The official schedule that fixes it is the first source.
- Search interest by month for the buyer's words, graded `measured`, over at least two years so that one year's event is not read as a season.
- The start dates of competitors' ads, where they cluster.

Write the result as twelve months in a row, the peaks marked, with how many times a year demand gathers and for how long. The pilot's window is then stated from it: the peak it aims at, and how many weeks before it the pilot must be selling.

## What the section holds

The market section of the review, in this order: who buys and who pays, in two sentences; the three sizes, each a sentence with its range; the assumptions table; the calendar row with the pilot's window; and what could not be sized, with what was looked for.
