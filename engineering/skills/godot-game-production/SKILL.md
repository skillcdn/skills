---
name: godot-game-production
description: "Sets up how a small team makes a 2D game in Godot and plans its week: who decides and owns what, the data files the game reads, the checks and clips reviews stand on, tasks cut by discipline. Use when a user says \"set up how our team makes this game\", \"split the game work between the designer and our agents\", \"plan this week around a demo video\", \"who owns the screen layout\", \"how do we review the art\", \"hand this game over to another agent\". The art itself is pixellab-game-pixel-art, the design on one page web-game-design-document-prototype-test-plan; a console team's roles and channels are console-agent-team-operations, which it runs. Not for coding a small game in one request. Reads the game, the board and the team, shows a production sheet (roles, folder owners, contracts for content, art, layout and look values, review route), writes it into the game's agreement and the board on the project owner's word, and works the week back from what the person will see at its end. Nothing is spent."
license: MIT
compatibility: Needs a shell with git in the game's repository, a Godot project (another engine keeps the contracts and replaces the engine notes), and the board the team works on, a SkillCDN Console's through the `console` command where there is one. Recording clips needs Godot with a display. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.7"
  tools: godot
skillcdn:
  translations:
    ko:
      title: 작은 팀의 2D 게임 제작 체계와 한 주 계획 (Godot)
      description: "작은 팀이 Godot으로 2D 게임을 만드는 방식을 세우고 한 주를 계획합니다. 누가 무엇을 정하고 어느 폴더를 맡는지, 코드 대신 게임이 읽는 데이터 파일, 검토가 기대는 검사와 클립, 분야별로 나눈 작업. '우리 팀이 이 게임 만드는 방식 잡아줘', '디자이너랑 에이전트들한테 게임 일 나눠줘', '이번 주는 데모 영상 기준으로 계획해줘', 'UI 배치는 누가 맡아?', '그림 검토는 어떻게 해?', '이 게임 다른 에이전트한테 넘겨줘'라고 할 때 쓰세요. 그림 자체는 pixellab-game-pixel-art, 원페이지 기획서는 web-game-design-document-prototype-test-plan, 콘솔 팀의 역할, 검토 규칙, 채널 일반은 console-agent-team-operations이고 이 스킬이 그것을 돌립니다. 작은 게임 하나를 한 번에 짜 달라는 요청에는 쓰지 않습니다. 저장소, 보드, 팀을 읽고 제작 시트(역할, 폴더 주인, 내용물·그림·배치·룩 값의 약속, 검토 길)를 보여 준 뒤 소유자가 승인하면 저장소의 작업 합의와 보드에 쓰고, 한 주를 끝에 사람이 볼 것에서 거꾸로 짭니다. 비용은 들지 않습니다."
---
# A small team's game, set up to be made in pieces

A game in a Godot repository and the team that makes it go in: one or two people who decide (the direction, and how it looks), and members, people or agent accounts, who plan, draw, direct the art and build.
A production sheet comes out and is put to work:
who decides what, which folder each discipline owns, the contracts that let each change its own part of the game with no one else's code (content in data, art by its id, the screen layout in one file, the look values in one file), the checks and the clips every review stands on, and a week worked back from what the person will see at its end, cut into tasks by discipline with their reviews.
A game is many small pieces from many hands: what keeps it moving is that each piece has one owner, reaches the game through data the code already reads, and is judged on the game's own screen.
Agents cannot feel how a game plays, so a person plays every stage and judges the look; agents judge what can be measured.

## How the user is involved

- **Questions:** in one message, after phase 1 has read the repository, the board and the team, only what they leave open: "Who decides how the game looks, and who decides the direction, the scope and what it costs?
  Their logins, and which member plans, draws and builds, where the board does not say."; "Is the art pixel art made with PixelLab, or drawn another way?" where the repository does not show it; and, where the board has no goal for the week, "What should you be able to see at the end of this week, and on which day: a build to play, a clip, a short video?"
- **Checkpoints:** the production sheet, before a line of the agreement, the board's rules or a task is written; the week's tasks, before they are written; the delivery.
- **Go-ahead:** "go ahead alone" writes the week's tasks without showing them first.
  The production sheet still waits for the project owner's yes, since every member works by what it says.
- **Changes mid-run:** a member moved to another role, or a folder given to another owner, re-enters at the production sheet and rewrites what it wrote; a change of what the week ends with re-enters at the week.
- **Run by an agent account:** nobody is in chat.
  Each question and checkpoint is a decision for the project's owner on the board, raised from the task the work runs under.

## Requirements

| What | Used for |
|---|---|
| A shell with git in the game's repository | Reading the folders, the data, the documents and the history; writing the agreement and the format pages |
| Godot, at the version the project pins, with a display | Running the game, the clips (its Movie Maker) and the checks that run the game |
| The board: a SkillCDN Console project through the `console` command, or the board the team uses | Goals, tasks, reviews, decisions |
| [console-agent-team-operations](/operations/skills/console-agent-team-operations/SKILL.md), where the board is a console | The team's roles, who decides and reviews, and channels, in the project's rules: run first where the rules hold no team yet |
| ffmpeg, where it is installed | A clip's frames made into a video; without it the frames are the clip |

