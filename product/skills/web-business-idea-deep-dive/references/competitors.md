# Competitors: who sells it, the company behind each, and when it came in

How the competition branch finds who already sells what the idea would sell, names the company behind each service, dates its entry and the field's, reads its prices as bands and its revenue from filings and how buyers take generated material, and how the review's competition section is laid out.
Read by the competition branch and before the section is written.

## Who counts

A competitor sells the same result to the same payer.
Two lists are kept apart from the start: those that sell to consumers and those that sell to businesses or institutions, since their prices, their sales and their numbers do not compare.
What the buyers do today in place of any product is a third list, "The buyer's other ways": doing it themselves (by hand, with a general tool, through a free public service), a person they pay, and doing nothing.
Each is a row with what it costs the buyer in money, in their own time and in what they must still do, read at its source (the public service's fee page, the tool's price page, a rate a professional body or the person's own page publishes) or said to be an estimate.
It is what the idea must beat first, and the row that is cheaper than the idea is written as plainly as the rest: the review's offer is argued from this list (verdict.md "The offer against the buyer's other ways").

## Finding them

1. Search in the market's language, with the words a buyer uses for the job and not the product's category name; then with the names the first results compare themselves to.
2. Search the store the idea would sell in with the same words: the market's app stores where it could be an app, the store of its kind where it would sell inside one.
3. Read a comparison article or a ranking as a pointer to names.
   Every name is then opened on its own site.
4. Stop adding names when two searches in a row bring none that is new, or when the budget's discovery share is spent, and say which in "Not seen".

## The company behind a service

The operator is read from the service's own pages, in this order, and the page that names it is the evidence:

1. The terms of service, whose opening clause names the company that provides the service.
2. The business details a seller's site carries, usually in the footer: on a Korean site the company's name, its registration number, its representative and its address (checked 2026-11).
3. The seller or publisher named on the product's store page (an app's, a book's, a course's), and the controller named in the privacy policy.

Where the pages disagree (a brand, a subsidiary and a parent), write each with its page.
Where none names a company, the row says "operator unconfirmed", and the service stays in the table.

## When it came in

No page states an entry date, so it is bounded by what can be dated, and the row says which of these it rests on:

- The domain's registration date, from a registry lookup (RDAP or WHOIS).
- The effective date written in the terms of service, and that of their first version where the page keeps a history.
- The product's first release date on its store page.
- The start date of the oldest ad of its Page still running in the Meta Ad Library.
- The first press mention.

The earliest of them is "no later than".
A brand older than the product (a company that added the service to an existing site) is dated by the terms and the ads, not by the domain.

## Entry over time

One date says when one competitor came in; the dates together say whether the field is filling, and so what it will be when the idea can first be sold.

- Where the idea sells in a store, the store's count gives the periods (store-sizing.md "The count"): `released` by period with its `share_of_store` beside, a period not over set only against its stretches, and `announced` for what is coming.
  This branch counts no listing of its own; where the idea would sell in several stores, the section names the one counted.
- Where nothing is counted, the named competitors' dates put by period show a direction only: they are a floor, and no number of entrants is written from them.

The section writes the periods in a row with their counts, a period not yet over marked with the day it was counted to.
The verdict reads it beside the time to a first version that can be sold (supply.md "The combination").

## Revenue

- A Korean operator, or a Korean company that a foreign operator's pages name behind it (its parent, or the owner that licenses it the service): `dart-company-figures`, run from the session and not from the branch, the row saying which company the figure is.
  Its row gives the figures in won, the basis, the check and the proof that the site and the filing are one company.
  Its `figures.json` goes in the idea's folder.
  A row whose check is `matches` or `sums-up` enters the table as it is; `announced-only` enters marked as announced and is listed for the user to confirm.
- A listed operator elsewhere: its own annual filing, read at the regulator's site, graded `filing`.
- No filing: what the company announced, graded `announced`, with the announcement's address.
  An adjective ("profitable", "record") is not a figure and is left out.
- An operator that sells many things: the segment where the filing has one; else the company's figure with a note that the service is a part of it.

## Prices

A price is read on the service's own price page, with the day it was read, as a band for each kind of product: the free tier and what it stops at, the one-off purchase, the subscription a month and a year, the price for a business where it is published.
The band runs from the cheapest to the dearest of that kind across the competitors.
One value does not describe a market, and a ratio of two single values (ours against theirs) is never written.

## Ads

Where competitors sell through ads, one run of `meta-ad-library-creative-research` reads them all, from the session: its subject the competitors, its terms the category word and each competitor's domain and name as exact phrases, its market the first of the buyers' main countries (the other named in "Not seen"), its folder inside the idea's folder.
The competition section takes three things from it, all in hand by its shortlist: how many ads each runs (the advertiser counts its shortlist loads; for a competitor in the pool but not on the shortlist, its ads in the pool, a floor said so;
for one with none in the pool, "none seen in <market>"), the start date of the oldest one still running (its pool), and the hooks in a line, from the shortlisted ads' copy, said so.
The run therefore goes as far as its shortlist and stops there: the session saves its checkpoint message as `checkpoint.md` in its folder, does not wait on it, and names it in a line of phase 4's checkpoint, where the user may ask for the deep read.

## The table

One table for consumers and one for businesses, the same columns:

| Column | Holds |
|---|---|
| Name | The service, with its address |
| Operator | The company, or "operator unconfirmed", with the page that names it |
| Form | What is sold and how: an app, a one-off file, a subscription, a service a person performs |
| Price | The band and the plans, with the day read |
| Came in | "No later than" a date, and which evidence |
| Revenue | The figure, its basis and its check, or blank |
| Source | The addresses the row rests on, each with its grade |

A table of more than a dozen rows is split by the form of what is sold, each part under its own heading.

## The closest one, in depth

The competitor nearest the idea gets a subsection: its funnel from the free step to each paid step with the price at each, what it covers and what it leaves out as its own pages show it, and its weak points as observations with their evidence (a review quoted with its address, a feature absent from its pages, a complaint repeated across reviews).
The review's "where to win" is written from these observations; a judgment on the company is not.

## How buyers take generated material

Where what the buyer sees or hears in the product would be generated (images, a voice, text, a likeness), or the competitors' own pages or the store say that theirs is, read how the market's buyers take it across the competitors that disclose or show it, not only the closest one, two ways.
Whether their sales held up: each such product placed by its sign among the products of the store's count released in the same period (its percentile there, `computed`), which compares them at a like age; where no store was counted, against the competitors of the same age that do not disclose it.
What buyers say: in the reviews read, how many mention it and which way, and which parts draw the complaints (a face, a cover, a voice, a mistake left in);
where a store shows a review's text only after a sign-in, their rating scores stand in, beside those of as many other products of the same periods taken evenly from the count's rows and opened within the branch's twenty loads, both numbers said.
Where the store marks the disclosure, find those products through the mark.
A store's pages are loaded within branch-note.md "Budgets", one at a time, and stop only at the store's pause, as that section says.
A count of reviews is `measured`, with the products, how many reviews were read and the day; a published analysis is `estimate`, with its address.
Both say how many products they rest on.
The supply section's route that would make such material points here for its `Use`, and the verdict weighs the placement first and the reviews for which way and on what.
