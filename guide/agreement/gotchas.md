# Gotchas

Read before you change how the pack is read or served, and whenever a tool or a run fails in a way you did not expect; add what you learn the hard way, under the heading it belongs to.
Moved word for word from the root `AGENTS.md`, which names this page.

How SkillCDN reads and serves a pack is the standard's to say: [the format](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/skill-repo.md) and [the tools](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md), with `npx @skillcdn/cli@latest check` for what it does with this pack today.
Below is what this repository does about it, and what its own runs taught.

## What the standard's behavior asks of this pack

- A page that must be searchable goes under a `docs/`; authoring material goes under `guide/`.
  Search sees skills, manifests and declared document directories; a README of a served folder and the pages it links are only readable ([Markdown references](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/skill-repo.md#markdown-references)).
- A document under `docs/` links only what an agent is meant to reach through the mount: skills, manifests, document directories, the README of a served folder.
  The format follows a served document's links, so a link into `guide/` would make authoring material readable there: the check rejects it.
- An area manifest declares `documents` only for a directory other than `docs`, and only one that exists.
- Rules travel with every skill and come first on its pages: keep an area's rules to a few lines.
  The reason is the page they cost, not the digest: a served skill's digest changes with its content, an included page or a manifest above it, and with nothing else (0.6.0).
- Keep `license: MIT` in every manifest and skill and `LICENSE.md` at the root: a skill is served in full only under a license the indexer recognizes as permissive, and the check prints the license it resolved for each ([Licenses](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/skill-repo.md#licenses)).
- Put a folder's jobs at the front of its manifest's `description`, two sentences at most: first the jobs in the words a user asks with, then when to use the folder; tool names and the list of skills belong in the README.
  The first sentence names only what the folder's skills do today: an agent decides from it, read alone, whether a job has a skill there, so a job it names that no skill does yet costs a search for a skill that is not there, and a job it leaves out is done by hand.
  What is planned stays in the area's README and `guide/roadmap.md`, and joins the sentence with the skill that does it.
  `scripts/check.mjs` holds the sentence of an area with skills to 200 characters; that each job in it has its skill is read in review, since no script can tell.
  The connection instructions quote only the front of each folder's description within 2,000 characters in all, shorter with every area added ([Connection and prompt](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#connection-and-prompt)); the check prints exactly what a client is told.
  The root manifest names no `start` page: a page every session is told to read before a task stays in its conversation, and the areas' lines found the same skills without one; [guide/finding.md](../finding.md) has the numbers, and says what bounds the finding as the pack grows and how it is checked.
- A reference that matters is `.md`, and a data file an agent must read is small JSON: nothing else is indexed.
- In an unquoted `description`, a colon followed by a space or a space followed by a hash makes the whole `SKILL.md` unreadable, and the skill is not served.
  Rephrase or quote; `scripts/check.mjs` rejects both.
- What every run reads is in `skillcdn.include`; what one phase reads is linked from that phase and costs no page of the load.
  A shared page's text is part of every skill that includes it, so an edit to it reaches each of them on the next load.
  The check prints what each skill weighs and where a page ends inside a table or a code block ([guide/skill-authoring.md](../skill-authoring.md), on size).
- The rules a tool family shares stay in each skill's hard rules, in the form that skill gives them: a manifest's rules reach only the skills below it, and a family can span areas.
  A set whose pages skills of two areas include sits at the root, because the format drops an include of a sibling area's page; a set whose including skills are all of one area stays in that area's `docs/`.
- Name `@latest` with the command: a bare `npx @skillcdn/cli` runs a cached copy by older rules.
- `scripts/check.mjs` checks that a link's file exists; a fragment that names no section is the indexer's to report, so `npx @skillcdn/cli@latest check` is the check for fragments, and `check --references` the one for links to other packs (`skill://...`).
  Both read a fenced code block as code, not links, so a template of another repository's file may show its links there.
- A push is served within about a minute, and until then the deployment answers from the last indexed commit.
  A commit that was never pushed looks the same from the mount: `git status -sb` says whether `main` is ahead of `origin/main`.
  Before a fresh run, read the mount as `engineering/docs/skillcdn/serving.md` says, and push nothing while an agent is loading a skill.
- The README's skill tables are written by `npx @skillcdn/cli@latest catalog --write`, between the `skillcdn:catalog` comments, from each skill's first sentence.
  Edit the description, not the table; CI fails on a table that is behind.

## What this pack's own runs taught

- Tool catalogs change under the skills.
  When a skill breaks because a parameter or a model went away, fix the discovery instruction, not just the value, so it does not break the same way twice.
- Some file-writing tools decode escape sequences on the way in: an escape such as U+00AD typed into a source file can land as the invisible character itself, which `scripts/check.mjs` then rejects.
  Build such characters with `String.fromCodePoint` and never paste them.
  Shell heredocs on Windows have their own trouble: the command line is truncated past a few thousand characters, so a long file written that way fails to parse or lands incomplete.
  Prefer the editor's file tools and let `.gitattributes` normalize to LF.
- A tool that is a website has no tool names and no changelog.
  The skill names capabilities (a shell with a browser, a browser the agent drives) and how to recognize them, and every fact about the site carries the date it was checked and the way to find it again; a remembered parameter or label is the first thing to break.
- Two skills that are each complete alone say nothing of the seam between them: which researched ad becomes the reference, what is taken over, whether the run goes on.
  A fresh agent improvised all three, and well, which proves nothing about the next one.
  The seam is written in the skill that needs the other's result, with a link to the other's `SKILL.md`; the other stays general (`guide/skill-authoring.md`), and it is tested with one request that needs both skills.
- Here, in a public repository, notes from real runs and worked examples are public too.
  A run's product, its persona, its lines, the reference it used and the advertisers it read stay out of them: record the behavior (a final consonant lost before a particle, a hook that gave the ending away), not the words that would let a reader find the site or the ad.
- The lockup at the top of the root README and the symbol at the top of every area's README are the brand files of `skillcdn/skillcdn`, linked by their raw URLs on its default branch (`packages/brand/`), because rendered files stay out of here (rule 3): a file renamed or moved there goes blank here, so check the URLs with a request after a release of SkillCDN.
  The pack's own picture is `assets/banner.webp`, shown by the explorer and the page of the address, not by the READMEs; a fork puts its own file at the path.
  The three pictures of `guide/listing/plugin/assets/` are copies, kept because a directory of AI apps reads a plugin's folder by its path and takes no link; the check allows those three by name.
  The area images are results of the pack's own showcase, served by the deployment at `/media/<sha>`.
  The badge is served by SkillCDN for the address (`https://skillcdn.ai/badge/<address>`), and a fork keeps it with its own address.
  The indexer skips the HTML block when it takes a README's introduction, so the first Markdown paragraph after it is what the explorer shows.
- A manifest rule that only states a condition is passed over by an agent that has not tested it.
  A fresh agent read the console clause in the root rules and went on as if unbound, because it had never looked at its folder and would not run a command nobody explained; the rule works since it says to check before the first step, with `console whoami`, and that the command only reads.
  State the check, not only the condition, and what each of its outcomes means.
- A secret scan is not a security review.
  Material derived from private projects went through a review subagent before each push, told that the reader does not know the source and must not learn it; it caught what no scanner flags:
  a dated incident readable as a policy breach, a list of a real admin's weaknesses that doubled as an attack checklist, vocabulary that named the product category, a price pair copied from a real list, a `same-origin` referrer policy that leaked private URLs.
  Run it before every push of such material, and once more on the fixes.
- An alternative named without its method is the stand-in in disguise.
  The card news skills said "an image search" for a reference whose site is walled from the host; a fresh agent with a text-only search tool went past it to the stand-in, and another measured thumbnails off a results page.
  Write an alternative with the tools it takes, its steps, what its result lacks and its place in the order of fallbacks, as fully as the main route, and say that a go-ahead takes the first way the host allows.
  The order itself, the go-ahead and the fall-through live once in `docs/browser/walls.md`; a site's set says where else its material is published, and a skill names its own rungs.
- A route list without a preference order is read as a menu, and a fresh agent picks the item that needs no input.
  The card news build listed its routes to a format by what the user wants, and sessions given no reference recommended a format of the user's own every time.
  Write routes in the order of preference with the default first, ask for the input the default needs before offering a lesser route, and keep the order where every skill reads it: the root rule on starting from a reference.
- A step that finds something out by writing is a write.
  The folder setup's draft tested the place it would use with a file before the user had seen the plan; its author and both checks passed it, and a fresh agent's dry read caught it against the rule on what is made before a yes.
  A place, a permission or a tool is recognized by reading, and tested with the first thing the plan approved.
- An agent searches a pack only where it expects a skill, and a search never says that there is none.
  Agents that read the pack through a console, with nothing to tell them what it is for, did by hand a job the pack has a skill for; told to search before every job, fresh sessions searched for a job the pack has no skill for as well.
  Given one read that says the areas' kinds of work, they went to the skill for five jobs of five kinds and read nothing for the sixth (`guide/finding.md` "Through a console").
  Say what there is before asking for a search, in the areas' descriptions, jobs first.
- A sentence that restates the standard goes stale without anyone touching it.
  This section said that a manifest edit changes every skill's digest and that a link from `docs/` to `guide/` cannot be followed; both were wrong by the time a review read them.
  Say what the pack does and link the standard's section for the rest.
