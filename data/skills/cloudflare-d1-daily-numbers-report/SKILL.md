---
name: cloudflare-d1-daily-numbers-report
description: Sends a team each morning yesterday's numbers from a live web app's own database, by ad source, campaign and ad, sessions, checkouts and paid orders against the same weekday a week earlier. Use when a user says "send the team yesterday's numbers every morning", "a daily report for the marketers", "sessions, checkouts and sales by ad", "compare the purchases Meta reports with our orders" or "why does the ad platform show more sales than we have". Reads the tables cloudflare-new-app, stripe-payments and meta-ads-setup leave in a D1 database. An operator's screens and digest are cloudflare-admin-dashboard; deciding on ads from the platform's figures is meta-ads-setup. Each statement is proven on a local copy of the schema to stay on an index before it touches the live database, counts are checked another way, the platform's purchases stand beside the site's as a ratio, and the agent's own schedule posts to the team chat. Nothing in the app changes but on the admin route the user picks; no paid service is used.
license: MIT
compatibility: Needs sqlite3, curl for D1's query endpoint (or Node.js for the project's Cloudflare CLI), Python 3.9 or later or Node.js to write the request bodies, a checkout of a project whose live database is Cloudflare D1, a read token for it and network access to the Cloudflare API. The ad platform's side needs its read-only token and its reporting API; without it the report carries the site's side alone. A morning schedule needs a host that starts the agent at an hour and a chat it posts in.
metadata:
  author: skillcdn
  version: "1.0"
  tools: cloudflare
skillcdn:
  translations:
    ko:
      title: 매일 아침 팀에 보내는 어제의 숫자 (앱 DB 기준, 광고별)
      description: 운영 중인 웹 앱의 자체 데이터베이스에서 어제의 숫자를 읽어 매일 아침 팀에 보냅니다. 광고 소스, 캠페인, 광고별 세션 시작, 결제 시작, 결제 완료를 지난주 같은 요일과 비교합니다. "매일 아침 어제 숫자를 팀에 보내 줘", "마케터용 일일 리포트를 만들어 줘", "광고별 세션과 결제를 매일 보고 싶어", "메타가 보고한 구매와 우리 주문 수를 비교해 줘", "광고 관리자의 구매가 실제 주문보다 많은 이유가 뭐야"라고 할 때 쓰세요. cloudflare-new-app, stripe-payments, meta-ads-setup이 D1 데이터베이스에 남기는 테이블을 읽습니다. 운영자의 화면과 일일 요약은 cloudflare-admin-dashboard를, 플랫폼 수치로 광고를 조정하는 일은 meta-ads-setup을 쓰세요. 모든 쿼리는 운영 DB에 닿기 전에 스키마의 로컬 사본에서 인덱스만 타는지 확인하고, 집계는 다른 방법으로 한 번 더 세고, 플랫폼이 보고한 구매는 사이트 기록 옆에 비율로 놓고, 에이전트의 자체 일정으로 팀 채팅에 올립니다. 사용자가 고른 관리자 워커 경로가 아니면 앱은 아무것도 바꾸지 않고, 유료 서비스도 쓰지 않습니다.
---
# Yesterday's numbers every morning, from the app's own database

What goes in: a project in a checkout whose live database is Cloudflare D1, the people who will read the numbers, the hour and the chat they want them in, and read access to the database and to the ad platform's reports.
What comes out: each morning, one short message with the sessions started, the checkouts started and the orders paid the day before, by where the visit came from (ad platform, campaign and ad; other tagged links;
no tag), against the same weekday a week earlier, with the purchases the ad platform reports beside the purchases the site recorded and their ratio, and the day's rows as a file; and, once, the **report spec** in the project that lets every later morning run without this setup.
The database serves customers while it is read, so every statement is proven to stay on an index before it goes there, and the app's own records are the count: the platform's figures stand beside them, never in their place.

## How the user is involved

