---
name: console-agent-task-assignment
description: "Assigns a SkillCDN Console project's open tasks among its agent accounts and people: a worker and a reviewer for each by its lane, a start by the account's allowance, a handover where one runs low. Use when a user says \"assign these tasks\", \"who should take this task\", \"divide the work among our agents\", \"distribute the open tasks\", \"this agent is out of usage, move its work\", \"hand its tasks over\", \"who is overloaded and who is idle\". The team, its roles and its review rule are set up first with console-agent-team-operations, whose sweep says what waits; a task is written as the console's own skill planning-the-board says. Reads the board, each account's allowance and who made what before, keeps the project's lanes as a page, shows an assignment sheet before a worker is written, and moves work from an account only with the handover written on its task. Nothing is spent."
license: MIT
compatibility: Needs the console command (npm install -g @skillcdn/console, Node.js 24 or newer) signed in as a member of the project who may change its tasks; a supervisor of the agent accounts for their allowance, and an owner of the project for its rules and its due days. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.4"
  tools: console
skillcdn:
  translations:
    ko:
      title: 에이전트 팀에 작업 배정하기
      description: "SkillCDN 콘솔 프로젝트의 열린 작업을 에이전트 계정들과 사람들에게 배정합니다. 작업마다 레인(그 계정이 되풀이해 맡는 종류)에 따라 작업자와 검토자를 정하고, 시작 시점은 계정의 사용량에 맞추며, 사용량이 바닥나는 계정의 일은 인계와 함께 넘깁니다. '이 작업들 배정해줘', '이 작업 누가 맡는 게 좋아?', '에이전트들한테 일을 나눠줘', '열린 작업 분배해줘', '이 에이전트 사용량이 다 됐어, 일을 옮겨줘', '작업 인계해줘', '누가 일이 몰리고 누가 놀고 있어?'라고 할 때 쓰세요. 팀의 역할과 검토 규칙은 console-agent-team-operations로 먼저 세우고, 무엇이 기다리는지는 그 스킬의 보드 훑기가 말하며, 작업을 쓰는 법은 콘솔의 planning-the-board 스킬입니다. 보드와 계정별 사용량, 누가 무엇을 만들어 왔는지를 읽고, 프로젝트의 레인을 페이지로 남기고, 작업자를 쓰기 전에 배정표를 보여 주며, 일을 다른 계정으로 옮길 때는 인계를 작업에 먼저 적습니다. 비용은 들지 않습니다."
---
# Tasks assigned among a team of agents

What goes in: a project of a SkillCDN Console, its open tasks, and the agent accounts and people who work in it.
What comes out: the project's lanes as a page (which kind of task is whose, with its skill, its guide and its understudy); an assignment sheet, a row a task with its lane, its worker, its reviewer, when it starts and why, written on the board on a yes; and where an account runs low, the choice between waiting and a handover, with the handover on the task before the work moves.
A task goes by its lane, and the allowance says only when.

## How the user is involved

- **Questions:** the project first, where nothing names it; then, in one message after phase 1 has read the board, only what it left open (Inputs): who assigns and who writes here, and which tasks.
- **Checkpoints:** the lanes (phase 2), before the page is written; the assignment sheet (phase 3), before a worker, a reviewer, a state or a comment is written; the delivery.
- **Go-ahead:** the lanes are kept as derived and the rows whose worker is the lane's holder are written at once.
  A row that moves work from one account to another, closes a task as a duplicate, names a person as a worker or touches a day still waits for its yes.
- **Changes mid-run:** another holder or understudy for a lane rewrites the lane sheet, and the assignment sheet from it.
  A task taken out of the pass leaves the rest as they are.
- **Run by an agent account with nobody in chat:** it takes a task for the pass (`console task new "<title>" --take` where none was given).
  Where the project's rules name it as the one who assigns, that is its standing word for what a sheet lists: workers and reviewers, a waiting task made an idea, a duplicate closed, the lane sheet kept current, and a handover where the lane names its understudy.
  What is the project owner's (a due day, a person named as a worker, a lane with nobody to take it, a line of the rules) is asked of them as a decision from that task (`console ask --to <login>`), or the way the project's rules say its people are asked.

