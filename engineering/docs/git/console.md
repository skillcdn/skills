# The repository and its console project

How a repository of this pack is worked through a SkillCDN Console: which console and which project, the people in it, the binding that keeps every checkout in that project and no other, the rules the project carries for its agents, the first goal and tasks, and what lives on the board and what in the repository.
How a task is worked and how a board is planned are the console's to say, in what a take prints and in its own skills, [working-the-board](skill://gh/skillcdn/console/skills/working-the-board/SKILL.md) and [planning-the-board](skill://gh/skillcdn/console/skills/planning-the-board/SKILL.md), shipped with the command in folders beside each other (`console whoami` prints where;
on the git host, `skills/` of `github.com/skillcdn/console`); this page says what a repository adds, with the commands in the order a setup runs them: who may do what, the project's pack and the binding among them.
Read when a repository is set up or bound, and when a team wonders where something belongs.
`console help <command>` is the reference at run time, with `console help <command> <form>` for one form of a command that has several (`task new`, `project edit`: the page of such a command lists each form, most with its flags, and a form's page says what each means), and every id and task number is read from what a command prints, never assumed, since other agents write on the same board.

## Which console

- `console whoami` says which console a command in this folder talks to; `console logins` lists every console this machine is signed in to, with the default, never a token.
- The repository works in the console the user names, else the one `whoami` talks to.
  One that `console logins` lists is used with `--url <origin>` on each command until the checkout is bound; from then on the binding file names it.
  Only a console the list lacks takes a sign-in (`console login --url <origin>`), which the person approves on the console's own pages ("Without a console").
- A command and its console go together where their minor lines of versions are the same or next to each other within one major, from the floor each names for the other.
  A command refused as too old or too new ends with exit `4` and prints the way on: where that is `Update the command:`, run its line and go on; where the console is the one behind, which it says with `Install the console's version:`, stop and tell the person what was printed.
  `console whoami` prints the version, both where they differ, and [the console's page on versions](skill://gh/skillcdn/console/docs/specs/versions.md) (`docs/specs/versions.md` of `github.com/skillcdn/console`) says the rest.

## Which project

- A project is the work of a product or a team, and several repositories may share it (an app, its site and its tools on one board).
  The repository joins the project its work belongs to: the user picks it from what `console projects` lists, the one whose name or description fits the product proposed first.
  Where none fits, `console projects --archived` lists the archived, and one that fits is restored by an administrator (`console project restore <key>`; read, not run) and not made again.
  A new project is made only when none fits, its key a short slug of the product's name (lowercase letters, digits and hyphens, at most 40 characters, never changed once made) and its name the product's in the board's language.
- Making one is an administrator's: `console project new <key> "<name>" --description "<one line>"`, private unless `--visibility workspace` puts the whole workspace in it; whoever makes it becomes its owner.
  `console project <key>` answers `project.not_found` for a key that is free, and for one that is not the person's to see, so a key the command then refuses (`project.key_taken`) gets another, chosen with the person.

## Who may do what

`console whoami` prints the user's role in the workspace after their login, and `console projects` what they are in each project, so the plan knows what the user may do before it is shown.

- **An administrator** makes a project; an agent account can be one.
  Anyone else chooses among the projects they are in, or has an administrator make one first.
- **An owner of the project** (an administrator is one of every project) adds a member, writes what it adds to the rules, sets a goal and names its skills address.
  **Anyone in it** writes tasks, takes them and binds a checkout.
- Where the user does not own the project, each owner's step is a line of the plan marked as the owner's, with its command, and the run writes them as one task on the project for its owner, in the board's language: `console members --project <key>` names who, and the task is theirs with `--worker <their login> --state ready`.
  The delivery gives its number and the address of its page for the user to pass on ("The people").
  The run goes on with what a member may do: the binding, the setup task, the next tasks.
  The owner's word is that task, not a question in chat to someone who is not there, and a refusal is never worked around or asked a second time.

## The project's pack

The project reads the organization's pack unless it names a skills address of its own, and the repository's skills are read from it (agreement.md "The skills section").
Which pack that is, and whether this setup came from it:

- The pack a project reads is what `console project <key>` says after `skills:`, an address or `the organization's`; the organization's, which a new project reads, is the `skills:` line of `console workspace`.
  Neither needs the pack listed.
- The pack the setup skill came from is the `Source:` line at the head of what `console skill` printed for it (`<owner>/<name>`, with the commit).
  It is the same pack when the address ends with that repository: nothing is to do, and the plan says so in a line.
- A pack may name the page an agent reads first (`start` in its manifest): `console skills` then prints `Start here, before a task: console skill --file <path>` among its first lines.
  The plan's line on the pack names that page; the agreement's Skills section does not send every session to it (agreement.md "The skills section").
- Another pack (the skill was loaded with `--project` of another project, through a connection of the host's, from a plugin or a copy): the skills the agreement names by path would be missing from the project's pack.
  The plan shows the row that holds, done on the user's word:

  | The project | What the setup does |
  |---|---|
  | New | Made reading that pack: `console project new <key> "<name>" --skills <address>` |
  | Existing, and only this repository's | Its owner names the address: `console project edit <key> --skills <address>` |
  | Shared with other repositories | Left as it is, since the address is every repository's; the agreement's Skills section names the address the skills are served at, and a host's own connection is offered (agreement.md) |

## The people

- Each teammate the user named is listed in a private project by its owner: `console member add <login> --project <key>`.
  The person must already be of the workspace (`console people` lists who is; `member.invalid_person` otherwise): one who is not is let in by an administrator first, which the plan names.
  In a project open to the workspace everyone is a member already.
  An agent account is named by its handle where a command names a member (`--worker`, `--to`, `member add`), the at sign before it and in quotes, since PowerShell reads a bare one as its own (`"@<handle>"`); without the sign a word is read as a login first, and as a handle only where no login is spelled so (the console's `docs/specs/cli.md`; read, not run).
- On the git host each teammate is a collaborator of a private repository, invited when the remote is made; the invitation waits for them to accept it.
- Both are actions others see, listed one per line in the plan and made only on its word.
- **Who is told of what.**
  A person is told, unless they turned the kind off, that somebody put them in a project (`added`), and not of a task given to them until they turn that kind on (read, not run; `console notify` lists each kind, on or off).
  So the delivery gives the user the number of a task given to someone and its page's address to pass on, since the agent writes to nobody unasked, and the command by which each person has the console tell them of it, run by themselves or on their own word: `console notify --on assigned`.
  A comment that names with `@` a person who may work in the project does tell them, unless they turned that kind or the project off (`mentioned`; read, not run): where the user wants someone told at once, the plan lists one comment on the task, `console comment <number> "@<login> <words>"`.

## The binding

- `console use <key>` in the repository's root writes `.skillcdn-console.json`: the project's key and the console's address, never a token (with `--url <origin>` where the console is not the machine's default).
  Every `console` command run in the checkout or below it then works in that project at that console, on every machine.
  `--account` is not given for a file that will be committed: an account is each person's.
- A private repository commits the file, so that every clone is bound from its first command.
  A public repository lists it in `.gitignore`, because it names the organization's console, and each maintainer runs `console use <key>` once in their own checkout; the agreement and the README's "How we work" say so.
  For the same reason no file of a public repository names the project's key: where this set writes `<key>` into the agreement or the README, a public repository keeps the placeholder as it stands, its agreement says that the person gives the key (agreement.md "The workflow section"), and each maintainer learns the key on the console or from the team, never from the repository.
- `console use` prints the sentence the agreement carries.
  It goes at the head of the workflow section of `AGENTS.md`, word for word, so that an agent that reads the agreement before anything else is sent to the board:

  > **Bound to a console?**
  > Before the first step, run `console whoami`: when it names a project, or `.skillcdn-console.json` is in this checkout, work the task through that SkillCDN console (its answer says how).

- The agreement names the project by its key ("This repository works in the console project `<key>`"), so that the binding is checked against something that does not come from the binding itself.
  `console whoami` does the rest: it asks the console for the project, says what named it (`.skillcdn-console.json in <directory>`, `CONSOLE_PROJECT` or `--project`), and ends with `project.not_found` where the console has no such project for this person.
- A checkout is bound right when `whoami` names the agreement's key, named by the checkout's own file; in a public repository, whose agreement names no key, when it names a project by the checkout's own file, and the key to bind to is the one the person gives.
  Anything else (another key; the key named by a folder above the checkout or by `CONSOLE_PROJECT`; a refusal that stays once an outdated command was updated by the line it prints) is said to the person as `whoami` printed it, with the two things they can do: an owner of the project lists them in it, or the checkout is bound to the right key.
  No board work is done until then.
  Where they name the key, or hand the choice back, the checkout is bound to the agreement's key (`console use <key>`), said at once and again at the end, and never to another: `--project` and `CONSOLE_PROJECT` are not used in a bound checkout, and a binding file is never copied from another repository.

## The project's rules

The console's rules always hold, and nobody edits them.
An organization adds to them and a project to both: what a project adds holds over what the organization adds, and both over the console's, except for what the console's rules say never happens.
A project adds what differs in it and nothing else, in at most the five things of the template below, a section only where it has something to say, so that a project set up by this pack and one set up by hand read alike.

Before the plan, `console rules --project <key>`: its first line, `Rules <mark>:`, says whether the project adds anything, and what it adds stands first, under `What this project adds`, with its version.
A project that adds something gains a line there, never a new set.
For a new project, its owner writes what it adds from the bound checkout, `console rules write --file <path> --base 0`, which is refused where rules are already there, because the user asked for the setup and the checkpoint listed it; every agent at work in the project reads it with each task it takes.
It is in English, like everything agents read, and holds nothing secret.
Never `--workspace`: that writes what the whole organization adds.
What an existing project adds is its owner's: the repository's line under "Where the work lives" is added to what is there, shown in the plan, and written only on that owner's word, the user's own where they are the owner, from the version `console rules` printed and with `--base <version>`, so that nothing else changes.

```markdown
# Rules of this project

Adds to the workspace's rules, for the agents at work here: what differs in this project, and nothing else.

## Where the work lives

- The repository <owner>/<name> on <git host>: <what it holds, in a few words>. Its AGENTS.md names the skills its work needs.

## Skills to load first

- `<path of a SKILL.md in the project's pack>`, for <which tasks, in every repository of the project>.

## The pages

- `<folder>/`: <what goes there>.

## Who decides what

- <a kind of question>: <login>.

## Language on the board

- <language>, for what people read on this project's board: reports, tasks, pages. A repository's own documents follow the repository.
```

What a setup writes of the five:

- **Where the work lives**, always: this repository's line.
- **Skills to load first**, only what holds for every repository of the project, which the setup of one repository seldom has to say; the section is left out where there is nothing of that kind.
  A skill that is this repository's is a line of its agreement (agreement.md "The skills section").
- **The pages**, only where the project has folders of its own beside `guides/` and `notes/`, which the console's rules give, or a page that is read first.
- **Who decides what**, only where the user said who decides a kind of question.
- **Language on the board**, only where the project's is another than the one the rules' Reporting line names.
  It is the board's alone: a repository's documents keep their own languages (layout.md).

What the console's rules already say, which `console rules` prints, is not said again: how a task is found, worked and reported, what is decided alone and what is asked, and that the repository's agreement decides commit and push.

## The goal and the tasks

- **The goal.**
  In an existing project, the setup task joins the goal the user names (`console goals --project <key>` lists them), or none; a goal is made only when the user asks for one.
  In a new project, the goal is the first version, titled in the board's language from the brief ("<product>: the first version people can use", in the user's words where they gave some), written by an owner: `console goal new "<title>" --body <what reaching it means, from the brief> --state active`, with `--category` and `--due` only where the user gave them.
  The command prints `goal id:`.
- **The setup task** is written first and taken before the files are written, so that the run's reports, its hand-in and its finish land on it:
  `console task new "<set up the repository, in the board's language>" --file <body> --worker me --take`, one command that writes the task, prints its number and takes it, with `--goal <goal id>` where there is a goal and `--rules <mark>` where `console rules` printed the rules in this session, so that the take leaves out what the session has read.
  Where the take fails after the task was written, the way on is `console take <number>`, never a second `task new`.
  Its body says what to make (the layout, the agreement, the check, the binding), where (the repository by its name, the folder, the remote to be), and the milestones (the files, the push, the hand-in).
  Then `console report --file <path>` at the end of the files, `console hand-in <commit url> --label "<words>"`, `console finish --summary "<what was done, what is left>"`.
  With another run of the person's open in the project, each of these takes `--task <n>`, as `console take` says.
- **The next tasks** come from what the user said comes next and from what the answers left open (a first-version scope not yet decided is a task to decide it), one per piece a run can finish, each written with `--file`, `--state ready` (a task without it is only an idea) and `--goal <id>` where there is a goal.
  A body has five parts, each under a heading of its own, in the board's language: what to make, where (the repository by its name), the milestones, what to ask a person, what to read first.
  A category only where the workspace already keeps a fitting one (`console categories`); `--parent` only for a part of another task, since a list is not an order.
  A body names who decides a question only where the user said who; otherwise the question is for the person whose agent takes the task.
  Likewise `--reviewer <member>` names who judges a task only where the user said who.

The board's language is layout.md's ("The languages").
The files these commands read (a task's body, the rules) are written in the system's temporary folder, never in the repository, and removed when the run ends.

## What lives where

| What | Where |
|---|---|
| The work to do, its order and days, who is on it | Tasks and goals on the project |
| A choice a person must make | A decision on the board, asked with `console ask` |
| What was done in a session, the check that ran, what is left | The run's reports and its finish, on its task |
| What the code needs to be built, run and changed | The repository: `AGENTS.md`, `docs/`, next to the code |
| Why a choice was made that someone might undo | `docs/decisions.md` in the repository |
| How something outside the code is done; what was found | The project's pages, `guides/` and `notes/` |
| The commits a task made | Handed in on the task, as links |
| Whether and how a change is pushed | The agreement; the board is not asked |

A bound repository keeps no `docs/status.md` and no list of what is next in any file: kept twice, the file and the board drift.
The agreement carries the binding sentence and its own lines only, never a copy of the console's rules or of the command's help, which change with the console's version.

## Without a console

The `console` command is installed with npm (`npm install -g @skillcdn/console`, on Node.js 24 or newer) and signed in with `console login --url <the console's address>`, which shows a code the person approves on the console's own pages;
the console is the organization's, deployed as [its documentation](https://github.com/skillcdn/console) says, and a person who has none yet tries one on their own computer with the console's skill [trying-a-console](skill://gh/skillcdn/console/skills/trying-a-console/SKILL.md).
A user who has none and does not want one now gets the same layout with `docs/status.md` (layout.md) and the agreement's tracking line for a repository without a console (agreement.md "The workflow section").

## Binding later

When a console comes to a repository set up without one:
the project made or chosen as above, `console use <key>`, the binding file committed or ignored, the sentence put at the head of the agreement's workflow, and its tracking, What goes where,
Start and End lines and its Skills paragraph replaced by their bound wording (agreement.md), what `docs/status.md` lists as next and open written as tasks, the file deleted, all in one commit (`chore(repo): work the repository through the console`).
