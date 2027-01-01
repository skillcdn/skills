# The working agreement: AGENTS.md, section by section

What `AGENTS.md` holds in every repository of this pack, so that developers, planners and designers, each with their own agent, keep working in it from session to session without being told and without rules piling up, within the size every session can carry.
Its shape follows the agreements of working repositories that agents build every day; its words are the repository's own, in English.
Read when a repository's agreement is written, and before a section of one is changed or moved.

## The two files

- `AGENTS.md` is the agreement.
  Codex and most agents read this name directly; it is the one file a rule is written in.
- `CLAUDE.md` holds the import Claude Code reads as the file's own, and a line that keeps rules and other imports out of it:

  ```markdown
  # CLAUDE.md

  The working agreement for this repository is [`AGENTS.md`](AGENTS.md), for every agent and every person. It is imported here so that Claude Code reads it as its own:

  @AGENTS.md

  Do not duplicate rules into this file. Change `AGENTS.md` instead. Import nothing else here.
  ```

## The sections

The opening paragraph says what the file is: "The working agreement for this repository, for AI agents and humans alike: what every session needs, within 8 KiB; its last section says what else to read, and when.
Fix a rule that turns out wrong or stale in the same change."
Then, in this order:

1. **Project.**
   One paragraph: what it is, for whom, who runs it, where it runs.
   Then two lines: status (not released, or live at its address) and shape (the language, the framework, the database, the host).
2. **Commands.**
   A table, the check first and bold: "**Verify (run before every commit)**".
   Then install, dev, test by layer, build, migrations, and whatever the stack adds.
   Every command run from the root.
3. **Map.**
   The top folders, one line each, and the single sources (configuration, the dictionaries, the database schema), each with what it holds.
   Dependencies between folders where they have a direction.
4. **Workflow.**
   The binding sentence first, then where the work is tracked and the loop, whose During line is the definition of done, and commits and pushes, whose steps are a page of their own (below).
5. **Rules.**
   At most eight, numbered, each with its why in the same sentence.
   The setup writes the one that holds for every repository from its first commit (secrets never in the repository, logs or chat, a secret file never opened or printed, `.env.example` saying what one holds) and those the code's structure already implies, a boundary a scaffold drew or a single source it keeps;
   every later rule enters after a slip that repeated or a correction made with emphasis, never in advance.
   The check green before every commit is the workflow's During line, and no rule repeats it.
6. **Testing.**
   Four to six lines, as testing.md "What the agreement says about tests".
7. **Documentation protocol.**
   A table, "When you change ...
   / update in the same change": a command or a requirement: `README.md` and the command table; how parts fit: `docs/architecture.md`, or its area's page and the index's lines; a decision, or an alternative turned down that the next person would try: its entry in `docs/decisions.md`, which says what a decision is; the scope: `docs/brief.md`; a procedure done for the first time:
   a page in `docs/guides/`; a document added (`DEPLOY.md`, a page of `docs/`): its row in `docs/README.md`; a folder: the map; a rule: this file where every session needs it, else the page or the folder's `AGENTS.md` it belongs to; a gotcha learned the hard way: the Gotchas, or `docs/agreement/gotchas.md` and its row in the last table where this file has no Gotchas section.
   Then: "How a document is written: `docs/README.md`.
   Current facts, not history: git is the changelog."
8. **Working alongside others.**
   Two lines and a third: concurrent work on one machine in separate worktrees, each on a short-lived branch rebased onto the main branch, one task to a checkout; hot files (the lockfile, this file, the migrations) edited small and rebased before a push, the second of two new migrations renumbered; another task's work never fixed in passing, written as a task instead.
9. **Skills.**
   That a job here begins with its skill where the pack has skills for its kind, the command that loads one and the read that says the kinds, and the skills that are this repository's (below).
10. **Gotchas.**
    "None yet." at first.
    One line each, what was learned the hard way and what to do; removed when the code makes it impossible.
    Left out, not moved, while it holds nothing and the file is past 8 KiB (agreement-growth.md).
11. **Read when the work calls for it.**
    A table, the one way from this file to the rest, each row a link with when to follow it; a row joins it for each folder with an agreement of its own and each section that moves out ([agreement-growth.md](agreement-growth.md)):

```markdown
| Before you... | Read |
|---|---|
| change what is built, for whom, or a word of the domain | [docs/brief.md](docs/brief.md) |
| change how parts fit, the data or an outside service | [docs/architecture.md](docs/architecture.md) |
| change how something works, or undo a past choice | the headings of [docs/decisions.md](docs/decisions.md), and the entry that bears on it |
| commit and push, or have a git command refused | [docs/agreement/pushing.md](docs/agreement/pushing.md) |
| do what a guide may cover, or find or write a document | [docs/README.md](docs/README.md), the map of the documents |
```

## The size

