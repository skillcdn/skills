---
name: sql-customer-lookup-reply
description: Looks a customer up in a live web app's own database from their email and drafts the reply for the operator to send, with what they bought, entered and got, and which ad brought them. Use when a user says "look this customer up and draft the reply", "this customer wants a refund, check what they bought", "they say the result is not what the ad promised", "answer this support email" or "this customer wants their account deleted". Reads the tables cloudflare-new-app, stripe-payments and meta-ads-setup leave, or another app's SQL tables; screens to search and refund orders are cloudflare-admin-dashboard, the day's numbers by ad cloudflare-d1-daily-numbers-report, and store reviews have no skill yet. Reads by light indexed statements one at a time, turns ad ids into names and copy, reports to the operator, asks the conclusion, tone and what not to say before drafting, makes a deletion its own step under a set rule, and removes the customer's material at the end. Nothing is spent.
license: MIT
compatibility: Needs read access to the app's live database (for Cloudflare D1 an API token with D1 Read; for another database a read-only role) and a shell with its client. A checkout of the app's code helps to read what columns mean and to check plans locally; without one the schema is read from the database. Naming the ads needs the ad platform's read-only token; without it the report gives the ids. A deletion needs write access for that step, or the operator runs the statements.
metadata:
  author: skillcdn
  version: "1.5"
  tools: sql
skillcdn:
  translations:
    ko:
      title: 고객 조회와 답장 초안 (앱 DB 기준)
      description: 운영 중인 웹 앱의 자체 데이터베이스에서 고객을 이메일로 찾아, 무엇을 사고 무엇을 넣고 무엇을 받았는지, 어떤 광고로 왔는지 읽고, 운영자가 보낼 답장 초안을 씁니다. "이 고객 찾아보고 답장 초안 써 줘", "환불해 달라는데 뭘 샀는지 확인해 줘", "광고랑 결과가 다르다는데 확인해 줘", "이 문의 메일에 답장 써 줘", "탈퇴하고 자료를 지워 달래"라고 할 때 쓰세요. cloudflare-new-app, stripe-payments, meta-ads-setup이 남기는 테이블이나 다른 앱의 SQL 테이블을 읽습니다. 주문을 찾고 환불하는 화면은 cloudflare-admin-dashboard, 광고별 하루 숫자는 cloudflare-d1-daily-numbers-report이고, 스토어 리뷰 답글은 아직 스킬이 없습니다. 인덱스를 타는 가벼운 쿼리로 하나씩 읽고, 광고 id를 이름과 문구로 바꾸고, 운영자에게 먼저 알린 뒤 결론, 말투, 말하지 않을 것을 물은 다음 초안을 쓰고, 삭제는 정해진 기준에 따라 따로 하고, 끝나면 고객 자료를 지웁니다. 비용은 들지 않습니다.
---
# A customer looked up, and the reply drafted for the operator

What goes in: a customer's message as the operator has it (a screenshot of their mail, a forwarded mail, pasted text) and what the operator wants to know about it.
What comes out: a short report to the operator, the finding in its first line; a reply ready to paste and send, from the subject to the sign-off, in the customer's language, concluded and worded as the operator chose;
where the customer asked for their data to be deleted or changed, that change made as a step of its own under the operator's rule, and where a result proved wrong, the right one put in its place; and, once per app, the **lookup map** the next case starts from.

## How the user is involved

- **Questions:** the customer's address, or the time and amount of the payment, when the message holds neither, and that time and amount too when a payment does not show; read access, when it is missing, with the database and its account where there is no checkout; and at the report, three answers in one message: the conclusion, the tone, what not to say (phase 4 has the words).
  An answer the request already gives, or a standing answer kept with the map, is stated and not asked.
  Once per app, with the first case's three answers: whether this operator wants the report before each reply, or the finished reply alone (phase 4).
- **Checkpoints:** the report with the three questions, before any draft; the change plan with its row counts, before the first write, only where the customer asked for a change or a result is to be corrected; the draft, which the operator sends or corrects.
  One short message each.
- **Go-ahead:** "go ahead alone" ends the wait at the report only where all three answers are already given.
  The change plan always waits, and the reply is never sent by the agent: the operator sends it.
- **Changes mid-run:** a correction of the draft re-enters phase 6 and holds for the rest of the case, and is kept with the map as a standing answer when the operator says it holds for every case of its kind; a new question about the customer re-enters phase 3 at the same pace; a changed conclusion re-enters phase 4's answers, then the draft.

## Requirements

