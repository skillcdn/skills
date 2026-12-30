---
name: html-employment-contract-from-terms
description: "Makes employment papers (a contract or an offer letter, a confidentiality agreement, consents, a personnel card) as PDFs from the terms, by the law in force where the person works: Korea, a US state. Use when a user says \"make the employment contract for our new hire\", \"renew this contract with next year's salary\", \"draft an offer letter and confidentiality agreement for our new hire in Texas\", \"write an NDA for our employees\" or \"is this clause in our employment contract still allowed\". Reads each provision at its source that day and shows a law table with how each was read, plans every clause with its ground, asks for what nobody decided, refuses what the law does not allow with what can be done instead, has a reader who saw nothing else check the drafts, and renders the final papers. Signatures by email are email-document-signing's. Not for judging a dismissal, a lawsuit, payroll or translating a contract, and not legal advice. Nothing is spent."
license: MIT
compatibility: Needs a web search or page reader, and a shell with Python 3 and a Chromium-family browser for the PDF (the helper uses Playwright from Python with the Chrome or Edge already installed); without them the papers are delivered as HTML to print. Works in any agent that can write files and run a shell.
metadata:
  author: skillcdn
  version: "1.0"
  tools: browser
skillcdn:
  translations:
    ko:
      title: 조건으로 만드는 근로계약서와 딸린 문서
      description: 정해진 조건으로 근로계약서(미국은 오퍼 레터), 비밀유지 서약서, 개인정보 동의서, 인사기록카드를 일하는 곳의 현행 법에 맞춰 PDF로 만듭니다. 한국과 미국(텍사스, 캘리포니아)을 다룹니다. "새로 들어오는 분 근로계약서 만들어 줘", "내년 연봉으로 재계약서 뽑아 줘", "텍사스 직원에게 줄 오퍼 레터랑 비밀유지 계약서 써 줘", "비밀유지 서약서 만들어 줘", "우리 계약서 이 조항 지금도 괜찮아?"라고 할 때 쓰세요. 법 조문을 그날 원문으로 확인해 확인 수준과 함께 표로 보여 드리고, 조항마다 근거를 붙이고, 정하지 않은 것은 지어내지 않고 묻습니다. 법이 허용하지 않는 요구는 까닭과 대안을 말하고, 처음 보는 눈으로 다시 읽힌 뒤 최종본을 드립니다. 이메일로 서명을 받는 일은 email-document-signing의 몫입니다. 해고가 정당한지의 판단, 소송 서류, 급여 계산, 계약서 번역에는 쓰지 않으며 법률 자문이 아닙니다. 비용은 들지 않습니다.
---
# Employment papers from the terms, by the law of the place

The terms of a job go in (who, what work, where, from when, for how much), with an earlier contract where there is one.
Out come a law table, a plan that gives each clause its ground, and the papers that place uses as final PDFs: in Korea a contract with its privacy notice and consents, a pledge and a personnel card as asked; in the United States an offer letter and a confidentiality and invention assignment agreement.
A filled-in form is wrong the day a law changes or the job is somewhere else, so this skill keeps no form and carries the way there.

## How the user is involved

- **Questions:** one message at the start, and the run waits for it, for what the request and the records leave open of the frame and the terms: "Under which name and address does the company sign, and who signs for it, with which title?
  Who is the person, by name, where will they work (country, state, city; at an office or from home), and from which day?
  How many people does the company employ, part-timers counted, and is this person among them?
  Is this a first contract, or the next one with someone who works for you already, and may I see the earlier one, or an offer already sent?
  What will they do, in three or four parts?
  What is the pay, per year, month or hour, what is in it, and on which day is it paid?
  Which hours and days, which leave, a trial period or an end date?
  What must stay secret, in three or four kinds?
  Will the papers be signed by hand or by email, and on which day?"
  The place's page adds what its law asks for.
  Only the open ones are asked, here with no recommendation, since a term is never filled with what is usual; "not decided" is an answer, and stays open until the plan.
  A wish the law may not allow is named here in a line, with what the place's page says of it and that it will be read again; with a next contract, so is such a clause of the earlier one, beside what was understood of the terms that go on.
- **Checkpoints:** two.
  The plan (phase 4): the law table, the clauses, what to decide with a recommendation each, what cannot be done as asked with what can.
  The preview (phase 6): the drafts, what the review found, the procedures to confirm, and the person's own details and consents still to be asked.
- **Go-ahead:** when the user says to go ahead alone, the plan's recommendations stand and the preview is not waited for.
  A missing term, a personal detail and a consent are still asked, and what the law does not allow stays out.
- **Changes mid-run:** a changed place or number of employees re-enters at the law table; a changed term at the plan; a word at the draft.
  "Too much explanation" or "too many duties" is applied to every paper, not to the sentence named.

## Requirements