- **Questions:** one message after the inventory, written under "Inputs": who reads the report, where and at what hour; the business day's time zone where the project does not say it; the two read tokens where they are missing.
- **Checkpoints:** the plan, before anything is read live; the first report, before it is sent to anyone; the schedule, before it is set.
  One short message each, and one word continues.
- **Go-ahead:** when the user says to go ahead alone, the plan's report needs no answer.
  The first send to the chat and the schedule still wait: they put a message in front of other people every day.
- **Changes mid-run:** a change to what is counted (a definition, the zone, the lookback) re-enters at phase 2 and is proven again in phase 3 before the next live read; a change to the wording or the order of the message applies from the next morning; a new reader or channel is confirmed as a first send is.

## Requirements

| What | Used for |
|---|---|
| A checkout of the project with its migrations, its Cloudflare configuration (a Wrangler file, or the typed `cloudflare.config.ts`) and the records the pack's skills leave (`DEPLOY.md`, `docs/payments.md`, `docs/ads.md`) | The inventory: tables, columns, indexes, the database's name and id, the locales and markets |
| A shell with `sqlite3` | The local database the statements are proven on |
| A Cloudflare API token with D1 Read on the one account and nothing else, made as reads.md "The live route" says from the token page of [tokens.md](/engineering/docs/cloudflare/tokens.md), kept in `.cf-read-token`, apart from the deploy token. The project's `.gitignore` lists `.cf-token` alone: add `.cf-read-token` to it, as a shown one-line change, before the token is asked for | Every live statement |
| curl for D1's query endpoint, the default route; else Node.js for the project's CLI (`npx wrangler`, or `npx cf` on a typed project) | Sending the statements |
| The ad platform's read access: for Meta the employee system user's token, `ads_read` alone ([access.md](/engineering/docs/meta-marketing-api/access.md)), and the account mapping, where meta-ads-setup leaves them: `META_ADS_ACCESS_TOKEN` and `META_AD_ACCOUNT_IDS` in the project's local secrets file | The platform's purchases, names and spend per ad and day |
| A host that starts the agent at a set hour, and a chat the agent can post in | The morning run and its delivery |
| Python 3.9 or later (on Windows with `python -m pip install tzdata`) for [daily_numbers.example.py](scripts/daily_numbers.example.py): the statements, their request bodies, the checks and the fold; else Node.js writes the bodies, and the rest is done by hand from reads.md and [report.md](references/report.md) | Writing and checking the reads |

Check these before the first message.
Without a checkout with migrations, stop: the statements cannot be proven, and an unproven statement does not go to a live database.
Without the database token, give the steps of tokens.md for a token with D1 Read alone and wait.
Without the platform's token, say that the report will carry the site's side alone and the ratio will be missing, and go on if the user agrees.
Without a host that can start the agent, phases 1 to 4 still give the report once; phase 5 then says how the user asks for it each morning.

