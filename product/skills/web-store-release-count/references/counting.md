# Counting: whole, by position, by sample

How phase 3 and phase 4 count a category so that the count can be made again and the spread of prices and signs is not drawn from the newest products alone.
The loads each method costs decide which is taken; the plan says which and why.

## Choosing the method

Let `T` be the number of products the category released from the start of the first period to today, `P` the page size, `n` the number of period boundaries (the start of each period, and the day after the last).

| The route | The category | Method | Loads |
|---|---|---|---|
| Filters by release date | Any | **The store's totals**: one load a period for its count, then a sample for the spread | `n`, plus the sample |
| Sorts by release date, no date filter | `T / P` fits in half the category's share of the cap | **Whole**: every page, newest first, until a row's date falls before the first period | `T / P` and one more |
| Sorts by release date, no date filter | Larger | **Positions and a sample**: the exact count of each period from positions, the spread from an even sample | About `n × log2(T / P)` for the positions, plus the sample |
| Neither sort nor filter | Any | A whole read of the order the store has, rows kept by date; or the search route term by term, a floor | Every page |

`T` is not known before the count: estimate it from the test page, as the rows a day its dates show times the days of the window, and never above the listed total the test recorded; say it is an estimate.
The category's share of the cap is the cap less the loads of phase 2, the head, the announced list and the whole store, split between the categories.
Say each method and its loads at the plan.
Where the test pages show a category releasing fewer than about 30 products a quarter (an illustration), the whole file counts by year in place of quarter, said at the plan.

## Whole

Page from the start, newest first, and stop after the first page whose last dated row falls before the first period's start.
Keep each product once, by its id: a listing that gains products while it is read shifts its rows down, so one page's last rows can come again on the next.
A row with no date is announced, counted apart.

## Positions

In the listing sorted by release date, newest first, the position of a day is the number of products released on it or after it, that is, the index of the first row released before it.
A period's count is the position of its start less the position of the day after its end.

Find a day's position by halving: begin with the first page and the store's total as the two ends; load the page in the middle (its start rounded to the page size); where every dated row of it is on or after the day, the answer lies after it; where every one is before, it lies before; where the page holds the change, the answer is the index of its first row before the day.
A page of announced rows only says nothing: take the next page down.
Boundaries are found from the newest to the oldest, each search starting where the last ended.
The products announced, listed above the released ones in some stores, are counted apart and taken out of the positions.

The positions are of one moment: find those of every category and of the whole store before any sample, in one sitting, since products are added at the top while the run goes on.

A listing served from a search index can return no rows past a window while its total says more ([tool-notes.md](tool-notes.md) "Finding the route"); the script then stops with `WINDOW`.
The positions found before it stand.
Count the rest narrower where the route allows (a date filter, a narrower category), else write the periods past the window as not reached and say so in `limits`.

## The sample

An even sample, sized period by period, since counts can rise tenfold within the window and pages spread by count alone leave the early periods thin:

1. **The floor:** every period gets at least 100 rows (an illustration; `sample_floor` in the plan), in pages that lie wholly inside it, evenly spread from its newest to its oldest.
   A period with fewer products than the floor is read whole.
2. **The rest:** the pages the plan allows beyond the floors are spread over the periods by their counts.
3. **The plan** says the pages a category takes; `sample <id>` with no pages reads the floors alone, `sample <id> <pages>` the floors and the rest.
4. **A top-up:** a period that came out under the floor (pages that held fewer rows of it than expected) gains pages of its own, `sample <id> <pages> <period>`, at starts not read before; nothing is deleted and nothing is read twice.

Each sampled row belongs to the period its date falls in; its weight is the period's count over the sampled rows of that period.
A period still under the floor shows its quartiles as a band, its sample's size beside them.
A sample that holds every product of its period is a whole read.
Never take the sample from the first pages alone: they hold only the newest products, the youngest and the least reviewed.

## The head

The first pages of the category sorted by sales or by sign (most reviewed, most users), read whole: the first 100 rows by default.
A few products hold most of the sales, and an even sample often misses them, so the sum of signs in a period is the head's rows released in it, exact, plus the sampled rows that are not in the head, each standing for the period's count less the head's rows over the sampled rows not in the head.
Say which sort the head was read by: a sort by current sales finds what sells now, a sort by sign what sold most since release.
Where the store has neither, the sum is the sample's alone, said to be low.

## Announced

The store's list of products not yet released in the category (coming soon, upcoming, pre-order): its total, and its first 100 rows, put by the quarter of the day they announce where they show one, else counted as undated.
A store's coming-soon list may be sorted by popularity; its total is all of them.
A store with no such list: the plan's `route.announced_sort` is `null`, and the snapshot says `none_in_store`.

## The whole store

The same positions with no category filter, the kind of product kept (`positions store`): the store's releases by period, so that the category's share of the store can be read and a category growing with the store told from one growing faster.
A store whose route filters by date gives it in a load a period (`totals store`).
Where its quarters would take more than a fifth of the cap, count it by year; where the cap cannot hold it at all, leave it out and say so.

## Two categories at once

A product carries all its categories on its row where the store shows them.
Products in two of the counted categories are counted once for each and once more as their overlap, from whole reads only; a sampled category's overlap is not written.

## A period not over

The current period is counted to yesterday, `complete: false`.
It is compared only with the same days of the same quarter in each earlier year of the window (its stretches): the plan adds them as periods of their own, `<id>-stretch` with `stretch_of`, found by positions or read from a whole read.
Its products are also younger: each period carries the median age of its products on the day of the count, and the signs of a young period are not compared with an old one's as if they were alike.

## Re-dated products

A store may show a product's latest release (out of a preview or beta stage, a relaunch, a new edition) in place of its first one, which puts an old product in a recent period.
Where a row shows an earlier listing date beside the release date (`first_listed`), a release more than a year after it is flagged.
Where it shows none and its release date can be a later one, `limits` says so; a created date is not re-dated.

## Stops: the pause, the cap, a window

A reply of 429, a 5xx, a page that is not the listing, or a check that the visitor is a person after pages that loaded, is the store's pause ([walls.md](/docs/browser/walls.md) "A site's pause"): stop loading, write what was counted as a floor with the last position reached, and say so.
The run resumes only on the user's word, from the cache, which holds every reply by its address: nothing read is read again.
At the cap, the same: the count so far is written, and more loads are the user's to allow.

With the script, each stop is an exit code: 3 the store's pause (a 401, 403, 429, 5xx, or a reply that is not the listing, which is not cached, so a resume loads that page again); 4 an address the store does not serve (another 4xx: the adapter builds it wrong, fix it and go on); 5 the cap; 6 a window ("Positions"); 1 a command given out of order, such as `sample` before the positions it needs.
