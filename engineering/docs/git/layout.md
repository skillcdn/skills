# The layout every repository of this pack has

The files and folders a repository set up with this pack's skills carries from its first commit, who reads each, the language each is written in, and what the pack's other skills add later.
The same layout in every repository means a person or an agent who has worked in one finds everything in the next, and nothing about how the work is done has to be explained twice.
Read when a repository is set up, and before a skill adds a file to one.

## The tree

```
README.md              people: what it is, quick start, how we work           readers' language
AGENTS.md              the working agreement: what every session needs          English
CLAUDE.md              one import of AGENTS.md, nothing else                   English
docs/
  README.md            the map of the documents (each file, its use, when it changes), and how one is written
  brief.md             what is built, for whom, scope and non-goals, the domain's words
  architecture.md      how it is built now: parts, data, boundaries, outside services, main flows
  decisions.md         what is decided and holds today, why, and what was turned down
  agreement/pushing.md the agreement's push steps, read before a push (agreement.md)
  guides/<topic>.md    how a thing is done here, added the first time it is needed
  assets/              the pictures the README and the documents show
<code>                 the stack's own layout (src/, app/, cmd/, a package per folder)
tests/ or beside code  per testing.md
e2e/                   end-to-end journeys, where the product has a screen or a client
scripts/check-agent-files.<ext>    the size check of the agent files, by stack (testing.md)
.github/workflows/check.yml    the check on every push and pull request
.gitignore  .gitattributes  .editorconfig  .env.example  <runtime version file>  <the stack's configuration files>
.skillcdn-console.json the console binding (console.md says when it is committed)
```

Everything in `docs/` is in English.
`docs/assets/`, `e2e/` and `docs/guides/` appear when their first file does; git keeps no empty folder.

## Who reads what

