# Meta Ad Library skills

How the skills that read the Meta Ad Library (`meta-ad-library-…`) are written and kept in step, for authors.
What the skills share at run time is the document set [`docs/meta-ad-library/`](../../docs/meta-ad-library/README.md), which agents read; this page says what goes there, what stays in a skill, how to check that the set still describes the site, and how the family is tested.

## The tool is a website

There is no MCP server and no account to connect.
A skill's Requirements name two capabilities and how to recognize them, a shell with a Chromium-family browser on the same machine and a browser the agent drives; a named product is a dated illustration at most.
The browser as a capability any skill may need has its own set and page, `docs/browser/` and [browser.md](browser.md); this family's set keeps what the library's site does.
The skills stay at the scale of one person's research: bulk collection and scheduled crawling are not added to them (`ad-library.md`, "Manners and limits").

## What is shared and what stays in the skill

| In `docs/meta-ad-library/` | In the skill |
|---|---|
| `ad-library.md`: what the library is evidence of, the routes, the URL parameters, what a result carries, counting by age, what needs a click, manners and limits, when no route works | What to search (the terms and the views), the page-load budget, the cleaning, what counts as proof or as an item, the classes, the checkpoint, the report and its data file |
| `record.md`: the record every route yields, where each field comes from, how long media addresses last | The fields the skill adds to its own data file (`assets/*.example.json`) |
| `page-dump.md`: the shell route on this site (its check and the flags that pass it) and `adlib.py`; what holds for any headless run is in `docs/browser/headless.md` | |
| `driven-browser.md`: what a driven browser does on this site, the in-page readers, the reach script; what any driven browser does is in `docs/browser/driven-browser.md` | The frame script of the creative research skill |

The test for a sentence: would it be true in the next skill that reads the library?
Then it belongs in the set.
The set sits at the root because its two skills are of two areas, the creative research in `marketing/` and the rising products in `product/`.
Both include `ad-library.md`, so a change to it reaches both on their next load and changes their served digests; who reads the other pages, and when, is the set's README, its table and "Who reads this".

What changes together:

- `ad-library.md` "When no route works" gives the ways in the order of the browser set's `walls.md` "The ways to the same material", in this site's terms: a change to that order is made in both.
- The snapshot of the rising products skill's watch mode is read by the market research skills ([market-research.md](market-research.md), "One change, several files").

## Check before changing

Five page loads show whether the set still describes the site: a keyword search (a count and Library IDs), the same with the most-recent sort, an advertiser view, a search with a date upper bound, and one ad by `id`.
The script in `page-dump.md` prints what each page gave:

```sh
python adlib.py check.jsonl US "q=<word>" "q=<word>&sort=recent" "page=<page id>" "q=<word>&before=30d" "id=<library id>"
```

The in-page readers of `driven-browser.md` and the frame script of the creative research skill are checked the same way in a driven browser: paste, run, compare with the page.
The snapshot comparison of the rising products skill is checked without the site: two snapshots named `<day>-meta-<market>-<category>.json` in one folder, `node compare-snapshots.example.mjs <folder>`, which must show an entry that grew, a `new basis` where a query differs, a `deferred` and a `dropped out`.
A statement the check shows wrong is fixed together with its way to find the value again, as the set's README says ("How these pages are written").

## Testing

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); this one adds:

- Both machine routes are exercised: the page dump from an agent with a shell, the driven browser from an assistant that has one.
- Media addresses expire within days, so a test collects and reads in one run.
- The seam with a skill that makes ads is written in that skill (`higgsfield-shorts-ad`, its `references/finding-a-reference.md`): the choice among the shortlist is that skill's, and the research stays general.
  One request that needs both ("make an ad for this product", with no reference) exercises it, run at least to the producing skill's cost checkpoint; read what the agent chose and why before reading what it made.
