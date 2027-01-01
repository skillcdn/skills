# Git skills

How the skills that set up or build a repository are written and kept in step, for authors.
What every repository of the pack shares at run time is the document set [`engineering/docs/git/`](../../engineering/docs/git/README.md), which agents read; this page says what goes there, what stays in a skill, and how the family is tested.

## The tool is git, the git host and the console

The skills drive git in a shell, the git host's command for what only the host does (`gh` for GitHub: creating the remote, watching a run of continuous integration), and the SkillCDN Console's `console` command for the board the repository is worked through.
They name git's commands exactly, because those are stable; they name `gh` commands with the version and the month they were checked and `console` commands with neither ([skill-authoring.md](../skill-authoring.md) "Knowledge pages"), and point at `<command> help` as the reference at run time, because both move.
A stack's tools (a test runner, a linter) are named as defaults with the way to find the current version; a framework's own choices win.

## What is shared and what stays in the skill

| In `engineering/docs/git/` | In the skill |
|---|---|
| `layout.md`: the tree, who reads what, the architecture's index, how a document and a decision are written, the languages, what other skills add later | What the skill asks, in which words, and what it derives |
| `agreement.md`: `AGENTS.md` section by section, its size, the binding sentence, the skills section (the project's pack through the console; a host's own connection on request); `agreement-growth.md`: what moves out past the size, a folder's own `AGENTS.md` | The order of the phases, its stops, its verdicts |
| `console.md`: the project, the binding, the project's rules, the first goal and tasks, what lives where | How the setup task is written and taken, and what is handed in |
| `readme-guide.md`, `testing.md`: the README and the test structure | What a skill that builds adds to them (a web app's sections, its rules, its secret files) |
| `studio.md`, `studio-know-how.md`, `studio-operating.md`: what a repository that keeps producing adds, how it keeps what it learns as a small pack of its own, who works in it and how | The studio skill's questions and plan, its templates and the scripts it ships as text |

The test for a sentence: would it hold for every repository the pack makes, whatever it holds?
Then it belongs in the set.
A sentence that holds for one kind of product (a web app's localization section, a deploy record) stays in the skill that builds that product, in the reference that says what it adds to the shared shape, as `cloudflare-new-app`'s `references/working-agreement.md` does.

The set sits in the area's `docs/` because the skills that read its pages are engineering skills; none includes a page, each reading one at the phase that names it, so that the load stays small (`guide/skill-authoring.md`, on size).

## How the set's pages are written and kept

What the console and the standard say themselves is pointed to, not restated, since both change with their versions:
`console.md`, `readme-guide.md` and the desk skill link the console's skills and its command's specification, and the standard's guide to writing a pack, by skill URI (`skill://gh/skillcdn/console/...`, `skill://gh/skillcdn/skillcdn/...`), and `npx @skillcdn/cli@latest check --references` asks whether each is still there.
The versions the pack was last read against are one record, [skillcdn.md](skillcdn.md) "A release review".
A page names whoever's word instructs an agent account as its session's first words say who that is, never by a list of supervisors, since the console has changed who that is from one release to the next.
The templates use placeholders (`<owner>`, `<key>`, `<check command>`), never a real repository, person or console.
A formatter leaves one sentence per line as it is: Biome 2.6.11 and Prettier 3 did not join the lines of a paragraph (2026-12).
Nothing of this section stands in the set's own README, which a run may read.

## The desk skill

`git-desk-setup` makes a member's own desk a repository.
The desk's files and the shell of its pages are the console's, written by `console desk` and `console agent setup`, and what a desk keeps and shows is the console's own skill keeping-a-desk, which this one hands over to;
so the skill carries only its method (what it asks, the checks before the first commit, the private remote) and one reference for building and serving the pages' shell, which only a run that builds it reads; it reads none of the set, since a desk has no layout of the pack's and is bound to no project.
What the console's command prints and writes changes with its version: the skill names the command and what it is for, and quotes of its output only the sentence it prints for a person to say to their agent, which is how a request for the skill arrives, and the words of `console whoami` a step turns on (`project <key>, named by`, `no project named here`, `Not signed in`).
An agent account's desk is made a repository by `console agent setup` itself, its git set to take the account's token from its store: the skill reads how the desk stands before it changes anything, and carries that setting only for a desk that has none, which the console's own skill does not give.

## The studio skill

`git-studio-setup` extends the setup skill for a repository that keeps producing: it lays the studio's files out, then runs `git-repo-setup` with what its run settled and leaves the remote to it.
The set's studio pages are read by agents at work in a studio long after the setup, so they say what holds for every studio and name no kind's renderer; what one kind of studio needs beyond them (a card news account's paths and policy headings) lives in that kind's own set and is linked from the starting values.
The scripts are dependency-free text the studio owns once copied: a change to one is tried on a throwaway studio (the new command, a change of state, the file command, the check with a broken link, an orphan page and an oversized page, the gallery and the local address) before it is committed.
A studio skill is written as an extension, and the template for it is a fenced block in the skill's `references/templates.md`, since a link in a template names a file of another repository.

## The review skill

`git-live-site-code-review` builds nothing and reads none of the set: it reads a repository somebody else made, at the commit that is live, and its family is git because the pinned checkout, the history and a sister site's list of fixes are what it works from.
Its briefs for the finder and the refuter are pages handed over whole, so each says its own rules with the owner's reason for each and links nothing; the question lists are one section an area, and an area's sentence holds for any site or it stays out.
It is tested where the owner of the code asked for the review, by a coordinator that has only the files: a run is read for what the refuter threw out and why, for the questions of an area no finder took, and for whether the report's order holds every finding of medium and above.

## Keeping every repository the same

- One layout.
  A skill that adds a file to a repository (`DEPLOY.md`, `docs/payments.md`) names it in `layout.md` "What grows later" in the same change, so that the map of every repository can say what each file is.
  A skill of another area that writes into one (a document, a design file kept in git) reads `layout.md` through the repository connection before it adds a file.
- Decisions as they hold.
  An entry of `docs/decisions.md` is edited in place and carries no date, as in SkillCDN's own repository, which replaced records that were never edited (its ADR-0195, 2026-12): questions about decisions then cost about a fifth less, and those whose detail had moved to the specification a fifth more.
  The file's opening (`layout.md`) and the agreement's documentation protocol (`agreement.md`) both say that a change of behavior gets an entry where an alternative was turned down, and change together: a run that took "behavior is no decision" for the whole rule wrote nothing and rebuilt such an alternative.
- One agreement, short enough for every session.
  A skill never writes a rule into `CLAUDE.md`; it adds to the section of `AGENTS.md` that agreement.md names, in English, or to the folder's `AGENTS.md` where the rule is one folder's.
  What an agent is handed without asking stays within the size `agreement.md` "The size" gives, held by the check each repository carries (`testing.md` "The check"), whose Node.js program the setup skill ships as text (`scripts/check-agent-files.mjs`) and which changes with that paragraph;
  the sizes are those of SkillCDN's own repository, settled from what Claude Code and Codex say of such files (its ADR-0149, 2026-12).
  A skill whose addition would take the file past 8 KiB moves out a part, in the order of `agreement-growth.md`, in the same commit.
- No host settings.
  A skill never writes or edits a host's settings file (`.claude/settings.json` and its kind): what an agent may do in a folder without asking is the person's to grant in their host, which asks them before such a write or refuses it, so a step that writes one stops a run at a refusal and leaves a person who is not a developer a file to write by hand.
  A read-only command a skill has an agent run (`console whoami`, the check) needs no entry there.
  `.claude/rules/folders.md`, the pointer at the folders' agreements, is no settings file: it grants nothing.
  A connection file (`.mcp.json`) is written only where the user asked for one (`agreement.md` "A host's own connection, on request").
- One console shape.
  The binding sentence is the console's, copied as it is from `skills/working-the-board/references/the-sentence.md` of the console's repository; a release that changes it changes `console.md` and `agreement.md` in the same review, and the setup skill's version.
- One way to the skills, said as an act.
  The pack is read through the console (`console skills`, `console skill <path>`), which needs nothing connected and reads a private pack with the project's token; the set writes a host's own connection only as the alternative a user asks for.
  The agreement says that a job begins with its skill in two places, its Skills paragraph and the Start line of its workflow (`agreement.md` "The skills section").
  It names no skill but the repository's own and lists nothing of the pack, which would grow with it and be read by every session of every repository; `guide/finding.md` says what was weighed and seen ("Through a console").

## Testing the family

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); what this one adds follows.

The setup skill is exercised from a fresh session on an empty folder, with a console the run may write to: one private test project the tester keeps for every run, on a console where they are an administrator (the console deletes no project:
a project made for each run would be archived after it and still count among those a workspace may hold), its tasks archived afterwards, and no remote, or a private remote deleted afterwards.
A headless run stops where the host asks a person before writing its own settings files (`engineering/docs/skillcdn/fresh-agents.md`), and the tester writes them.
The run is read for the files against the layout, the check's result with the sizes of the agent files it printed, the binding (`console whoami` in the new checkout names the key and says the checkout's own file named it), the project's rules, goal and tasks as written, the setup task's reports, hand-in and finish, and the language of every file.
A run on a fresh scaffold, and the new-app skill's phase 5 running it, are the second and third cases.
The desk skill is exercised from a fresh session in a folder `console desk` wrote, as a person signed in to a console, with a private remote deleted afterwards or none, once with its pages and once without; and as an agent account in the desk its setup wrote, from the console's first message to it.