| What | Used for |
|---|---|
| The customer's message, as the operator has it | The address, what they ask, their language |
| Read access to the live database by a route of [lookups.md](references/lookups.md) "The read route": for D1 a token that reads alone, never the deploy token | Every read of the customer's records |
| A shell with the database's client (for D1 `curl` and `jq`) and `sqlite3` | The reads, and each statement's plan on a local copy |
| Optional: a checkout of the app's code with its migrations | What a column means, the indexes, the local copy; without it the schema is read from the database |
| A search of the payment provider, at its dashboard or through its API (lookups.md); optional where the message has an address and no payment is missing | A guest's order, where no index serves the orders' address; the order of a message that holds only a payment's notice, by time and amount |
| Optional: the ad platform's read-only token (for Meta `ads_read`), one per business whose ads may have brought the customer, as lookups.md "The secrets" says | The names and the copy of the ad that brought them |
| Only for a change: write access for that step (for D1 a token with D1 Edit), or the operator running the statements | A deletion or a correction the customer asked for, or a corrected result |

Check these before the first message.
Without read access, give the steps for it and wait; the report cannot be made from the message alone.
Without the ad token, lookups.md says what the report gives instead.

**Run live in part.**
On a live app its reads by D1's query endpoint, the search for a guest's order at Stripe by time and amount, the reply after the three answers, a few deletions under the operator's rule and one corrected result have held (2026-12).
Not yet run live: the search at Stripe by address, the read of an ad's copy and the check of stored objects, tested against local stand-ins alone; another database than D1 and the restricted Stripe key, not tested at all.
The first run of one of them says in its report whether it held.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rules take this form here: the operator's three answers are asked at phase 4; the customer's material lives in the case folder of phase 1 alone, reaches the operator alone (the report and the draft by direct message or as a case-folder file, never on a board, a task or a shared channel) and is removed at phase 7 with every copy the case made (hard rule 6 has the one exception).

## Inputs

| Input | Source |
|---|---|
| The customer's message | Given; read for the address, the ask, the language and the dates it names |
| Their address | The message; else, where it holds no payment's notice, asked: "The message shows a name but not the address it came from. Which email address did they write from? The app finds people by address, and the name on a mail is often not the account's." |
| The payment's time and amount, where there is no address or a payment does not show | A card's or a wallet's notice in the message; else, where the operator has no address to give or the address finds no such payment, asked: "When was the payment, to the minute if the notice shows it, and for how much? With both I can find it at the payment provider." |
| What the operator wants to know | The request ("did they buy the wrong one", "where did they come from"); else what the customer asks |
| The three answers | Asked at phase 4, unless the request or a standing answer gives them |
| Everything else | Derived and shown in the report: the tables, the statements, the operator's zone for every time, the reply's language (the customer's) |

## Workflow

### Phase 1: The case

Produces the **case** and the **case folder**: a scratch folder outside any repository, made private (`mktemp -d`, or `mkdir -m 700`), that holds the message, every result read, the drafts and every tool's log (lookups.md "Values, files and logs").
Read from the message: the address it came from; the name it is signed with, which is not a key; what they ask for, in their words, and what they do not ask for; their language; the dates and products they name; from a card's or a wallet's notice, the time with its zone, the amount and the currency.
A request to delete or change their data marks phase 5 for this case.

### Phase 2: The map

Read [lookups.md](references/lookups.md) before this phase; phase 3 follows it too.
Produces the **lookup map**, once per app, in the shape of [lookup-map.example.json](assets/lookup-map.example.json), as lookups.md "The map" says: each role's table, keys, index and plan, every table with a column that leads to the person, what the values mean, the standing answers and the change rules.
A map that exists is read and its tables compared with the migrations, or with the schema read again; a table changed since is mapped again.
Keep it outside the case folder where the next case finds it: in the agent's own notes for this app where it keeps them, else in a file the report names for the operator to keep.
It holds none of a customer's material.

### Phase 3: The lookup

Produces the **findings**, in the case folder, by lookups.md; one statement at a time, at its pace.

1. **The person:** the address in the members, and in the orders where an index serves it (else through the payment provider, as lookups.md says);
   with no address, or a payment they made and do not see, the payment by its time and amount at the provider, and only then the order by its key (lookups.md "A payment with no address, or one the app does not show"); the member of every order found and that member's orders; their other account where the customer says something is gone or an order's member is not the address's.
2. **What they did:** each order's usage record and its messages; with two orders, what differs between them and how much of each was used, side by side.
3. **How they came**, where the question needs it (an ad they cite, a result they say differs from the ad): the ad ids turned into names and copy.
4. **Whether the result is right**, where the customer says it is wrong: the app's own calculation is checked against a source that is not the app's before any conclusion (lookups.md "A result the customer says is wrong").
5. **What the operator will ask next:** what a refund of this order would take back or reduce, by the map; whether the agent can do what the customer asks, and how: a change to the app's data is phase 5, and a refund or a cancellation is the operator's, made where they make them.

Every time is said in the operator's zone.
What the records show beyond the question that bears on the decision (the buyer appears to be under age; the product did something wrong) goes into the findings too.

### Phase 4: The report and the three answers

Produces the **report** and the operator's **answers**.
The report, in the operator's language and short: the first line is the finding in one sentence; under it, how they came (the ad, its campaign and the words it said; another link;
nothing tagged), what they entered, what they received and how much they used, the money (paid after any discount, status, refunded, an active subscription), what a refund would take back, whether the agent can do the action and how, and what bears on the decision unasked.
A defect of the product is offered to be filed for whoever keeps the app, with none of the customer's material.
Whether to refund or grant is the operator's; the report says what each choice would do, and the suggestions below follow the findings and the app's published policy where it has one.
Where the standing answers say this operator wants the finished reply alone and hold all three answers for this kind of case, the report is not sent on its own: its first line comes with the draft at phase 6.
A finding those answers did not foresee (the product at fault, money that went astray, a buyer who appears under age) brings the report back.
Otherwise stop: "Before I draft the reply, three answers.
**Conclusion:** grant <what they asked>, refuse, or comfort only?
I suggest <one, and why>.
For a refund: how much, and is it done, or yours to do after the reply?
**Tone:** explain, ask for their understanding, or apologize?
I suggest <one>.
**Not to say:** the reply will not say that we read their records or their conversations unless you want it to.
Anything else to leave out, such as the policy, the law, or a refund they did not ask for?"
A message with two complaints (a payment and a result) takes a conclusion for each.
A plain yes takes all the suggestions; an answer that gives some of the three leaves the rest open, asked at the next stop.
The first time for an app, add: "From the next case on, do you want this report before each reply, or the finished reply alone wherever the answers you have given cover it?"