**Not yet run live.**
Written from a run on a made-up SQLite database with the platform's answer as a fixture, this skill has not yet run against a live D1, a real insights read or a chat send.
The first live run checks what reads.md "What the first live run confirms" lists, and its delivery says which held.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The project and its database | The checkout the agent is in; the database's name and id from the Cloudflare configuration (`database_name` and `database_id` in a Wrangler file, the `d1` binding's `id` in `cloudflare.config.ts`) |
| Readers, chat and hour | Asked: "Who reads the report, where should it arrive, and at what hour? For example the marketing channel at 09:00." |
| The business day's zone | The project's records (`DEPLOY.md`, the admin's configuration); else the ad account's zone; else asked: "Which time zone's midnight ends your day?" |
| The tokens | Asked with their steps when the files are missing; never pasted into the chat |
| Everything else | Derived and shown in the plan: the tables and columns, what each number counts, the comparison day, the lookback, the purchase action, the caps, the lines of the report, the schedule |

## Workflow

### Phase 1: Inventory

Read [reads.md](references/reads.md) before this phase; phases 2 to 4 follow it too.
Produces the **inventory**, from the checkout, of what reads.md "The inventory" lists: the session and order tables with their columns, times and indexes, the sent mark, the database, the locales, the markets and their ad accounts, and the admin Worker.
An app the pack's skills built has these under the names reads.md gives; another app is mapped column by column, and what it lacks is named with what the report then leaves out.

### Phase 2: Plan

Produces the **report spec**, `scripts/daily-numbers/spec.json` in the project, in the shape of [report-spec.example.json](assets/report-spec.example.json), with a copy of the example script beside it where Python is there.
The statements are written from the spec each time and kept nowhere.
Decide by reads.md "What each number counts" and "When no index serves", and by report.md "The message"; the lookback starts at seven days and the first report sets it.
Then stop: "Here is the plan.
**Counted:** sessions started, checkouts started and orders paid on <weekday> <day>, <zone> time, against <weekday> a week earlier, by <the lines>.
**Left out and said so:** orders completed at no charge, test orders, visitors who opted out of measurement (counted apart).
**Beside it:** the purchases <platform> reports for the same day and the last seven.
**Read with:** six statements a campaign with recent sessions, listed live each morning, each on an index, at most <cap> a morning and none expected over <rows> rows<; what no index serves and what I do instead>.
**Sent to:** <chat> at <hour> by <route>.
**Added to the project:** the spec<, the script> and `docs/daily-numbers.md`, committed as the project's agreement says.
Nothing is read live until you say OK."

### Phase 3: Proof

Produces the **proof**, at no cost and with no network.
In a scratch folder outside the repository, removed once the proof is reported, build a local SQLite database from the project's migrations applied in order, never from an export of the live one, and fill it with made-up rows that include the cases of reads.md "Rows the proof needs".
Write its `indexes` answer into the spec's `proven.indexes`: every index of the three tables with its `sql`.
For every statement: `EXPLAIN QUERY PLAN`, read as reads.md "Reading a plan" says.
Run the statements, fold them, and count the same day another way (every row read whole, each time converted to the business zone one by one), which only a local database permits; the two must agree line by line.
Report in a line: how many statements, that each is light, that the counts agree.
A statement that is not light is rewritten, not excused.

### Phase 4: The first report

Produces the **first report**.
Read report.md, and [d1.md](/engineering/docs/cloudflare/d1.md) "Reads on a live database", before this phase.
Compare the live indexes and migrations with the proof's lists, send one statement of each shape, a key's count before its other two, and check what each read against what it should (reads.md "The live route", "The first live statements"); then the rest, one at a time with a pause.
Set the lookback from the paid rows (reads.md "The statements").
Read the platform's side as report.md "The platform's side" says, fold, and show the message and the file to the user, with what looks off said first (an id with no name, a ratio far from one, a line that is all zeros).
Then stop: "This is what <chat> would receive each morning.
Send this one there now?"
The answer also settles the wording.

### Phase 5: Schedule

Produces the **schedule** and `docs/daily-numbers.md` in the project, as report.md "The schedule" says, which also chooses the route: the agent's own host, else the admin Worker's cron, else the user asking each morning.
Stop before setting it: "I will run this every day at <hour> <zone> and post it to <chat>, until you say stop.
Your OK now stands for every morning's send: I will not ask before each one.
Each morning costs about <the agent's usage of the first report's run, as the host shows it> and <n> rows read on D1, against the plan's allowance ([platform.md](/engineering/docs/cloudflare/platform.md) "Plans and what they include"); the platform's reports cost nothing.
OK?"

### Each morning

Produces the **day's report**, from the spec alone, as reads.md "Each morning's reads" says.
First set the next morning's wake where the host takes one wake at a time, so that a run that breaks does not end the schedule.
Phases 1 to 3 are not repeated unless the migrations the live database lists differ from the spec's list; then the proof runs again first, on those files read from the branch with the working tree untouched.

1. The day is yesterday in the spec's zone; the comparison day is seven calendar days before it.
2. Read the live indexes, the locales and the keys, then send the statements one at a time with the pause, each answer checked as it comes; what stops the run, and what is told to whom, is in reads.md.
   A statement that fails as overloaded is not sent again at once: send the readers one line that today's numbers wait, set a wake two hours on, and run the whole read once more then; a second failure goes to the user, and the day is skipped.
3. Read the platform's side.
   If an account's read fails, the site's side goes out with a line that says the platform could not be read.
4. Fold and check (report.md "The fold").
   A check that fails holds the report: the readers get the line that today's numbers wait, and the user gets the check that failed with its counts.
5. Send the message, with the rows as a file, and keep the day's numbers and what each statement read in the run folder the spec names, outside the project's repository, where the next morning finds them.

## Verdicts

| Result | Verdict |
|---|---|
| Every line of a plan is light as reads.md "Reading a plan" says | The statement may go live |
| Any other line, such as a `SCAN` of a table or a `SEARCH` whose parentheses stop before the range | Rewritten by reads.md "When no index serves"; never sent as it is |
| The fold and the other count agree on every line of the proof | Accepted |
| They differ | Found and fixed before any live read: the day's bounds, the statuses, the zero-amount rule and the lookback are the usual causes |
| An index of the three tables added, missing or changed on the live database | Stop before any statement; report it, and build the proof again from the migrations the live database lists |
| The first live statement of each shape reads about what it should | The rest follow |
| It reads far over that | Stop; the live planner chose otherwise. Report it, and do not try variants on the live database |
| A ratio far from one, an id with no name, a line of zeros | Sent as it is, with its reading from report.md; the report does not explain away what it cannot show |

## Hard rules

1. No statement reaches the live database unless one of its shape had its plan read on a local database built from the migrations the live one has, and statements go one at a time with a pause.
   The database is serving customers, and a heavy read fails their requests, not the report.
2. The report reads and changes nothing in the database.
   An index the reads lack is proposed to whoever keeps the app's code, as a migration of theirs, since a migration on a live database is their deploy.
   The admin Worker's route is the one change to the app's code, made only where the user picks it.
3. A value read from the database or the platform (a key, an id, a name) reaches a statement only as a parameter of the endpoint's body or inside a statement file, never on a shell line, and a URL only as an id of digits alone (an ad account's `act_` and digits).
   The keys come from links anyone can write; on a command line one would run as a command on the user's machine, beside their tokens.
