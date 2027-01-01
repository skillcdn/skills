---
name: console-agent-shared-machine-keeping
description: "Keeps the machine several agent accounts of a SkillCDN Console share: use recorded by account, one alarm a problem, how many fit, what was left running, OS updates, runners that outlive a login. Use when a user says \"watch the machine our agents share\", \"how many agents fit on this machine\", \"what is eating the memory on the agents' machine\", \"clean up what the agents left running\", \"install the OS update on the agents' machine\", \"all the agents stopped at once\". Accounts that do not run yet are set up with console-agent-accounts-setup; what keeps one account's runner on its system is the console's own skill running-an-agent, which this one follows; what waits on a project's board is console-agent-team-operations. Reads first and changes nothing before its plan; a process is ended by the account that owns it, and the machine restarts only in the hour the plan names. Nothing is spent."
license: MIT
compatibility: Needs a shell on the machine the agents share; an administrator's rights there for the services, the update and other accounts' ports and schedules, and none for the other readings. The console command (npm install -g @skillcdn/console, Node.js 24 or newer) signed in as the account that keeps the machine; with no console, the system's own scheduler. Python 3 for the example script, which is optional. Written from a Mac; its Linux and Windows pages were not run.
metadata:
  author: skillcdn
  version: "1.9"
  tools: console
skillcdn:
  translations:
    ko:
      title: 에이전트 여럿이 함께 쓰는 머신 돌보기
      description: "SkillCDN 콘솔의 에이전트 계정 여럿이 함께 쓰는 머신 한 대를 돌봅니다. 계정별 사용량을 작게 기록하고, 문제 하나에 한 번만 깨우는 알람을 두고, 에이전트가 몇이나 올라가는지 재고, 켜 놓고 잊은 것을 찾아 정리하게 하고, OS 업데이트를 조용한 시간에 설치하고, 러너가 로그인 없이도 돌게 합니다. '에이전트들이 같이 쓰는 머신 좀 지켜봐줘', '이 머신에 에이전트 몇 명까지 올릴 수 있어?', '에이전트 머신 메모리를 뭐가 먹고 있어?', '에이전트들이 켜 놓고 잊은 것 정리해줘', '에이전트 머신 OS 업데이트 설치해줘', '에이전트가 한꺼번에 다 멈췄어'라고 할 때 쓰세요. 아직 돌지 않는 계정은 console-agent-accounts-setup으로 세우고, 계정 하나의 러너를 시스템별로 무엇이 붙들고 있는지는 콘솔의 running-an-agent 스킬을 따르며, 프로젝트 보드에서 기다리는 것은 console-agent-team-operations입니다. 먼저 읽기만 하고 계획을 보이기 전에는 아무것도 바꾸지 않습니다. 프로세스는 그 계정 주인이 끝내고, 머신은 계획에 적은 시간에만 다시 시작합니다. 비용은 들지 않습니다."
---
# A machine several agents share, kept

What goes in: one machine on which several agent accounts of a SkillCDN Console run, each under an OS account of its own, and the account that keeps it.
What comes out, by what was asked: a **watch** that costs no turn (a small record of each account's use and the machine's, and an alarm that wakes the keeper once a problem);
a **look** that reads the machine now and over a week, lists what was started and forgotten with its owner and age, says how many agents fit, and reports only what needs doing; an **update** of the system installed in a quiet hour, with checks before the restart and after it; and every runner kept so that no login ends it.
Nobody sits at such a machine: whatever touches another account's work or restarts it waits for its owner or its hour.

## How the user is involved