### Phase 5: A change the customer asked for

Only where the customer asked for their data to be deleted or changed, or a result is wrong by phase 3 or by the operator's own word, and the operator's conclusion grants it.
A corrected result goes by changes.md "A corrected result", which has its own plan and its own stop; the rest of this phase is a deletion's and a correction's of their data.
Read [changes.md](references/changes.md) before this phase.
Produces the **change record**: the rule the operator set for this kind of change, or set now when there is none; the plan over every table changes.md finds, statement by statement in its order, each with the rows it will change counted now, and the references and triggers it reads;
one that reaches a kept table stops the plan there; stored objects are checked and listed for the operator to delete.
Then stop: "This changes the live database and cannot be undone. <Each account it reaches, how it is tied to the requester, how they were confirmed.> <Per table: rows, deleted or unlinked; each table no key reaches, and each delete that reads a whole table, for you to decide;
per store: the objects found or not, for you to delete at the dashboard afterwards.> <What is kept, why, for how long.> <The opt-out, where the rule has one.> OK?"
Then one statement at a time, each one's changed rows checked against its count; an error stops everything.

### Phase 6: The reply

Produces the **reply draft**, by the three answers: a subject, a greeting, the body and the sign-off the operator gave or a standing answer holds (else a placeholder the message points out), ready to paste, in the customer's language, with its meaning in the operator's language under it where the two differ.
It answers what the customer asked and raises nothing they did not; it says what the records showed only where the answers chose to; where the operator chose comfort it does not explain the product's workings;
it states no amount, date or consequence (when the money arrives, what access ends) the operator did not give, and a refund as done only once they say it is; after a change it says what was deleted (stored files once the operator confirms) and what was kept, with why and how long as the answers chose, and after a corrected result what is right now, once the operator has seen the page;
an order the app's keeper mends is called open only once the app shows it so.
Then stop: "Here is the reply to send from the address they wrote to.
Send it as it is, or tell me what to change.
Tell me once it is sent, and I will remove the case's files."
The operator sends it.

### Phase 7: Close

Produces the **case log**, once the operator says the reply is sent or the case is closed.
Remove every copy the case made: the case folder, with the results, drafts and tools' logs in it; the direct messages that carried the report and the draft, deleted where the messenger lets the agent, else named for the operator; anything saved elsewhere (a download, an export).
The one thing that stays, where the operator said yes to it, is the old row of a corrected result, in the folder changes.md names, until its day: the log gives the day, and the operator gets the folder's path where the agent cannot come back to remove it.
Name the operator's own copies (the screenshot they saved, the mail) for them to remove, and say plainly that the host's transcript of this session keeps what the agent read, for the host's own retention.
The log, a few lines where the agent records its work (the task it took, its own record; else the closing message), says what was done: the kind of case, the tables read, the conclusion chosen, the rows changed by table, a defect filed.
It carries no address, name, birth date, id or word of the customer's.
A defect the operator agreed to is filed where the app's work is tracked, with the inputs that trigger it described in general or made up.