Before the first message: `git status` and the project's engine version (`project.godot`, or a version file the repository pins); `console whoami` where there is a console.
Without a board, the week is written as a plan file in the repository's documents.
Without Godot, the sheet and the week are written and the clip command is a task for development, said so, and a review passes nothing, since it did not see the game's screen.
How Godot behaved (clips, pixel-exact display, checks, scripts) is [godot-notes.md](references/godot-notes.md), read before phase 2.

Where the project's owner is not the user, the sheet and the week go to the owner as one decision with their text, and the checkpoint says so.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on showing a change before it lands takes this form here: the production sheet holds the agreement's new text and each format page's outline, and nothing is written before the project owner's yes.

## Inputs

| Input | Source |
|---|---|
| The game | The repository the session is in, or the one the request names. Read: its agreement (`AGENTS.md`), and what phase 1 lists. |
| The team | The board's members and accounts with what each does, or the request; each member's role is derived from what it does, and shown in the sheet. |
| Who decides | The request, the project's rules, the board's decisions; else asked (above). |
| The data's format | The game's own; for a new game, JSON the game reads at start, a file a kind, which every member edits as text. |
| What the week ends with | The board's goal for the week, or the request; else asked (above). |
| Everything else | Derived and shown in the sheet: the folder owners, the contracts the game lacks, the checks and the clip command, the reviewer of each kind of task, the stages ahead. |

## Workflow

Each phase produces a named artifact and ends with one line to the user.
The sheet and the plan are scratch files outside the repository until they are written where the sheet says.

### Phase 1: Frame