| What | Used for |
|---|---|
| A web search and a page reader, better a browser the agent drives | Reading each provision at its source; several governments' law sites show a plain reader no text, and the place's page says which and what to read there |
| A shell with Python 3, Playwright in it, and Chrome or Edge | `scripts/render.py` numbers the clauses, holds each against the law table and prints the PDFs; [document-file.md](references/document-file.md) "Running it" says what to do without them |
| A way to start a fresh agent | The reader of phase 6 |
| The organization's records | The company's name, address, registration and representative, earlier contracts, the house style: read first where they exist |

Check before the first message (`render.py --browser-check` tries the browser), and say what is missing with what differs because of it.
Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The frame: the place of work, the employer and its number of employees, whose side the papers are written for, a first contract or the next, a term or none, signing by hand or electronically | The request, the records, else asked. The papers are the employer's unless the user is the person hired |
| The terms: work, pay and its parts, hours, start, trial period, leave, benefits, what is to be kept secret | The user's word. An offer already sent or a job post is held against them, and a difference is shown |
| The earlier contract | Asked for with a next contract: which terms go on, in which words, and what it promised. Its clauses go through the plan like new ones |
| The person's own details and consents | The person, through the user, in phase 7. Not needed before |
| The papers wanted | The place's page says which set is usual; the user's wish decides |
| Everything else | Derived and shown at the plan: exempt or not (United States), the set, the clauses, their order, the file names (`<year> <name> <paper>`), the folder (the person's or the hiring folder in the records; where there are none, one folder for this hire, named in the delivery) |

## Workflow

Personal details, pay and drafts stay in the folder the user keeps such papers in and in the run's folder, a scratch folder of its own: a page reader, a search or a page asked for a provision is never told whose contract it is.

Two requests take a part of the way:

- "Is this clause still allowed": phase 1 for the frame, phase 3 for what the clause touches, phase 4 step 2; the message gives each clause's verdict, its row with how it was read, and words that would hold, and no paper is made unless asked.
- The user is the person hired: phases 1 to 3, then the employer's draft goes through phase 4 step 2 and the reading of phase 6; delivered is a list by clause of what it means for them, what the law does not allow and what to ask to have changed.

### Phase 1: Frame

Produces the **frame**, in a few lines.
Settle it from the request, the records and the earlier contract.
Read the page of the place, which says what to ask for there: [korea.md](references/korea.md), or [us-federal.md](references/us-federal.md) with [us-texas.md](references/us-texas.md) or [us-california.md](references/us-california.md), and no other.
Where the request names no place, take the likeliest from its language and the records, read that page, and let the place be the first question.
Then ask for what is missing in the one message, terms included, and wait for the answer.
A country or a state the skill has no page for is taken on as [law-table.md](references/law-table.md) "A place with no page here" says, and said now.

### Phase 2: Terms

Produces the **terms list**: each term, its value, and who gave it (the user, the offer, the earlier contract).
A value nobody gave stays open under its name; a value two sources give differently is asked.

### Phase 3: The law table

Produces **`law.json`** and its printed table.
Read [law-table.md](references/law-table.md) before this phase.
Look up each topic of the place's page, today, in the version law-table.md "Which version" names, and write a row for each, those that do not apply included.
Say how each was read, no better than it was.

### Phase 4: The plan

Produces the **clause plan**.
Read [clauses.md](references/clauses.md) before this phase.

1. For each paper of the set, the clauses in order, each with what it does, its ground, what goes wrong without it, and what is to decide: a page in the run's folder, in a form the user opens; the message names the clauses.
2. Hold each wish of the user and each clause of the earlier contract against the table.
   One the law does not allow is not reworded until it passes: say the provision, what it would lead to, and what can be done for the same purpose.
3. Checkpoint, one message, what needs the user first: what was refused and what stands in its place; **what to decide**, each with a recommendation; the terms as they were understood; the set, with the clauses of each paper by name; the law table's file, the rows that decide something, those below `copy` and the count by how they were read; the house style that will be used.
   "OK" takes the recommendations.
   What has none (a term still open, which personal data the company really uses) stands apart as questions, and the drafts wait for those answers.

### Phase 5: Draft

Produces the **document files** and the drafts, in the run's folder.
Read [document-file.md](references/document-file.md) before this phase.
Turn each `if` row that the user's answers settled into `yes` or `no` first.
Write each paper as clauses.md says, with each clause's `basis`, each reference as a mark and each open value as `[?name]`, and render the set with `--law`, `--draft` and `--png`.
The helper's lines on what no clause cites and on what rests on a summary go to the review.

### Phase 6: Review, and the preview

Produces the **review list** and the corrected drafts.
Read [review.md](references/review.md) before this phase.
Go through your own pass, then give the rendered drafts to a fresh reader with its brief; fix what both found and render again.

Checkpoint, the preview, in the order in which the user needs it:

1. the drafts, by path or attached;
2. each open mark and what else needs an answer, numbered;
3. the sentences that tell someone to do something, to confirm that the company works that way;
4. the company's promises that stayed out or could still come out, a line each with the reason, to decide;
5. the questions of phase 7, ready to send on;
6. what the review changed in the meaning; the rows below `copy`, and those that were read and do not plainly cover the case. Its whole list is a page in the run's folder.

### Phase 7: The person's own part

Produces the filled **details and consents**.
Through the user, ask the person for what the papers need and no more: the name as they sign it, an address or a contact where a paper carries one, and an answer to each consent and each choice the papers give them, with the text it stands in.
The name they sign with stands in the papers; the one they are called by, in the greeting alone.
For signatures by email, also settle:

- the address each signer signs from: theirs alone, and for someone hired not one an earlier employer keeps;
- the date the papers carry: a day on which all can reply, since a changed date is a new paper; where no one day fits the set they carry none, and the certificate gives the times;
- each paper's document number, by the organization's own scheme, else by the signing skill's, written as `number` before the final render.

Write what they answered and nothing else; no answer is an open value, and a consent refused is `false` and changes nothing it need not.
On paper, the consents and the blanks may be left for the person's own hand.

### Phase 8: Final papers

Produces the **final PDFs**.
Render without `--draft`, look at every page as a picture (a paper to be signed by email whose number is still open is called ready for signing, not final, and is rendered once more with it), and copy the PDFs into the person's folder.
The employer's own working papers (the document files, the law table as `law.json` and PDF, the review's list) go into a folder of their own inside it, never handed over with the rest; a file already there is not written over without the user's word.
Deliver, first what the user does next: the papers, by path; how many are printed or what goes out, who signs each and in which order (whoever commits the employer first).
Then what to hand over beside them and what the company does itself, by the place's page; what the user decided and what was derived; what was not confirmed, and what was changed after the last fresh reading; when the papers need another look (a law already passed, a number of employees at which the law changes, the end of a term).
Where a day on which laws often start, such as 1 January, lies between the reading and the signing, offer to read those rows once more.
Say in this message what hard rule 9 asks.

