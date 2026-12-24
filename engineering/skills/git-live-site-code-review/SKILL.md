---
name: git-live-site-code-review
description: "Reviews the whole code of a live website or web app that has customers and hands its owner a short report of what is wrong and what to fix first. Use when a user says \"review the code of our live site\", \"is anything wrong with our site before we spend on ads\", \"audit our web app and tell me what to fix first\", \"find the bugs that cost us customers\" or \"is our checkout safe\". Not for one diff or pull request, nor for a site whose code the person does not hold; it changes no code, and each fix is a task of its own afterwards. Finders carry an area's questions (money, access, customer data, the admin, abuse, jobs, computed results, stale content, phone screens, the database, the clock, a sister site) to the bad result, another agent tries to disprove each finding, and the weighty ones are checked by hand. One agent alone for a small site. Reads the code and runs local copies only. Costs its agents' tokens, estimated in a plan that waits for the person's word."
license: MIT
compatibility: Needs a shell with git and the site's repository, and what the site needs to run locally. A browser the agent drives walks the screens; a way to start a fresh agent (a subagent tool, or a second session) gives the finders and the refuters, and without one the agent works alone in passes. Where the site takes payments, the vendor's test mode, with a test key of the person's, reproduces a finding about money. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.0"
  tools: git
skillcdn:
  translations:
    ko:
      title: 운영 중인 사이트의 전체 코드 검토와 고칠 순서 보고
      description: "손님이 있는 운영 중인 웹사이트나 웹 앱의 코드 전체를 검토하고, 무엇이 문제이고 무엇부터 고칠지 짧은 보고로 드립니다. '운영 중인 우리 사이트 코드 검토해줘', '광고 돌리기 전에 사이트에 문제 없는지 봐줘', '우리 웹 앱 점검하고 뭐부터 고쳐야 하는지 알려줘', '손님 놓치는 버그 찾아줘', '결제 쪽 안전한지 봐줘'라고 할 때 쓰세요. 변경 하나나 풀 리퀘스트 하나의 리뷰, 코드를 갖고 있지 않은 사이트에는 쓰지 않습니다. 코드는 고치지 않고, 고칠 것은 그 뒤에 하나씩 따로 작업합니다. 찾는 에이전트가 영역마다(돈, 접근 권한, 다른 사람의 개인정보, 관리자 화면, 밖에서 비용을 키울 수 있는 곳, 주문 뒤와 예약 작업, 사이트가 계산하는 값, 모르는 새 틀리거나 낡은 내용, 휴대폰 화면, 데이터베이스, 날짜가 바뀌면 틀리는 것, 자매 사이트) 질문을 들고 사람이 할 수 있는 행동에서 나쁜 결과까지 따라가고, 다른 에이전트가 그 발견을 반박하고, 무거운 것은 직접 확인한 뒤에만 보고에 넣습니다. 작은 사이트는 에이전트 하나로, 큰 사이트는 영역마다 하나씩 나눠서 합니다. 코드를 읽고 로컬 사본만 돌립니다. 에이전트가 쓰는 토큰이 비용이고, 계획에서 어림해 승인을 받은 뒤 시작합니다."
---
# A live site's code, reviewed for what to fix first

The repository of a website or web app that is live and has customers goes in.
One short report comes out, from which its owner, often no programmer, decides: whether anything must be stopped tonight, what is fixed first and what after it, each line in what happens to a customer or to the business.
A review that only finds hands over many maybes, so it runs in three hands: finders carry questions from what a real person can do to the bad result, somebody else tries to disprove each finding, and whoever runs the review checks the weighty ones with their own hands.
In one review (2026-12, illustrative) 86 findings came in, ten of them as "high", of which two stood after refuting.
It changes no code.

## How the user is involved

- **Questions:** in one message after phase 1, only what the reading left open; where no answer would change the plan, they go with the plan in one message.
  "What would hurt your customers or you most: something paid for and not got, something private seen by the wrong person, something others rely on being wrong?"; "Which commit is live?";
  "What is switched on in the live deployment, what stands in front of it (a proxy, a cache, a firewall), and is it one process or several?"; "What do you already know of and have stopped another way, and what was left as it is on purpose?";
  "Who else runs this code: a sister site, people who host it themselves, another build?"; "Is a date near that matters?"; and, where the site generates content, "Do you have real samples of it, with the names taken out?"
- **Checkpoints:** the plan; a count in production records, each time; the report.
  A finding a customer may be meeting now is no checkpoint: it is told at once, and the run goes on.
- **Go-ahead:** "go ahead alone" ends the questions and runs from the plan to the report.
  The plan still waits, since a large review takes much of an allowance, and so does every count in the owner's records.
