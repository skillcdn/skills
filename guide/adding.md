# Adding to your repository

A repository in this layout, this one or a fork of it, grows one piece at a time: a skill that drives a tool, an area that groups the skills of one kind of work, or a document set that an agent reads.
All of it is served through SkillCDN as soon as it is on `main`, so every addition is a public release.
These steps are the one list of what an addition touches; what a change to something that exists touches is [agreement/docs.md](agreement/docs.md).

## A new skill

An agent does these steps with the authoring skill, [`engineering/skills/skillcdn-skill-authoring/`](../engineering/skills/skillcdn-skill-authoring/), from the work already done: it reads the session, the transcripts, the memory and the results for the evidence, designs the skill, writes it, checks it and has a fresh agent try it.
By hand, the steps are:

1. Read [skill-authoring.md](skill-authoring.md), the rules in [`SKILLCDN.md`](../SKILLCDN.md), the manifest of the area the skill belongs to, and `tools/<family>.md` where its family has a page.
   Open the existing skill closest to yours and copy its skeleton; for a job of a new kind, start with `marketing/skills/higgsfield-shorts-ad/`.
   If no area fits, add the area first; for a tool the pack does not drive yet, see "A new tool family".
2. Write `<area>/skills/<name>/` as skill-authoring.md says: its name, what the directory carries and what it links, the body in the skeleton's order, and the front-matter, with the `description` as [finding.md](finding.md) "A skill's description" says and a `translations` entry for each language you can write.
3. Add what a new skill changes outside its directory:
   - its row in the area README's table, written by `npx @skillcdn/cli@latest catalog --write <area>/README.md` from the description's first sentence;
   - its section in the jobs index `docs/pack/jobs.md`, under its area's heading: the sentence a user says, what comes back, the skill's path, other phrasings, the look-alike skill;
   - its row and its coverage notes on its milestone's page under `roadmap/`, with the stage's count in [roadmap.md](roadmap.md) where the row is new (that page says how they are kept);
   - where the skill brings its area a kind of work the area does not name yet, each place that says what the area does: the first sentence of its `description`, its row in "Skills" of the root `README.md`, the opening of its own README and its `description` in `.claude-plugin/marketplace.json`;
   - a word of the root description, where its job earns one ([finding.md](finding.md) "What a description says" for this and the line above);
   - a row in "What you can ask for" of the root `README.md`, where no row there covers its job, and its words in `guide/listing/` where the listing names the job.
4. Run `node scripts/check.mjs` and fix what it reports, then `npx @skillcdn/cli@latest check`, which shows what an agent would get, with the indexer's own parser ([serving.md](../engineering/docs/skillcdn/serving.md) "The two checks").
   A skill over the 16,384 bytes it aims at lists its included files by weight: move out what only one phase reads.
5. Try the skill end to end with an agent that has the required tools, from a fresh session, following only what the files say.
   Whatever you had to explain in chat is missing from the skill: add it.
