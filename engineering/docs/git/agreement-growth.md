# When an agreement grows: what moves out, and a folder's own

What is done when `AGENTS.md`, a folder's agreement or `docs/architecture.md` would pass the size agreement.md gives it, and how a folder with rules of its own keeps them.
Read when a repository is set up from files that already hold more (an agreement or an architecture past 8 KiB, a folder's README with rules), and before a part is moved out or a folder is given an agreement of its own.

## What moves out

While a file is past 8 KiB, at the setup or later, parts leave it in this order:

1. What an agreement never holds (layout.md "Who reads what") goes to its own document: an overview of the architecture to `docs/architecture.md`, a how-to to `docs/guides/<topic>.md`.
2. The gotchas, as `gotchas.md`, once they hold a line.
3. What serves one part of the work only, the part sessions need least first: working alongside others (`sharing.md`), a section a skill added (named for its topic), the testing (`testing.md`), the documentation protocol (`docs.md`).
   A rule of the Rules goes with its part only where work outside that part cannot break it: a rule any change can break (every locale written from the first commit, dates formatted with the locale) stays in the Rules while its section moves.

A section that holds nothing yet (the Gotchas' "None yet.") is left out, not moved: as a page with its row it would cost more than it saves.
The documentation protocol's row for it then names the page it gets with its first line (agreement.md, section 7).

Each part moves whole, with its words, to a page under `docs/agreement/`: the root's, or the folder's own (`<folder>/docs/agreement/`), so that one pattern keeps every such page out of the formatter (testing.md).
The page opens with a line that names the file it belongs to and when it is read; that file's last table gains its row in the same commit (the documentation protocol's joins the push steps' row: "commit and push, or have a git command refused", `docs/agreement/docs.md`, then `docs/agreement/pushing.md`), and nothing else of the part stays behind.
`docs/README.md` names `docs/agreement/` in one row.
What every session needs never moves: the Project, the Commands, the Map, the Workflow (whose push steps are a page from the first commit, agreement.md), the Skills, the rules for every session and the last table.

`docs/architecture.md` past 8 KiB becomes the index layout.md describes.

## A folder's own agreement

A folder with rules or gotchas of its own (a package of a monorepo, an app beside its libraries, a generated folder) keeps them in an `AGENTS.md` of its own, held to the same size with its pages under `<folder>/docs/agreement/`, and its README names that file in a line.
A README's "Rules" or "Gotchas" section moves there with its words, put into English where they were not:

```markdown
# Working in <folder>

For whoever changes <folder>/: read the root [`AGENTS.md`](<relative path>) first. <What this folder is, in a line.>

## Rules

- **<The rule>.** <Its why.>

## Gotchas

None yet.
```

No `CLAUDE.md` stands beside it.
The root's last table names it ("edit in `<folder>/`"), and one path-scoped rule for every such folder, `.claude/rules/folders.md`, points Claude Code at it.
The rule is committed: a `.gitignore` that ignores `.claude/` ignores `.claude/*` instead, with `!.claude/rules/` after it.

```markdown
---
paths:
  - "<folder>/**"
---

# Changing a folder with rules of its own

You opened a file of a folder that keeps its rules, and the gotchas learned there, in an `AGENTS.md` of its own: `<folder>/AGENTS.md`. Read it before you change anything there, unless it is in your context already. This file holds no rule of its own.
```

A folder added later gains its line under `paths`, its name in the sentence and its row in the root's last table, in the commit that writes its `AGENTS.md`.
