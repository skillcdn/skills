---
name: web-store-release-count
description: "Counts what one store has released in a category, by quarter or year, with price bands, the sign of sales each product shows and the products announced, into one data file graded measured. Use when a user says \"how many e-books came out in this genre on this store each year\", \"count the releases in this category over the last two years\", \"what do prices and reviews look like for new products here\", \"how crowded is this category in the store\" or \"what is coming out in this category\". web-business-idea-deep-dive sizes a market inside one store from the file, and web-market-entry-signals counts a theme's entrants and their outcomes with it; apps found by search terms in an app store are web-market-entry-signals' own count. Reads the store's terms first, finds the listing its own pages use, sorted by release date, pages it one load at a time, counts small categories whole and large ones by position with an even sample, and reads the best sellers and the announced list. Nothing is spent."
license: MIT
compatibility: Needs a way to read a page in full (a fetch tool, a browser the agent drives, or a shell with curl) and, for a count in bulk, a shell with network access that runs a loop, best with Node.js 22 or newer for the example scripts. A browser the agent drives finds the listing a store's page calls. Any agent with these can run it.
metadata:
  author: skillcdn
  version: "1.1.1"
  tools: web
skillcdn:
  include:
    - /docs/market-research/evidence-grades.md
  translations:
    ko:
      title: 한 상점의 분류별 출시 수, 가격, 판매 신호 세기
      description: 한 상점이 한 분류에서 분기나 해마다 무엇을 얼마나 내놓았는지 세고, 가격대, 상품마다 보이는 판매 신호(리뷰 수 등), 출시 예정작을 measured 등급의 데이터 파일 하나로 냅니다. "이 상점에서 이 장르 전자책이 해마다 몇 개 나왔어?", "이 분류 최근 2년 출시 수 세 줘", "여기 신작들 가격이랑 리뷰는 어때?", "이 분류 상점 안에서 얼마나 붐벼?", "이 분류에 뭐가 나올 예정이야?"라고 할 때 쓰세요. web-business-idea-deep-dive는 이 파일로 한 상점 안의 시장 크기를 재고, web-market-entry-signals는 테마의 진입자와 그 성과를 이 파일로 셉니다. 앱 스토어 검색에서 검색어로 찾는 앱 테마의 첫 출시 수는 web-market-entry-signals가 직접 셉니다. 상점의 약관을 먼저 읽고, 상점 페이지가 쓰는 출시일순 목록을 찾아 한 번에 한 페이지씩 읽으며, 작은 분류는 전부, 큰 분류는 위치와 고른 표본으로 세고, 판매 상위와 출시 예정 목록을 함께 읽습니다. 비용은 들지 않습니다.
---
# A store's releases in a category, counted

A store and a category go in, in the store's own words; one data file comes out: the products the category released in each period, the band of their list prices, the sign of sales each shows (a review or rating count, a band of downloads or users) and how it spreads, the best sellers, the products announced, and the whole store's releases beside them, every count graded `measured` with the store, the query as sent, the sort and the day. A count is worth something only when it can be made again: so the route is the store's own, small categories are read whole, large ones are counted by position and described by an even sample, and the best sellers are read whole, since a few products hold most of the sales. What the sign says of sales is the caller's estimate.

## How the user is involved

- **Questions:** one, only when the request leaves the store or the category open: "Which store, and which category in the store's own words (a tag, a genre, a menu category)? More than one is fine." A calling skill passes both.
- **Checkpoints:** the terms, even after a go-ahead, only when the store's terms or a `robots.txt` bear on the route; the plan, before the count; the result.
- **Go-ahead:** the plan is stated and the run goes on without waiting, as it does where a calling skill's plan already covered the count. Never skipped: the terms stop, a load past the cap.
- **Changes mid-run:** a category added runs phases 3 to 5 for it, from the cache; a changed period is tabulated again from the rows where they reach back, else read within the cap; another storefront is another file. Loads added within the cap to meet a verdict (pages for a thin quarter) are said in a line, with no stop; what is counted changes only at the plan.

## Requirements

| Need | Any one of, in this order | When missing |
|---|---|---|
| Read the terms and the route | A fetch tool or a shell with curl for the terms and `robots.txt`; a browser the agent drives that shows a page's network requests, else the page's HTML read in full, for the listing's route ([reading-pages.md](/docs/browser/reading-pages.md)) | Stop and say what to add. |
| Load the listing in bulk | A shell with Node.js 22 or newer that reaches the store, which runs [count.example.mjs](scripts/count.example.mjs) and [tabulate.example.mjs](scripts/tabulate.example.mjs); else the same loop in the shell's own language; else a browser the agent drives, page by page, within a cap of 40 loads | The browser route: say at the plan that the count is a sample or a floor, and how far it can reach. |
| Write the files | A file tool | The summary in the reply, the rows left out, said so. |