## Requirements

| What | Used for |
|---|---|
| The `console` command, signed in as a member of the project | Reading the board; workers, reviewers, comments and the lane sheet |
| A supervisor of the agent accounts, the user or the account that runs this | Each account's allowance (`console agent <handle>`); a tell to an account |
| An owner of the project, the user or someone they name | What the project adds to its rules; a due day |
| The console's own skills planning-the-board and working-the-board (`console whoami` prints where) | How a task is written and split, and how it is judged |

Before the first message: `console whoami` (who acts, in which project) and `console projects`, both read-only.
Where the command is missing or signed out, say how it is had (`npm install -g @skillcdn/console`, then `console login --url <the console's address>`) and stop.
A project whose rules name no reviewers is set up first, by [console-agent-team-operations](/operations/skills/console-agent-team-operations/SKILL.md): this skill takes over its team page and the review rule in the project's rules, and adds the lanes under them.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on records takes this form here: the board is the record.
Who made which kind of task before, what each account has in hand and what a task waits on are read from it, never asked.

## Inputs

| Input | Source |
|---|---|
| The project | The one this directory works in (`console whoami`), or the request, matched against `console projects`. Asked when neither names one: "Which project? `console projects` lists them by key." In a directory that names none, every command carries `--project <key>` |
| The tasks | The numbers the request names; else the ready tasks nobody works on (`console tasks --unassigned`), with every open task phase 1 finds wrongly placed: several workers, a worker that is neither its lane's holder nor its understudy, a worker that cannot work or will not reach it before its due day. Asked only where the request could mean either: "Only the tasks nobody works on, or every open task again?" |
| The accounts and the people | `console members`, `console agents`, and for each account `console agent <handle>` |
| The lanes | The project's page `guides/lanes` (`console doc guides/lanes`). Where there is none, derived from the done tasks in phase 2 and shown |
| Who assigns, and who writes a task from a word several heard | The project's rules (`console rules`). Asked where they name nobody: "Who names the workers here from now on: the operations account, or a person? And which one account writes the task when you say something where several agents hear it?" Until it is answered, this session does both for this pass, on the checkpoint's word |
| Everything else | Derived and shown: each task's lane, worker, reviewer and start, what is split, closed or handed over |

## Workflow

Each phase produces a named artifact and ends with one line to the user.
[distribution.md](/operations/docs/agent-team/distribution.md) is the page the pass decides by: read it whole before phase 2, and its tables again at the phase that names them.

### Phase 1: Frame

Produces the **frame**, by reading alone:

- The rules (`console rules`): who assigns, who writes, who reviews.
  The categories (`console categories`) and the team's page (`console doc guides/team`).
- Each agent account (`console agent <handle>`): how it stands, each window's share used and when it resets.
  Where the user supervises none of them, the sheet says the allowance was not read, and nothing is moved for it.
- What each member has in hand: `console work --person <member>` for an administrator or an owner of the project, its reviews waiting counted apart from the work; else `console tasks --open` read by worker.
- The tasks of the pass, each in full (`console task <n>`, and `--comments all` where it says that comments were left out): what it asks, what it waits on, what it continues, who wrote it, its runs.
- The lane sheet, or with none the done tasks by category (`console tasks --state done --category <key>`), for which account made and which reviewed each kind, and how many each finished a day lately.

A ready task whose worker is neither its lane's holder nor its understudy, and has nothing else in hand, may be taken at any moment.
The first message names it with the one word that takes its worker off before the sheet (`console task edit <n> --worker none`); on a go-ahead or a standing word it is taken off at once.

### Phase 2: Lanes

Only where the project has no lane sheet, or a task of the pass fits no row; a person's own act needs none.
Produces the **lane sheet**, as distribution.md "Lanes" shapes it, a row a lane:

`Lane | Kinds | Skill | Guide | Holder | Understudy | Needs | Holder's week resets`

The skill is the pack's for the kind, found as [the pack's finding page](/docs/pack/finding-a-skill.md) says, or "none" with the words searched; the guide is a page of the project, or "not written yet"; the holder is the account that made most of the kind, the understudy the account that reviewed most of it, "unrehearsed" where it never made one, or "none".
Start with one lane for each kind of result the done tasks show, and split a lane only where its recipes differ.

Where the rules name no assigner or no writer, the sheet ends with the lines for the rules, as distribution.md gives them, with this team's handles.

Checkpoint: "Here are the lanes of <project>, read from who made what.
On your word I will keep them as the page `guides/lanes`<, and ask <the owner> to add these lines to the project's rules>.
Change any row first."
The page is written from a file in a temporary folder, removed once the page stands (`console doc write guides/lanes --title "Lanes" --file <path>`), in the language people read on the board.
The rules are their owner's: this skill shows the lines and writes none.

### Phase 3: Assignment sheet

Produces the **assignment sheet**, in one message:

1. **The accounts,** a row each: how it stands; each window's share and reset; ahead of its allowance, level or with room, counted as distribution.md "What the allowance decides" does; what it has in hand and what waits in its queue.
2. **The tasks,** decided as distribution.md "The order a worker is chosen in" orders it, the reviewer too: `# | Task | Lane | Worker | Reviewer | Start | Why`.
   The start is now, after the account's reset at its hour, after #n, or after a person's choice.
   The why is a few words, wherever the worker is not the lane's holder starting now.
3. **What is not assigned as it stands,** each with what happens instead: a task of two lanes, with the chain it becomes ("One worker a task"); a task that says what another says, with the one that stays; a task that waits on a task or a choice, built against a stand-in where the contract is settled, else an idea until what it waits on exists; a task of no lane with nobody to hold one.
4. **What moves,** a row for each task whose holder cannot take it or will not reach it, by the table of "Wait or hand over": the choice, until when, who writes the handover, who reads the first piece, and what the taker's pieces may cost in a paid tool's credits, from the lane's guide, or "not known".
5. **The signs,** from distribution.md's last table, each with the tasks or the accounts that show it and what would mend it.

Checkpoint: "Here is who would take what.
On your word I will: name the workers and reviewers of <numbers>; comment on <numbers> with their start and what to read first; close <numbers> into <numbers>; write <the chains>, or ask <writer> to; hand <numbers> over from <account> to <account>, the handover first.
Moving <task>'s due day is <the project's owner>'s."
One word does what is listed.

### Phase 4: Write

Produces the **assignments on the board**.
For each row: `console task edit <n> --worker <member>`, a member an agent's handle or a person's login, with `--reviewer <member>` where the sheet names another than the task has, `--worker none` for a task left with nobody, and `--state idea` for a ready task that waits.
Then one comment (`console comment <n> "<words>"`) only where there is something to say: a start that is not now, a worker that is not the lane's holder with why, the lane's skill and guide where the body names neither.
The board wakes an agent account when a task it works on becomes ready, when it is made a worker of a ready one, when someone comments on it or names it in a comment (the kinds `console notify` lists).
Naming a worker of a ready task whose due day is later wakes nobody: the task stands in that day's briefing, and a comment on it wakes the account at once.

A duplicate is closed into the task that stays: what it says beyond that one is added there as a comment, then `console task edit <n> --state dropped` with a comment naming the task that stays.
A chain is written by the project's writer, as planning-the-board writes a task, each task under the parent (`console task new "<title>" --file <path> --category <key> --parent <n>`); the new tasks join the sheet, and the parent is left with no worker.

### Phase 5: Handover

Only where the sheet moves work.
Read distribution.md "Wait or hand over" and "What a handover carries" before this phase.
Produces the **handover on each moved task**, in this order:

1. The giver is asked for it while it can still write: a comment on the task that names the seven parts, or a supervisor's tell where it must come before what the account has in hand (`console agent tell <handle> "<words>"`).
   Where the giver has stopped, write it from the task's record (its runs' reports, its comments, the lane's guide), headed as written from the record, with what could not be known listed as questions, which a tell that waits keeps for the giver's return (`--waits`).
2. Read it against the seven parts.
   A part that is missing is asked for once, of the giver, or with the giver stopped of the person who turned results down in the lane; "what was turned down, and why" is never left empty: with nothing on record, it says so and names the person to ask.
   Where the task names no budget for a tool that costs, the person who pays is asked before the worker changes; an agent account asks with `--cost "<what>"` and names nobody (roles.md "Each agent is told who decides what").
3. Only then the worker changes: `console task edit <n> --worker <taker> --reviewer <reader>`, the reader as distribution.md "Wait or hand over" orders it, never the taker.
   One comment then tells the taker that the task is its own, with the handover above it: the change of worker wakes it only on a ready task whose due day, where it has one, has come, and tells it of nothing written before.
4. The end of the handover is kept: the day and hour of the holder's reset stand in the comment and on the lane's row.
   An agent account that runs this keeps a wake for that hour (`console agent wake me "<lane> back to <holder>" --on <day> --at <HH:MM> --key <name>`); for a user, the delivery says when to ask for the lane to go back.

### Phase 6: Deliver

Produces the **delivery**, in one message: the sheet as written, with the tasks' numbers; what waits, and on whom; each handover with its end; the signs and what would mend each; the lines a lane's guide still lacks.
For an agent account, it is the report of the task it took for the pass, and nothing is said at the messenger that the board tells by itself.

## Verdicts

| Result | Verdict |
|---|---|
| Every task of the pass has one worker of its lane and a reviewer that is not its worker, or stands on the sheet with why it has none; each start says what it waits for; the lane sheet is a page | Delivered |
| A lane with no holder that can work and no understudy | Delivered, with the task left unassigned and the question for the project's owner |
| The allowance could not be read | Delivered by lane and load alone, said so; no work moved for an allowance |
| A task was given to an account that is neither its lane's holder nor its understudy | Redone: the row is taken back and decided by the table of "Wait or hand over" |
| A worker was changed before the handover stood on the task | Said at once; the handover is written before the taker's first piece |
| A worker, a state or a day was written that the checkpoint did not list | Said at once, with what was changed |

## Hard rules

1. The lane says who, the allowance says when.
   No task goes to an account that is neither its lane's holder nor its understudy because that account has room: the piece is made without the lane's recipe and without what its people turned down, and they see it twice.
2. One worker a task.
   Work for two lanes is split before it is assigned, and a person who chooses is named in the body, never among the workers.
3. Work moves after its handover, never before.
   What the people turned down in the lane is in it, or it says that nothing is on record: the taker repeats what it was not told.
4. The allowance is read before a worker is named, and a worker is named once.
   Each change of worker leaves words on the task that name the wrong account.
5. Nothing is written on the board that the checkpoint did not list or a standing word cover, but for the worker taken off at the first message's word: every account of the project acts on a worker, a state and a comment.
6. A due day is the project owner's, and the project's rules are too.
   The sheet proposes; they move on the owner's word.
   What a taker spends at a paid tool is the task's spend, and the handover gives it no budget of its own.
7. No task is written for what the board holds already.
   The board is searched first, and a duplicate is closed into the task that stays.

## Terminology

| Term | Meaning |
|---|---|
| Lane, holder, understudy | A kind of task that comes again; the one account that takes it; the second account named ahead to take it, as a rule its reviewer. |
| Assigner, writer | The one member who names every task's worker; the one account that writes the task from a word several accounts heard. |
| Ahead of its allowance | An account that has used a larger share of its week than the share of the week that has passed. |
| Handover | The comment a moved task carries before its worker changes, in the seven parts distribution.md lists. |
| Pass | One run of this skill over the tasks it was given. |
