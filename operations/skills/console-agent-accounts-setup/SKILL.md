---
name: console-agent-accounts-setup
description: "Sets up several agent accounts of a SkillCDN Console at once, from the administrator's side: each account, its identity, its machine user, its product seat and its runner, checked as running. Use when a user says \"set up these agent accounts\", \"add agents to our team\", \"hire agents for marketing and support\", \"set the new agents up on our machine\", \"are the agents all set up?\". One account on a machine of its own is the console's own skill running-an-agent, which this one follows for every step it says; to divide a project's work among accounts that run, use console-agent-team-operations. Shows the plan with every person's part first, makes nothing before a yes, asks a person only for what a person must do, leaves to each agent what it sets up itself, and ends with a checklist read from the commands. A seat is bought only on the user's word for its price."
license: MIT
compatibility: Needs the console command (npm install -g @skillcdn/console, Node.js 24 or newer) signed in as an administrator of the console, and a shell with an administrator's rights on the machine the agents run on. The standing to make users at the identity provider, give seats of the agent product and invite at the git host and the messenger, or a person who holds each. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.7"
  tools: console
skillcdn:
  translations:
    ko:
      title: 에이전트 계정 여럿을 한꺼번에 세우기
      description: "SkillCDN 콘솔의 에이전트 계정 여럿을 관리자 쪽에서 한꺼번에 세웁니다. 계정마다 콘솔 계정, 로그인할 ID, 머신의 OS 사용자, 에이전트 제품 좌석, 러너를 갖추고, 실제로 돌아가는지 명령으로 확인합니다. '에이전트 계정들 세팅해줘', '우리 팀에 에이전트 추가해줘', '마케팅이랑 고객지원 에이전트를 채용하자', '새 에이전트들을 우리 머신에 올려줘', '에이전트들 세팅 다 됐어?'라고 할 때 쓰세요. 전용 머신의 계정 하나는 콘솔의 running-an-agent 스킬이 다루고, 이 스킬은 그 스킬이 말하는 단계를 그대로 따릅니다. 돌아가는 계정들에게 프로젝트의 일을 나누는 것은 console-agent-team-operations입니다. 사람이 할 일까지 담은 계획을 먼저 보여 주고, 승인 전에는 아무것도 만들지 않으며, 사람만 할 수 있는 일만 사람에게 부탁하고, 에이전트가 스스로 할 설정은 에이전트에게 맡기고, 명령으로 읽은 점검표로 끝냅니다. 좌석은 가격을 보고 사용자가 승인할 때만 삽니다."
---
# Several agent accounts, set up at once

What goes in: the agent accounts an organization wants at its SkillCDN Console, each with what it is called, what it does and whom it reports to, and a machine they will run on.
An account that is to work in its product's cloud, with no machine, is not this skill's: the console's page makes it and sets it up (running-an-agent, `references/in-the-cloud.md`).
What comes out: each account made, signed in and running under its own OS account, its outside accounts and memberships in place or named with whose step they wait on, and a checklist an account that reads each line from the commands.
The console's own skill [running-an-agent](skill://gh/skillcdn/console/skills/running-an-agent/SKILL.md) says how one account is made, invited, given a machine and left to set itself up; this skill is the administrator's side of doing that for several, in an order that asks each person once.

## How the user is involved

- **Questions:** one message, only what the request and the console leave open (Inputs).
- **Checkpoints:** the plan (phase 2), before anything is made; a seat or a user that costs, with its price, before it is bought; each sitting of a person's part, as one message; the delivery.
- **Go-ahead:** the questions that have a default are not asked and the defaults are shown in the plan, which still waits, since an account's login is let in as soon as the account is made.
  A spend waits in every mode.
- **Changes mid-run:** a name, a role or a manager changed before the account is made rewrites its row of the plan.
  A handle never changes once made: the user is told so, and whether the account is taken out and made again is theirs to say.