Each file an agent is handed without asking (`AGENTS.md` at the root and in a folder, `CLAUDE.md`, a rule under `.claude/rules/`) holds what every session there needs, within 8 KiB and 200 lines: the size check (testing.md "The check") notes it past 8 KiB and fails it past 12 KiB or 200 lines.
A file is measured, in bytes and in lines, with what it imports by `@<path>`, since a part moved out and imported back is read all the same.
A file that would pass 8 KiB, at the setup or later, and a folder with rules of its own: [agreement-growth.md](agreement-growth.md).

## The workflow section

It opens with the binding sentence: the one `console use` printed when the checkout was bound, copied from there as it is and never typed from memory (console.md "The binding").
Then the lines that are this repository's own, and no more.
How work is put on the board, followed up, decided and reported is the console's to say: its rules arrive with every task and the skill `console whoami` names says how a run goes, so the agreement restates none of it.
Each line below is given for a bound repository first, then for one without a console, which has no binding sentence.

- **Where the work is tracked.**
  "This repository works in the console project `<key>`, which other repositories may share.
  `console whoami`, a session's first command, names `<key>`, named by this checkout's `.skillcdn-console.json`.
  Anything else (another project, one named from outside this checkout, a refusal that is not mended by the line `Update the command:` prints) means it is bound wrong: tell the person what it printed, whole, and do no board work until they fix it, name the key or leave it to you: then bind it to `<key>` (`console use <key>`), say so, and never to another key.
  A task is worked here only when it is this repository's.
  Work asked for here with no task is looked for on the board first (`console tasks --search <word>`, one word a title would hold), else written and taken in one command as `console whoami` says, its number told; where the take fails, `console take <number>`, never a second task.
  What is next and open is on the board, in no file here; a `TODO` names its task, `TODO(#<number>)`."
  A public repository, whose binding file is not committed, names the key in no file either, since the key names the organization's project as the file names its console.
  Its line opens instead: "This repository is public, so no file in it names the console project its maintainers work in: `<key>` below is that project's key, which the person gives.
  `console whoami`, the first command of a session, names the project this checkout's own `.skillcdn-console.json` binds it to; in a fresh checkout it says `no project named here` and mostly lists the keys of the person's projects (`console projects` has them all, with their names):
  ask the person which is this repository's, run `console use <key>` once before any command of the board, and write the key into no file here.
  A project named from outside this checkout, or a refusal that is not mended by the line `Update the command:` prints, means it is bound wrong: tell the person what `console whoami` printed, whole, and do no board work until they name the key."
  It then goes on from "A task is worked here only when it is this repository's."
  Without a console the whole line is: "This repository's work in progress, what is next and what is open is `docs/status.md`, rewritten at the end of every session."
- **What goes where.**
  "What the code needs to be built, run and changed lives here, versioned with it; what the team needs beyond it (accounts, operations, research, notes) lives on the console project's pages, which link here."
  Without a console, the second half is "lives where the team keeps it, linked from here".
- **Start.**
  "`console whoami`; `git pull --rebase`; in a fresh clone, the README's quick start; take the task (`console take <n>`); load the job's skill (Skills, below); read the documents its area touches."
  Without a console: "`git pull --rebase`; in a fresh clone, the README's quick start; read `docs/status.md`; load the job's skill (Skills, below); read the documents its area touches."
- **During.**
  "One task, small commits; new behavior with its tests; the check green before every commit; the documentation protocol in the same commit."
  It is the definition of done too, with the first rule (nothing secret committed) and the Testing section (a fix starts with a failing test), so no separate list repeats them.
- **End.**
  "Push (Commits and pushes, below); hand the commits in on the task as links; finish the run with what is left.
  Nothing the next person needs stays in chat or in an agent's memory."
  Without a console: "Push (Commits and pushes, below); rewrite `docs/status.md`.
  Nothing the next person needs stays in chat or in an agent's memory."

**Commits and pushes**, in a line, with the steps on a page: "Conventional Commits, the body saying why; one logical change per commit, each passing the check; <how the team pushes:
'pushed directly to `main`', or 'through a branch and a pull request'>, by the steps of `docs/agreement/pushing.md` <written as a link>; never a force-push to `main`, never a skipped hook; a trailer the agent's own product adds is kept, and none other is written."
The steps are a page from the first commit, since they are read only where a session pushes and are the longest fixed wording of the agreement; the last table names it.
`docs/agreement/pushing.md`:

```markdown
# Pushing

Part of the working agreement, [AGENTS.md](../../AGENTS.md).
Read before the first push of a session, and when the host refuses a git command.

<Directly to `main`, or: Through a branch and a pull request, whose pushes are judged the same way,> in this order:

1. The commit, after a green check.
2. `git pull --rebase`, run as a command of its own, and its answer read; the check again where it brought commits.
3. The push, run as a command of its own with nothing piped after it, and judged by git's exit status, never by a search of its output: a refusal (`! [rejected] main -> main (fetch first)`) holds the words a success prints.
   A refusal goes back to step 2.
4. After a push that passed, `git fetch` and `git status -sb`, whose first line then names the upstream branch and no `ahead`.

A host may keep an agent from writing under `.git`, so that a pull, a commit or a push is refused.
The work and the check go on all the same: report what is changed and not committed, with the check's result, write out for the person, in the chat, the commands left to run, in order, and call nothing done that is not pushed.
```

