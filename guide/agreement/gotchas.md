# Gotchas

Read before you change how the pack is read or served, and whenever a tool or a run fails in a way you did not expect; add what you learn the hard way, under the heading it belongs to.
An entry is the trap and what to do about it, in a sentence or two; a rule that every skill follows has its home in [guide/skill-authoring.md](../skill-authoring.md) and is not said again here.

How SkillCDN reads and serves a pack is the standard's to say: [the format](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/skill-repo.md) and [the tools](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md), with `npx @skillcdn/cli@latest check` for what it does with this pack today.

## Serving

- A sentence that restates the standard goes stale without anyone touching it.
  Say what the pack does and link the standard's section for the rest.
- The format follows a served document's links, so a link from a page under a `docs/` into `guide/` would send an agent that runs a skill into authoring material: the check rejects it.
- Only Markdown and small JSON are indexed: a reference that matters is `.md`, and a data file an agent must read is small JSON.
- An edit to a shared page changes every skill that includes it, on its next load; `npx @skillcdn/cli@latest check` prints which skills include which page.
- Name `@latest` with the command: a bare `npx @skillcdn/cli` runs a cached copy by older rules.
- `scripts/check.mjs` checks that a link's file exists; a fragment that names no section is the indexer's to report, so `npx @skillcdn/cli@latest check` is the check for fragments, and `check --references` the one for links to other packs (`skill://...`).
  Both read a fenced code block as code, not links, so a template of another repository's file may show its links there.
- A push is served within a minute or a few, and until then the deployment answers from the last indexed commit.
  A commit that was never pushed looks the same from the mount: `git status -sb` says whether `main` is ahead of `origin/main`.
  Before a fresh run, read the mount as [`serving.md`](../../engineering/docs/skillcdn/serving.md) says, and push nothing while an agent is loading a skill.

## Writing files

- Some file-writing tools decode escape sequences on the way in: an escape such as U+00AD typed into a source file can land as the invisible character itself, which `scripts/check.mjs` then rejects.
  Build such characters with `String.fromCodePoint` and never paste them.
- A shell heredoc on Windows is truncated past a few thousand characters, so a long file written that way fails to parse or lands incomplete.
  Prefer the editor's file tools and let `.gitattributes` normalize to LF.

## Rules and reviews

- A manifest rule that only states a condition is passed over by an agent that has not tested it.
  State the check to run, that it only reads, and what each of its outcomes means, as the console clause of the root rules does.
- A step that finds something out by writing is a write.
  A place, a permission or a tool is recognized by reading, and tested with the first thing the plan approved.
- A secret scan is not a security review.
  Material derived from private projects is read by a review agent before each push, told that the reader does not know the source and must not learn it, and once more on the fixes.
  It catches what no scanner flags (a dated incident readable as a policy breach, a list of weaknesses that doubles as an attack checklist, vocabulary that names the product category, a price pair copied from a real list, a referrer policy that leaks private URLs).

## Pictures, brand files and the listing

- The lockup at the top of the root README and the symbol at the top of every area's README are the brand files of `skillcdn/skillcdn`, linked by their raw URLs on its default branch (`packages/brand/`), because rendered files stay out of here (rule 3).
  A file renamed or moved there goes blank here: check the URLs with a request after a release of SkillCDN.
- The pictures of `guide/listing/` are copies, since a directory of AI apps reads the folder or the ZIP it is given and takes no link; the check allows those four by path.
- A directory refuses a plugin's folder for a file that is not its own to take, the other format's connection among them, while the product's own `validate` command passes the same folder: each format of a listing keeps a folder of its own ([the listing's page](../listing/README.md)).
- The indexer skips the HTML block when it takes a README's introduction, so the first Markdown paragraph after it is what the explorer shows.
