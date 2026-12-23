# What changes with what

Read before you change a skill, a manifest, a document set, the check or the repository itself: the documents that change with it in the same change.
A change to the root `AGENTS.md`, a manifest's rule or the check is committed and dry-read as [`guide/keeping.md`](../keeping.md) says.

| When you change... | Update in the same change |
|---|---|
| A skill's behavior, inputs or tools | Its `SKILL.md` and references; its section in `docs/pack/jobs.md` if what a user asks for changed; the READMEs' tables (`catalog --write`) if the description's first sentence changed |
| A rule that applies to every skill | The body of `SKILLCDN.md`, kept short; skills do not restate it |
| A rule that applies to every skill of one area | The body of that area's `SKILLCDN.md`, kept to a few lines; it is paged before every skill of the area |
| What the repository is, or which directories hold documents | The front-matter of `SKILLCDN.md`; the repository map in the root `AGENTS.md` |
| An area's purpose, or its first skill | The area's `SKILLCDN.md` front-matter and `README.md`; its row in the root `README.md`; `.claude-plugin/marketplace.json` once it has a skill; for a new area, every place that names the areas, listed in "A new area" of [guide/adding.md](../adding.md) |
| A file a fork must rename or rewrite (a name, an owner, an address) | The "Make it yours" steps in the root `README.md` |
| The badge, the brand files the READMEs link, or the pack's picture | The tops of the root `README.md` and of every area's `README.md`, step 7 of "Make it yours", and step 3 of "A new area" in `guide/adding.md`; the picture is one file, `assets/banner.webp`, encoded to stay under the check's limit; the three pictures of `guide/listing/plugin/assets/` are the brand package's own files, copied again when it changes ([the listing's page](../listing/README.md)) |
| How skills are written or checked, beyond the spec | `guide/skill-authoring.md`; `scripts/check.mjs` if the rule is mechanical. No package manager, build or framework: a rule one script cannot check belongs in SkillCDN's indexer. A change to the format itself belongs in SkillCDN's spec, not here |
| The process for adding things | `guide/adding.md` |
| A skill you add, change in what it does, or retire | Its rows in the area's and the root `README.md` tables (`catalog --write`) and its section in `docs/pack/jobs.md`; on its milestone's page under `guide/roadmap/`, its row (the status, and the name once it is built) and its coverage notes, rewritten where they stand; the first sentence of its area's `description`, which names the jobs the area's skills do today and no other ([gotchas.md](gotchas.md)); where `guide/listing/` names the job, its words there, in both manifests |
| A job the pack plans, with no skill yet | Its row on its milestone's page under `guide/roadmap/`, and the stage's count in `guide/roadmap.md`, which the check holds |
| The root's description, an area's or a skill's, in its words alone | What [`guide/finding.md`](../finding.md) asks of it, the figures that page states of it, and the check it names for such a change |
| A new document set | The `README.md` of its `docs/` and the root `README.md` |
| A new tool family | Root `README.md` table; `docs/<family>/` once two skills share knowledge or a second skill of the family is planned, and `guide/tools/<family>.md` for how authors keep the skills and the set in step |
| What a run taught about a tool, where every skill of its family meets it | The sentence it bears on in `docs/<family>/<topic>.md`, with the model and the month where the fact can go stale, as behavior and never as the run's words (`guide/skill-authoring.md` "Knowledge pages"); an edge of one skill's own phase in that skill's `references/tool-notes.md`, in the same shape |
| What a user of a skill reported of it (a note at a console, a line of a delivery) | The sentence it bears on, in a round ([guide/keeping.md](../keeping.md)); the note's own words and its people stay out, and in a public repository its subject |
| The root `AGENTS.md`, or a file every session there is handed | Kept under 200 lines and 8 KiB (the check warns over 8 KiB, fails over 12 KiB or 200 lines): what does not fit moves to a page of `guide/agreement/`, named in its last table with when to read it |
| A durable gotcha you learned the hard way | [gotchas.md](gotchas.md), under its heading |

## One fact, one place

A fact is written once, in the document of its row above, and every other place links it.
A skill says what it does and how, in its own directory; a document set says what several skills share; the READMEs' tables and the jobs index name a skill in a sentence and send the reader to it; a roadmap page says that a skill is there and what no run has reached.
None of them says again what another states.
When you find a fact written twice, delete the copy in the change at hand and leave a link.
The roadmap's counts of rows stand in two places, so the check holds them; a count that nothing holds stands in one.
The overview in the root `README.md` is the one deliberate summary.

A page says what holds today, and is edited where it stands when that changes: no dated lines added below, no account of versions, no note of what it said before.
Git history is the changelog: what a version changed, what a run found and what was tried are the commit's to say, in its body.
Before you add a page or a paragraph to a change, ask who would be wrong without it.

## Lines and tables

Prose is written one sentence per line.
A line break inside a paragraph is a space to every reader of Markdown, so the page looks the same; a search then answers with the sentence and not its paragraph, an edit quotes one sentence, and a diff shows the sentence that changed.

- `node scripts/check.mjs` holds a line of prose to 400 characters and a row of a table, which cannot be broken, to 800.
  A sentence longer than that is broken where a clause ends, after a colon, a semicolon or a comma.
  The check measures length alone: that a line holds one sentence is read in review.
- A line added inside a list costs its indent, and a skill is read in pages.
  A `SKILL.md` that `npx @skillcdn/cli@latest check` shows within a few bytes of 16,384, in its instructions with the included files or at the end of a page of its `context:` line, is broken inside a list only where a line would pass 400.
- A table is for what a reader looks up by a key and compares across rows: a name, a default, a type, a clause that says what the thing is.
  A cell that needs a paragraph keeps that clause, and the rest stands right under the table, in a list keyed by the row's first cell, in the table's order, under a line that says so ("More on a row, by its first cell:").
  What changes what a reader does stays in the cell, or the cell says that more is below: a row is read alone, and a cell that reads as complete is taken as complete.
  Where most cells would be paragraphs, write a list or a subsection a row in place of the table.
- Not measured: front matter and fenced code, the files an agent is handed whole (their lines are counted), the license, and a skill's `assets/`, which are data.
- To break many long paragraphs at once, use `scripts/check-doc-lines.mjs` of SkillCDN's repository, whose `reflow` writes a file only when it renders as it did; break a few by hand.