| File | Read by | When | It holds | It never holds |
|---|---|---|---|---|
| `README.md` | People on the git host | First visit, setting up a machine | What it is, the quick start, how the team works, the license (readme-guide.md) | Rules, architecture, history |
| `AGENTS.md` | Every agent, every person who changes the code | Before the first change of a session | How the work is done here, within 8 KiB and 200 lines, and what to read when (agreement.md) | Product description beyond a paragraph, how-tos longer than a line, what one part of the work needs once it no longer fits |
| `CLAUDE.md` | Claude Code, which reads this name | Every session | The import of `AGENTS.md`, as agreement.md gives it | Rules of its own, another import |
| `docs/brief.md` | Everyone, planners first | When the scope is in question | The purpose, the users, what is in and out of the first version, the domain's words and what each means | An open question, tasks, dates (below) |
| `docs/architecture.md` | Whoever changes how parts fit | Before a change across parts | The parts and their boundaries, the data and where it lives, outside services and why, the main flows; current design only. Past 8 KiB an index: the overview, then a few lines per area and its page under `docs/architecture/`, the section as it was, the headings kept so that a link to one still arrives | History, plans |
| `docs/decisions.md` | Whoever changes how something works | Before the change, by its headings | What holds today, an entry per decision: what was decided, why, what was turned down (below, "The map and the decisions") | What a decision was before (git's), debate |
| `docs/guides/<topic>.md` | Whoever does that thing | When doing it | Steps that worked, in the imperative | Facts about the code that belong next to it |

Work in progress, what is next and what is open, a question of scope too, live on the console project the repository is bound to (console.md): its tasks, goals, decisions and run reports.
A repository with no console keeps them in `docs/status.md`, rewritten at the end of every session: a list each under Done (what the last session finished), Next (the first task first) and Open (a question and who decides it); it is the only file whose presence depends on the console.

## The map and the decisions

`docs/README.md` is a table, a row per document, and under it how one is written, `README.md` at the root included.
Whoever edits a document reads it there, so that no other session pays for it:

```markdown
## How a document is written

- A fact is written once, in the document it belongs to, and the others link to it.
  A copy met on the way is deleted in the change at hand, and a link left in its place.
  The root `README.md` is the one summary kept on purpose: what the product is, and the commands the agreement's table also holds.
- Prose is one sentence per line.
  The page renders the same, a search returns the sentence, and a diff shows the one that changed.
- A sentence past 400 characters is broken where a clause ends, and a row of a table stays within 500.
  The search an agent uses leaves a matching line past 500 characters out of its answer.
- A table is only for what is looked up by a key and compared across rows.
  A cell holds a phrase, and what needs more goes in a list under the table.
- A guide or a specification whose readers come for one part of it becomes a first page and a folder of its name.
  The first page holds what every reader needs and a table of what each page answers, where the pages have their rows; a page holds one subject whole.
```

The bound of a row is the one the console's own repository holds, and its reason was seen once: Claude Code's search answered a matching row of some 800 characters as an omitted line (2026-12).

`docs/decisions.md` opens with its own rule:

```markdown
# Decisions

What is decided and holds today.
A decision that changes is edited where it stands, its heading and the links to it included; one that is gone is deleted; the commit says what it was.

A decision is expensive to undo, or something someone would reasonably propose to undo.
Behavior (a limit, a default, a wording) is written once, in the document that states it or, where none does, in the code.
Its reason is in the commit, and in a comment beside it where the next editor would undo it.
A change of behavior gets an entry all the same when you turned down an alternative the next person would try.
An entry stays a few sentences, with no behavior in detail, no history and no measurements.

Past 16 KiB the entries move to a page per area, `docs/decisions/<area>.md`, and this file lists the pages.

## <What was decided, as a statement>

<What follows from it, where the statement does not say it.>

- Why: <the reason that decided it.>
- Turned down: <what someone would propose again, and why not; a line for each, none where there is nothing.>
```

An entry has no date, which git keeps and an edit would make untrue, and no number until code must point at one.

A repository set up earlier, whose file holds dated lines, keeps it until a change next touches a decision.
That change makes the whole file over first, in a commit of its own, so that no file holds both shapes:

- The file gains the opening above, and its dated lines go.
- Each decision that still holds, by the opening's own test, becomes one entry.
  What its lines say was superseded or refused goes under its "Turned down", where someone would propose it again.
- Something that was taken out again is turned down too: it stands in the entry it touches, or in one of its own that says the project does without it.
- A line that only gives a value the code or a document states gets no entry.

## The languages

- Every file of the repository an agent reads is in English: `AGENTS.md`, `CLAUDE.md`, everything in `docs/`, code, comments, identifiers, commit messages, test names; and the console project's rules, which agents read with every task.
  One language for agents keeps a rule from being read two ways and a search from missing half the documents.
- `README.md` is in the language of its readers, the user's unless they name another.
  A second language is a second file (`README.en.md`), linked from the first line of each, and only when asked.
- What the product says to its users is in their languages, in the product's own dictionaries.
- What people read on the console (the project's name and description, the goal, tasks, reports, decisions, hand-in labels) is in the board's language: the one the rules' Reporting line names (`console rules` prints it), or the project's own where what the project adds names another.

## What grows later

A file is added when its first content exists, never as an empty placeholder:

| Added | When | By |
|---|---|---|
| `docs/brand.md` | The product has a look and a tone | `cloudflare-new-app`, or the person who sets it |
| `DEPLOY.md` | The product is deployed | `cloudflare-deploy` |
| `docs/payments.md` | The product takes payments | `stripe-payments` |
| `docs/ads.md` | The product runs ads on Meta | `meta-ads-setup` |
| `docs/admin.md` | The product has an operator dashboard | `cloudflare-admin-dashboard` |
| `docs/specs/<name>.md` | A contract has a caller outside the repository (a public API, a file format, a protocol) | Whoever publishes the contract |
| `docs/guides/<topic>.md` | A procedure was done once and will be done again | Whoever did it |
| A folder's own `AGENTS.md`, and `.claude/rules/folders.md` naming it | A folder has rules or gotchas of its own (a package of a monorepo, a generated folder), as agreement-growth.md says | Whoever writes its first rule |
| `docs/agreement/<topic>.md`, the root's or a folder's (`<folder>/docs/agreement/`); `docs/architecture/<area>.md`; `docs/decisions/<area>.md` | The agreement, or the architecture, would pass 8 KiB (agreement-growth.md), the decisions 16 KiB, or a skill writes a part there from the start (a web app's localization) | Whoever adds what would take it past |
| `SKILLCDN.md`, `studio.json`, `skills/<job>/`, `docs/start.md`, `docs/policy.md`, `docs/trials.md`, `formats/`, the unit's folder, the ledger, `scripts/` | The repository is a studio, one that keeps producing one kind of thing, running one kind of round, or both ([studio.md](studio.md)) | `git-studio-setup` |
| `.mcp.json`, `.cursor/mcp.json`, `.codex/config.toml` | The user asks for the skills in their tools through a connection of the host's own (agreement.md "The skills section") | `git-repo-setup`, on request |

Each document added gets a row in `docs/README.md` (the pages of `docs/agreement/` one row together, since the agreement's last table names each, and the pages of a document that became a folder in its first page's table) and, when it changes how work is done, a line in the agreement's documentation protocol, in the same commit.

## What stays out

A personal note or an agent's memory (what the team needs is in the repository or on the board), and a second copy of anything that has a home here.
A host's own settings file (`.claude/settings.json` and its kind) is not written either: what an agent may do in a folder without asking is each person's to grant in their host, which asks them before an agent writes such a file, or refuses the write.
What keeps a secret out of an agent's context is the agreement's first rule, which every host reads.