For signatures by email, [email-document-signing](/operations/skills/email-document-signing/SKILL.md) takes the PDFs with their numbers, each signer's name, role and address, and which of them marked consents in a paper.
There the employer's responsible person replies first: with a signature, and on a paper only the employee signs, with an approval. Say so.
After the last reply it gives the times: write them as `signed` into a copy of the document file and render the filled copy it asks for.

## Verdicts

Read before the preview and before the delivery.

| Result | Verdict |
|---|---|
| Each clause stands on a row that applies here or on the parties' agreement; what must be written is written; the amounts come out; the fresh reader's five lines are the terms | Accept |
| A clause rests on a row read in a summary or not at all | Read it at another source. Failing that, no figure stands on it, and its wording stays only on the user's word, named in the delivery as unconfirmed |
| A sentence explains, persuades or tells a story; a list of duties runs on; a table cell carries a remark | Redo the sentence in every paper |
| A sentence only promises what the law already asks of the company, or more | Take it out, or leave it on the user's word ([clauses.md](references/clauses.md) "What the company promises") |
| A clause of another place, or of an earlier contract with no ground today | Take it out, and say so |
| A value the user did not give stands in a paper as if they had | Redo from the terms list; ask |
| The fresh reader understood a term otherwise than it was agreed | Redo the clause, whichever of the two is right |

## Hard rules

1. A provision and its date come from its source, read for this run.
   What could not be read is said to be unconfirmed, and a search summary is never called the original: the user signs on the strength of the table.
2. The law of one country or state is not carried into another's papers.
   When the place changes, the table is made again before any clause is touched.
3. No term, personal detail or consent is made up or chosen beforehand.
4. A paper holds what was agreed, and no reasons, calculations, commentary on the law or sentiment: each invites a dispute over what it means.
5. Duties, grounds and kinds are three or four groups and a general phrase, not everything that comes to mind.
6. What the law does not allow is refused with its reason and an alternative, never hidden in softer words: a void clause protects nobody and can cost the employer the rest.
7. No paper has a place for a number the law keeps for its own forms (a resident registration number, a Social Security number) or for a bank account.
8. The paper takes the organization's form, black and gray, with no seal, signature or official word drawn by the run.
9. That this is no legal advice, and whether a professional read it, is said once at the delivery and never in the paper.

## Terminology

- **Law table**: the rows of the law for this employer and this person, each with its source, its date, and how it was read.
- **Ground** (`basis`): the rows a clause stands on, or the parties' own agreement.
- **How a row was read**: `original`, `copy` (the full text on another site), `summary`, `unconfirmed`.
- **Set**: the papers one hire gets; **next contract**: one with someone who works there already.
- **Exempt**: in the United States, outside the overtime rules, by salary and duties together.
- **Filled copy**: the signed paper rendered again with names and times in its signature fields.
