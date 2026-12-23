# Console skills

How the skills that set up and run a team of agent accounts at a SkillCDN Console, and keep the machine they share, are written and kept in step, for authors.
What a team shares at run time is the document set [`operations/docs/agent-team/`](../../operations/docs/agent-team/README.md), which agents and people read; this page says what goes there, what stays in a skill, and how the family is tested.

## The tool is the console, and the console has skills of its own

The skills drive the `console` command: the accounts, their stores, the board, the rules, the decisions.
How one agent account is made and run, how a task is worked and how a board is planned are the console's own skills, shipped with its command (`running-an-agent`, `working-the-board`, `planning-the-board`, `keeping-a-desk`).
The pack's skills link them by skill URI (`skill://gh/skillcdn/console/...`) and say only what the pack adds: the administrator's side of several accounts at once, and how a team divides, assigns, reviews and paces a project's work.
A sentence that restates a command's help or a runner's behavior is cut, since both move with the console's version; a command is named with no version ([skill-authoring.md](../skill-authoring.md) "Knowledge pages"), and `console help <command>` is the reference at run time.
`npx @skillcdn/cli@latest check --references` asks whether each linked file is still there.

What the console does by itself is not done again around it.
A step that stands in for something the console does not do yet (a word at the messenger that a task is up for review, a request that an account hear a channel) is taken out with the release that makes the console do it: every account that meets such a step pays a turn for it.
The text a skill writes into a project's rules is read whole by every session that takes a task (a take prints it unless given its mark), so a line there is paid again and again; it holds what changes what an agent does, and nothing the board does or says itself.

A step that is one agent product's own (a token sign-in, a permission mode) names the product and the month, and says where the other products a console runs were not seen.
Whether a way of working is permitted for an agent is not the pages' to say (`AGENTS.md`, rule 11): a refusal is written as what a product did, and the step as whose it then is.

## What is shared and what stays in the skill

| In `operations/docs/agent-team/` | In the skill |
|---|---|
| `accounts.md`: what an account is made of, the order, a person's part, one product's sign-in with nobody logged in, the checklist | What the accounts skill asks, its plan and its stops, its verdicts |
| `roles.md`, `reviews.md`, `channels-and-pages.md`: the shape of a team, the review rule and its text, where a team talks and writes | The team sheet, the checkpoint before a rule is written, what is the owner's |
| `board-and-pace.md`: days as targets, the count, what holds a team up, the allowance | The phases of a sweep, its briefing, what it sends on whose word |
| `distribution.md`: the lanes, the order a worker is chosen in, what the allowance decides, when to wait and when to hand over, what a handover carries, how a lane's know-how grows, the lines for a project's rules | The lane sheet and the assignment sheet, the checkpoint before a worker is written, the handover before the worker changes |

The test for a sentence: would a person who runs such a team want to find it with no skill at hand?
Then it belongs in the set.
A question's wording, a stop and a rule stay in the skill.

## The machine the accounts share

`console-agent-shared-machine-keeping` is the family's one skill whose tool is the machine as much as the console: the system's own readings, its service manager and its updates, with the console for the accounts, a job that costs no turn, the wake and the decisions.
What it knows stays in its own directory and joins no document set: its reader is the one account that keeps a machine, at the moment it does that job, and a page of the team's set is read by the other skills and by people who run a team.
The split inside it is by who needs a page and when:

| In `SKILL.md` | In `references/` |
|---|---|
| What no system changes: the entries, the phases and their stops, the verdicts, the rules | A page a phase (the watch, the reading, leftovers, updates, runners), a page a system (macOS, Linux, Windows), read on that system alone, and a page for accounts that each have a machine of their own |

The skill includes none of its references: each is read at its phase, and `SKILL.md` alone comes to the one page a skill aims at, so a sentence added there takes another out.
A sentence that needs a command of the system belongs on that system's page; the main page and the phase pages name the reading in words, and carry only the console's commands and the example script's.
A system's page says at its top what of it was run and on which version, and a page nobody ran says so in its first lines: the first run on that system corrects it.
A number (a line of the alarm, an account's weight, what a login costs) is an illustration with what it was measured on and the month, and the skill's first values are where a keeper begins, not a setting.
What the console does for one account (what keeps its runner, the notice of a process that passed a day) is linked and never written again; the skill starts where that ends, at the machine as a whole.

The skill names one folder for the keeper's notes, the record of what runs and a look's tables, and every step that ends a turn (jobs the runner takes between two turns, an install at its hour, a restart) names the wake that begins the next: a fresh reader stalls first on what the keeper knows between conversations and on what takes more than one turn.
The example script is run on the system it was written on; its paths for another system are tried on made-up files, and both the script and that system's page say so.

It is tested by reading: the frame, a look to its briefing and an update to its plan change nothing, and are run on a machine the tester keeps.
The watch installed, an owner asked, a process ended, an install with its restart and a runner moved each change what other accounts live with, and are run on their keeper's word or on a machine made for the test.

## Practice, on a public page

The set is written from practice, and its README ("How these pages are written") keeps every organization out of it: for an author that is also no channel, no dated incident, no head count and no decision of theirs as theirs.
A practice is written as what holds (a reviewer is never the worker) with the fact behind it as behavior (a queue grows faster than a person reads).
The examples are invented and say so.
Before a push of such material a fresh agent reads the diff for anything that belongs to an organization ([the gotcha](../agreement/gotchas.md) on a secret scan).

## Testing the family

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); what this one adds follows.

None of the skills can be run to its end without changing what others see: accounts, seats, a project's rules, channels, a task's worker.
A fresh run therefore goes to the first checkpoint, the plan, the team sheet or the assignment sheet, on a console the tester may read, and that checkpoint is left unanswered; a sweep is read-only up to its briefing and is run to there.
A run to the end needs accounts and a project made for the test, on a person's word each time.
The roadmap's coverage notes say what a run reached.
