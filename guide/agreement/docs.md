# What changes with what

Read before you change a skill, a manifest, a document set, the check or the repository itself: the documents that change with it in the same change.
A change to the root `AGENTS.md`, a manifest's rule or the check is committed and dry-read as [`guide/keeping.md`](../keeping.md) says.
Moved word for word from the root `AGENTS.md`, which names this page.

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
| A skill you add, change in what it does, or retire | Its rows in the area's and the root `README.md` tables (`catalog --write`) and its section in `docs/pack/jobs.md`; its row on its milestone's page under `guide/roadmap/`: the status, and the name once it is built; the first sentence of its area's `description`, which names the jobs the area's skills do today and no other ([gotchas.md](gotchas.md)); where `guide/listing/` names the job, its words there, in both manifests |
| A new document set | The `README.md` of its `docs/` and the root `README.md` |
| A new tool family | Root `README.md` table; `docs/<family>/` once two skills share knowledge or a second skill of the family is planned, and `guide/tools/<family>.md` for how authors keep the skills and the set in step |
| What a run taught about a tool, where every skill of its family meets it | The sentence it bears on in `docs/<family>/<topic>.md`, with the model and the month where the fact can go stale, as behavior and never as the run's words (`guide/skill-authoring.md` "Knowledge pages"); an edge of one skill's own phase in that skill's `references/tool-notes.md`, in the same shape |
| What a user of a skill reported of it (a note at a console, a line of a delivery) | The sentence it bears on, in a round ([guide/keeping.md](../keeping.md)); the note's own words and its people stay out, and in a public repository its subject |
| The root `AGENTS.md`, or a file every session there is handed | Kept under 200 lines and 8 KiB (the check warns over 8 KiB, fails over 12 KiB or 200 lines): what does not fit moves to a page of `guide/agreement/`, named in its last table with when to read it |
| A durable gotcha you learned the hard way | [gotchas.md](gotchas.md), under its heading |

One topic, one file.
Link instead of restating.