- **Changes mid-run:** "look at this too" becomes an area of the next round, refuted like the rest; "we know that" or "that was on purpose" joins the known list and takes the finding out, counted under "At a glance"; "this is more urgent" re-enters at the report's order.
- **Run by an agent account, or as a subagent:** nobody is in chat.
  Each question and checkpoint is a decision for the site's owner where the team tracks work, or the message the turn ends with; what a customer may be meeting now goes to the owner directly.

## Requirements

| What | Used for |
|---|---|
| A shell with git and the site's repository | The checkout pinned at the live commit, the history, the documents |
| What the site runs on locally: its package manager, a local database, stubs for outside services | Reproducing a finding, running the tests, turning the clock |
| A browser the agent drives, headless, with a phone profile | Walking the screens of a local copy |
| A way to start a fresh agent: a subagent tool, or a second session the person starts | Finders and refuters |
| Where the site takes payments: the vendor's test mode, with a test key the person gives | Reproducing a finding about money to its end, and letting time pass on the vendor's test clock |

Before the first message: `git status`, the repository's agreement and documents, and which of the tools above the machine has.
Nothing is installed or started before the plan's yes.
What is missing narrows the review and is said in the plan and under "Not looked at": without a browser no screens are walked, without a local run every finding is carried by reading, without a test key a money finding is read and not reproduced, without a fresh agent the review is one agent's, in passes.

How a host starts a subagent or a second session and how its stops come back is [fresh-agents.md](/engineering/docs/skillcdn/fresh-agents.md), "A subagent", "A second session" and "Its stops"; the rest of that page is about testing a skill.
Where a host refuses a subagent its report file, the findings come back as its last message and the coordinator saves them under `out/`.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on proving what is claimed takes this form here: every finding says "reproduced" or "carried through by reading", and what holds is said with how much was run.

## Inputs

| Input | Source |
|---|---|
| The site's code | The repository the session is in or the request names; several sites are several checkouts of one review |
| What would hurt most | The request; else asked, and it sets the order of the brief |
| The live commit, and what is on there | The deploy record, the branch that deploys, the deployment's configuration; else asked |
| Known and decided | The repository's decisions and documents, the board; then asked |
| Real material | Samples the person gives of what the site generates; without them, such findings say "seen on a stand-in" |
| Who else runs the code | The request, a second repository, a shared history, an image others install; else asked |
| Everything else | Derived and shown in the plan: the areas, the number of agents and rounds, what is left out |

## Workflow

Each phase produces a named artifact and ends with one line to the person, which in phase 1 is the questions.
Everything the review writes lies in a review folder outside the repository, where it outlasts the session: `BRIEF.md`, `REFUTE.md`, `out/`, `scratch/`, the checkouts and the report.

### Phase 1: Frame

Produces the **frame**, by reading alone: what would hurt the customers or the owner most (what is sold, what is private, what others rely on) and what the key to it is (an account, a token, the link itself); how it is paid, where it is; the framework, the host, the database and the outside services;
the live commit and what is switched on there; the size (lines, routes, tables, jobs, languages); the documents that decided something; who else runs the code; the dates ahead.
With it the **known list**: what the documents and the board name as known, accepted or stopped another way.

### Phase 2: Plan

Produces the **plan**.
Open [areas.md](references/areas.md) and keep the areas the site has, in the order of what would hurt most; the clock is always one.

| The site | Finding | Refuting |
|---|---|---|
| Small: one purpose, a handful of routes, no admin | The agent itself, one pass through each area's questions | One fresh agent for all of it; where the host starts none, the agent in a new pass by the refuter's brief, from the code and not from its notes |
| One site with members and an admin | Three or four finders, the weightiest area alone and the others grouped; the screens are one | One fresh agent a batch, small batches together |
| Several sites, or one too large for four | A finder an area on the largest, one for each sister, one for each small site whole; a second round from what the first did not look at | One a batch, the highest findings first |

The person's allowance decides between the rows as much as the size does.
Two agents run at a time, the screen walker first, since it takes longest; on a shared machine the heavy work (an install, a build, the tests, a browser) goes by turns, which the brief names.
Two reviews, both illustrative (2026-12), tokens as the host reported them: several sites took 14 finders and 10 refuters, 3.3 and 1.7 million, finders 9 to 17 minutes and screen walkers 27 to 68, and four at a time ran into the host's limit;
one site took four finders of 123 to 255 thousand each and three refuters of 106 to 117, about a million and an hour.

Checkpoint: "Here is the review I would run: <areas, in the order of what would hurt most>, with <n> finders and <n> refuters in <n> rounds, about <tokens, from the figures by agent>.
Left out: <what, and why>.
Nothing on the live site is touched and no code is changed.
OK?"

### Phase 3: Find

Produces the **findings**, a file an area under `out/`.