Check the first two before the first message: the shell reaches the store when curl reads its `robots.txt`. Save the two scripts as they are served into the run's work folder (Inputs); `adapter.mjs` is written there, in the shape of [adapter.example.mjs](scripts/adapter.example.mjs), once the route is found. A store that answers only a browser engine, and one the host cannot reach, are met as [store-map.md](references/store-map.md) "Walls" says. Read [tool-notes.md](references/tool-notes.md) before phase 2.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rules take this form here: the file holds what was counted, each figure with its basis; what a count implies (a market's size, a field filling up) is the caller's inference; the plan says what it assumes and what stays open; and what the count could not reach is listed in the file's `limits`.

## Inputs

| Input | Source |
|---|---|
| Store and category | The request, or the calling skill. Several categories of one store go in one file, counted one after another. |
| Periods | The request's words: "the last two years" is the last eight full quarters and this one to date, "since <year>" from its first quarter. Else quarters of the last two full years and this year to date. The current quarter is counted to yesterday, with its stretches; years in place of quarters as counting.md says. |
| Everything else | Derived and shown at the plan: the storefront, its currency, the platform and the language, as store-map.md "What a route must give" says; the category's id in the store; the kind of product asked, by the store's own filter (not its extras or bundles); the sign and its scope; the cap, 300 loads 3 s apart; the folder, `snapshots/` of the market folder ([watch-record.md](/docs/market-research/watch-record.md): `market/` in the working directory, or the unit's folder in a studio), and the run's work folder, `work/<YYYY-MM-DD>-<store>/` in the working directory, for the route, the plan, the adapter, the cache and the rows as read. |

## Workflow

Each phase produces a named result in the run's work folder; the last writes the snapshot.

### Phase 1: Intake

Produces **the count as asked**, the first lines of `route.md`: the store, the storefront, each category in the store's words, the periods, today's date from the system.

### Phase 2: Route and plan

Produces **`route.md`** and **`count-plan.json`**. Read [store-map.md](references/store-map.md) before this phase.

1. Before any page of the listing: the store's terms for visitors and `robots.txt` of its host. A clause that forbids reading the store by script, bots or automated means, or a `Disallow` that covers the route, is quoted with its address and the day, and the terms checkpoint follows; a limit on calls sets the cap and the pace under it.
2. The route, in this order: the store's documented catalog API; the request its own listing page makes for more results; its HTML listing pages; its search, term by term, which gives a floor. Read its host's `robots.txt` and its API's terms first where they differ from step 1's. Write in `route.md` the address of one page, the filters, the sort keys, the page size, where the total is, what a row carries, and which date counts as the release.
3. Write `adapter.mjs` and load the test page, `test <id>` with the script: dates in order, the total, the sign and its scope as a row shows them, checked on three products' own pages. Every load of this phase counts against the cap.
4. Choose each category's method by [counting.md](references/counting.md) "Choosing the method", and write the plan to `count-plan.json` in the shape [data-file.md](references/data-file.md) gives.

Terms checkpoint, even after a go-ahead: "<store>'s <terms page, or robots.txt> says: '<the clause, or the Disallow line>' (<address>, read <day>). Counting it by script would be done in your name, and your own agreement with the store and any account you hold there answer for it. I have loaded none of its listing. Go on, or stop?" Only the user's word goes on, and the file records it in `terms.user_word`.

Plan checkpoint: "<store> (<storefront>, <currency>), <category> (id <id>, <n> listed). Periods <first> to <last>, the current one to <day>. Method: <the store's totals by period | read whole | positions and <k> sample pages>. Sign: <what>, <scope>. Best sellers: <n> by <sort>; announced: <sort, or none in this store>. Assumed: <the release date, the scope, the storefront>; open: <what is>. About <n> loads of 300, <minutes> minutes. Terms: <finding>. OK, or change?"

### Phase 3: Count

Produces **the rows** of each category, in `rows.csv`, and its counts by period. Read [counting.md](references/counting.md) before this phase. One load at a time, 3 s apart, every reply the adapter reads cached by its address so that nothing is loaded twice; the store's pause stops the run (hard rule 2). With the script, in the work folder and in the background where the shell cuts long commands: first `positions <id>` (or `totals <id>` where the route filters by date) for every category and then for the store, then `whole <id>` or `sample <id> [pages]` by each category's method (counting.md "The sample"). What each of its stops means is counting.md "Stops".

### Phase 4: Best sellers and announced

Produces the rows marked `head` and `announced`, as counting.md "The head" and "Announced" say: `head <id>` and `announced <id>` with the script.

### Phase 5: Tabulate and check

Produces **the snapshot**, `snapshots/<YYYY-MM-DD>-store-<store>-<storefront>.json` with `.rows.csv` beside it, by [tabulate.example.mjs](scripts/tabulate.example.mjs) where the shell runs it, else by hand in the shape of [store-count.example.json](assets/store-count.example.json). Read [data-file.md](references/data-file.md) before this phase. Run its checks ("The checks"); a check that fails is redone within the cap or written into `limits`.

### Phase 6: Deliver

One message: for each category the periods in a row (released, the paid band, the free share, the median sign, the share at or above the line the request or the caller names; where the store shows no prices, that in place of the band), the announced total or that the store lists none, the whole store's releases, the limits, the loads used, the files. Each number carries its grade: the counts `measured`, sample sums and shares `computed`. Called from a skill, the run ends here and that skill goes on. The work folder is the run's own: it is removed at the delivery, unless the count is a floor the user may resume, which the message says.

## Verdicts

| Result | Accepted | Accepted with a change | Redone |
|---|---|---|---|
| A period's count | The store's total for a query filtered to the period, a whole read past the period's start, or positions with both boundary rows read, dates in order | The listing stopped short (the cap, the store's pause, a window, the end of its paging): a floor, with how far it reached | Dates out of order beyond a few rows, or a sort that is not by release date: find the sort, read again |
| A distribution | The whole period, or an even sample of at least about 100 rows in it (an illustration) | Fewer rows: the quartiles as a band, the sample's size beside them | A sample from the newest pages used for older periods |
| The sum of signs | The head read whole, the rest from the sample by its weights | No sort by sales or by sign: the sample alone, said to be low | A sample scaled by the store's total and written as the market |
| A price band | List prices per period, free products apart, the day's discounts beside | The listing shows only the day's price, or none: said so | One price for a period |
| The sign | One scope on every row, checked on three products' pages | Two scopes made one by reading the other rows again in one scope, said so | Rows of two scopes summed |
| A period not over | Marked with the day it was counted to, compared with its stretches, its median age beside it | | Compared with whole periods |