## Verdicts

| Result | Verdict |
|---|---|
| A draft whose conclusion, tone or omissions were not given | Not shown; the three questions first |
| A draft that raises what the customer did not ask (a refund, a policy), or states an amount, a date or a consequence the operator did not give | Redone without it |
| A draft that says their records or conversation were read, not chosen by the operator | Redone without it |
| A draft that explains the product's workings where the operator chose comfort | Redone as comfort alone |
| A draft that cites the policy or the law where the operator asked for understanding | Redone without them, in a kinder register |
| A draft in the operator's language to a customer who wrote in another | Redone in theirs, with the meaning beside it |
| A draft ready to paste, in the answers, leaving out what the operator named | Shown; the operator sends it |
| An order found by time and amount alone, with a second paid one that fits | Not the customer's until something tells the two apart (lookups.md); none is reported as theirs |
| "No money reached us", with the attempt not matched by its id | Not said; the report says what was looked for |
| A complaint that the result is wrong, and the result not checked against another source | No conclusion suggested; checked first, or said to be unchecked |
| A statement whose plan scans a table, or searches an index without the key | Not sent; rewritten, or the route changed (lookups.md); in a change plan, a line no key reaches, or a delete that scans a table referencing it, for the operator (changes.md) |
| A read whose own duration passes about two seconds | Reading stops; the report says what was found and what was not |
| A change statement that errors, or whose changed rows differ from its count | Everything stops; the operator is told which statement did what |
| A change plan with a cascade, a trigger or a reference that reaches a kept table | Stopped there; the operator decides |

After a second redo of one draft, ask the three answers again in one message rather than guess a third time.

## Hard rules

1. No draft before the three answers: the conclusion, the tone, what not to say.
   A reply drafted on the agent's guess of them was written three times in one case.
2. The reply does not tell the customer that their records, inputs or conversations were read, unless the operator chose to say it.
   What was looked up is told to the operator; what the customer is told of it is the operator's choice.
3. The reply raises nothing the customer did not: a refund they did not ask for, a policy, a law, unless the operator chose it.
   What a reply offers, the operator owes.
4. Read only, by a key, one statement at a time with a pause, and stop at a slow one.
   A wide read once failed customers' pages while it ran.
5. A change to a customer's data is a step of its own, under a rule the operator set, counted before and checked statement by statement; a corrected result, one row whose old state is kept, needs no rule, only the yes to that row.
   A deletion cannot be undone, and a statement that changes more rows than were counted has reached someone else.
6. The customer's material stays in the private case folder, with every tool's log, and is removed at the close, but for a corrected result's old row the operator said yes to keeping; the log says what was done, never who it was for.
   The customer gave it to have their case answered.
7. No value the case read (the customer's words, a row's field, a stored key, an id in a service's answer) goes onto a shell line or into a program's arguments, which any account of the machine lists: a program reads it from a file, into a body, a parameter or, once checked, a URL (lookups.md).
   Only the app's ids (account, database, bucket, namespace) are typed.
   An address may hold `$(…)`; an ad column, whatever a landing URL carried.
8. Every token and key lives in the one folder of lookups.md "The secrets", made before the first is asked for, but the app's ads token it names; each goes from its file into the request (a header on curl's standard input, never on its command line, or the command's environment), never printed, put in a URL or saved in the case folder.

## Terminology

| Term | Meaning |
|---|---|
| Operator | The person who answers the app's customers and sends the reply; usually the one who asked for the lookup. |
| Case | One customer's message and everything done to answer it. |
| Case folder | The scratch folder of one case, the only place its customer's material is kept, removed at the close but for hard rule 6's one exception. |
| Lookup map | The record of where an app keeps each role, by which index each is read and what its values mean; it holds no customer's data. |
| Usage record | The row of what a person started in the app (a session, an item, a document): what they entered, what it produced, how they came, how far they used it. |
| Light read | A statement whose plan searches an index by a key, or reads a row by its primary key. |
| Standing answer | An answer to one of the three questions that the operator said holds for every case of a kind, or how they want to hear (the report first, or the finished reply alone), kept with the map. |
| The three answers | The conclusion (grant, with the amount for a refund; refuse; comfort only), the tone (explain, ask understanding, apologize) and what the reply leaves unsaid. |
