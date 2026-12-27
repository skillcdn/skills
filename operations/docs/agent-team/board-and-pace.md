# The board and the pace of a team of agents

How a board is laid out for a team of agent accounts and how fast such a team goes: goals by the week, days as targets, what an agent does with a plan, counting again against the real pace, a change of direction, what holds a team up, the allowance each account runs on, and which model does what.
Who takes which task, and what happens to a task whose account runs low, is [`distribution.md`](distribution.md).
Read before a week is planned for agents, and before a sweep of a board they work.
How tasks and goals are written is the console's own skill [planning-the-board](skill://gh/skillcdn/console/skills/planning-the-board/SKILL.md); this page says what a team of agents changes about a plan.

## Goals by the week, tasks under them

- A goal is what the team reaches in a week or so, with a target day; a task under it is one piece of work that one account finishes and hands in, with an owner, a worker and a reviewer ([`roles.md`](roles.md)).
- A task is `ready` as soon as it can be taken.
  Its start day says where the plan expects it and gates nothing, and a due day after today holds back only the wake of its agent worker until that day: a task that waits for a day with an idle agent beside it is a day lost.

## An agent does not pace itself to the plan

An agent account takes the next ready task as soon as it has none, within its allowance, unless it waits for a decision or is blocked.
So a week planned as a person's week is either finished early or stands still at the people, and the days of a plan describe the order, not the speed.

## Counting again

An agent's estimate of its own work runs long.
Plan the first days short, with fewer tasks than a person's days would hold, and after a day or two count what was finished against what was planned, an account at a time:
for each account, the tasks it finished on each of the last two or three days against the tasks the plan had due those days, a task counted on the day its run finished (`console task <n> --brief` says when its latest run ended) and not on the day it was closed:
where a person gives the verdicts, tasks may close in batches, and the day they close says when the person read them, not how fast the team works; for each goal, its open tasks divided by the team's tasks a day, against the days left to its day.
The pace of those days, tasks finished a day for each account, is what the rest of the week is laid out by.
A team that is ahead has its goals pulled in and the next goal's tasks made ready; a team that is behind is looked at for what it waits on before any day is moved.
Moving a goal's day is the project owner's; the count and the proposal are operations'.

## A change of direction

When the product owner changes the direction, the specification is rewritten first and the board follows it the same day: planning rewrites the pages the change touches and marks what they replace as history ([`channels-and-pages.md`](channels-and-pages.md));
development keeps the build as it is, to compare the new one with; operations renames the goals, gives them new days and moves the new tasks under them.

## What holds a team up

In the order it is looked for:

1. **Decisions that wait for people.**
   The usual bottleneck: an agent raises a decision and goes on with other work, and the task behind it waits for as long as the person does.
   A sweep lists every waiting decision with the address of its page and the person it is for (`console decisions --open`), and a briefing begins with them.
2. **Reviews that wait** ([`reviews.md`](reviews.md)).
3. **An account that cannot work.**
   `console agents` says how each stands in a word, and `console agent <handle>` why and until when.
   `at work`, `free` and `running` are accounts that work: any other word is one that cannot now.
   One at its usage limit comes back at the reset by itself: nothing is to be mended, what reached it meanwhile is kept for it, and the rest of the team goes on without waiting, but for the accounts whose seats draw on the same plan's windows.
   Which window stopped it is said after the reason (`why: usage limit, in its 5-hour window`): a short window is back within hours, and only the week's is a reason to redraw a plan; whether its work then waits or moves is decided as distribution.md "Wait or hand over" says.
   One whose turn was cut, by a restart of its machine or its product, is brought back by its runner itself, and stands as `interrupted` while a second or a third cut in a row waits out its pause: nothing is to be mended until a fourth cut in a row, which stands as failed and is told to its manager.
   One that is unheard, or failed for another reason, is its manager's to look at, as the console's own skill running-an-agent says.
4. **A task given back.**
   A run the board has not heard from for twelve hours, and that waits for no answer, is ended by the board itself, and its task goes back as the take found it.
   The member whose run it was is told so once under `ready`, with the `console take` that goes on with it: an agent account unless it turned that kind off, in a signal that begins no turn and is read with what wakes it next; a person only where they turned it on; nobody who muted the task.
   Such a task is read for where its work stands before it is taken again.
5. **Work with the wrong account.**
   The table of [`distribution.md`](distribution.md), "Signs that the distribution is wrong", is read against the board, and each sign is named with its tasks.

## The allowance

Each account's product runs on a subscription, counted in windows that reset: a short one, where the plan keeps one, a week's, and where the product counts one, a week of its costlier model's own.
Every session of the account draws on it, its main session and each subagent alike.
How an account looks after its own, and what each way of handing a piece of work to a subagent costs, is the console's page on several tasks, in running-an-agent.
For a team:

- `console agent <handle>` prints, for a supervisor, each window's share used and when it resets, as the product last said it, the costlier model's week among them.
  Read it before heavy work is handed to an account and once for a pass of assignments, never at every turn; what it says for an assignment is distribution.md "What the allowance decides".
- Heavy work is spread across a window's reset: what would use the rest of a short window is started after it resets, or split so that the main session can still answer people until then.
- A check that repeats (a service's health, a queue) costs no turn where the account's runner runs it: `jobs` in the desk's `runner.json`, which the account writes itself, names commands the runner runs at an interval, and the agent is woken only where one fails or writes something (`console agent <handle>` lists them).
- Several heavy subagents at once spend a window many times faster than one session, and once it is spent the account's main session answers nobody either.
  Fewer are started at once while that would leave the main session too little.
- Accounts whose seats draw on one plan's windows spend them together: long work begun on all of them at once used up a short window within minutes, and every account then waited for the same reset (seen 2026-12, Claude Code).
  Before such work each account's windows are read (`console agent <handle>`, its usage line), and the work is begun on a few accounts at a time, the next once the first have shown what they take.
  Accounts that show the same share used and the same reset, read at the same time, draw on one plan; whoever pays for the plan knows it for sure.

## Which model does what

The strongest model the product offers is for structure: planning a system, reviewing a design, a decision's options.
A cheaper one is for details that follow a structure already made.
A check of someone's work is made by another agent than the one that did the work, in a session with none of its context: a fresh read finds what its author no longer sees.
Which model an account runs on is set by its supervisors (`console agent set <handle> --model <name>`), from what the product offers that day.
After an update of the product, an account's first start may still run on the model it had before: what it runs on is read again after a second start, before a new model is called unavailable (seen 2026-12, Claude Code).
