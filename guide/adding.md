# Adding to your repository

A repository in this layout, this one or a fork of it, grows one piece at a time: a skill that drives a tool, an area that groups the skills of one kind of work, or a document set that an agent reads.
All of it is served through SkillCDN as soon as it is on `main`, so every addition is a public release.

## A new skill

An agent does these steps with the authoring skill, [`engineering/skills/skillcdn-skill-authoring/`](../engineering/skills/skillcdn-skill-authoring/), from the work already done: it reads the session, the transcripts, the memory and the results for the evidence, designs the skill, writes it, checks it and has a fresh agent try it.
By hand, the steps are:

1. Read [skill-authoring.md](skill-authoring.md), the rules in [`SKILLCDN.md`](../SKILLCDN.md) and the manifest of the area the skill belongs to.
   Open the existing skill closest to yours (start with `marketing/skills/higgsfield-shorts-ad/`) and copy its skeleton.
2. Create `<area>/skills/<name>/SKILL.md`.
   The directory name is the skill name.
   Prefix it with the tool family (`higgsfield-`, `github-`, ...), and hyphenate every word (`card-news`, not `cardnews`), because search matches a name by its parts.
   If no area fits, add the area first (below).
3. Put anything longer than a paragraph in `references/`, and link each reference from the phase that uses it.
   List the references every run needs in `skillcdn.include` in the front-matter, so that they arrive with the skill.
   Data files go in `assets/`.
   Reach outside the skill by a root-relative path, and only for three things: a document, `docs/<family>/<topic>.md` at the root or in an area's `docs/`, in `skillcdn.include` when every run needs it and it is the root's or the skill's own area's, otherwise as a link from the phase that reads it (another area's page is always linked, since the format does not serve it with the skill);
   another skill of the pack this one runs before, after or under itself, by its `SKILL.md`; and a script of another skill a step runs as it is.
4. Do not restate the repository's or the area's rules; they arrive with the skill.
   Name the tools the skill requires in "Requirements", with what to do when one is missing, and end the section with the one sentence for a copy ([skill-authoring.md](skill-authoring.md), the skeleton).
5. Fill the READMEs' tables with `npx @skillcdn/cli@latest catalog --write README.md --write <area>/README.md` (a row is the description's first sentence, so write that sentence for it), add a section to the jobs index `docs/pack/jobs.md` (the sentence a user says, what comes back, the skill's path, other phrasings, the look-alike skill),
   and set the skill's row on its milestone's page under `roadmap/` (the [roadmap](roadmap.md) names them); where the skill brings its area a kind of work that the first sentence of the area's `description` does not name, add it there, since that sentence says what the area's skills do today ([agreement/gotchas.md](agreement/gotchas.md));
   weigh its job against the words the root description names, which some hosts go by alone: [finding.md](finding.md) says which jobs earn a word there, and when the search examples are run again.
   If it is the area's first skill, add the area to `.claude-plugin/marketplace.json` (below).
6. Run `node scripts/check.mjs`.
   Fix what it reports.
   `npx @skillcdn/cli@latest check` shows what an agent would get, with the indexer's own parser:
   the connection instructions, each skill's license, what it weighs and in how many pages it is read, where a page ends inside a table or a code block, the shared pages it includes, whether the MCP skills extension answers it, and whether the pack at its root is small enough for a host to list its skills.
   A skill over the 16,384 bytes it aims at lists its included files by weight: move out what only one phase reads.
7. Add a `translations` entry for each language you can write, under `skillcdn` in the skill, so that people who read the page in that language see what the skill is, and a query written in that language finds the skill by it where its script is another than the pack's (SkillCDN 0.6.5): say the job in the words its users ask with ([skill-authoring.md](skill-authoring.md), on the description).
8. Try the skill end to end with an agent that has the required tools, from a fresh session, following only what the files say.
   Whatever you had to explain in chat is missing from the skill: add it.
9. Commit as `feat(<area>): add <name>`.

## A new area

An area, the pack's category, is a directory at the root that groups the skills of one kind of work, for the people who do that work.
It is named after the function, in one lowercase word:
`marketing`, `media`, `product`, `engineering`, `design`, `operations` today, `writing` for the skills whose result is the text itself, `learning` for the skills with which a person learns something themselves, where the result is what they can do, `life` for a person's own everyday matters (beauty and skin, health habits, cooking, travel, the household),
where the result is advice that fits them and what they do about it day by day, `data` for the skills that read what a product's own records say and put the numbers before the people who decide on them,
`support` for the skills that answer a product's customers from what they wrote and what the product holds of them, for the operator who speaks to them, and, when their first skill arrives, `sales`, `finance`, `legal`, `people`.
Use one of these names before inventing one; an agent and a person both find things by function.

**The scope, written to be chosen by.**
An agent decides from an area's line, read alone, whether a job has a skill there, and an author by the same line where a new skill goes.
The scope is therefore said three times, each for its reader:

- The first sentence of the manifest's `description` is the line: the jobs the area's skills do, in the words a user asks with, the most asked first, since the connection quotes only its start, fewer characters with every area added.
  Once the area has a skill it names what the skills do today and nothing that is only planned, in 200 characters at most, which the check holds; before the first skill it names the scope and says that the skills are to come.
- The second sentence begins "Use when" and draws the border: whose matter it is and what the result is, then what the area is not, said against the area a job could be mistaken for ("not to have a text written").
  A job that two areas' borders fit equally is a finding about those sentences.
- The area's README says the whole scope, with what is planned; the roadmap has the rows.
  [agreement/gotchas.md](agreement/gotchas.md) says why a line names only what exists.

What to create and update:

1. Create `<area>/SKILLCDN.md`.
   Its `name` is the function's name in title case, and its `description` the two sentences above; it is also shown on the page of the address.
   Add `translations` for each language you can write, and `license: MIT`.
   An `image`, optional, is the picture the explorer shows for the folder, an `https` URL or a file of the repository; without one the root's stands.
   Do not declare `language` (it is inherited from the root) or `documents` (`docs` next to the manifest is the default; declare it only for another directory, and only one that exists).
2. Write the body: a level-one heading, then only the rules that hold for every skill of the area and are not already rules of the repository, each in a sentence or two.
   The body is paged before every skill of the area, so keep it to a few lines.
   A rule for one skill belongs in that skill.
3. Create `<area>/README.md`: the top every area README shares (the symbol, the area's name, the badge for its address), what the area is, its catalog region (`<!-- skillcdn:catalog -->` and `<!-- /skillcdn:catalog -->`, empty until the first skill), and where its documents go.
   Copy an existing area's README and change the name and the address wherever they appear, in the badge's picture URL as in its link.
   `<area>/docs/README.md` comes with the area's first document set (below), not before.
4. Add the area to "Skills" in the root `README.md`: a heading, a line that says what the area is with a link to its folder, and a catalog region that names it (`<!-- skillcdn:catalog folder=<area> -->`); take its name out of the line of areas to come, where it stood there; add the region's file to the catalog check in `.github/workflows/ci.yml`.
5. Name the area wherever the areas are listed by hand: the names in the first paragraph of this section, and a stage of its own in [roadmap.md](roadmap.md) with its page under `roadmap/`, where its kind of work is no stage that exists.
   Where the area widens what the pack is for (work for a company, then what a person studies), say so where the pack says what it is: "Project" in the root `AGENTS.md`, the opening of the root `README.md`, and the root manifest's `description` where the area should stand among its roles, within the 240 characters the connection keeps of it.
   Nothing else lists the areas: the check, the catalog command, the kinds a console prints and the connection's folder lines all read the manifests.
6. Run `node scripts/check.mjs`, then `npx @skillcdn/cli@latest check`, and read two things it prints.
   The kinds of work: a line a folder with skills, whole only while all of them fit in 1,500 characters, so a new area's sentence is first shortened to the room that is left.
   What a client is told on connect: every folder keeps its line within the 2,000 characters, and where the lines no longer fit whole the descriptions are cut to one length for all of them, which the check says beside the length.
   Say in the commit what it then prints, see that each area's line still names its jobs within the cut, write the new figures into "What bounds it as the pack grows" of [finding.md](finding.md), and run its fresh-agent round.
   A folder has its line in both only once it holds a skill or a document: for an area created empty, the check prints what it printed before, and this reading and the round are done with the first skill.
   Commit as `feat(repo): add the <area> area`.
7. Say, in the report of the change, what describes the pack outside the repository and names its areas or its kinds of work (the repository's description on the git host, a page of another repository or of a site): a push changes none of it, and whoever keeps it decides.

The area's first skill also adds, beside what "A new skill" asks: one entry in `.claude-plugin/marketplace.json`, with `name` equal to the area directory, `source` set to `./<area>` and a one-sentence `description` (Claude Code then installs the area's `skills/` as one plugin;
the check requires the entry once the area has a skill, and rejects it before); the area's heading in `docs/pack/jobs.md`, above the skill's section; its heading and the skill's row in "What you can ask for" of the root `README.md`; and the first sentence of the area's `description` turned from the scope to what the skill does.

## A new tool family

The first skill for a tool that the repository does not cover yet also needs:

- A line in the "Tool families" table in the root `README.md`: what the tool is, how the user connects it (an MCP server address, an install step) and where its own documentation lives.
- The `metadata.tools` value in the front-matter, so skills can be found by family.
- The first skill carries everything it knows about the tool in its own `references/`.
  When a second skill of the family would repeat it (how the tool behaves, what it did in runs, the knowledge runs add to), or as soon as one is planned, move that into `docs/<family>/` (or `<area>/docs/<family>/` when every skill that includes its pages is in that area;
  a skill of another area links them) as a document set (below), one file per topic, and reach it from both skills by root-relative paths, the page every run needs included and the rest linked from the phase that reads them; `guide/tools/<family>.md` then says, for authors, what belongs in the set and what stays in a skill, and how a run's findings get there.
  Each skill still carries what it cannot work without (its workflow and its hard rules), because a plugin install or a copy has no shared page, and a mount below the repository root only the included ones.

## A new document set

A document set is a directory of Markdown without a `SKILL.md`, under a document directory: `docs/` at the root for what serves every area (a handbook, or what the skills of one tool family share, as `docs/<family>/`), `<area>/docs/` for what serves one.
SkillCDN lists and searches it through `browse_repo` and `search_repo` and serves it through `read_repo_file`; no skill is needed.

1. Create `<docs>/<name>/` with a `README.md` that says what the set is and how it is organized.
   For the first set of an area, create `<area>/docs/README.md` as the area's document catalog as well.
2. Give each document a front-matter `title` and `description`, or a level-one heading followed by one summary paragraph, because that is what search shows; and headings that name its parts, because a search result names the sections that matched and `browse_repo` outlines a file by them.
3. Link only to what an agent can reach through the mount: skills, manifests, document directories, and the README of a served folder.
   The check rejects a link to anything else.
4. Add one row to the `README.md` of that `docs/` and one to the root `README.md`.
5. Run `node scripts/check.mjs`.
6. Commit as `feat(docs): add <name>`, or `feat(<area>): add <name> documents` for an area's set.

A document set that should live in another directory is declared by adding that directory to `documents` in the nearest manifest.

## Changing an existing skill

- Keep the change to one skill.
  A rule that turns out to be wrong in one skill is fixed in that skill; a rule that holds for every skill of an area is fixed in the area's `SKILLCDN.md`; a rule that holds for every skill is fixed in the root `SKILLCDN.md`.
- If a tool's behavior changed under the skill (a renamed parameter, a removed model), fix the skill in the same change and say so in the commit body.
- A skill that no longer works with the current tool is removed from the catalogs rather than left broken.
