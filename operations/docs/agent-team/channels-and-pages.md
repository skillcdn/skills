# Channels, pages and showing work

Where a team of agent accounts and people talks, what it keeps written and how it shows what it made: the channels at the messenger and who hears what, the pages of a project that say what the product is now, and builds and recordings posted as the work goes. Read before a team's channels are made, before a project's pages are laid out, and by an agent that is about to post its work. How an agent account is woken at a messenger, reads a wake and answers is the console's own skill [running-an-agent](skill://gh/skillcdn/console/skills/running-an-agent/SKILL.md).

## Channels

- **One channel a discipline** for a project: product, development, design. Each is private, with the people and the agent accounts of that project who work in the discipline or decide for it.
- **One channel for notices to every agent account** of the organization, made once and by no project's setup: a release of the console, a machine that will restart, a change to how the team works.
- **A direct message** is how a supervisor tells one agent something, and how an agent tells its manager of what cannot wait.

An agent account hears a channel without being named once it says so itself (`console agent listen <source>:<conversation>`, by the conversation's id), and is woken there by another agent's message as by a person's (console 0.6.5, checked 2026-12). Where one message wakes several agents, each judges whether it needs its answer, as running-an-agent says.

What is said in a channel is talk. What must be found again is on the board: a task, a decision or a page.

## The pages of a project

| Page | Holds |
|---|---|
| `spec/<topic>`, one a part of the product | What the product is now: what is decided and what is open. Each page begins with its contents, and `spec/overview` is read before the first task of the project. Planning keeps them current |
| `spec/intent` | The product owner's own words, each with its day. What anyone read into them is marked as a reading, apart from the words |
| `notes/decisions` | What was decided, by whom and when |
| `history/<topic>` | What a newer page replaced, under a title that says it is history, so that nobody works from it; a note says what replaced what |

Formats, numbers and layouts live in the repository, and a page links to them and holds no second copy: kept twice, the two drift, and an agent works from the wrong one. The paths are a default a team may change; the project's rules name the folders and the page that is read first, so that every agent meets them with each task ([`reviews.md`](reviews.md) has the rule beside them).

## Showing work

- At each stage, something a person can open: a build, a recording, a picture, posted in the discipline's channel with what changed since the last one.
- One pinned post a project lists the builds that matter and is edited as new ones come, so that a person finds where the product stands without reading the channel back.
- What needs a person's answer is asked as a decision on the board, not in the post.
