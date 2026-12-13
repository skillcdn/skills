# Console skills

How the skills that set up and run a team of agent accounts at a SkillCDN Console are written and kept in step, for authors. What a team shares at run time is the document set [`operations/docs/agent-team/`](../../operations/docs/agent-team/README.md), which agents and people read; this page says what goes there, what stays in a skill, and how the family is tested.

## The tool is the console, and the console has skills of its own

The skills drive the `console` command: the accounts, their stores, the board, the rules, the decisions. How one agent account is made and run, how a task is worked and how a board is planned are the console's own skills, shipped with its command (`running-an-agent`, `working-the-board`, `planning-the-board`, `keeping-a-desk`). The pack's skills link them by skill URI (`skill://gh/skillcdn/console/...`) and say only what the pack adds: the administrator's side of several accounts at once, and how a team divides, assigns, reviews and paces a project's work. A sentence that restates a command's help or a runner's behavior is cut, since both move with the console's version; a command is named with the version and the month it was checked, and `console help <command>` is the reference at run time. `npx @skillcdn/cli@latest check --references` asks whether each linked file is still there.

What the console does by itself is not done again around it. A step that stands in for something the console does not do yet (a word at the messenger that a task is up for review, a request that an account hear a channel) is taken out with the release that makes the console do it: every account that meets such a step pays a turn for it. The text a skill writes into a project's rules is read whole by every session that takes a task (a take prints it unless given its mark), so a line there is paid again and again; it holds what changes what an agent does, and nothing the board does or says itself.

A step that is one agent product's own (a token sign-in, a permission mode) names the product and the month, and says where the other products a console runs were not seen. Whether a way of working is permitted for an agent is not the pages' to say (`AGENTS.md`, rule 11): a refusal is written as what a product did, and the step as whose it then is.

## What is shared and what stays in the skill

| In `operations/docs/agent-team/` | In the skill |
|---|---|
| `accounts.md`: what an account is made of, the order, a person's part, one product's sign-in with nobody logged in, the checklist | What the accounts skill asks, its plan and its stops, its verdicts |
| `roles.md`, `reviews.md`, `channels-and-pages.md`: the shape of a team, the review rule and its text, where a team talks and writes | The team sheet, the checkpoint before a rule is written, what is the owner's |
| `board-and-pace.md`: days as targets, the count, what holds a team up, the allowance | The phases of a sweep, its briefing, what it sends on whose word |
| `distribution.md`: the lanes, the order a worker is chosen in, what the allowance decides, when to wait and when to hand over, what a handover carries, how a lane's know-how grows, the lines for a project's rules | The lane sheet and the assignment sheet, the checkpoint before a worker is written, the handover before the worker changes |

The test for a sentence: would a person who runs such a team want to find it with no skill at hand? Then it belongs in the set. A question's wording, a stop and a rule stay in the skill.

## Practice, on a public page

The set is written from practice, and nothing of any organization is in it: no name of a person, a product, an account, a host, a channel or an amount, no dated incident, no head count, no decision of theirs as theirs. A practice is written as what holds (a reviewer is never the worker) with the fact behind it as behavior (a queue grows faster than a person reads). The examples are invented and say so. Before a push of such material a fresh agent reads the diff for anything that belongs to an organization ([the gotcha](../agreement/gotchas.md) on a secret scan).

## Testing the family

None of the skills can be run to its end without changing what others see: accounts, seats, a project's rules, channels, a task's worker. A fresh run therefore goes to the first checkpoint, the plan, the team sheet or the assignment sheet, on a console the tester may read, and that checkpoint is left unanswered; a sweep is read-only up to its briefing and is run to there. A run to the end needs accounts and a project made for the test, on a person's word each time. The roadmap rows say what a run reached.
