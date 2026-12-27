# Agent team: what its skills share

A team of agent accounts at a SkillCDN Console, an agent a discipline and one that keeps the board, beside the people who decide, is set up once and then run every day.
The three skills that do this (`console-agent-accounts-setup`, which sets the accounts up from the administrator's side, `console-agent-team-operations`, which puts them to work on a project and looks over what waits, and `console-agent-task-assignment`, which gives each task to the account whose lane it is) share what running such a team taught:
what an account is made of and in which order, who does and decides what, who takes which task and how work is handed over, how a board is planned for agents and how fast they go, how reviews are given, and where the team talks and writes.
That lives here once, one file per topic, for any product and any agent product a console runs; each skill reads a page before the phase that needs it, and carries its own method (what it asks, where it stops, what it accepts, its rules) itself.
A person who is about to run such a team reads the pages as they are, with no skill.

| Document | Holds | Read |
|---|---|---|
| [`accounts.md`](accounts.md) | What an agent account is made of and who makes each piece, the standing a setup needs, the order for several accounts at once, what only a person does and what they are handed, an agent product signed in with nobody logged in, secrets on the way, several agents on one machine, memberships, how to tell that the setup is done, and what a release of the console asks afterwards. | Before several accounts are set up; by the accounts skill before its plan; its last section after a release of the console. |
| [`roles.md`](roles.md) | The shape of a team (the people who decide, an agent a discipline), what a discipline keeps, the worker, owner and reviewer of a task, the operations role and who reports to whom, how each agent is told who decides what, a credential met in the work. | Before a team is laid out; by the team skill before its team sheet. |
| [`distribution.md`](distribution.md) | The lanes an account repeats, who writes a task and who assigns it, the order a worker is chosen in, what the allowance decides, when to wait and when to hand over, what a handover carries, one worker a task, a person as a worker, how a lane's know-how grows from memory to a guide to a skill, the lines for a project's rules, the signs that the distribution is wrong. | Before tasks are assigned or work is moved from an account that runs low; by the assignment skill before its lanes, and its last table by a sweep. |
| [`board-and-pace.md`](board-and-pace.md) | Goals by the week and days as targets, what an agent does with a plan, counting again against the real pace, a change of direction, what holds a team up, the allowance each account runs on, which model does what. | Before a week is planned for agents, and before a sweep. |
| [`reviews.md`](reviews.md) | Why a person's verdict on every task stops holding, the rule that delegates it and its text for a project's rules, who reviews, what is checked, what goes to which person, the look over what has waited. | Before a project's review rule is written, and before a sweep looks over its reviews. |
| [`channels-and-pages.md`](channels-and-pages.md) | The channels at the messenger and what reaches an account there, what is not said there, the pages that say what the product is now, the owner's words, the history, how work is shown as it goes, and what a project's rules may set otherwise. | Before channels are made or pages laid out, and by an agent that is about to post its work. |

## Who reads this

[`console-agent-accounts-setup`](../../skills/console-agent-accounts-setup/SKILL.md) reads `accounts.md`.
[`console-agent-team-operations`](../../skills/console-agent-team-operations/SKILL.md) reads `roles.md`, `board-and-pace.md`, `reviews.md` and `channels-and-pages.md`, each before the phase that names it, and the last table of `distribution.md` where a sweep comes to it.
[`console-agent-task-assignment`](../../skills/console-agent-task-assignment/SKILL.md) reads `distribution.md` whole.
None includes a page, so that each skill stays within what one load holds.
A page is at `operations/docs/agent-team/<topic>.md`: through a console `console skill --file <path>`, through a connection of the host's `read_repo_file`, or the file at `docs/agent-team/` of the operations plugin.
The set sits in the area's `docs/` because the three are operations skills.

## What the console says itself

How an agent account is made, invited, given a machine, woken, told and stopped, how a task is worked and how a board is planned are the console's own skills, shipped with the `console` command in folders beside each other (`console whoami` prints where; on the git host, `skills/` of `github.com/skillcdn/console`):
[running-an-agent](skill://gh/skillcdn/console/skills/running-an-agent/SKILL.md), [working-the-board](skill://gh/skillcdn/console/skills/working-the-board/SKILL.md), [planning-the-board](skill://gh/skillcdn/console/skills/planning-the-board/SKILL.md) and [keeping-a-desk](skill://gh/skillcdn/console/skills/keeping-a-desk/SKILL.md).
These pages point there and restate none of it: a sentence about a command's flags or about what a runner does belongs to the console's version, and `console help <command>` is the reference at run time.
A task is worked by taking it: what `console take <n>` prints is the task, the board's rules and the commands of a run, and working-the-board is opened for a question a take leaves, not before.

## How these pages are written

Each page says what holds now, by topic, so that a reader finds a fact where they would look for it.
A fact about an agent product or an outside service that can go stale names what it was seen on and the month, at the end of its sentence; what the console does carries neither, and says only where it was read and not seen run; a step that is one agent product's own names that product, and says where the others were not seen.
The examples are invented, and no page names an organization, a person, a product, an account, a host or an amount: what a team learned is written as behavior.
What a run of any of the skills teaches goes into the sentence it bears on, never as a dated note; an agent that runs a skill without the repository at hand says the finding in its delivery, for whoever maintains the pack.
