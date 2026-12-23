# Git skills

How the skills that set up or build a repository are written and kept in step, for authors.
What every repository of the pack shares at run time is the document set [`engineering/docs/git/`](../../engineering/docs/git/README.md), which agents read; this page says what goes there, what stays in a skill, and how the family is tested.

## The tool is git, the git host and the console

The skills drive git in a shell, the git host's command for what only the host does (`gh` for GitHub: creating the remote, watching a run of continuous integration), and the SkillCDN Console's `console` command for the board the repository is worked through.
They name git's commands exactly, because those are stable; they name `gh` and `console` commands with the version and the month they were checked, and point at `<command> help` as the reference at run time, because both move.
A stack's tools (a test runner, a linter) are named as defaults with the way to find the current version; a framework's own choices win.

## What is shared and what stays in the skill

| In `engineering/docs/git/` | In the skill |
|---|---|
| `layout.md`: the tree, who reads what, the architecture's index, how a document and a decision are written, the languages, what other skills add later | What the skill asks, in which words, and what it derives |
| `agreement.md`: `AGENTS.md` section by section, its size, the binding sentence, the skills section (the project's pack through the console; a host's own connection on request), the agents' settings; `agreement-growth.md`: what moves out past the size, a folder's own `AGENTS.md` | The order of the phases, its stops, its verdicts |
| `console.md`: the project, the binding, the project's rules, the first goal and tasks, what lives where | How the setup task is written and taken, and what is handed in |
| `readme-guide.md`, `testing.md`: the README and the test structure | What a skill that builds adds to them (a web app's sections, its rules, its secret files) |
| `studio.md`, `studio-know-how.md`: what a repository that keeps producing adds, and how it keeps what it learns as a small pack of its own | The studio skill's questions and plan, its templates and the scripts it ships as text |

The test for a sentence: would it hold for every repository the pack makes, whatever it holds?
Then it belongs in the set.
A sentence that holds for one kind of product (a web app's localization section, a deploy record) stays in the skill that builds that product, in the reference that says what it adds to the shared shape, as `cloudflare-new-app`'s `references/working-agreement.md` does.

The set sits in the area's `docs/` because the skills that read its pages are engineering skills; none includes a page, each reading one at the phase that names it, so that the load stays small (`guide/skill-authoring.md`, on size).
A skill of another area that writes into a repository (a document, a design file kept in git) reads `layout.md` through the repository connection before it adds a file, and adds its file to the layout's "What grows later" table in the same change.

## How the set's pages are written and kept

Each page says what holds now, by topic.
What the console and the standard say themselves is pointed to, not restated:
`console.md`, `readme-guide.md` and the desk skill link the console's skills and its command's specification, and the standard's guide to writing a pack, by skill URI (`skill://gh/skillcdn/console/...`, `skill://gh/skillcdn/skillcdn/...`), and `npx @skillcdn/cli@latest check --references` asks whether each is still there.
The pages stand at console 0.7.0 and SkillCDN 0.7.0 (2026-12), which changed none of their steps:
the command and the console go together within one line of versions, `console skills` says the page a pack's manifest names as the first to read, a repository that is a pack has its README's skill table written by `skillcdn catalog --write` and held by `--check`, and its content check is `npx @skillcdn/cli@latest check`.
From the console's 0.6.1 they say also who the console tells of what, how an agent account is named in a command, and that a git host's command signed in as the account is used as it is.
From 0.6.3 they name the help page of one form of a command, a secret a member offered an account, whoever's word instructs an account by its own first words in place of a list of supervisors, which the console changed in two releases running, and the console's skill for trying a console on one computer.
From 0.6.5 they read a bare word as a login first and a handle after, and look among the archived projects before one is made.
From 0.6.6 the agreement's Start line takes the task, which prints what a run needs, a task names who judges it only where the user said, the delivery passes on whose verdict `console finish` says the setup task waits for, and a person is told of a task given to them once they turn that kind on.
A fact about a tool that can move (a command's flag, a host's file format) carries the month it was checked; a rule of the layout carries none, and changes when a run shows it wrong.
The templates use placeholders (`<owner>`, `<key>`, `<check command>`), never a real repository, person or console.
A formatter leaves one sentence per line as it is: Biome 2.6.11 and Prettier 3 did not join the lines of a paragraph (2026-12).
What a run taught goes into the sentence it bears on: a layout rule that did not hold in a real repository, a command of the console or of the git host that behaved differently, with the version and the month.
What only the setup skill's method learned goes in its own `references/tool-notes.md`.
None of this is in the set's own README, which a run may read.

## The desk skill

`git-desk-setup` makes a member's own desk a repository.
The desk's files and the shell of its pages are the console's, written by `console desk` and `console agent setup`, and what a desk keeps and shows is the console's own skill keeping-a-desk, which this one hands over to;
so the skill carries only its method (what it asks, the checks before the first commit, the private remote) and one reference for building and serving the pages' shell, which only a run that builds it reads; it reads none of the set, since a desk has no layout of the pack's and is bound to no project.
What the console's command prints and writes changes with its version: the skill names the command and what it is for, and quotes of its output only the sentence it prints for a person to say to their agent, which is how a request for the skill arrives.
An agent account's desk is made a repository by `console agent setup` itself, its git set to take the account's token from its store (console 0.5.2, 2026-11): the skill reads how the desk stands before it changes anything, and carries that setting only for a desk that has none, since the console's own skill gives none any more.

## The studio skill

`git-studio-setup` extends the setup skill for a repository that keeps producing: it lays the studio's files out, then runs `git-repo-setup` with what its run settled and leaves the remote to it.
Its two pages are read by agents at work in a studio long after the setup, so they say what holds for every studio and name no kind's renderer; what one kind of studio needs beyond them (a card news account's paths and policy headings) lives in that kind's own set and is linked from the starting values.
The scripts are dependency-free text the studio owns once copied: a change to one is tried on a throwaway studio (the new command, a change of state, the file command, the check with a broken link, an orphan page and an oversized page, the gallery and the local address) before it is committed.
A studio skill is written as an extension, and the template for it is a fenced block in the skill's `references/templates.md`, since a link in a template names a file of another repository.

## Keeping every repository the same

- One layout.
  A skill that adds a file to a repository (`DEPLOY.md`, `docs/payments.md`) names it in `layout.md` "What grows later", so that the map of every repository can say what each file is.
- Decisions as they hold.
  An entry of `docs/decisions.md` is edited in place and carries no date, as in SkillCDN's own repository, which replaced records that were never edited (its ADR-0195, 2026-12): questions about decisions then cost about a fifth less, and those whose detail had moved to the specification a fifth more.
  A run there took "behavior is no decision" for the whole rule, wrote nothing and rebuilt an alternative that had been turned down, so the file's opening and the agreement's documentation protocol both name that case.
- One agreement, short enough for every session.
  A skill never writes a rule into `CLAUDE.md`; it adds to the section of `AGENTS.md` that agreement.md names, in English, or to the folder's `AGENTS.md` where the rule is one folder's.
  What an agent is handed without asking stays within 8 KiB and 200 lines, and the size check each repository carries (testing.md "The check") fails it past 12 KiB or 200 lines; the layout follows SkillCDN's own repository, where it was settled from what Claude Code and Codex say of such files (its ADR-0149, 2026-12).
  A skill whose addition would take the file past 8 KiB moves out a part, in the order of `agreement-growth.md`, in the same commit.
- No host settings.
  A skill never writes or edits a host's settings file (`.claude/settings.json` and its kind): what an agent may do in a folder without asking is the person's to grant in their host, which asks them before such a write or refuses it, so a step that writes one stops a run at a refusal and leaves a person who is not a developer a file to write by hand (the setup wrote one until 1.12).
  A read-only command a skill has an agent run (`console whoami`, the check) needs no entry there.
  `.claude/rules/folders.md`, the pointer at the folders' agreements, is no settings file: it grants nothing.
  What keeps a secret out of an agent's context is the agreement's first rule, which every host reads; a connection file (`.mcp.json`) is written only where the user asked for one.
- One console shape.
  The binding sentence is the console's, copied as it is from `skills/working-the-board/references/the-sentence.md` of the console's repository; a release that changes it changes `console.md` and `agreement.md` in the same review, and the setup skill's version.
  How a task is worked, a board planned and an agent account run are the console's own skills, shipped with its command: the set says what a repository adds and points there, and a sentence that restates the console's rules or the command's help is cut, since both change with the console's version.
- One way to the skills, said as an act.
  The pack is read through the console (`console skills`, `console skill <path>`), which needs nothing connected and reads a private pack with the project's token; the set writes a host's own connection only as the alternative a user asks for.
  The agreement says that a job begins with its skill where the pack has skills for its kind, and names the load of the skill a task names and the console's read of the kinds, in its Skills paragraph and in the Start line of its workflow.
  It names no skill but the repository's own and lists nothing of the pack, which would grow with it and be read by every session of every repository; `guide/finding.md` says what was weighed and seen ("Through a console").

## Testing the family

The setup skill is exercised from a fresh session on an empty folder, with a console the run may write to: one private test project the tester keeps for every run, on a console where they are an administrator (the console deletes no project:
a project made for each run would be archived after it and still count among those a workspace may hold, console 0.6.5), its tasks archived afterwards, and no remote, or a private remote deleted afterwards.
A headless run stops where the host asks a person before writing its own settings files (`engineering/docs/skillcdn/fresh-agents.md`), and the tester writes them.
The run is read for the files against the layout, the check's result with the sizes of the agent files it printed, the binding (`console whoami` in the new checkout names the key and says the checkout's own file named it), the project's rules, goal and tasks as written, the setup task's reports, hand-in and finish, and the language of every file.
A run on a fresh scaffold, and the new-app skill's phase 5 running it, are the second and third cases.
What a run taught about a command goes into the sentence of the set it bears on, with the version and the month.
The desk skill is exercised from a fresh session in a folder `console desk` wrote, as a person signed in to a console, with a private remote deleted afterwards or none, once with its pages and once without; and as an agent account in the desk its setup wrote, on its onboarding task.
