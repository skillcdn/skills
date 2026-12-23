# Card-news skills

How the skills that make card news, and the one that posts it, are written and kept in step, for authors; the set's README names them.
They drive three tool families (a website read with a driven browser, the open web, HTML rendered by a headless browser), so what they share is not a tool but the artifacts they pass:
the document set [`docs/card-news/`](../../docs/card-news/README.md) holds the shape of each, and this page says what goes there, what stays in a skill, and how the skills are tested together.

## The skills and the seams between them

One request in a user's words ("make a card-news post the way that account does it") is three jobs: a study of the account, a research of the story, a build of the slides.
Each is a skill that is complete alone and useful alone (a study of an account's format, a sourced brief for any post, a build from any brief), and the seams are written in the skill that needs the other's result: the build says where its spec and its brief come from and what it does with neither; the study and the research stay general.
The study and the build are design skills, because a format is measured and followed and a render is checked, and the research is a product skill, because a brief keeps evidence apart from inference; the set sits at the root `docs/`, since the format serves a page to skills of several areas only from there.
No skill includes a page of it: each reads the spec's or the brief's fields at the phase that needs them (the study before it writes the spec, the build where the JSON leaves a field open), and the indexer's check prints what each skill does include.

| In `docs/card-news/` | In the skill |
|---|---|
| `format-spec.md`: the fields of the spec, how each is measured and how the build reads it, and the ways to a spec when the reference's site is walled from the host, which apply the browser set's `walls.md` to a format | How posts are read on the site, which posts, the slide log, the verdicts of the study |
| `topic-brief.md`: the fields of the brief, how each is obtained and how the build reads it | How candidates are searched and ranked, the facts table, the angle test, image sourcing from where the articles point (their photos, a cited clip's frames, the subject's pages, a search last), legibility |
| `account.md`: what an account that keeps posting holds beside its posts, and where: the policy's headings, a post's record and its states, the ledger and what counts as an overlap | What each skill does with the record: the research's candidates against the policy and the ledger, the states the build writes, the batch's and the posting's writes |
| | The script's checks, how the spec's slide types become the page's classes (the build has no catalogue of its own), the page, the server and export scripts, the review |

The test for a sentence: would the next skill that writes or reads a spec or a brief need it?
Then it belongs in the set.
Everything about one skill's method stays in that skill, because each may be mounted alone or copied.
The build carries no layouts of its own, as its hard rules say with the reason: the spec's slide types are its classes, and its one stand-in page for a build with no spec (`no-spec.md`, not included, read only then) is said to be a stand-in at every checkpoint.
What the site a study reads does is kept in `docs/instagram/`, and what a host's browser does in `docs/browser/` ([instagram.md](instagram.md), [browser.md](browser.md)).

## Testing

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); what this one adds follows.

Each skill is tried alone from a fresh session, and the study, the research and the build together with one request that needs all of them ("make a card-news post about <a stand-in topic> the way <a stand-in account> does it") at least to the build's plan checkpoint;
a request that names no reference ("card news for our new magazine about <a stand-in topic>") tries the route through the design variations the same way.
A finding about a field of the spec or the brief changes the shared page and the skill that writes it in the same change.
The posting skill is tested as [instagram.md](instagram.md) "Testing" says; the batch skill has no recipe here until a run of it gives one ([M6](../roadmap/m6-promotion.md), its coverage note).