Produces the **frame**, by reading alone: the game on one page (what it is, its core loop, its screens, what stage it is at; written from the documents where the repository has no such page, and offered as the first of the team's pages); the folders and who has changed each lately (`git log` by path);
what the code already reads from data and what it hard-codes (a content id or a picture file named in code, a position or a colour in a script); the checks and how a clip or a screenshot of a named moment is made today; the board's goals, open tasks, reviews waiting and decisions; the team and what each member has done; the project's rules on who decides and reviews.
Where the board is a console and its rules hold no team yet, console-agent-team-operations sets it up now, at its own stops, its week left to phase 4 here.

### Phase 2: Production sheet

Read [ownership-and-contracts.md](references/ownership-and-contracts.md) before this phase.
Produces the **production sheet**, in one message:

1. **Who decides what**: a row a kind of question (the direction, the scope and cost; how it looks; the story's words; a technical choice), with its person, and that a disagreement goes to the person who decides the direction.
2. **Roles and folders**: a row a role (planning, art, development; art direction where a member other than the art worker holds it; operations where an account coordinates), its member, the folders it owns and changes directly, and what it asks of others as tasks.
3. **The contracts**: for each one the game lacks or breaks (content as data, art by its id with a placeholder, the layout file, the look file), its file, its owner, its reader in the code, and the task that makes it, with the order that keeps the check green.
4. **What every review stands on**: the one check command and when the git host runs it, the clip command with a start and a seed, the art's statuses, the headless runs that measure balance, and what a build check needs beyond them (ownership-and-contracts.md "What a build check needs"); for each the game lacks, the development task that makes it: this run writes none of the game's code.
5. **The review route**: who reviews each kind of task (the project's review rule, else ownership-and-contracts.md "Who reviews"), what goes to the person who decides the look and how it is recorded, and the handover rule.
6. **The text** that will be written: the agreement's sections on the folder map, the owners, the contracts and the commands, whole; where the board is a console, the sheet as the project's page `guides/production`, linking the agreement, while who decides and reviews stays in the project's rules.
   Where the sections would take `AGENTS.md` past the size its repository holds it to (8 KiB where it names none), parts move out to pages under `docs/agreement/` in the order [agreement-growth.md](/engineering/docs/git/agreement-growth.md) gives, never the map or the commands: of these sections the contracts first, and the checkpoint lists that page with the format pages.

Checkpoint: "Here is how the game would be made.
On your word I will write <these sections> into `AGENTS.md` and the format pages <list>, committed to <branch> and <pushed or not, as the agreement says or you say>, <n> tasks for the contracts the game lacks, and the page `guides/production`.
OK?"

### Phase 3: Into the repository and the board

Produces the **written sheet**: the agreement's sections and the format pages, committed as the checkpoint said, with the check green where there is one; the contract tasks on the board, each for its folder's owner;
where the board is a console, the page (`console doc write guides/production --title "Production" --file <path>`), and a row of who decides or reviews that the project's rules lack put to console-agent-team-operations as a change, at its own stops; then the agreement read back.

### Phase 4: The week

Read [weeks-and-tasks.md](references/weeks-and-tasks.md) before this phase, and [elements.md](references/elements.md) for each kind of piece the week touches.
Produces the **week**, to the day what it ends with is due: what the person will see at its end, as a list of the moments it shows (for a video, its cuts in order, each with what is seen, how long, from which game state, and whether the build has it yet); what is fixed before anything is produced for it (the look of what it shows, the one map or level it is shot on);
and the tasks, each a chain by discipline (planning's layout or data, art's pieces, development's code), each the size of one screen region, one picture, one map or one effect, with its worker, its reviewer, the task it waits on, and "done when" as a named moment in the game.

Checkpoint, skipped on a go-ahead: "This week ends with <what is seen>. <n> tasks: <one line each, owner, reviewer, waits on>.
Fixed first: <list>.
Left for later: <list>.
OK?"
Then the tasks are written as the console's skill for planning says ([planning-the-board](skill://gh/skillcdn/console/skills/planning-the-board/SKILL.md)), under the request's parent task, each naming its reviewer; on a console the week is a goal, whose day is the project owner's.

### Phase 5: Review and handover

Entered on its own, on any day of the week: a task that is done or a member that must stop.
A run that sets up goes from phase 4 to phase 6.
Read [elements.md](references/elements.md) for the kind of piece, with its "Review"; before a handover, weeks-and-tasks.md "Cutting tasks", on whether the work moves.
Produces the **review** or the **handover**:

- **A review**, by another member than the worker, on the game's screen: the task's body read against the result, the check green on its commit, the element's checklist, the whole picture each round.
  What fixes how the game looks (a new reference, a new kind, the style, a screen's look) goes to the person who decides it as one decision with the picture and two answers ("good, put it in" or "something to fix"), and waits in review; a piece of a kind whose reference is fixed is judged by its reviewer in the game.
  The verdict names the commit and the decision it followed.
- **A handover**, when a member's allowance or time ends (for one already stopped, from what its task and branch show, the unknown said so): a comment on the task with the state, the files (the branch pushed, the originals, the scripts, the run's notes with what was spent), exactly the next step, what must be kept and what was rejected and must not be used again;
  the next member says back what it understood before it starts.

### Phase 6: Deliver

Produces the **delivery**, in one message: who decides and owns what, as written; the agreement's version (its commit) and the format pages; the contract tasks and the week's tasks by number; what waits and on whom; the clip command and the check; and what nothing tracks, if the board was missing.

## Verdicts

| Result | Verdict |
|---|---|
| Code that names a content id, a picture file, a position or a colour the data should hold | Sent back: the value goes into its file and the code reads it, so its owner can change it |
| A change to another discipline's folder in a worker's commit | Sent back as a patch on the task, applied by the owner or with their word in the same commit as the code that needs it |
| A piece shown to the person who decides the look before an agent reviewed it in the game | Taken back, reviewed by the checklist, then shown |
| A mock-up approved, and the game showing it otherwise | The game's screen is what is judged; the mock-up is made again from the game |
| A task as large as a screen and its art and its code | Split into the chain, one owner each |
| A small change of look asked for by the person who decides it | One small task, a screenshot, a decision; several a day |
| A decided change of the rules that breaks the balance | Kept; the balance fixed in a data task of its own, measured by the headless runs |
| A week that will not reach what it ends with | The scope narrowed to fewer pieces at the quality asked for, said to the person who decides the direction, before the last day |
| A review that found the same fault twice | The checklist gains its line |

## Hard rules

1. Each folder has one owner who changes it directly; what another's folder needs is asked as a task.
   Two members writing one file at once is how a team of agents loses work.
2. Content, layout and look values are data the game reads: no code names a content id or a picture file, and a missing value or picture falls back to a placeholder or the current look.
   Owners then change the game without code, and art, data and code land in any order.
3. Every stage is played by a person, and the look is decided by the person named for it, on the game's screen; agents review first, and nothing reaches that person unchecked.
   Their time is what the week is short of.
4. A week is worked back from what the person will see at its end, and its look is fixed before anything is produced for it: a video shot from a build whose look then changes is shot again.
5. Nothing the next member needs stays on one machine or in chat: branches are pushed, originals and scripts are on the task, decisions are recorded where the team keeps them, neutrally, with a link.

## Terminology

| Term | Meaning |
|---|---|
| Production sheet | Who decides and owns what, the contracts, the checks, the review route: the game's way of being made, before it is written |
| Contract | A file one discipline owns that the game reads, with its format page and its fallback, so that no other discipline's code changes when it does |
| Folder owner | The one role that changes a folder or a file directly |
| Project owner | The person who owns the project on the board, whose yes writes the sheet |
| Chain | A request cut into tasks by discipline, each waiting on the one before |
| Named moment | A start, a seed and a time in the game that show a piece, so that anyone can see it again |
| Stage | A build the person plays, with what it shows and the question it closes |
| Handover | The comment that lets another member go on from exactly where one stopped |
