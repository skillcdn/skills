---
name: console-agent-team-operations
description: "Puts a team of agent accounts and people to work on one project of a SkillCDN Console: roles, who decides what, a review rule, channels and the week's goals, then sweeps the board for what waits. Use when a user says \"run this project with our agent team\", \"who does what on this project\", \"who should review what\", \"the reviews are piling up\", \"sweep the board\", \"what is the team waiting on\", \"recount the plan\". Accounts that do not run yet are set up first with console-agent-accounts-setup; which account takes which task is console-agent-task-assignment; tasks and goals are written as the console's own skill planning-the-board says. Shows the team sheet with the rules' text first and writes a project's rules only on its owner's word. Nothing is spent."
license: MIT
compatibility: Needs the console command (npm install -g @skillcdn/console, Node.js 24 or newer) signed in as a member of the project; an owner of the project for its rules, its goals and its members, and a supervisor of an account to name who answers what it asks that costs. Agent accounts that are set up and running, and for the channels a messenger the console is connected to with someone who may make channels there. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.9"
  tools: console
skillcdn:
  translations:
    ko:
      title: 에이전트 팀으로 프로젝트 굴리기
      description: "SkillCDN 콘솔의 프로젝트 하나를 에이전트 계정들과 사람들이 한 팀으로 굴리게 합니다. 역할, 누가 무엇을 정하는지, 검토 규칙, 채널, 이번 주 목표를 세우고, 굴러가는 팀의 보드를 훑어 기다리는 것을 찾습니다. '이 프로젝트를 우리 에이전트 팀으로 굴려줘', '이 프로젝트에서 누가 뭘 맡아?', '검토는 누가 해?', '검토가 쌓이고 있어', '보드 한번 훑어줘', '팀이 뭘 기다리고 있어?', '일정 다시 세어줘'라고 할 때 쓰세요. 아직 돌지 않는 계정은 console-agent-accounts-setup으로 먼저 세우고, 어느 계정이 어느 작업을 맡는지는 console-agent-task-assignment이고, 작업과 목표는 콘솔의 planning-the-board 스킬대로 씁니다. 규칙 문안까지 담은 팀 시트를 먼저 보여 주고, 프로젝트 규칙은 소유자가 승인할 때만 씁니다. 비용은 들지 않습니다."
---
# A project run by a team of agents

What goes in: a project of a SkillCDN Console, the agent accounts and the people who work in it, and what its owner wants the team to reach.
What comes out, the first time: a team sheet (who does what, who decides what, who reviews what), that sheet written into what the project adds to its rules, the channels the team talks in, and a week of goals and ready tasks, each naming its reviewer.
And any day after: a sweep of the board, which names every decision that waits with its person and every review that waited with its judge, counts the plan against the real pace and says which account cannot work.

## How the user is involved

- **Questions:** the project first, where nothing names it; then one message, after phase 1 has read the board, with only what the request, the board and the rules leave open (Inputs): who decides what, who gives the verdict, where the work lives, what the week is for.
- **Checkpoints:** in the setup, the team sheet (phase 2), before a rule, a channel, a goal or a task is written; in a sweep, the briefing (phase S3), before a line is sent, a reviewer named or a goal's day moved; the delivery.
- **Go-ahead:** the questions with a default are not asked. The team sheet still waits for its yes, since it holds the rules' text and what others will see. In a sweep the briefing is delivered at once; what it would send or change still waits.
- **Changes mid-run:** a member moved to another role, or another person named for a kind of question, rewrites the team sheet and the rules' text from it, and the sheet is shown again.
- **Run by an agent account:** nobody is in chat. A question and a checkpoint are decisions for the project's owner, raised from the task it takes for the work (`console task new "<title>" --take` where none was given). A sweep its supervisors asked it to make every day names its reviewers and posts its briefing where they said, on that standing word, and stops only for a goal's day;
  one wake that comes again brings it (`console agent wake me "<what>" --every day --at <HH:MM> --key <name>`).

## Requirements