A redo spends loads from the cap; past the cap, the user is asked.

## Hard rules

1. The store's terms and `robots.txt` are read before the first page of the listing. A clause that forbids reading the store by script, or a `robots.txt` that disallows the route, stops the run: it is quoted to the user with its address, and the run goes on only on their word, since the reading is done in their name and their own agreement and account at the store answer for it.
2. One load at a time, at least 3 s apart on the store's host, every reply cached by its address, within the cap the plan stated; categories are read one after another, never side by side. The store's pause (a 401, 403 or 429, a 5xx, an error page or a check after pages that loaded) stops loading: what was counted is written as a floor, and the run resumes only on the user's word.
3. Every count carries the store, the storefront, the query as sent, the sort and the day, graded `measured`; a sample says how it was drawn and its weight; a floor is never written as a count.
4. The sign is the store's own, in one scope on every row, and is not turned into sales here: a multiplier is the caller's, graded `estimate`. A third-party tracker's figure is `estimate`, and read only where its own terms allow it.
5. A price is a band of list prices for each period, free products apart, the day's price beside where it differs.

## Terminology

| Term | Meaning |
|---|---|
| Listing | The store's own list of products for a query, in pages, with a total. |
| Route | The address that returns one page of the listing, with its filters and sorts. |
| Load | One request to a store's host (a listing page, a product page, an API call), paced and counted against the cap; its terms and `robots.txt` are not loads. |
| Released | The day a product was first available in the store: its release date, else the day it was created or listed; never a last-updated date. |
| Sign | What a store shows of a product's sales on its row: a review or rating count, a band of downloads or users. Its scope is what it covers (which buyers, since when). |
| Position | A product's place in the listing sorted by release date, newest first; the position of a day is the number of products released on it or after it. |
| Sample weight | What one sampled row stands for in its period (counting.md "The sample", "The head"). |
| Head | The first rows of the store's sort by sales or by sign, read whole. |
| Announced | A product listed with no release yet, dated or not. |
| Stretch | The same days of the same quarter in each earlier year of the window, counted for comparison with a quarter not over. |
| Floor | A count that stopped short, said with how far it reached. |
| Cap | The loads the plan allows the run. |