1. Pin the code: `git worktree add --detach <review folder>/<site> <live commit>`, or a clone at that commit, so that line numbers hold while the main branch moves.
2. Fill [finder-brief.md](references/finder-brief.md) as `BRIEF.md`: the frame, the order of what matters, the known list, the real material, how turns for heavy work are taken.
3. Write each finder its area note (areas.md "The area note") and start it, in the background, with the brief and the note alone; alone, read the brief as your own and take the areas one by one.
4. Meanwhile prepare what a local run needs and no finder can make for itself, the database first, since a screen walker waits for it: the local database (on a machine with no container runtime, an embedded build or the site's own test setup) and a built copy of your own for phase 5.
5. Read each last message as it comes.
   A critical or high finding goes to phase 5 at once, before its refuter is done; a finder that ended with questions of its area untaken is sent on, or the area is named as left open.
6. Build the next round, where the plan has one or the person grants one later, from the "Not looked at" lines (areas.md "A later round").
   Once its report is in, delete a finder's copies of the site, since each holds the site's packages again; its scripts and their output stay for the refuter.

### Phase 4: Refute

Produces the **verdicts**, a file a batch: STANDS, STANDS at another severity, FALLS or CANNOT TELL.
Hand each batch to a fresh agent with [refuter-brief.md](references/refuter-brief.md) as `REFUTE.md` and a note naming the findings' file, the finder's scratch folder and which findings to begin with.
A finder never refutes its own batch, unless no other agent can be started (phase 2).
In the weightiest area the note also names what the finder held sound without running it, for the refuter to attack.
Refuting costs about half of finding and changes the order most: it cuts and widens severities, and corrects fixes that would not have worked or would have opened another fault.

### Phase 5: Check by hand

Produces the **checked list**: the verdicts merged, the same finding from two finders counted once, each line with what the coordinator itself did.

For every finding that is high or critical, at once and side by side:

1. **Reproduce it yourself**, in your own built copy; for money, to its end in the vendor's test mode, and where time must pass, on the vendor's test clock or a turned local one.
2. **Find what stops it today**: a setting, a switch, a step somebody can take by hand.
   Where a customer may be meeting it now, tell the owner at once with that one line, and do not wait for the report.
   A finding that hangs on a setting of the live deployment nobody here can see is told at once too, with the one look that settles it.
3. **Ask to count who met it**, where the act leaves a row or a line of an access log.
   "May I count in the production records how many <orders, requests> since <date> match this? I take out numbers and dates, no names or addresses." The owner runs the count, or gives a way to read.
   What nobody has met yet can wait for its bundle; what somebody has met moves up; what leaves no trace is said as not countable.

A FALLS is read once against the code before it is dropped; a CANNOT TELL goes to the report as one look to take.

### Phase 6: Report

Read [report.md](references/report.md) before this phase.
Produces the **report**, as a file in the review folder, checked by that page's list before it is shown.

Checkpoint: "<Whether anything must be stopped tonight>.
<n> findings stand: <by severity>.
The order I propose: <bundles, one line each>.
Left open: <areas or questions nobody reached>.
The page is <path>; the findings with their steps stay in <review folder> for whoever fixes them.
Shall I write the first bundle as tasks?"

Then look for processes the review left running (a dev server of a deleted copy among them) and stop them.
Once the question about tasks is answered, remove the pinned checkouts (`git worktree remove`) and the copies; the briefs, `out/`, the scripts and outputs in `scratch/` and the report stay, for whoever fixes and for a later round.

## Verdicts

| Result | Verdict |
|---|---|
| STANDS, run again by the refuter | Into the list at that severity; high and critical through phase 5 first |
| STANDS at another severity | The refuter's, with its reason in a clause |
| FALLS | Dropped after one read by the coordinator; counted under "At a glance" |
| CANNOT TELL | "What one look would settle", with the look and who can take it |
| Needs a feature that is off in the live deployment | Kept, under "Before it is switched on" |
| Known, accepted or stopped another way | Out of the list; kept only where its reason no longer holds |
| A fix that opens another finding's path, or would not work | The refuter's fix, and the order says which goes first |

## Hard rules

- **Nothing on an agent's word alone.**
  A finding enters the report refuted, and a high one checked by the coordinator: the owner spends days of work on each line.
- **Read only, and local.**
  The live site, its vendors and its data are the owner's: a test against them is a customer's slow page, a real charge or a real mail, and a vendor's test mode with a test key is the one place outside the machine a run reaches.
- **A count in production records is asked first**, each time, and takes numbers and dates alone: the records are the customers'.
- **No way to reproduce an open finding where many read**: not in the report, a task's title, a channel or a commit.
- **No code is changed.**
  A fix made during a review is a change nobody reviewed, on a live site.
- **What a customer may be meeting now is told at once**, with what stops it today.
- **The plan waits for the person's word**, and a round or an agent beyond it is asked again.
- **Every finding of medium and above has its place in the order, or its reason.**

## Terminology

- **Finder, refuter, coordinator**: the agent that looks for defects in one area; the fresh agent that tries to disprove its batch of findings; the session that runs the review. Alone, one agent is all three in separate passes.
- **Critical, high, medium, low**: as the finder's brief defines them.