| What | Used for |
|---|---|
| The `console` command, signed in as a member of the project | Reading the board; tasks, comments and pages |
| An owner of the project, the user or someone they name | What the project adds to its rules, its goals, its members |
| A supervisor of each account, the user or someone they name | Naming who answers what it asks that costs money or cannot be undone (`costs` in its settings) |
| The console's own skills planning-the-board and working-the-board (`console whoami` prints where) | How goals and tasks are written, and how a verdict is given |
| A messenger the workspace names, and someone who may make channels there | The channels, in the setup |

Before the first message: `console whoami` (who acts, in which project) and `console projects` (what the user is in each), both read-only.
Where the command is missing or signed out, say how it is had (`npm install -g @skillcdn/console`, then `console login --url <the console's address>`) and stop.
Accounts the team needs that are not made or not running are set up first, by [console-agent-accounts-setup](/operations/skills/console-agent-accounts-setup/SKILL.md): this skill takes over the accounts its checklist calls set up, and names the others in the team sheet as not set up yet.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on records takes this form here: the board is the record.
Who is in the project, what is open and what the rules say are read from it before anything is asked.

## Inputs

| Input | Source |
|---|---|
| The project | The one this directory works in (`console whoami`), or the request: a name is matched against `console projects`, and one match is used and said. Asked when neither names one, or several match: "Which project? `console projects` lists them by key." An archived one (`console projects --archived`) is said to be written in by nobody. In a directory that names none, every command carries `--project <key>` |
| The entry | Derived, and said in the first line. The sweep, when the request is about what waits ("sweep the board", "the reviews are piling up", "recount the plan"). The setup, when it is about who does, decides or reviews what, even where the project's rules hold such a rule already (the sheet then shows the change). With neither, the sweep where the rules hold a review rule, otherwise the setup. A review rule without `console task pass` is an older text: a sweep says so, and the setup replaces it |
| The team | `console members` for the project, `console people` for each member's title and `console agents` for the accounts, each with what it does and whom it reports to. A role is derived from what each does, and shown in the sheet |
| Who decides what | The request, then the project's rules, a change from them marked in the sheet; a name matched against the members. Asked for what is left: "Who decides what here? I need a person for each: the direction and the scope, with what goes outside the team or costs money; and how it looks." The other kinds [roles.md](/operations/docs/agent-team/roles.md) gives the product owner go with the direction |
| Who gives the verdict | Asked of the project's owner in the setup, unless the request or the rules say it: "When a task is finished, who gives the verdict: you, on each one, or an agent of the team that did not work on it, with only what needs a person sent to you?" The second is recommended for a team of several agents (reviews.md says why); the first leaves the review rule out of the sheet. With the second, unless they said it: "Should an account's own work in its own discipline close on its machine-run checks, or still go to a reviewer?" A reviewer is the default |
| Where the work lives | The project's rules, else asked: "Which repository holds this project's work?" |
| The week | The request, or the goals open on the board. In the setup, with neither: "What should the team reach this week, in your words?" |
| Everything else | Derived and shown: the reviewer of each category, the channels and their names (`<project>-<discipline>`), the tasks' workers and reviewers, the days |

## The setup

Each phase produces a named artifact and ends with one line to the user.

### Phase 1: Frame

Read [roles.md](/operations/docs/agent-team/roles.md) before this phase.
Produces the **frame**, by reading alone: the project and what the user is in it; its members; the agent accounts, each with how it stands (`console agent <handle>`); the categories (`console categories`); the goals and the open tasks (`console goals`, `console tasks --open`);
what the project adds to the rules, with its version (`console rules`, and `console rules --json` for the version where the project adds something); its pages (`console docs`), for the folders the rules will name.

### Phase 2: Team sheet

Read [reviews.md](/operations/docs/agent-team/reviews.md) and [channels-and-pages.md](/operations/docs/agent-team/channels-and-pages.md) before this phase.
Produces the **team sheet**, in one message:

1. **Roles:** a row a member, a person or an account: its role, the categories it works in, whom it reports to, and whether it is to be added to the project. A role the product needs and nobody holds is a row that says so.
2. **Who decides what:** a row a kind of question, as roles.md's table gives them, with the person's login. A kind nobody was named for is a row that says it goes to the asking account's manager.
   What costs money or cannot be undone is answered only by an account's supervisors and whom they named for it (roles.md).
   An account for which the person the sheet names is neither above it (`console person <member>`) nor an administrator nor named in its `costs` (`console agent settings <handle>`, its supervisors' to read) is a row that says so, and so is one whose settings could not be read.
3. **Who reviews,** where the owner chose an agent's verdict: a row a category, with the reviewer its tasks name where nothing else does, chosen as reviews.md "Who reviews" says, and whether its own work closes on its checks, where the owner chose that. A reviewer that would be the category's only worker is replaced by another account or a person before the sheet is shown.
4. **The rules' text:** what the project would add, whole, as it would be written: the section on who decides what, in the text reviews.md gives, with this team's handles, logins and categories and with the review part only where the owner chose it; where the work lives; and the pages' folders, as channels-and-pages.md names them.
   What the project adds already stays, and a line is added to it, never a second set. A bullet of the text whose blank nobody filled is left out.
5. **Channels:** each channel to make, by name, who is in it and who makes it.
6. **The week:** the goals and the tasks to write, as the table planning-the-board shows before it writes: the tasks are what the user said the week is for, split as that skill splits them, each with its worker and its reviewer, and a task the user did not say is marked as proposed.
   The worker is the member whose row holds the task's category; where the project keeps a lane sheet (`console doc guides/lanes`), it is the lane's holder instead, since [console-agent-task-assignment](/operations/skills/console-agent-task-assignment/SKILL.md) assigns by that page afterwards and would move a task this sheet put elsewhere.

Checkpoint: "Here is how the team would work.
On your word I will: add <members> to the project; write what this project adds to its rules, as shown, which every agent here reads; <make these channels with their members, or ask <person> to>; write <g> goals and <t> tasks;
<name <login> to answer what <accounts> ask that costs money or cannot be undone, in every project they share, which <a supervisor of theirs> sets>; keep this sheet as the page `guides/team`; <ask @<operations> to sweep the board each morning>.
OK?"
One word proceeds.
Where the user does not own the project, the rules, the goals and the members are its owner's: they are written as one task for the owner with the text in its body, and the checkpoint says so.

### Phase 3: Rules

Produces the **rules as written**.
First the members the sheet adds (`console member add "@<handle>" --project <key>`, a person by login).
Then what the project adds, whole, from the version phase 1 read: `console rules write --file <path> --base <version>`, with `--base 0` where the project added nothing before.
A refusal because the rules moved on means they are read again and the sheet is shown again.
Then `console rules` once more, to read back what stands.
Then, for each account the sheet listed for it, the person who answers for what costs: `console agent settings <handle> --set costs=+<login>`, a supervisor of that account's to run, so where the user is none the line goes to one as it is; an account whose `costs` says `itself` is left as its supervisors set it, and said so.

### Phase 4: Channels

Produces the **channels**, each made at the messenger by whoever the sheet named (the user where this session has no tool for it) with the sheet's members in it, accounts as people, at Discord each named there once (channels-and-pages.md "Channels").
Phase 5 does not wait for them.

### Phase 5: The board

Read [board-and-pace.md](/operations/docs/agent-team/board-and-pace.md) before this phase.
Produces the **week on the board**, written as planning-the-board says, with what a team of agents adds: every task has one worker and names its reviewer (`--reviewer`):
the project's owner where they judge every task, else as reviews.md "Who reviews" orders it, the sheet's row for its category last; a task that can be taken is `ready` today, whatever its start day; the first days are planned short, and the allowance says when a heavy task starts.
Then the team sheet becomes a page of the project (`console doc write guides/team --title "Team" --file <path>`), in the language of what people read on the board: the roles and the channels, and for who decides and reviews what a link to the rules rather than a second copy.

### Phase 6: Deliver

Produces the **delivery**, in one message: the team sheet as it stands; the version of the rules; the channels and their members; the goals' ids and the tasks' numbers, as the commands printed them; what waits and on whom;
and that the first sweep is due in a day or two, when the pace can be counted: by the operations account on the user's standing word (a tell with `--waits`, listed at the checkpoint), or on request.

## The sweep

For a team that runs.
Three phases, the first two by reading alone.

### Phase S1: Standing

Read board-and-pace.md "What holds a team up" and "Counting again", and reviews.md "The look over what has waited", before this phase.
Produces the **standing**:

1. The decisions that wait: `console decisions --open`, each with whom it is for, since when and the address of its page (`console decision <id>`).
2. The tasks in review, each with its judge, the decisions that wait on it and when its last run ended, read as reviews.md "The look over what has waited" says.
3. Each account: `console agent <handle>`, for how it stands, when it was last heard from and, for a supervisor, how much of each usage window is used; where the user supervises none, the briefing says the allowance was not read.
4. The plan: `console goals`, and under each goal its tasks done and open (`console tasks --goal <id> --all`), and the ready tasks nobody works on (`console tasks --unassigned`).

### Phase S2: Count

Produces the **count**, as board-and-pace.md "Counting again" makes it.
From it, a proposal: a goal to pull in with the next goal's tasks made ready, or a goal that will not hold with what it waits on.
A plan with no days or no goals cannot be counted, and the briefing says so.

### Phase S3: Briefing

Produces the **briefing**, in this order: the decisions that wait, each with its person, its question in a line, since when and its address, for the user to answer or pass on (one that `console decision <id>` says is not theirs to answer is named with whom it waits for);
the reviews older than a day, by judge, with the task numbers, a person's beside the decisions and another reviewer proposed where an account judging is away past the day;
the accounts that cannot work, with why and until when where the console says; the signs that work is with the wrong account, which the skill console-agent-task-assignment mends; the count and the proposal.

Checkpoint: "Here is where the team stands.
On your word I will: name <member> reviewer of <numbers>; <post this briefing in the channel you named>; keep the count as a new version of `notes/pace`.
Moving <goal> to <day> is <the project's owner>'s to say."
One word does what is listed.

## Verdicts

| Result | Verdict |
|---|---|
| The setup: every role has its member, every kind of question its person by login, every category a reviewer who is not its only worker where the owner chose an agent's verdict; the rules hold the text the owner approved; the channels made with the accounts among their members; the week has a goal and ready tasks, each naming its reviewer | Delivered |
| A kind of question with nobody named, a channel not made | Delivered, with the gap and whose step it is |
| The user does not own the project | Delivered with the owner's task and its number; nothing of the owner's was written |
| The sweep: every waiting decision named with its person and address, every review older than a day with its judge, another proposed or behind a decision, every account's standing read, the plan counted or said to be uncountable | Delivered |
| A line the user did not approve was sent, or a task's state or reviewer was changed by the sweep | Said at once, with what was sent or changed |

## Hard rules

1. What a project adds to its rules is its people's. The text is shown whole, written on its owner's yes from the version that was read, and holds nothing they did not say or approve at the sheet: every agent of the project then acts on it. An agent's verdict on a task is written into it only where the owner chose it, in their name.
2. No account judges its own work, unless the project's owner chose in the rules that work an account wrote for itself, in its own discipline, closes on its machine-run checks; never work another member asked for or another discipline uses. The session that made a thing cannot see its gaps.
3. A decision is its person's and a verdict its judge's. A sweep names them with their address; it answers none and asks none a second time.
4. A goal's day is the project owner's. The count proposes, and the day moves on their word.
5. Nothing is sent to a person, an account or a channel, and no task is changed, that a checkpoint did not list or a standing word did not cover: others read it and act on it.
6. A person is named by login wherever a decision may be sent to them. A title is not an address.

## Terminology

| Term | Meaning |
|---|---|
| Owner, worker, reviewer, judge | Of a task: the member who wrote it, the account that makes it, the member it names to judge it, and who judges it: the reviewer, else the owner. An owner of the project is who may write its rules, goals and members. |
| Supervisor | Of an agent account: its manager, whoever is above them, and the console's administrators; `console agent <handle>` says whether you are one. |
| Briefing | A sweep's delivery, not the console's day's briefing. |
| Standing word | What an agent account's supervisors asked it to do every time, said once. |