## Code that arrives later

A repository set up before its code (the layout and the documents now, a framework's scaffold later) gets the code without losing its files:
the scaffold is made in a folder beside the repository and its files are moved in, where a file of both (`.gitignore`, `README.md`) keeps the repository's content with the scaffold's lines merged in, and a scaffold's own `AGENTS.md` or `CLAUDE.md` guidance moves to `docs/guides/<tool>.md`, a row of the agreement's last table with when to read it.
Then the agreement's Commands, Map and Testing sections, the check and `docs/architecture.md` are filled from the code, in the same commit.
A repository set up before its code gets no section of the agreement for this: its Project section's status says that no code is there yet, and the scaffolding is one of its next tasks, with these steps in its body.

## The skills section

The skills a repository is worked with are the pack of its console project, read through the console by every person's agent with nothing to connect.
The section says what an agent does about that when a job begins, as an act, and the workflow's Start line names the act in its place in the loop: a paragraph that says only where the skills are read is passed by, and the job is then done by hand.
Then it names the skills that are this repository's:

> A job here begins with its skill where this console project's pack has skills for its kind: `console skill <path>` loads the one the task names, else `console skills --kinds` says the kinds and how a skill is found.
> Otherwise the work goes on by this file, which wins wherever a skill differs.

Without a console, the paragraph names the pack the setup was read from (`gh/skillcdn/skills` for this pack; a fork writes its own) and reads it with SkillCDN's command, which needs no console:

> A job here begins with its skill where the pack `<pack>` has skills for its kind: `npx @skillcdn/cli@latest skills <pack> --kinds` says the kinds and how a skill is found, and `npx @skillcdn/cli@latest skill <pack> <path>` loads it.
> Otherwise the work goes on by this file, which wins wherever a skill differs.

`console skills --kinds` is the console's read of what a pack has skills for: a line a folder that holds skills, with the jobs its description begins with, then the search and the load a job of one of those kinds begins with.
An agent reads it once in a conversation.
A job of none of those kinds costs no search, which would only say that nothing matches closely, and an agent that has not read the kinds searches only where it expects a skill.
The paragraph names neither the search nor what a board wants noted where no skill fits: the read says the first, and the console's rules the second.

- **A line per skill that is this repository's** (the one that built it, the one that deploys it), under that paragraph, by the path of its `SKILL.md` in the pack and what it is for: "`engineering/skills/cloudflare-deploy/SKILL.md`, for anything on Cloudflare".
  The setup adds none for itself; a skill that built product code in the repository adds its own.
  Its home is the agreement and not the project's rules, for three reasons: the agreement is handed to every session in the checkout before any step, a task taken or not; whoever sets the repository up can write it, while a project's rules are its owner's; and a project may be shared, so that a skill of one repository would need a qualifier there.
  A project's rules name only the skills that hold for every repository of the project (console.md "The project's rules").
- **No sentence for a pack's first page.**
  A pack may name the page an agent reads first (console.md "The project's pack"), and the paragraph sends no session to it: that page says how a pack is searched through a connection, some thousands of characters before the first job of every session, and what a session through the console needs of it the read of the kinds says in a few lines.
- **Which pack** the project reads, and what a setup that came from another does, is settled at the plan (console.md "The project's pack").
  Where that leaves a shared project on another pack, the section names the address the skills are served at, and the connection below is written.

### A host's own connection, on request

Written only when the user asks for the skills in their tools without the console ("connect the skills in Cursor too"), or for a shared project whose pack is another.
One file per tool, committed, each naming the address the pack is served at (`https://skillcdn.ai/gh/skillcdn/skills` for this pack; a fork writes its own) under the pack's server name (`skillcdn-skills` for this one):

| File | Tool | Content |
|---|---|---|
| `.mcp.json` | Claude Code | `{"mcpServers":{"<server name>":{"type":"http","url":"<address>"}}}`; the tool asks each person to approve the project's servers the first time it opens the folder (checked 2026-10) |
| `.cursor/mcp.json` | Cursor | `{"mcpServers":{"<server name>":{"url":"<address>"}}}` (checked 2026-10) |
| `.codex/config.toml` | Codex CLI | `[mcp_servers.<server name>]` with `url = "<address>"`, read for trusted projects (checked 2026-10) |

The section then ends with: "The same skills are served at <address>, declared for each tool in the repository (`.mcp.json`, `.cursor/mcp.json`, `.codex/config.toml`); your tool asks you to approve the connection the first time it opens this folder.
An agent that finds the server missing says so in one line and asks the person; no agent adds a connection on its own."
Said so, the files read as the team's own setup, to a person and to a host's injection filters.

What this route costs beside the console's: every person approves the connection in each tool; a private pack asks each of them for access of their own at SkillCDN, where the console reads it with the project's token; and Claude Code asks the person before an agent writes `.mcp.json`, so a session that cannot ask shows the content and the path and waits for the person to write it.
The layout's map and the README's "How we work" then name the files (layout.md, readme-guide.md).
