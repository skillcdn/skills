# Counting entrants so that the count can be made again

Gate 03 asks whether new competitors are coming in.
This page says which counts answer it, how each is made, and what each misses.
Read by the branch that counts, and before the verdicts.

## Names are a floor, not a count

The companies a note happens to name are the ones the articles named.
Counted, they give a floor far under the real number: a recount of one theme from first release dates in an app store found several times as many entrants in each year as the names in the notes.
So a count of names is never written as a number, in a note, a verdict or a memo.
Write "at least the three named here" in words, and count by one of the ways below.

## App store first release dates

For a theme sold as an app.
The App Store search answers without a key ([sources.md](/docs/market-research/sources.md)); [appstore-entrants.example.mjs](../scripts/appstore-entrants.example.mjs) reads it, keeps the apps that pass the tests, counts them by the year of first release and writes every kept app to a CSV.

1. **Terms.**
   About twenty, in the country's language: the words a buyer types for this kind of app, not brand names.
   At most 200 apps come back for a term, so several narrow terms find more than one broad one.
2. **The core test.**
   The words that make an app one of this theme's business, looked for in the name and the start of the description.
   Too few words lose apps; a word that also names another business brings strangers.
3. **The AI test**, when the theme is the AI form of an older business: an AI mark in the name, or an AI word close to a core word in one sentence of the description.
   Leave it out when any entrant counts.
4. **Exclusions.**
   Words of neighbouring businesses that the core test lets in, and of services the user has a stake in.
5. Read twenty rows of the CSV from different years before the count is used: strangers that remain mean a tighter test and a second run.

What it misses, said with the count: only apps in the store today are counted, so those that left are gone; a web service or a messenger channel has no app; a first release can be older than the app's present business.
The count is `measured`, and the note keeps the country, the terms, the tests and the day.

## One store's releases

For a theme whose products are listed and bought inside one store other than a mobile app store (the App Store, Google Play), such as a marketplace or a store of e-books, games or add-ons.
[web-store-release-count](/product/skills/web-store-release-count/SKILL.md) counts it, and nothing of a store is counted by hand: what its category released by period beside the whole store's, the list price band, the sign of sales each product shows, the best sellers and what is announced, in `snapshots/<YYYY-MM-DD>-store-<store>-<storefront>.json` of the market folder.

- **Who runs it.**
  A branch that finds such a theme names on its Entrants line the store it sells in most, by what it read, the country and the category in the store's words, and counts nothing.
  Once the notes are in, the survey's own session puts the plans of all its store counts to the user in one message (that skill's plan checkpoint, at its default periods and cap), then runs one count a store and storefront, with every category the notes name there, one store after another.
  A store's terms stop goes to the user as that skill says.
- **What is read.**
  For 03, `released` by period, whose rise is the gate's test ([gates.md](gates.md)), a period not over compared only with the same days of earlier years (its stretch); `share_of_store`, whether the category outgrows the store; `announced`, what is coming.
  For the price band, each period's `price.band`; for 04, the best sellers and the signs, as gates.md says.
  `/product/skills/web-store-release-count/references/data-file.md` "What a reader takes" names the fields.
  The counts are `measured`, what is worked out from them `computed`, and a count marked `floor` is called a floor.
- **The entrants are its products.**
  The company behind one is looked up in filings only where a note names it.
  The year of the inflow comes from the notes; where the first period counted already holds releases, the memo says the inflow began before it.
- **A category wider than the theme**, as a store's categories mostly are: the plan adds the store's own tag or search for the theme's words, read whole, and the theme's products are picked from its rows by the words of their names and summaries, as the core test of the app store count above.
  The theme's counts are then a selection, `computed`, with its words, and twenty of its rows are read for strangers before it is used; the category's counts stand beside it.
- **What it misses**, said with the count: products that left the store, sales made outside it, and what the selection's words miss.

## Official registrations and formations

For a theme sold by registered businesses: new online sellers by category from the filings file, registered businesses of an everyday type, new businesses by industry, business applications by sector.
[sources.md](/docs/market-research/sources.md) says where each is and when it comes out.
The category that holds the theme is wider than the theme: say which category was read and that it is an upper bound on the theme's own entrants.
The count is `official` where the release states it and `computed` where it is counted from a downloaded file.

## Ads against a baseline

For any theme that advertises: the number of different sellers on the pages read for the theme's phrase, and the theme's active ads against the baseline term's, from `meta-ad-library-rising-products` in its watch mode.
It counts sellers who advertise now on one platform, not all who entered.
`measured`.

## Which to use

| The theme is sold as | First count | Second, to bound it |
|---|---|---|
| An app | App store first release dates | Ads against a baseline |
| Products inside one store other than a mobile app store | One store's releases | Ads against a baseline |
| A web service, a channel in a messenger, a shop | Official registrations in its category | Ads against a baseline |
| A service to businesses | Official formations in its sector | Named entrants, in words |

Two counts that disagree are both written, with what each misses.
A theme with one count says so in the memo; a theme with none is `unknown` on gate 03.
