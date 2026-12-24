# Market research skills

How the skills that find a market to enter, measure it again, look into one business idea, count a store's releases, read a company's filings and put the result out as a market report issue are written and kept in step, for authors.
What they share at run time is the document set [`docs/market-research/`](../../docs/market-research/README.md), which agents read; this page says what goes there, what stays in a skill, what changes together, and how the chain is tested.

## The tools are public sources, and the chain is the job

Five skills of two areas, and a sixth by two handovers: `web-market-entry-signals` (the survey and its later rounds), `web-business-idea-deep-dive`, `web-store-release-count` and `dart-company-figures` in `product/`, `html-market-report-deck` in `design/`, and `meta-ad-library-rising-products`, whose watch mode feeds the survey and whose ranked report the deep dive starts from.
They read official statistics, filings, app stores and other stores, and the public ad library with a search tool, a page reader or a driven browser, and a shell for their scripts, each named as a capability; there is no account to connect.

The measuring again is not a skill of its own: a round reads what is due on the watch list, by the same gates, into the same file as the survey that wrote it, so it is a second entry into `web-market-entry-signals` (`references/round.md`).
A repository that keeps running rounds is a studio, set up by `git-studio-setup`, which keeps the record, the log and the next date; the round's method stays in the skill.

The handovers are the table "Who hands what to whom" of the set's README, each written in the skill that needs the other's result or, where the watch list receives, in the skill that writes to it, with a link to the other's `SKILL.md`.
`dart-company-figures`, `web-store-release-count` and `meta-ad-library-rising-products` stay general: their descriptions name their callers, and their bodies depend on none.

## What is shared and what stays in the skill

| In `docs/market-research/` | In the skill |
|---|---|
| `evidence-grades.md`: the four vocabularies (the grade of a number, the check of a number against its source, the check of a company's announced figure against its filing, the verdict of a gate), one table each | Which grade a skill accepts for which use: the survey's verdict cells, the market report's company cards |
| `watch-record.md`: the watch list's shape, the observation line, the statuses and who moves which, what may be compared, the files of a market folder | The gates and their thresholds (`references/gates.md`), how entrants are counted (`references/entrant-count.md`), the branch brief and note, the round, the schema, the example and the two scripts, all in `web-market-entry-signals` |
| `sources.md`: the public sources read again, by country, with when each comes out and how its number is found | What a skill searches beyond them, and its budget of searches |
| `README.md`: who hands what to whom, and what every skill of the set does the same way | The handover itself, in the receiver's Inputs |

The test for a sentence: would it be true in the next skill of the set?
Then it belongs in the set; else in the skill.
The set sits at the root because skills of two areas include `evidence-grades.md`, and the format serves an include to two areas only from there.
That page is included by all five skills, so an edit to it reaches each on its next load and changes each one's served digest: keep it to tables.
The other pages are read at the step that names them, and the indexer's check prints what each skill includes.
Examples are `example-theme-a` and `<placeholders>`, a company is `<company>`, and the market report's scene templates hold placeholder text and no logo.

## One change, several files

- **A vocabulary changes in one change**: `evidence-grades.md`, the lists in `scripts/check-watch.mjs` (`GRADES`, `VERDICTS`, `STATUSES`, `CADENCES`), `assets/watch.schema.json`, and the `check` values `dart-company-figures` writes.
- **The watch list's schema is versioned** (`market-watch/1`).
  A field added is a new schema string, a line in `watch-record.md`, the schema file, the example and the checker together; `watch.mjs` must still print an older file.
- **The file names between the skills are fixed**, in `watch-record.md` "The market folder" and, for `figures.json`, in the README's "Who hands what to whom".
  A rename is a change to those tables and to every skill of the set.
- **A snapshot is its counting skill's.**
  The ad snapshot's schema, file name and compare script live in `meta-ad-library-rising-products`, and the survey and the round call that skill's watch mode and run its script.
  The store snapshot is `web-store-release-count`'s, and its `references/data-file.md` names the fields a caller takes.
  No caller carries a copy.
- **The renderer is the product deck's.**
  `html-market-report-deck` runs `scripts/render.mjs` of `html-product-deck`, linked as that skill's file: a check the market report needs is added there in a way the product deck is not changed by.

## Testing

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); this one adds what to run and what to look for:

- **The subject** of a fresh run is a public one that has nothing to do with the organization.
- **The survey**: one fresh run on a public subject in two countries.
  Look for the budget per branch said at the plan, entrants counted by a source that can be counted again, an address in every verdict cell, a "Not seen" at the end of each note, and `check-watch.mjs` passing.
- **The round**: a placeholder watch list (three themes, six metrics, a made-up first observation) and one fresh round.
  Look for the targets chosen, the line written for a source that could not be read, the snapshot comparison, the check, and a report of three lists only.
  No round has run with a source due (the roadmap's coverage notes): the round's status rules are the first thing to revisit when one is folded in.
- **The company figures**: three public companies, one listed (a consolidated business report), one unlisted and audited (a separate audit report), one subsidiary of a listed parent (the announced figure consolidated, the sum matched in the parent's report).
- **The deep dive**: two fresh runs on public ideas, in two countries and two kinds of customer.
- **The market report**: a short issue of six to eight slides from placeholder research and one public brand site: the tokens taken from the site, an address and a check on every line of the ledger, small figures that all differ, the closing view checked against its slides, the render's findings at zero.
- **The seam from the rising products**: one request that crosses it, a ranked report and then the deep dive on the entry the user picks.
  Look for the entry's sellers at the start of the competition note, and no entry picked by the agent.
- **The chain**: one request that needs it whole, the survey, two entrants through the company figures, then a short issue.
  A seam is tested only by a request that crosses it.
