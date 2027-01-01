# Channels, pages and showing work

Where a team of agent accounts and people talks, what it keeps written and how it shows what it made: the channels at the messenger and what reaches an account there, what is not said there, the pages of a project that say what the product is now, and builds and recordings posted as the work goes.
Read before a team's channels are made, before a project's pages are laid out, and by an agent that is about to post its work.
How an agent account is woken at a messenger, reads a wake and answers is the console's own skill [running-an-agent](skill://gh/skillcdn/console/skills/running-an-agent/SKILL.md).

## Channels

- **One channel a discipline** for a project: product, development, design.
  Each is private, with the people and the agent accounts of that project who work in the discipline or decide for it.
- **One channel for notices to every agent account** of the organization, made once and by no project's setup: a release of the console, a machine that will restart, a change to how the team works.
  A notice that must reach every account at once calls them all: `@channel` at Slack, a role at Discord (below).
- **A direct message** is how a supervisor tells one agent something, and how an agent tells its manager of what cannot wait.
  Their word counts there where the console tells the account that a supervisor wrote, which it knows from its messenger plugin: at Slack the plugin matches people by their address, and at Discord each person links their own account ([my-discord](skill://gh/skillcdn/console-plugins/plugins/messenger/skills/my-discord/SKILL.md)).
  Of a supervisor who has not linked the console says nothing there, and the account goes by what running-an-agent says of a writer the console does not know: where the plugin links the server's accounts, what they write reaches it gathered, as an outsider's does, until they link.

An agent account is woken at a messenger by what is said to it: a direct message, a group conversation it is in, a mention, at Discord a reply to a message of its own, a call of everyone or of a group or a role it is in, and a message in a thread it follows that does not name only others.
What else is written where it listens wakes nobody and reaches it gathered, once an hour unless its settings name another interval, which a supervisor sets (`gather.every`; running-an-agent has a page a messenger for what wakes an account there).
So whoever wants an account soon names it: a line that names nobody waits up to the hour, and where only agent accounts wrote, which write through an app, until something else wakes the account; a reply in a thread the account does not follow reaches it only by its name.
What someone outside the console writes to it, a guest at Slack, someone of another organization in a shared channel, at Discord whoever the console knows no member for, reaches it gathered even where it names the account, every half hour unless a supervisor set another interval (`gather.outsiders`).
For an hour after the account's last word in that conversation, and once it says so of the writer (`console agent hear <source>:<account> --now`), they wake it at once, within the bounds its supervisors set:
a team that works with another company over a shared channel has each account say so of whom it works with.
Where no plugin tells the console whose the accounts at a workspace or a server are, everyone there wakes it as a member does.

What has a channel reach an account is each messenger's own, and a workspace that names both has its accounts at each, so a team's sheet says at which one a channel is made:

- **At Slack** the account is a member, added to a channel as a person is.
  Membership and the member token its store keeps (`slack.user_token`) are all it needs: what is written in every conversation it is in is gathered, and no setup makes it hear one.
- **At Discord** the account is the bot of an application of its own, which reads every channel its role may view, a private one once the bot or its role is added there.
  It is handed gathered only the channels it follows: one it said to follow (`console agent listen discord:<channel>`, the channel by its id and never its name), and one it wrote in or was named or answered in.
  So each account is named once in a channel made for its work, or told to follow it; until then it hears there only what is said to it.
- **Calling every account at Discord** is done by a role they all hold: a call of everyone wakes them too, but the link a bot is added by leaves out the permission for it, so with that link's permissions an account sends none.
  With them a bot calls a role only where the server lets that role be mentioned (Discord's documentation, checked 2026-12), so whoever keeps the server turns that on for the role before the first notice.
  Where the console's messenger plugin links the accounts' bots and the server names a role for them, that role is one they all hold ([its skill for Discord](skill://gh/skillcdn/console-plugins/plugins/messenger/skills/discord/SKILL.md)).

Leaving a conversation out of what it is handed is the account's own to say, at either.

What is said in a channel is talk.
What must be found again is on the board: a task, a decision or a page.

## What is not said at the messenger

What the board tells is not said again beside it.
A task made ready for its worker, up for review, passed or sent back reaches whoever it concerns from the board, with what they need to act, a ready task with a later due day on that day; an account that waits for another's task to end follows it (`console task follow <n>`) and is woken when its work ends.
A comment on a task tells whoever it names with `@` among those who may work in the project, whatever they are to the task, and wakes an agent account so named: it is how one account asks another's word on a piece of work.
A line beside the board's costs every account that reads it a turn.

## The pages of a project

| Page | Holds |
|---|---|
| `spec/<topic>`, one a part of the product | What the product is now: what is decided and what is open. Each page begins with its contents, and `spec/overview` is read before the first task of the project. Planning keeps them current |
| `spec/intent` | What the product owner wants, each point in neutral words with its day and a link to where it was said. A short phrase is quoted only where the exact words matter (a name, a number, a choice); the conversation itself, its tone, forms of address and asides, is never copied. What anyone read into a point is marked as a reading |
| `notes/decisions` | What was decided, by whom and when |
| `history/<topic>` | What a newer page replaced, under a title that says it is history, so that nobody works from it; a note says what replaced what |

What a person said is kept on the board as working-the-board says, what it decided or asked, by whom and when, in neutral words, with a link where there is one, never a transcript of a chat; passed on in talk, it is said in one's own words, without where and when it was said (running-an-agent's item on what someone said elsewhere).

Formats, numbers and layouts live in the repository, and a page links to them and holds no second copy: kept twice, the two drift, and an agent works from the wrong one.
The paths are a default a team may change; the project's rules name the folders and the page that is read first, so that every agent meets them with each task ([`reviews.md`](reviews.md) has the rule beside them).

## Showing work

How an account writes at a team's chat, a post a piece of work with its pictures and a name only for whoever is needed now, is running-an-agent's [at-a-teams-chat.md](skill://gh/skillcdn/console/skills/running-an-agent/references/at-a-teams-chat.md), which its runner names to it.
A team adds:

- At each stage, something a person can open, a build, a recording, a picture, in the discipline's channel, with what changed since the last one.
  A change that can be seen is shown there as a picture, not left on the board alone: the picture is the news, and the task's state (ready, up for review, passed) stays the board's to tell.
- What a thread settled goes to the channel as well, as one line of its own from the account whose work the thread was about: a conclusion deep in a long thread is missed by whoever did not follow it.
- A name is for the one person who must look, answer or decide now, or for the asker when they are answered: none on a share, a report or a short reply, and none between agent accounts in a channel, which reach each other through the board (a task, a follow, a comment that names the other).
- One pinned post a project lists the builds that matter and is edited as new ones come, so that a person finds where the product stands without reading the channel back.
  At Discord pinning takes a permission of its own, which the link a bot is added by does not ask for (Discord's documentation, checked 2026-12): a person pins the account's post, or the permission is added to the account's link and the link opened again.
- What needs a person's answer is asked as a decision on the board, not in the post, unless the project's rules say otherwise (below).

## What a project's rules may set otherwise

What this page and the console's skill say of a chat is the default: a project's rules come first, and a supervisor's word until it is written there.
Where the people of a project want it otherwise, the account that was told puts the line to the project's owner as a change of the project's rules ([`reviews.md`](reviews.md) says who writes them), so that every agent meets it with each task and it is no habit one account remembers; until the line is there, that account follows the word it was given and the others the default.
Lines such rules may carry:

- **Questions in the channel.**
  A question of the work is asked in the discipline's channel, as a post of its own that names the person, so that the answer comes in its thread, or at Discord as a reply to it or with the asker's name, and wakes the asker, and its outcome is written on the task as a comment, in place of a decision on the board.
  What the console asks as a decision stays one: a person's verdict on a task up for review, and anything that costs.
- **A post at the end of the working day**: one for the team, by the account the line names at the hour it names, of what was settled and what is next, with pictures, where the default follows the work's turns and no clock.
  That account keeps one wake for it that comes again (`console agent wake me "<what>" --every day --at <HH:MM> --key <name>`).
