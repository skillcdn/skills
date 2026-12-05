---
name: console-agent-team-operations
description: "Puts a team of agent accounts and people to work on one project of a SkillCDN Console: roles, who decides what, a review rule, channels and the week's goals, then sweeps the board for what waits. Use when a user says \"run this project with our agent team\", \"divide the work among our agents\", \"who should review what\", \"the reviews are piling up\", \"sweep the board\", \"what is the team waiting on\", \"recount the plan\". Accounts that do not run yet are set up first with console-agent-accounts-setup; tasks and goals are written as the console's own skill planning-the-board says, and one task is worked with working-the-board. Reads the project and its accounts, shows a team sheet with the rules' text before anything is written, writes what the project adds to its rules only on its owner's word, and in a sweep names each waiting decision with its person and address, routes reviews older than a day, counts the plan again and reads each account's allowance. Nothing is spent."
license: MIT
compatibility: Needs the console command (npm install -g @skillcdn/console, Node.js 24 or newer) signed in as a member of the project; an owner of the project for its rules, its goals and its members. Agent accounts that are set up and running, and for the channels a messenger the console is connected to with someone who may make channels there. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.2"
  tools: console
skillcdn:
  translations:
    ko:
      title: 에이전트 팀으로 프로젝트 굴리기
      description: "SkillCDN 콘솔의 프로젝트 하나를 에이전트 계정들과 사람들이 한 팀으로 굴리게 합니다. 역할, 누가 무엇을 정하는지, 검토 규칙, 채널, 이번 주 목표를 세우고, 굴러가는 팀의 보드를 훑어 기다리는 것을 찾습니다. '이 프로젝트를 우리 에이전트 팀으로 굴려줘', '에이전트들한테 일을 나눠줘', '검토는 누가 해?', '검토가 쌓이고 있어', '보드 한번 훑어줘', '팀이 뭘 기다리고 있어?', '일정 다시 세어줘'라고 할 때 쓰세요. 아직 돌지 않는 계정은 console-agent-accounts-setup으로 먼저 세우고, 작업과 목표는 콘솔의 planning-the-board 스킬대로 쓰며, 작업 하나를 하는 것은 working-the-board입니다. 프로젝트와 계정들을 읽고, 규칙 문안까지 담은 팀 시트를 먼저 보여 주고, 프로젝트 규칙은 소유자가 승인할 때만 쓰며, 훑을 때는 기다리는 결정을 사람과 주소와 함께 짚고, 하루 넘은 검토를 검토자에게 돌리고, 계획을 실제 속도로 다시 세고, 계정별 사용량을 읽습니다. 비용은 들지 않습니다."
---
# A project run by a team of agents

What goes in: a project of a SkillCDN Console, the agent accounts and the people who work in it, and what its owner wants the team to reach. What comes out, the first time: a team sheet (who does what, who decides what, who reviews what), that sheet written into what the project adds to its rules, the channels the team talks in, and a week of goals and ready tasks. And any day after: a sweep of the board, which names every decision that waits with its person, routes the reviews that have waited, counts the plan against the real pace and says which account is not at work.

## How the user is involved

- **Questions:** the project first, where nothing names it; then one message, after phase 1 has read the board, with only what the request, the board and the rules leave open (Inputs): who decides what, who gives the verdict, what the week is for.
- **Checkpoints:** in the setup, the team sheet (phase 2), before a rule, a channel, a goal or a task is written; in a sweep, the briefing (phase S3), before a line is sent to anyone or a goal's day is moved; the delivery.
- **Go-ahead:** the questions with a default are not asked. The team sheet still waits for its yes, since it holds the rules' text and what others will see. In a sweep the briefing is delivered at once; what it would send still waits.
- **Changes mid-run:** a member moved to another role, or another person named for a kind of question, rewrites the team sheet and the rules' text from it, and the sheet is shown again.
- **Run by an agent account:** nobody is in chat. A question and a checkpoint are decisions on the board for the project's owner. A sweep its supervisors asked it to make every day sends its lines and posts its briefing where they said, on that standing word, and stops only for a goal's day.