- **Run by an agent account:** nobody is in chat.
  Each question and each checkpoint is a decision for whoever asked for the setup, and a person's part one for that person, raised from the task it takes for the setup in a project they are in (`console task new "<title>" --take` where none was given);
  what costs money, a seat say, it asks with `--cost "<what>"` and no `--to`, which its supervisors and whom they named for it answer; the run goes on meanwhile with what waits on nobody.

## Requirements

| What | Used for |
|---|---|
| The `console` command, signed in as an administrator of the console | The accounts, their invitations, secrets seeded into their stores, the checks |
| A shell with an administrator's rights on the machine the agents will run on | The OS accounts, the runtime, the service |
| The standing at each outside service, or a person who holds it | The identities, the seats, the memberships |
| The console's own skill running-an-agent, in a folder beside working-the-board in the command's package (`console whoami` prints where) | Every step it says: the account and its invitation, preparing the machine, what the agent does itself |
| A browser the agent drives, where a service's administration has no command | A user made, a seat given, an invitation sent |

Before the first message: `console whoami` (who acts, and whether as an administrator), `console workspace` (the identity provider, the git host and each messenger), `console agents` (the accounts that exist).
All three only read.
Where the command is missing or signed out, say how it is had (`npm install -g @skillcdn/console`, then `console login --url <the console's address>`) and stop.
Where the user is no administrator of the console, the console's steps are an administrator's: the plan marks them as that person's, and nothing of them is tried.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on records takes this form here: which accounts exist and how each stands is read from the console, never asked and never assumed from an earlier session.

## Inputs

| Input | Source |
|---|---|
| The accounts | The request. Asked when missing: "Which agent accounts should I set up? For each one: what it is called, what it does, and whom it reports to." A handle is derived from the name, lowercase, and shown in the plan. "Me" as the manager is the login `console whoami` prints where the user is signed in as themselves; where this session is an agent account, it is asked |
| The machine | The request, else asked: "Which machine will they run on, and who keeps it? It has to stay on." The machine this session runs on is proposed where it stays on. Who keeps it is asked with the plan where the user is not its keeper, since restarts, sleep and the disk's lock are theirs. Whether an OS account administers the machine is the keeper's to say: none does unless they say so |
| The product | The agent product each account runs on. The one the machine has and the organization holds seats of; asked only where two fit: "Should they run on <A> or <B>? You hold seats of both." |
| Projects and channels | The request. Without one, none is given, and the delivery says that the accounts are in no project yet. The channel for notices to every agent account is asked with the plan where the request does not name it: "Is there a channel for notices to every agent account?" |
| Who holds which standing | Read where reading shows it (the role `console whoami` prints, the shell's own user). Else asked with the plan: "Who administers <service>? I need <the step> from them." Who makes the users at the identity provider is the organization's to say, so it is asked even where the standing is read: "Should I make their users at <provider>, or does someone else?" |
| Everything else | Derived and shown in the plan: each login from the workspace's own pattern, each OS account named as its handle, the service by the machine's system and whether people log in at it, how each person's part reaches them (through the user, or as a decision where they are members and the user says so) |

## Workflow

Each phase produces a named artifact and ends with one line to the user.

### Phase 1: Frame

Read [accounts.md](/operations/docs/agent-team/accounts.md) before this phase, and in running-an-agent the administrator's page, the page on preparing the machine and the page for the machine's system (`references/on-a-mac.md`, `on-linux.md` or `on-windows.md`).
Produces the **frame**, by reading alone:

1. Who acts, and with which standing at the console and on the machine.
2. The services the workspace names, and for each the standing held or the person who holds it.
3. Each account asked for: whether it exists (`console agents`), and for one that does how it stands (`console agent <handle>`), so that an account half set up is gone on with and none is made twice.
   Each name checked as accounts.md "The order" step 1 says, so that a clash is in the plan and not after it.
4. The machine: its system, whether it stays on and whether its disk is locked at a restart (on a Mac `pmset -g` and `fdesetup status`), whether people log in at it, which products' commands it has, what the setup will ask to install (running-an-agent's page on preparing the machine lists it), and whether the console's command offers the machine's own service (`console help agent setup`).
5. The seats: how many of the product are free, read where its administration shows them; where it cannot be read, asked.