4. No statement selects what a customer typed, received or can be known by: no email, no address, no content column, no stored IP.
   The message goes to a chat many people read; it carries counts and the ids of campaigns, ads and orders.
   Tag values are text any visitor can put in a link: they reach the chat with its markup removed and cut short, and the file with a formula's first character escaped.
5. The site's count and the platform's count are never added, averaged or replaced by one another, and a side not read is never shown as zero.
   They answer different questions, and the difference between them is the finding.
6. The first send to a chat, a new reader and the schedule each wait for the user's word.
   The schedule's OK names the chat, the hour and the report, and stands for each morning's send of it; a change to any of the three asks again.
7. The tokens are read-only, live in files the project's `.gitignore` lists before they are asked for, and appear in no message, saved answer, file of the repository or log; what a read sends and receives stays in the private run folder, Wrangler's and npm's logs included (reads.md "The live route"); the account mapping is read from its secrets file and written nowhere else.

## Terminology

| Term | Meaning |
|---|---|
| Business day | Midnight to midnight in the zone the business reports in; 23 or 25 hours long on the days the clocks change. |
| Session | The row the app writes when a visitor starts the thing it offers; where the visit's ad ids and tags are kept. |
| Checkout | An order row created at its price, whatever became of it, apart from orders completed at no charge. |
| Paid order | An order that reached a paid status, counted on the day it was paid, refunded later or not. |
| Key | A locale and a campaign id with sessions from the comparison day less the lookback to the day's end, or a locale's empty campaign id: what a statement names for the sessions index to serve it. |
| Lookback | How many days of sessions before the day are searched for the day's checkouts. |
| Ratio | The platform's reported purchases divided by the site's paid orders that carry that platform's ids, for the same days. |
| Report spec | The file in the project that holds the mapping, the definitions, the caps, the delivery and the lists the proof was made on, from which a morning runs. |
