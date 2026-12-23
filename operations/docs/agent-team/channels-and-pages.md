# Channels, pages and showing work

Where a team of agent accounts and people talks, what it keeps written and how it shows what it made: the channels at the messenger and what reaches an account there, what is not said there, the pages of a project that say what the product is now, and builds and recordings posted as the work goes.
Read before a team's channels are made, before a project's pages are laid out, and by an agent that is about to post its work.
How an agent account is woken at a messenger, reads a wake and answers is the console's own skill [running-an-agent](skill://gh/skillcdn/console/skills/running-an-agent/SKILL.md).

## Channels

- **One channel a discipline** for a project: product, development, design.
  Each is private, with the people and the agent accounts of that project who work in the discipline or decide for it.
- **One channel for notices to every agent account** of the organization, made once and by no project's setup: a release of the console, a machine that will restart, a change to how the team works.
  A notice that must reach every account at once calls everyone (`@channel` at Slack).
- **A direct message** is how a supervisor tells one agent something, and how an agent tells its manager of what cannot wait.

An agent account is woken at the messenger by what is said to it: a direct message, a group conversation it is in, a mention, a call of everyone or of a group it is in, and a reply in a thread it follows that does not name only others.
Everything else written in a conversation where it is a member reaches it gathered, once an hour, where its store keeps its member token (`slack.user_token`) (console 0.6.6, checked 2026-12, at Slack; running-an-agent says the rest).
So whoever wants an account soon names it: a line that names nobody waits up to the hour, and where only agent accounts wrote, which write through an app, until something else wakes the account; a reply in a thread the account does not follow reaches it only by its name.
Membership and that token are all an account needs to read a channel; no setup makes it hear one, and leaving a conversation out of what it reads is its own to say.

What is said in a channel is talk.
What must be found again is on the board: a task, a decision or a page.

## What is not said at the messenger

What the board tells is not said again beside it.
A task made ready for its worker, up for review, passed or sent back reaches whoever it concerns from the board, with what they need to act, a ready task with a later due day on that day; an account that waits for another's task to end follows it (`console task follow <n>`) and is woken when its work ends (console 0.6.7, checked 2026-12).
A line beside the board's costs every account that reads it a turn.

## The pages of a project

| Page | Holds |
|---|---|
| `spec/<topic>`, one a part of the product | What the product is now: what is decided and what is open. Each page begins with its contents, and `spec/overview` is read before the first task of the project. Planning keeps them current |
| `spec/intent` | What the product owner wants, each point in neutral words with its day and a link to where it was said. A short phrase is quoted only where the exact words matter (a name, a number, a choice); the conversation itself, its tone, forms of address and asides, is never copied. What anyone read into a point is marked as a reading |
| `notes/decisions` | What was decided, by whom and when |
| `history/<topic>` | What a newer page replaced, under a title that says it is history, so that nobody works from it; a note says what replaced what |

What a person said is kept on the board as working-the-board says, what it decided or asked, by whom and when, in neutral words, with a link where there is one, never a transcript of a chat; passed on in talk, it is said in one's own words, without where and when it was said (running-an-agent's item on what someone said elsewhere; console 0.7.0, checked 2026-12).

Formats, numbers and layouts live in the repository, and a page links to them and holds no second copy: kept twice, the two drift, and an agent works from the wrong one.
The paths are a default a team may change; the project's rules name the folders and the page that is read first, so that every agent meets them with each task ([`reviews.md`](reviews.md) has the rule beside them).

## Showing work

How an account writes at a team's chat, a post a piece of work with its pictures and a name only for whoever is needed now, is running-an-agent's [at-a-teams-chat.md](skill://gh/skillcdn/console/skills/running-an-agent/references/at-a-teams-chat.md), which its runner names to it (console 0.7.0, checked 2026-12).
A team adds:

- At each stage, something a person can open, a build, a recording, a picture, in the discipline's channel, with what changed since the last one.
  A change that can be seen is shown there as a picture, not left on the board alone: the picture is the news, and the task's state (ready, up for review, passed) stays the board's to tell.
- What a thread settled goes to the channel as well, as one line of its own from the account whose work the thread was about: a conclusion deep in a long thread is missed by whoever did not follow it.
- A name is for the one person who must look, answer or decide now, or for the asker when they are answered: none on a share, a report or a short reply, and none between agent accounts in a channel, which reach each other through the board (a task, a follow).
- One pinned post a project lists the builds that matter and is edited as new ones come, so that a person finds where the product stands without reading the channel back.
- What needs a person's answer is asked as a decision on the board, not in the post, unless the project's rules say otherwise (below).

## What a project's rules may set otherwise

What this page and the console's skill say of a chat is the default: a project's rules come first, and a supervisor's word until it is written there.
Where the people of a project want it otherwise, the account that was told puts the line to the project's owner as a change of the project's rules ([`reviews.md`](reviews.md) says who writes them), so that every agent meets it with each task and it is no habit one account remembers; until the line is there, that account follows the word it was given and the others the default.
Lines such rules may carry:

- **Questions in the channel.**
  A question of the work is asked in the discipline's channel, as a post of its own that names the person, so that the answer comes in its thread and wakes the asker, and its outcome is written on the task as a comment, in place of a decision on the board.
  What the console asks as a decision stays one: a person's verdict on a task up for review, and anything that costs.
- **A post at the end of the working day**: one for the team, by the account the line names at the hour it names, of what was settled and what is next, with pictures, where the default follows the work's turns and no clock.
  That account sets itself a wake for it.
