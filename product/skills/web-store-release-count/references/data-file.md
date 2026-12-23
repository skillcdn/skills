# The data file: the plan, the snapshot, the rows

What phase 2 writes as the plan, what phase 5 writes as the snapshot, and what a skill that reads the snapshot takes from it.
[store-count.example.json](../assets/store-count.example.json) shows the snapshot with placeholder values and one period of three.

## The plan: count-plan.json

Written in phase 2 in the run's `work/` folder, and shown at the plan checkpoint.
It holds the snapshot's fields `store`, `storefront`, `currency`, `measured_on`, `counted_to`, `route`, `terms`, `sign`, `lines` and `periods`, a `categories` list of `id`, `label`, `query` and `method` only, and:

| Field | Holds |
|---|---|
| `cap`, `gap_seconds` | The loads allowed and the seconds between two loads, 300 and 3 unless the user or a caller set others. |
| `sample_floor` | The rows of the sample each period gets at least, 100 unless set (counting.md "The sample"). |
| `periods` | One list for every category of the file. One entry a period: `id` (`2025Q4`, or `2025` for a year), `from`, `to`, both days included; the current one with `to` the day counted to and `complete: false`; a stretch, `<id>-stretch`, with `stretch_of` naming the quarter it is the same days of. |
| `categories[].method` | `totals` (the route filters by date), `whole`, or `positions` (with a sample), as counting.md "Choosing the method" says. |
| `baseline.query` | The listing address with no category filter, for the whole store. |
| `limits` | What the count cannot reach, added as the run finds it. |
| `route.announced_sort` | The sort of the store's coming-soon list, or `null` where the store has none. |
| `paused` | `true` once the store's pause stopped the run; the script also records it in `loads.json`. |

## The snapshot

`snapshots/<YYYY-MM-DD>-store-<store>-<storefront>.json` in the market folder: the day of the count, the store's name and the storefront in lowercase words joined by hyphens.
The name is the one the store's own pages give it, punctuation dropped; a host stands for it only where the store shows no name, with `www.` and the top-level domain dropped and its dots made hyphens (`shop.example.com` becomes `shop-example`).
A store with one storefront for every country has `global`.
One file holds every category of one store and storefront counted that day.

| Field | Holds |
|---|---|
| `schema` | `store-count/1`. |
| `store`, `storefront`, `currency` | As at the plan; `currency` is `null` where the store shows no prices. |
| `measured_on`, `counted_to` | The day of the count, and the last release day counted. |
| `grade` | `measured`: every count of the file is the run's own on that day. What is worked out from the counts (a sum from a sample, a share, a quartile, a weight) is `computed`, and the delivery tags it so. |
| `route` | The listing's address template and its sort keys, with the day it was checked. |
| `terms` | The terms and `robots.txt` read, the finding, the day, and `user_word`: the user's answer, quoted with the day, where the terms checkpoint was met, else `null`. |
| `sign` | What the sign counts, its scope, and `hidden_below`, the count under which the store shows none (such rows count as 0 in the spread, said so), or `null`. |
| `lines` | The signs at or above which `at_least` gives a share; the request's or the caller's line is added. |
| `loads` | Used, the cap, the pause, and whether the store's pause stopped the run. |
| `categories[].periods[]` | `released` with `count_basis` (`store total`, `whole`, `positions`) and `floor`; `rows` and `weight`, the rows the spread was read from and what each stands for in the spread, not in a sum; `price` (`free`, `paid`, `none_shown` as counts, `band` of list prices of the paid ones, `discounted_on_day`, and `pay_elsewhere`, the products flagged as needing a payment outside the store); `sign` (`shown`, `p25`, `median`, `p75`, `p90`, `at_least`, `sum` with `sum_basis`: `whole`, `head+sample` or `sample`); `median_age_days` on the day of the count. |
| `categories[].share_of_store` | Each period's releases over the whole store's. |
| `categories[].head` | The sort, the rows read, those released in the window, their share of the window's sum of signs, the ten largest. |
| `categories[].announced` | The store's total of its coming-soon list for the category, the rows read, those dated by quarter, the undated; `none_in_store: true` where the store has no such list. |
| `categories[].checks` | Dates out of order between neighbouring rows, rows met twice and dropped, undated rows, re-dated rows flagged, the sign scopes met. |
| `store_baseline` | The whole store's releases by period. |
| `overlaps` | Products in two of the counted categories, from whole reads only. |
| `limits` | What the count misses, in sentences. |
| `rows_file` | The rows beside it. |

A number that could not be counted is `null`, never 0.

## The rows

`<snapshot name>.rows.csv`, one line a row as read: `category` (the id, or `store`), `part` (`whole`, `sample`, `head`, `announced`), `position` in its listing, `id`, `name`, `released`, `first_listed`, `announced`, `price_list`, `price_now`, `pay_elsewhere` (`true`, `false`, or empty where the store shows no such flag), `sign`, `scope`, `categories` (the store's ids, space between).
A product read in two parts has two lines.
A row names the product, never a person: no author's or seller's name.
The rows let a reader count again and compute what the summary does not, such as an entrant's outcome.

## What a reader takes

- **A market sized inside one store** takes the periods' `released`, the `price.band`, the `sign` spread and `sum` with their bases, and, for the outcomes of recent entrants, the rows of the last two full years, each product once by its `id`:
  a head row for itself, any other row for its period's `released` less the head rows released in it, over its period's sampled rows not in the head (counting.md "The head"), since the period's `weight` describes the sample's spread alone.
  The sign becomes sales by the reader's own multiplier, graded `estimate`.
- **Entrants by period** takes `released` by period and `share_of_store`, a period not over only against its stretch, and `announced` for what is coming.
- **A later count of the same store** compares only periods counted by the same `query`, `sign` and storefront; a changed definition is a new series.

## The checks

Run before the snapshot is shown, by the tabulate script where the shell runs it, else by hand:

| Check | Fails when | Then |
|---|---|---|
| Date order | More than a few neighbouring rows out of order | The sort is not by release date: find it in phase 2 again |
| One scope | `scopes` holds two values | Read the rows of the other scope again in one scope, or write the split into `limits` |
| Counts | A period's `released` is `null`, or a position is missing | Find the position within the cap; past a window or the cap, the period is not reached, said in `limits` |
| The sample | A period read by sample with fewer `rows` than the floor | A top-up for that period within the cap, `sample <id> <pages> <period>`, said in a line; else its quartiles are a band |
| Re-dated | `redated_flagged` above a few | Said in `limits` with the count |