## Requirements

| What | Used for |
|---|---|
| The `console` command, signed in as a member of the project | Reading the board; tasks, comments and pages |
| An owner of the project, the user or someone they name | What the project adds to its rules, its goals, its members |
| The console's own skills planning-the-board and working-the-board, in folders beside each other in the command's package (`console whoami` prints where) | How goals and tasks are written, and how a verdict is written on a task |
| The messenger the console is connected to, and someone who may make channels there | The channels, in the setup |

Before the first message: `console whoami` (who acts, in which project) and `console projects` (what the user is in each). Both only read. Where the command is missing or signed out, say how it is had (`npm install -g @skillcdn/console`, then `console login --url <the console's address>`) and stop. Accounts the team needs that are not made or not running are set up first, by [console-agent-accounts-setup](/operations/skills/console-agent-accounts-setup/SKILL.md): this skill takes over the accounts its checklist calls set up, and names the others in the team sheet as not at work yet.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on records takes this form here: the board is the record. Who is in the project, what is open and what the rules say are read from it before anything is asked.

## Inputs

| Input | Source |
|---|---|
| The project | The one this directory works in (`console whoami`), or the request: a name is matched against `console projects`, and one match is used and said. Asked when neither names one, or several match: "Which project? `console projects` lists them by key." In a directory that names none, every command carries `--project <key>` |
| The entry | Derived, and said in the first line. The sweep, when the request is about what waits ("sweep the board", "the reviews are piling up", "recount the plan"). The setup, when it is about who does, decides or reviews what, even where the project's rules hold such a rule already (the sheet then shows the change). With neither, the sweep where the rules hold a review rule, otherwise the setup |
| The team | `console members` for the project, `console people` for each member's title and `console agents` for the accounts, each with what it does and whom it reports to. The accounts the team needs that are not members of the project yet are named in the sheet, to be added. A role is derived from what each does, and shown in the sheet |
| Who decides what | The request, then the project's rules, a change from them marked in the sheet; a name matched against the members. Asked for what is left: "Who decides what here? I need a person for each: the direction and the scope, with what goes outside the team or costs money; and how it looks." The other kinds [roles.md](/operations/docs/agent-team/roles.md) gives the product owner go with the direction |
| Who gives the verdict | Asked of the project's owner in the setup, unless the request or the rules say it: "When a task is finished, who gives the verdict: you, on each one, as the console does by default, or an agent of the team that did not work on it, with only what needs a person sent to you as a decision?" The second is recommended for a team of several agents (reviews.md says why); the first leaves the review rule out of the sheet |
| The week | The request, or the goals open on the board. In the setup, with neither: "What should the team reach this week, in your words?" |
| Everything else | Derived and shown: the reviewer of each category, the channels and their names (`<project>-<discipline>`), the tasks' workers, the days |

## The setup

Each phase produces a named artifact and ends with one line to the user.

### Phase 1: Frame

Read [roles.md](/operations/docs/agent-team/roles.md) before this phase. Produces the **frame**, by reading alone: the project and what the user is in it; its members; the agent accounts, each with how it stands (`console agent <handle>`); the categories (`console categories`); the goals and the open tasks (`console goals`, `console tasks --open`); what the project adds to the rules, with its version (`console rules`, and `console rules --json` for the version where the project adds something); its pages (`console docs`), for the folders the rules will name.

### Phase 2: Team sheet

Read [reviews.md](/operations/docs/agent-team/reviews.md) and [channels-and-pages.md](/operations/docs/agent-team/channels-and-pages.md) before this phase. Produces the **team sheet**, in one message:

1. **Roles:** a row a member, a person or an account: its role, the categories it works in, whom it reports to, and whether it is to be added to the project. A role the product needs and nobody holds is a row that says so.
2. **Who decides what:** a row a kind of question, as roles.md's table gives them, with the person's login. A kind nobody was named for is a row that says it goes to the asking account's manager.
3. **Who reviews,** where the owner chose an agent's verdict: a row a category, with its reviewer, chosen as reviews.md "Who reviews" says. A reviewer that would be the category's only worker is replaced by another account or by a person before the sheet is shown.
4. **The rules' text:** what the project would add, whole, as it would be written: the section on who decides what, in the text reviews.md gives, with this team's handles, logins and categories and with the review part only where the owner chose it; where the work lives, asked where the rules do not say it; and the pages' folders, as [channels-and-pages.md](/operations/docs/agent-team/channels-and-pages.md) names them. What the project adds already stays, and a line is added to it, never a second set. A bullet of the text whose blank nobody filled is left out.
5. **Channels:** each channel to make, by name, who is in it, who makes it, and which accounts will be asked to listen there.
6. **The week:** the goals and the tasks to write, as the table planning-the-board shows before it writes: the tasks are what the user said the week is for, split as that skill splits them, and a task the user did not say is marked as proposed.

Checkpoint: "Here is how the team would work. On your word I will: add <members> to the project; write what this project adds to its rules, as shown, which every agent here reads with each task; <make these channels, or ask <person> to>; ask <accounts> to listen there and to be told when their tasks move; write <g> goals and <t> tasks; keep this sheet as the page `guides/team`; <ask @<operations> to sweep the board each morning>. OK?" One word proceeds. Where the user does not own the project, the rules, the goals and the members are its owner's: they are written as one task for the owner with the text in its body, and the checkpoint says so.

### Phase 3: Rules

Produces the **rules as written**. First the members the sheet adds (`console member add "@<handle>" --project <key>`, a person by login). Then what the project adds, whole, from the version phase 1 read: `console rules write --file <path> --base <version>`, with no `--base` where the project added nothing before, the file in the system's temporary folder and removed after. A refusal because the rules moved on means they are read again and the sheet is shown again. Then `console rules` once more, to read back what stands.

### Phase 4: Channels and wakes

Produces the **channels and who hears them**. Each channel is made at the messenger by whoever the sheet named, the user where this session has no tool for it, who is asked for its id. Where an account listens, and whether it is told when its task moves, are the account's own to set: each is asked by one of its supervisors (`console agent <handle>` says whether the user is one), by a tell from the user (`console agent tell <handle> "<words>"`), or, where the user supervises the account it reports to, by a tell to that account to pass on. The words: "Listen at <channel>, the channel of <project> for <discipline>: `console agent listen <source>:<id>`. And turn on being told when a task of yours moves: `console notify --on moved`." `<source>` is the messenger as `console agent <handle>` names it among the account's wake sources. Then read back where each account listens, with the same command; `moved` is the account's to confirm. Phase 5 does not wait for the channels.

### Phase 5: The board

Read [board-and-pace.md](/operations/docs/agent-team/board-and-pace.md) before this phase. Produces the **week on the board**, written as planning-the-board says, with what a team of agents adds: every task has a worker, and its owner is whoever writes it (roles.md "One worker, one owner"); a task that can be taken is `ready` today, whatever its start day; each carries what planning-the-board asks of a task; the first days are planned short; an account near the end of its window (`console agent <handle>`) gets its heavy tasks after the reset. Then the team sheet becomes a page of the project (`console doc write guides/team --title "Team" --file <path>`), in the language of what people read on the board: the roles and the channels, and for who decides and reviews what a link to the rules rather than a second copy.

### Phase 6: Deliver

Produces the **delivery**, in one message: the team sheet as it stands; the version of the rules; the channels and who hears them; the goals' ids and the tasks' numbers, as the commands printed them; what waits and on whom; and that the first sweep is due in a day or two, when the pace can be counted: by the operations account, where the user supervises it and asks it to sweep each morning (a tell, listed at the checkpoint), or by the user asking for one.

## The sweep

For a team that runs. Three phases, the first two by reading alone.

### Phase S1: Standing

Read board-and-pace.md "What holds a team up" and "Counting again", and reviews.md "The look over what has waited", before this phase. Produces the **standing**:

1. The decisions that wait: `console decisions --open`, each with whom it is for, since when and the address of its page (`console decision <id>`).
2. The tasks in review: `console tasks --state in_review`, each with its owner, since when (`console task <n>`), and its reviewer by the project's rules. One with an open decision of its review, a decision its page names, belongs to the first list.
3. Each account: `console agent <handle>`, for how it stands, when it was last heard from and, for a supervisor, how much of each usage window is used; where the user supervises none, the briefing says the allowance was not read.
4. The plan: `console goals`, and under each goal its tasks done and open (`console tasks --goal <id>`), and the ready tasks nobody works on (`console tasks --unassigned`).

### Phase S2: Count

Produces the **count**, as board-and-pace.md "Counting again" makes it. From it, a proposal: a goal to pull in with the next goal's tasks made ready, or a goal that will not hold with what it waits on. A plan with no days or no goals cannot be counted, and the briefing says so.

### Phase S3: Briefing

Produces the **briefing**, in this order: the decisions that wait, each with its person, its question in a line, since when and its address, for the user to answer or pass on; the reviews older than a day, by reviewer, with the task numbers; the accounts not at work, with why and until when where the console says; the count and the proposal.

Checkpoint: "Here is where the team stands. On your word I will: send <reviewer> one line with its waiting reviews <numbers>; post this briefing in <channel>; keep the count as a new version of `notes/pace`. Moving <goal> to <day> is <the project's owner>'s to say." A line to a reviewer is a tell where the user supervises it, else a message naming it in its discipline's channel; the briefing goes to the product channel unless the user names another. One word does what is listed. A decision is never answered here.

## Verdicts

| Result | Verdict |
|---|---|
| The setup: every role has its member, every kind of question its person by login, every category a reviewer who is not its only worker where the owner chose an agent's verdict; the rules hold the text the owner approved; the accounts hear their channels; the week has a goal and ready tasks | Delivered |
| A kind of question with nobody named, a channel not made, an account that did not answer the ask | Delivered, with the gap and whose step it is |
| The user does not own the project | Delivered with the owner's task and its number; nothing of the owner's was written |
| The sweep: every waiting decision named with its person and address, every review older than a day routed or behind a decision, every account's standing read, the plan counted or said to be uncountable | Delivered |
| A line the user did not approve was sent, or a task's state was changed by the sweep | Said at once, with what was sent or changed |

## Hard rules

1. What a project adds to its rules is its people's. The text is shown whole, written on its owner's yes from the version that was read, and holds nothing they did not say or approve at the sheet: every agent of the project then acts on it. An agent's verdict on a task is written into it only where the owner chose it, in their name.
2. No account reviews what it worked on. The session that made a thing is the one that cannot see its gaps.
3. A decision is its person's. A sweep names it and gives its address; it answers none and asks none a second time.
4. A goal's day is the project owner's. The count proposes, and the day moves on their word.
5. Nothing is sent to a person, an account or a channel that a checkpoint did not list, or a standing word did not cover: others read it and act on it.
6. A person is named by login wherever a decision may be sent to them. A title is not an address.
7. Where an account listens and what it is told of are its own to set. They are asked of it, on a supervisor's word, and never set around it.
8. A sweep gives no verdict on a task, unless the project's rules name the account that makes it as that task's reviewer.

## Terminology

| Term | Meaning |
|---|---|
| Team sheet | Who does, decides and reviews what in one project, with the rules' text, the channels and the week. |
| Owner, worker | Of a task: the member who wrote it, as the console records it, and the account that makes it. An owner of the project is who may write its rules, goals and members. |
| Supervisor | Of an agent account: its manager, whoever is above them, and the console's administrators; `console agent <handle>` says whether you are one. |
| Standing word | What an agent account's supervisors asked it to do every time, said once. |
| Sweep | A look over a board a team works: what waits, on whom, and how the plan stands. |
| Briefing | What a sweep delivers, the waiting decisions first. |