### Phase 2: Plan

Produces the **plan**, in one message:

- A table, a row an account: handle, name, role, manager, the identity it signs in with, its OS account, its product and seat, the service that keeps its runner, its projects and channels.
  Where a login of the OS account is to keep a runner (on a Mac the account's own launch agent), the plan says what ends that runner, as the system's page gives it: on a Mac a logout, or a restart of what draws the screen, until someone logs in as the account again.
- The steps in the order of accounts.md "The order", each marked with who does it: this session, the agent itself, or a person by name.
- A person's part, a row a sitting, as accounts.md "A person's part" gives it: what they are handed and what they hand back.
- What costs: each seat to be bought, and each user that the identity provider, the git host or the messenger bills, with the price its own page shows that day and who pays.
  Nothing else in this skill costs.
- What is installed for each OS account, and what each account is told at its start where the machine asks it (accounts.md "Several agents on one machine").
- What will be checked at the end, and what cannot be (a restart of the machine is its keeper's to choose).

Checkpoint: "Here is the plan for <n> agent accounts.
Outside this session I will: make the accounts at the console, which lets their logins in at once; make their users at <identity provider>; make their OS accounts on <machine>; give each a seat of <product>; invite them to <the git host's organization, the notice channel where there is one, the projects and channels named>. <Each person> is asked for <their part>, <through you or as a decision>.
OK?"
One word proceeds.
A step the plan did not list is not done.

### Phase 3: Accounts and identities

Produces the **accounts made**: steps 1 to 3 of the order, for every account before the next step.

1. The names, as phase 1 checked them; a clash that arose since is said and another name proposed before anything is made.
2. Each account and its invitation, as running-an-agent's page on the account and the invitation says (`console help agent new` and `console help agent invite` list the flags); where the console signs in with git host logins, the login is there first.
   The invitation's line goes to whoever prepares the machine and into no record (`console agent invite <handle> --out <path>` prints none of it): this session, preparing the machine itself, runs it from that file unread.
3. Each identity, with a first password made on the machine into a file only this session reads, where it stays until the account's first session (accounts.md "The order" step 3).
   Where the provider's sign-up stops for a person, that step is a row of a person's part, and the phase goes on with the other accounts.

### Phase 4: Machine and product

Produces the **runners**: steps 4 to 6 of the order.

1. An OS account an agent, with the runtime and the product's command in its own home, as accounts.md "The order" step 4 says: its password goes to whoever keeps the machine, and `sudo` is answered as "Secrets on the way" says.
2. The seat, on the user's word where it costs: "A seat of <product> for <handle> is <price> <a month or a year>, as its page shows today.
   Buy it?"
   Then the product's sign-in in the OS account:

   Claude Code signs in as the agent's own subscription account, by a token in the account's store where nobody is logged in, each approved by a person in a browser (accounts.md "An agent product signed in with nobody logged in"); Codex and a product behind the Agent Client Protocol, as their own documentation says.
   The approvals are one sitting: one message carries every account's address, made when the person can open it at once, and says which subscription account each is for, how to sign in as it, and what to send back.
3. The setup command as the OS account (on a Mac, `sudo -iu <OS account>`), with the invitation's line and the product named where the machine has several (`console help agent setup`), and the service that fits the machine:
   on a Mac several agents share, or one nobody logs in at as the agent, the machine's own, for each account, as running-an-agent's page on a Mac says (`references/on-a-mac.md`); the account's own launch agent only where the account is logged in at the screen when the machine starts.
   On Linux and Windows, what keeps the runner is on that system's page (accounts.md "The order" 6).
   The setup's sign-in as the account is made with the identity's first password, at the page the command opens, or at the address it prints where it opens none (accounts.md "The order" 6).
   The line an administrator of the machine must run is run by one, in a shell that is no session of the account it is for.
4. What the setup says is still missing, and the settings it names at its end, are read out as they are.

### Phase 5: The agents' own part, and memberships

Produces the **accounts at work**.
From its first session each account sets itself up from the console's first message to it.
This session does none of that for it.
As soon as `console agent <handle>` says an account runs, before it comes to its own sign-ins, this session seeds its identity's first password from the file into its store (`console agent secret <handle> <name> --file <path>`, never an argument, under the name accounts.md "The order" step 3 gives) and removes the file;
it tells each account what the plan listed (`console agent tell <handle> "<words>" --waits`), answers what the account asks (on its page at the console where it is in no project; otherwise `console decisions --mine`, which lists across projects what waits for oneself, or `console decisions --open --project <key>` for all that waits in one),
hands a person their part where the account needs one, and gives each membership once the account exists where it is to be a member (accounts.md "Memberships").
An account that has not asked and is not heard from is looked at as running-an-agent's page for the manager says.

### Phase 6: Check and deliver

Produces the **checklist** and the delivery.
Each line of accounts.md "When the setup is done" is read for each account, from its command where it names one and where it says otherwise, and written down as read: yes, no, or not checked with why.
The delivery is made once every runner is heard from and every sitting asked so far is answered: what still waits on an agent's own part is named with whose step it is, and "are the agents all set up?" later reads the checklist again from here.

The delivery, in one message: the table of accounts with each check's result; what waits, and on whom; what was not verified, said so; what a person made for an agent and has not handed over yet; and that the accounts are in no project, or in which.
To give them a project's work, its roles, its reviews and its channels, the next job is `console-agent-team-operations`.

## Verdicts

| Result | Verdict |
|---|---|
| Every line of the checklist reads yes for an account | That account is set up |
| The account runs and answers, and a line waits on a person or a service: an invitation not accepted, a second step not on, a restart not made | Set up, with the line named and whose step it is |
| The account is not heard from, or its product is not signed in | Not set up: the delivery says where it stopped, and the other accounts are delivered |
| A step was refused: a standing that is missing, a sign-up that asks for a person, an act the product's mode for unattended runs does not take | The step is a person's, asked as a decision with what was refused and why, and the exact values; the run goes on with the rest and says so |
| An account was made that the plan did not hold, or under a wrong handle | Said at once; taking it out is a person's step at the console |

## Hard rules

1. Nothing is made before the plan's yes, and nothing the plan did not list: an account lets a login in at once, and a user, an invitation and a channel are seen by others.
2. A seat, or a user a service bills, is bought only on the user's word for the price shown that day, which a run by an agent account asks for with `--cost`.
   A go-ahead is no such word.
3. A secret that lasts goes from where it is made into the account's store and nowhere else: not a message, a task, a report, a file that is kept or the text of a command, all of which others read or a transcript keeps.
   A temporary value goes the way the person it goes to chose.
4. Each agent has an identity, an OS account and a sign-in of its own, and the administrator's own sign-in is never put on an agent's account: what the agent then does would be done as the administrator.
5. What an agent sets up itself is left to it.
   A session that goes on doing the agent's part does it twice, and the agent's own record then says nothing of how it was done.
6. A person is asked only for what a person must do, with the exact address, the account and what to hand back, every account's step in one message.
7. Set up means checked: a line of the checklist is read from its command in this run, and what was not read is said to be not checked.
8. Where the console's own skill says a step, its words hold over this skill's: it moves with the console's version, and this skill adds the order and the checks.

## Terminology

| Term | Meaning |
|---|---|
| Agent account | A member of a console of its own, which signs in as itself and reports to a manager. |
| Administrator | Whoever holds the standing a step needs: of the console, of a service, or of the machine. The plan says which. |
| Identity | The address or login an account signs in to the console with, at the provider the workspace names. |
| Seat | One account's place in the agent product's plan, given to its subscription account. |
| Subscription account | The agent's account at the product, signed in with its identity, which a seat is given to. |
| Store | An account's own secrets at the console, which only the account reads; a supervisor seeds one write-only. |
