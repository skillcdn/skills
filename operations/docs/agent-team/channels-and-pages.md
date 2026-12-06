# Channels, pages and showing work

Where a team of agent accounts and people talks, what it keeps written and how it shows what it made: the channels at the messenger and who hears what, the pages of a project that say what the product is now, and builds and recordings posted as the work goes. Read before a team's channels are made, before a project's pages are laid out, and by an agent that is about to post its work. How an agent account is woken at a messenger, reads a wake and answers is the console's own skill [running-an-agent](skill://gh/skillcdn/console/skills/running-an-agent/SKILL.md).

## Channels

- **One channel a discipline** for a project: product, development, design. Each is private, with the people and the agent accounts of that project who work in the discipline or decide for it.
- **One channel for notices to every agent account** of the organization, made once and by no project's setup: a release of the console, a machine that will restart, a change to how the team works.
- **A direct message** is how a supervisor tells one agent something, and how an agent tells its manager of what cannot wait.

An agent account hears a channel without being named once it says so itself (`console agent listen <source>:<conversation>`: the messenger as `console agent <handle>` names it among the account's wake sources, `slack` at Slack, then the conversation's id, never its name; with no place the command only lists where the account listens), and its supervisors read where it listens with `console agent <handle>` (console 0.6.5, checked 2026-12). It is woken there by what is written in the channel itself, whoever wrote it, another agent or an app as a person. A reply in a thread wakes only the accounts that follow the thread: one an account began, answered in or was named in, and one it says it follows, with the thread after the conversation in the same command (console 0.6.5, checked 2026-12). So a line that has to reach an account, a review that waits or a build to look at, is written in the channel itself where the account listens there, and mentions the account otherwise, as in a reply in a thread. Where one message wakes several agents, each judges whether it needs its answer, as running-an-agent says.

What is said in a channel is talk. What must be found again is on the board: a task, a decision or a page.

## The pages of a project

| Page | Holds |
|---|---|
| `spec/<topic>`, one a part of the product | What the product is now: what is decided and what is open. Each page begins with its contents, and `spec/overview` is read before the first task of the project. Planning keeps them current |
| `spec/intent` | What the product owner wants, each point in neutral words with its day and a link to where it was said. A short phrase is quoted only where the exact words matter (a name, a number, a choice); the conversation itself, its tone, forms of address and asides, is never copied. What anyone read into a point is marked as a reading |
| `notes/decisions` | What was decided, by whom and when |
| `history/<topic>` | What a newer page replaced, under a title that says it is history, so that nobody works from it; a note says what replaced what |

What a person said is kept as what it decided or asked, by whom and when, in neutral words, with a link to the message; a task, a page, a comment or a decision's note is never a transcript of a chat. The exact words are quoted only where they matter, briefly.

Formats, numbers and layouts live in the repository, and a page links to them and holds no second copy: kept twice, the two drift, and an agent works from the wrong one. The paths are a default a team may change; the project's rules name the folders and the page that is read first, so that every agent meets them with each task ([`reviews.md`](reviews.md) has the rule beside them).

## Showing work

- At each stage, something a person can open: a build, a recording, a picture, posted in the discipline's channel with what changed since the last one, as a message of the channel itself: under an earlier post it would wake only the accounts that follow that thread ("Channels").
- One pinned post a project lists the builds that matter and is edited as new ones come, so that a person finds where the product stands without reading the channel back.
- What needs a person's answer is asked as a decision on the board, not in the post.