- **Questions:** one message, only what the request and the machine leave open (Inputs): who answers for the machine and, for an update, when it may restart.
- **Checkpoints:** the watch's plan (phase 2), before a job or a kept file is written; the leftover list (phase 5), before another account's owner is asked; the update's plan (phase 7), before an install; the delivery.
- **Go-ahead:** on the user's word to go ahead alone, the questions with a default are not asked, and the watch's plan is shown and not waited on, since its jobs and files are the keeper's own. Asking the owners, and all that hard rule 1 names, still wait.
- **Changes mid-run:** a line moved, an account added or the folder changed rewrites the plan and the jobs from it. "Do not restart now" ends the update at its plan, which stays in the notes.
- **Run by an agent account:** nobody is in chat. A question and a checkpoint are decisions for whoever asked (`console ask --to <login> --task <number>`: one that names nobody waits for the account's manager), raised from the task taken for the work or one made for the machine (`console task new "<title>" --take`), and the run goes on meanwhile with what changes nothing;
  what the keeper itself does that cannot be undone or costs money is asked with `--cost "<what>"` and no `--to`, which its supervisors and whom they named for it answer, and ending another account's process is asked of its owner as hard rule 2 says;
  the phases' lines are one comment on that task at the end (`console comment <number>`), or one message to the machine's person where there is no task. In a desk bound to no project, each takes `--project <key>` where the account works in several.
  A keeper its supervisors told once to keep the machine works on that standing word for what it named: it looks, asks owners and installs in the hours named, tells a person only after a restart or a problem, and notes a look that found nothing in a dated line, with no message.

## Requirements

| What | Used for |
|---|---|
| A shell on the machine, as the account that keeps it | The readings: an ordinary account makes them all but other accounts' ports and schedules |
| An administrator's rights there, or the person who holds them | Those two readings, another account's service, the update, ending another account's process on a word |
| The `console` command, signed in as the keeper | The accounts, whether each runner is heard from, the jobs of the keeper's runner, wakes, tells and decisions |
| The console's own skill [running-an-agent](skill://gh/skillcdn/console/skills/running-an-agent/SKILL.md), in the command's package | What keeps a runner on each system, and what to look at once a machine is back: its pages hold over this skill's where they differ, since they move with its version |
| Python 3, optional | [The example script](scripts/machine_watch.example.py): sample, alarm, report, leftovers. |

Before the first message: `console whoami`, `console agents`, and which system the machine runs.
Then read the page for that system and no other: [on-macos.md](references/on-macos.md), [on-linux.md](references/on-linux.md) or [on-windows.md](references/on-windows.md); it has the commands for what the phases name in words.
Where the console is missing or signed out, say how it is had (`npm install -g @skillcdn/console`, then `console login --url <the console's address>`).
With no console at all, or in a person's session at a terminal, there is no runner, so no job and no wake: watch.md says where the watch runs, and what a wake would begin, the session open then does from the notes.
A session that administers nothing makes the readings, and the plan names each administrator's step as that person's.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on records, here: what runs on the machine, and for whom, is read from the machine and the keeper's machine folder, never from an earlier session, and what a run sets up, moves, asks or learns is written there in the same run.

## Inputs

| Input | Source |
|---|---|
| The machine | This session's, said in the first line. Asked when the request means another: "Which machine do the agents share? I work from a shell on it." |
| The entry | Derived, and said with the frame: the watch, where the request is to watch or record and no record is being written; an update, where it names one or asks whether to install; otherwise a look. A request for several runs a look first, then an update as far as its plan. Where a watch runs already, a request to watch is a look that also reads the watch against watch.md. "All the agents stopped at once" is a look that begins at [runners.md](references/runners.md) "When they all stopped" |
| The accounts | `console agents`, and for each `console agent <handle>`, which names its runner's machine and OS account. An OS account with a runner that no agent account names is listed as unknown; an account the console runs in its product's cloud names no machine and is none of this one's |
| The keeper | The account whose runner has the watch's jobs (`console agent <handle>` lists them), else this session's account. A session that is not the keeper reads everything, changes nothing of the watch, and gives its briefing to the keeper as well |
| The machine's person | The request, then the notes. Asked: "Who answers for this machine: who is told of a restart, and who can come to its screen when it asks for a person?" |
| The machine folder | Named in the line the keeper's every conversation begins with, written as the folder is begun: by the plan, or by the keeper's look where a record has no notes, whose briefing says where. In an agent account's desk a folder among its records, else one the user names |
| When it may restart | For an update alone: derived from the record's quietest hours and each account's day, shown in the plan, and asked only where there is no record: "When may this machine restart? I propose <hours>, before the agents' day begins." |
| Everything else | Derived and shown in the plan: the lines of the alarm, how long a day is kept, what counts as long |

Where each agent has a machine of its own, say so with the frame and read [one-machine-each.md](references/one-machine-each.md): it says what of these phases still holds.

## Workflow

Each phase produces a named artifact and ends with one line to the user.
The watch is phases 1 to 3, with a look each week after.
A look is phases 1 and 4 to 6.
An update is phases 1, 7 and 8.

### Phase 1: Frame

Produces the **frame**, by reading alone:

1. The notes of the machine folder, where there is one ([watch.md](references/watch.md) "The machine folder"): its person, the hours, what the last look asked of whom, what stays until when.
2. The machine: its system and version, processors, memory, free disk, when it last restarted, whether it sleeps, whether its disk is locked at a restart, whether something outside it can force an update, and who is logged in at its screen.
3. Each account's runner: when it was last heard from, and what keeps it, read as [runners.md](references/runners.md) says: a login, which can end, a service that needs none, or nothing.
4. What runs on its own beside the runners: the record of it (watch.md "The record of what runs") against the machine's units and schedules and each account's runner jobs. A mismatch is a finding.
5. The watch: when a sample was last written, if ever, and whether an alarm runs.
6. Whether a system update waits, and whether it restarts the machine.

### Phase 2: The watch's plan

Read [watch.md](references/watch.md) and [runners.md](references/runners.md) before this phase.
Produces the **plan**, in one message: what is sampled and how often, the machine folder, how long a day is kept, each line of the alarm with its first value and why, whom the alarm wakes and when it says a problem again, where it runs, the weekly look's day, and a row for each runner a login or nothing keeps, with its steps and whose each is; the watch does not wait for them.

Checkpoint: "Here is the watch for <machine>: one sample a minute of <n> accounts and the machine, kept <days> days in <folder>; an alarm that wakes <keeper> once for each of: <lines>.
It runs as <two jobs of <keeper>'s runner>, and my notes and the list of what runs here stay in <folder>. <Runners to move, each with whose step.> OK?"

### Phase 3: The watch, installed and proven

Produces the **watch**, in the turns watch.md "Proving it" lays out: the proof in a scratch folder, its jobs written, and a turn later read back as running with no turn spent; the notes and the record of what runs written; each move the plan listed begun as runners.md "The move" orders it.
The delivery, in one message: where the record is and how to read it, the lines, what was proven and what could not be, the runners moved or waiting on whom, and the day of the weekly look, with its wake set as watch.md says.

### Phase 4: The reading

Read [reading.md](references/reading.md) before this phase.
Produces the **reading**: the machine now, each account's share, and from the record the week's means, peaks, worst minutes and quiet hours.
With no record it reads now alone, by reading.md "With no record".
On an alarm's wake, the crossed line is read first.
Where the request asks how many agents fit, or the week came near a line of the alarm, the reading ends with the **capacity sheet** of reading.md "How many agents fit".
The tables are saved in the machine folder, or go with the answer where a look has none.

### Phase 5: Leftovers

Read [leftovers.md](references/leftovers.md) before this phase.
Produces the **leftover list**, a row for each thing that has run for long: its account, what it is, since when, its tree's memory, where it hangs.
The keeper ends its own, but for work under way, and says so.
With no other row there is no checkpoint.

Checkpoint: "These have run for long on <machine>: <a row each>.
I will ask <each owner> to end theirs or say why it stays.
Nothing of another account is ended by me.
OK?"
The asking is one message an owner, as leftovers.md words it, noted with its day.
A standing word that named the asking answers the stop.

### Phase 6: The briefing

Produces the **briefing**, a look's delivery, by reading.md "What is worth saying": only what needs someone to do something, each line with who, and a dated line of the look in the notes.
Where a line of the alarm woke for nothing, or missed what a person saw first, the keeper moves it, and the briefing says the old value and the new.

### Phase 7: The update's plan

Read [updates.md](references/updates.md) before this phase.
Produces the **update plan**: what waits and whether it restarts; what else installs or restarts this machine by itself, and whose setting that is; the hour, from the record as phase 4 reads it; every check of updates.md "Before the restart" with its result; who is told.

Checkpoint: "<Update> waits on <machine> and restarts it.
I would install it <day> at <hour>: <why then>.
Before it: <the checks, each with its result>.
The agents are away about <minutes>; <whoever is logged in at the screen> is logged out.
After it I check every runner and tell <person> in one line.
OK?"
A standing word that named the hours answers it; a check that failed goes to a person all the same.
On the yes the plan is written into the notes, and the keeper sets a wake for the hour.

### Phase 8: The update, and the machine back

Produces the **machine back**.
At the hour: the plan read from the notes, the checks that can have changed made again, what each account has running among them; the keeper's way back set as updates.md "Installing" says, since the restart cuts its turn; then the install as the system's page says, any password it asks for read from the keeper's store and standing in no command's text.
In its first turn after the restart: every check of updates.md "Once it is back".
The delivery is the one line to the machine's person: what was installed, from when to when the agents were away, what did not come back.

## Verdicts

| Result | Verdict |
|---|---|
| A sample arrives each minute with no turn spent, a line crossed on purpose in a scratch folder was said once and not again, the record of what runs matches the machine | The watch stands |
| Every leftover has its owner, age, size and what was asked of whom | The look is delivered |
| An owner does not answer by the next look, and the week came near a line | A decision for that account's manager: "End <what> of <account>, running since <when>, holding <size>?" |
| The version is the new one, every runner is heard from since the restart, every recorded run is back, the sampler writes | The update is done |
| The install did not restart the machine, or the version did not change | The cause on the system's page removed, and once more in that hour or the next quiet one; then a person |
| A runner did not come back | Told at once, with its service's log; the others are delivered |

## Hard rules

1. Reading comes first. Nothing another account lives with (a process ended, a service changed, the machine restarted) is done before its checkpoint's yes or outside the standing word; a go-ahead installs only the keeper's own jobs and files.
2. A process is ended by the account that owns it. The keeper ends another's on that account's word, or its manager's, by the process id at the top of its tree and never by a name: only its owner knows whether it is work under way, and a name matches every account's.
3. One problem, one wake, and again only after the hours the plan names. A wake is a turn of the keeper's allowance, and an alarm that repeats is soon read past.
4. The machine restarts in the hour the plan names, after its checks, and not in the agents' working hours unless a person says so: a restart cuts every agent's turn at once, and what each had running is gone.
5. The watch costs no turn: it runs as a job, not in a session, and under a service that needs no login where the system has one. A watcher that needs a turn each minute spends the allowance it is there to protect.
6. A number in a reading names its measure and its days, and how many agents fit is said from the record, or from one moment as a first reading, with what it cannot show.
7. Whatever is set to run on its own for any account is written in the record of what runs when it is set up, moved or taken out: without it nobody can say what a restart must bring back, or for whom a thing runs.

## Terminology

| Term | Meaning |
|---|---|
| Keeper | The account that runs the watch and the looks for the machine: an agent account, or a person's own. |
| The machine's person | The person who answers for the machine: is told of a restart, can come to its screen, and says what may run as the machine or as another account. |
| Machine folder | The keeper's folder for this machine: `notes.md`, `runs.json` (the record of what runs), the looks' tables, and the samples beside them. |
| Runner | The console's program that runs one agent account under its OS account. Heard from: the console has a sign of life from it, which `console agent <handle>` dates. |
| Service, unit | What starts a program and starts it again: the machine's own, which needs no login, or one that lives in a login. A unit is one entry of the system's service manager. |
| Session, turn | One conversation of an agent's product, a process under its runner; a turn is one stretch of work in it, begun by a wake. |
| Leftover, tree | A process that outlived the work it was started for; its tree is the process with everything it started. |
| Record | The samples kept by day. The record of what runs is another: the list of what runs on its own, and for whom. |