6. Commit as `feat(<area>): add <name>`.
7. Once it is served, ask the [search examples](finding-rounds.md#search-examples) again ([finding.md](finding.md) "How it is checked").

The first skill of an area also adds:

- one entry in `.claude-plugin/marketplace.json`, with `name` equal to the area directory, `source` set to `./<area>` and a short `description` (what the area is for and its kinds of work in a sentence or two, no skill retold): Claude Code then installs the area's `skills/` as one plugin, and the check requires the entry once the area has a skill and rejects it before;
- the area's heading in `docs/pack/jobs.md`, above the skill's section, and its heading in "What you can ask for" of the root `README.md`;
- the first sentence of the area's `description`, turned from the scope to what the skill does.

## A new area

An area, the pack's category, is a directory at the root that groups the skills of one kind of work, for the people who do that work.
It is named after the function, in one lowercase word.
The areas today are the rows of "Skills" in the root `README.md`, and the areas to come the line under that table.
Use one of these names before inventing one: an agent and a person both find things by function.

1. Create `<area>/SKILLCDN.md`.
   Its `name` is the function's name in title case, and its `description` the two sentences [finding.md](finding.md) "An area's description" asks for: an agent decides from the first, read alone, whether a job has a skill there.
   Add `translations` for each language you can write, and `license: MIT`.
   An `image`, optional, is the picture the explorer shows for the folder, a file of the repository or an `https` URL (three areas show a result of the pack's own showcase, which the deployment serves at `/media/<sha>`); without one the root's stands.
   Do not declare `language` (it is inherited from the root) or `documents` (`docs` next to the manifest is the default; declare it only for another directory, and only one that exists).
2. Write the body: a level-one heading, then only the rules that hold for every skill of the area and are not already rules of the repository, each in a sentence or two.
   The body is paged before every skill of the area, so keep it to a few lines.
   A rule for one skill belongs in that skill.
3. Create `<area>/README.md`: the top every area README shares (the symbol, the area's name, the badge for its address), what the area is and what is planned for it, its catalog region (`<!-- skillcdn:catalog -->` and `<!-- /skillcdn:catalog -->`), and where its documents go.
   Fill the region with `npx @skillcdn/cli@latest catalog --write <area>/README.md`, which writes `No skills.` until the first skill: CI's check fails a region left empty.
   Copy an existing area's README and change the name and the address wherever they appear, in the badge's picture URL as in its link.
   `<area>/docs/README.md` comes with the area's first document set (below), not before.
4. Add the area's row to "Skills" in the root `README.md`, and take its name out of the line of areas to come, where it stood there; add its README to the catalog check in `.github/workflows/ci.yml`.
5. Give the area a stage of its own in [roadmap.md](roadmap.md) with its page under `roadmap/`, where its kind of work is no stage that exists.
   Where the area widens what the pack is for (work for a company, then what a person studies), say so where the pack says what it is: "Project" in the root `AGENTS.md`, the opening of the root `README.md`, and the root manifest's `description` where the area should stand among its jobs.
   Nothing else lists the areas: the check, the catalog command, the kinds a console prints and the connection's folder lines all read the manifests.
6. Run `node scripts/check.mjs`, then `npx @skillcdn/cli@latest check`, and read two things it prints.
   The kinds of work: a line a folder with skills, whole only while all of them fit in 1,500 characters, so a new area's sentence is first shortened to the room that is left.
   What a client is told on connect, within 2,000 characters: where the kinds no longer fit whole they are cut to one length for all of them, down to forty characters, and past that the last kinds are counted and not said, which the check says beside the length.
   Say in the commit what it then prints, see that each area's line still names its jobs within the cut, write the new figures into "What bounds it as the pack grows" of [finding.md](finding.md), and run its fresh-agent round.
   A folder has its line in both only once it holds a skill: for an area created empty, the check prints what it printed before, and this reading and the round are done with the first skill.
   Commit as `feat(repo): add the <area> area`.
7. Say, in the report of the change, what describes the pack outside the repository and names its areas or its kinds of work (the repository's description on the git host, a page of another repository or of a site): a push changes none of it, and whoever keeps it decides.

## A new tool family

The first skill for a tool that the repository does not cover yet also needs:

- A line in the "Tool families" table in the root `README.md`: what the tool is, how the user connects it (an MCP server address, an install step) and where its own documentation lives.
- The `metadata.tools` value in the front-matter, so skills can be found by family.
- The first skill carries everything it knows about the tool in its own `references/`.
  When a second skill of the family would repeat it (how the tool behaves, what it did in runs, the knowledge runs add to), or as soon as one is planned, move that into a document set (below), one file per topic, and reach it from both skills by root-relative paths, the page every run needs included and the rest linked from the phase that reads them.
  `guide/tools/<family>.md` then says, for authors, what belongs in the set and what stays in a skill, and how the family is tested; its name joins the list of family pages in [README.md](README.md).
  Each skill still carries what it cannot work without (its workflow and its hard rules), because a plugin install or a copy has no shared page, and a mount below the repository root only the included ones.

## A new document set

A document set is a directory of Markdown without a `SKILL.md`, under a document directory: `docs/` at the root for what serves every area (a handbook, or what the skills of one tool family share, as `docs/<family>/`), `<area>/docs/` for what serves one.
A set whose pages skills of two areas include sits at the root, because the format serves an included page only from the root's `docs/` or the skill's own area's.
SkillCDN lists and searches it through `browse_repo` and `search_repo` and serves it through `read_repo_file`; no skill is needed.

1. Create `<docs>/<name>/` with a `README.md` that says what the set is and how it is organized.
   For the first set of an area, create `<area>/docs/README.md` as the area's document catalog as well, and name that `docs/` in "Document sets" of the root `README.md` and where the area's README says where its documents go.
2. Give each document a front-matter `title` and `description`, or a level-one heading followed by one summary paragraph, because that is what search shows; and headings that name its parts, because a search result names the sections that matched and `browse_repo` outlines a file by them.
   Write its pages as [skill-authoring.md](skill-authoring.md) "Knowledge pages" says.
3. Link only to what an agent can reach through the mount: skills, manifests, document directories, and the README of a served folder.
   The check rejects a link to anything else.
4. Add one row to the `README.md` of that `docs/`, a clause that says what the set holds: the set's own README says the rest.
5. Run `node scripts/check.mjs`.
6. Commit as `feat(docs): add <name>`, or `feat(<area>): add <name> documents` for an area's set.

A document set that should live in another directory is declared by adding that directory to `documents` in the nearest manifest.

## Changing an existing skill

- Keep the change to one skill, and change with it what [agreement/docs.md](agreement/docs.md) names.
  A rule that turns out to be wrong in one skill is fixed in that skill; a rule that holds for every skill of an area is fixed in the area's `SKILLCDN.md`; a rule that holds for every skill is fixed in the root `SKILLCDN.md`.
- If a tool's behavior changed under the skill (a renamed parameter, a removed model), fix the skill in the same change and say so in the commit body.
  Fix the instruction by which the skill discovers the value, not only the value, so that it does not break the same way twice.
- A skill that no longer works with the current tool is removed, with its rows, rather than left broken.
