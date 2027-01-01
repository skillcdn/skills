# Korea: what to look up

The topics of the law table for work done in Korea, with the provision that decides each and where it is read.
What a provision says here was read on 2026-12-30, in the text of law.go.kr or in a copy at casenote.kr whose date and act number matched it, unless the line says otherwise; read it again for the run ([law-table.md](law-table.md)).

## Where it is read

- `https://www.law.go.kr/법령/<name>` and `/법령/<name>/제N조` are the official text.
  A plain page reader gets the header alone (시행일, 법률 번호) and no article; a browser the agent drives, a headless one from a shell too, shows the text (2026-12).
  The address of an article opens the whole act there, and an article with a passed change stands twice, the later one marked `[시행일: ...]`: take the one [law-table.md](law-table.md) "Which version" names.
  `/법령/<name>/(<시행일>,<법률 번호>,<공포일>)`, three numbers as in `(20270101,21533,20260407)`, opens the version of a later day, and `https://www.law.go.kr/LSW/lsHstListR.do?lsId=<id>` lists every version, the coming ones too.
  `https://www.law.go.kr/LSW/lsRvsDocListP.do?lsId=<id>&chrClsCd=010202&lsRvsGubun=all` gives every amendment's text to a plain reader (`001872` is 근로기준법; its 시행령 has an id of its own, which such a reader did not find). An annex (별표) is a PDF linked there, and in a browser on the page of its own act: 별표 1 is the 시행령's.
- `https://casenote.kr/법령/<name>` carries the full text, spaces in the name written as underscores and a dot as U+00B7; a name without them can bring an old act in silence, so the header of the whole act is held against law.go.kr's.
  `/제N조` opens one article, whose header is that article's last amendment and not the act's; several decrees have the whole page alone.
  A coming version is at `?a=<법률 번호>&e=<시행일>&tab=history`, from the act's own list; ask for one page at a time, since a batch was refused (429).
- The yearly minimum wage: `https://www.minimumwage.go.kr/minWage/policy/decisionMain.do`.
- Guidelines and notices: `https://www.moel.go.kr`, by the address of a press release a search gives.

## Settle first

상시 근로자 수 (under 5, 5 to 9, 10 to 29, 30 or more; the daily average of the month before, part-timers counted, by 근로기준법 시행령 제7조의2), whether there is an end date, the hours a week, the place, the start date, and whether this is a first contract or the next one.
Most of what follows turns on the first.
Near a threshold, ask whether the representative or a registered officer is in the number the user gave: they are as a rule no 근로자, and which officer is one was not confirmed here.

Ask as well, where the request leaves it open: the start and end of a day with the break, the paid weekly holiday, what the wage is made of and whether it is before tax, the payday and how it is paid,
whether public holidays and annual leave are given where the law does not ask for them, the company's address and representative as registered, and what personal data is used beyond the contract (a photo, a staff list, a support program), who does the payroll, and whether staff data is kept with a service abroad.
The payday, the public holidays, the leave, and with the company's questions the personal data, the payroll and the service abroad may wait for the plan.

The plan settles, with a recommendation each, which a go-ahead does not take where it sets pay, hours or leave:
what an hour of overtime is paid at where 제56조 does not bind, since it changes the base pay; the pay period, a part month (the fixed overtime hours in it too), a payday that falls on a holiday, when overtime past the fixed hours is paid, and pay already received for days after the last one;
absence together with the paid weekly holiday, as one question, since "only the hours missed are taken off" and "paid for whoever worked the whole week" cannot both stand;
where leave is given without the law, on which day it arises and what becomes of unused days; and by when a probation is decided.

## The papers

| Paper | When | Holds |
|---|---|---|
| 근로계약서 | Always | The terms, by the rows below |
| 개인정보 처리 안내와 동의서 | Always the notice; a consent only for what needs one | What is processed without consent and on which ground, apart from what is consented to, item by item |
| 비밀유지 서약서 | Asked for, or the work touches secrets | What is secret, how it is used, returned and for how long |
| 인사기록카드 | Asked for | What the 근로자 명부 needs and what the person fills in; never 주민등록번호 or an account number |

One contract with the confidentiality in it serves a small employer as well: the user chooses.

## The rows

| Topic | Provision | What it decides |
|---|---|---|
| Terms in writing | 근로기준법 제17조, 시행령 제8조 | Wage items, how they are worked out and paid, contracted hours, holidays and annual leave go into a paper handed over (an electronic one counts); the place, the work and what 취업규칙 would cover are stated. Again whenever they change |
| Fixed term, part time | 기간제 및 단시간근로자 보호 등에 관한 법률 (기간제법) 제3조, 제4조, 제17조, 시행령 제2조, 별표 1 | From five employees up: six things in writing (term, hours and breaks, wage, holidays and leave, place and work, and for part time the days and the hours of each); past two years, counted from the day of joining over every contract, no fixed term. Under five the two years do not bind: "Under five employees" below (official text, 2027-01-01) |
| Leaving in a term, working on after it | 민법 제661조, 제662조 | Within a term either side may end it for a compelling reason (부득이한 사유), and whoever caused that by fault owes the loss; no number of days' notice stands there. Whoever works on after the end unopposed goes on by the same terms (read in the copy) |
| Under five employees | 근로기준법 시행령 별표 1 | Which articles bind the employer: read the annex itself, below |
| Minimum wage | 최저임금법 제5조, 제6조 제4항, 시행령 제3조, the year's notice | 10,700 won an hour in 2027 (2,236,300 a month of 209 hours), 10,320 in 2026 (official page). Ten percent less only for a contract of a year or more, in the first three months of probation, and never for simple labor. Meal money (식대) paid each month counts in full since 2024 (부칙 제2조), and as pay fixed for the regular work into the ordinary wage (근로기준법 시행령 제6조): the helper's `--month` includes it, and the table shows it apart from the base |
| Overtime | 제50조, 제53조, 제56조 | 12 hours a week over 40, half again as much pay; neither binds under five, where the rate is agreed (`--premium` of the helper) |
| Fixed overtime pay | 고용노동부 포괄임금 지도 지침 (2026-04-09, read in full; the PDF is linked from `https://www.moel.go.kr/news/enews/report/enewsView.do?news_seq=19208`) | Agreed allowance by allowance, base pay and each one apart; the difference is paid when the real hours come to more, and the whole sum is owed when they come to less. One sum for everything (정액급제), or for all allowances together (정액수당제), is not accepted |
| Breaks, weekly rest | 제54조, 제55조 제1항 | One paid day a week for whoever worked the contracted days |
| Public holidays | 제55조 제2항, 관공서의 공휴일에 관한 규정, 노동절 제정에 관한 법률 | Paid from five employees up; one that falls on an unpaid Saturday need not be (법제처 22-0145, `https://www.law.go.kr/expcInfoP.do?expcSeq=333539`, which speaks of a day with no duty to work): the paper says that the month's pay stays the same. 노동절 is a paid holiday by an act of its own, and since 2026 a public holiday too, as 제헌절 is |
| Annual leave | 제60조 | From five up: 15 days after a year of 80 percent, one a month before it. An act already passed changes leave from 2027-06-10 |
| Paying the wage | 제43조, 제48조 | In money, to the person, whole, once a month on a fixed day; a statement each time. What is taken from it needs a law or a true agreement; pay given too much may be set off soon after, told beforehand with its amount (대법원 2007다90760, read in the copy, on a miscalculation and not on absence) |
| Fines and fixed damages | 제20조, 제114조 제1호 | No sum for breach may be set in advance, at any size of employer: a fine of up to 5,000,000 won |
| Dismissal | 제23조, 제26조, 제27조, 민법 제660조 | Thirty days' notice or pay, but not within the first three months of service, so a probation of three months is decided before they are full; just cause and a written reason only from five up; without a term, 민법 제660조 for the rest |
| Settling at the end | 근로기준법 제36조 | Wages and everything else owed, within 14 days |
| Retirement pay | 근로자퇴직급여 보장법 제4조, 제9조 | From one year at 15 hours a week or more, within 14 days, into the person's 개인형퇴직연금 account |
| Secrets | 부정경쟁방지법 제2조 제2호, 제14조의2 | A secret is what is kept as one; up to five times the loss for a deliberate taking. Parts change on 2027-03-16. Customers' personal data is never told on, with no end to it (개인정보 보호법 제59조), so a term of years leaves it out |
| Works and inventions | 저작권법 제9조, 발명진흥법 제10조, 제15조 | A work made on duty and published in the company's name is the company's; a clause that takes inventions made off duty is void; fair compensation is owed for those on duty |
| Personal data | 개인정보 보호법 제15조, 제17조, 제22조, 제23조, 제24조의2, 제28조의8 | Below |
| Hiring notices | 채용절차의 공정화에 관한 법률 (채용절차법) 제3조, 제4조 | From 30 employees: no worse than the advertisement without good reason |
| Work rules | 근로기준법 제93조 | From ten employees: written and filed; the contract is held against them |
| Keeping | 근로기준법 제42조, 시행령 제20조, 제22조, 제27조 | The contract and the register, three years from the end of the work; 제20조 and 제27조 list what the register and the wage ledger hold, and so what the notice names |
| Electronic signature | 전자서명법 제3조, 전자문서 및 전자거래 기본법 (전자문서법) 제4조, 제4조의2, 제5조 | Not refused for being electronic, and as good as a signature by hand where the parties agreed to it: the papers say so in a line |

## Under five employees

By 별표 1 as read in the official PDF (개정 2026-12-07), these of the provisions a contract meets bind an employer of four or fewer, beside the general ones (제1조 to 제13조) and what protects the young, mothers and the injured: 제15조, 제17조, 제20조, 제23조 제2항, 제26조, 제35조 to 제45조, 제47조 to 제49조, 제54조, 제55조 제1항, 제63조.
Not in the list: 제23조 제1항 (just cause), 제27조, 제50조, 제53조, 제55조 제2항, 제56조, 제60조, and the chapter on harassment at work (제76조의2, 제76조의3).
기간제법 has an annex of its own, 별표 1 of its 시행령 (the official PDF, read 2027-01-01): it leaves out 제4조, so the two years do not bind, and keeps of 제17조 the term, breaks, wage, holidays, place and work; 근로기준법 제17조 asks for the hours at any size.
The contract may still give what the law does not ask for (annual leave, public holidays, half again for overtime): then it is agreed, and owed.
So the plan asks which of them the employer gives, and the clause is written as the employer's promise, with no article cited as if it applied.
Say what changes when a fifth person joins: the rows whose `applies` turns to `yes`.

## Personal data

- No consent is needed for what a law requires or what the contract cannot be made or carried out without (제15조 제1항 제2호, 제4호): the notice lists these, with the ground, apart from the consents (제22조 제3항).
- Each other purpose has its own consent, with its purpose, items, period, and the right to refuse with what refusing leads to (제15조 제2항, 제22조).
  What refusing leads to is told as it is: no loss of the job where there is none.
  On paper the period and the other weighty points stand out, in bold (제22조 제2항, 시행령 제17조 제3항; the notice that says how was not read).
- Sensitive data, a fingerprint or a face among them, needs a separate one (제23조); another way is offered to whoever refuses.
- 주민등록번호 is processed only where a law asks for it, and consent does not make it lawful (제24조의2): no paper of the set has a place for it, and the payroll filing takes it by its own way.
  Which law covers which filing was not confirmed.
  Ask whether the numbers, and what is held of dependants for the year-end tax settlement, lie on the same service abroad, and advise that they do not.
- Storage abroad (제28조의8), as with an office suite's servers: what the contract needs goes without a consent where the notice itself, or the posted policy, tells the items, the country, when and how, the recipient's name and contact, the purpose and period, and how to refuse with what follows (제1항 제3호, 제2항).
  What is held by consent takes a separate consent for it (제1호), one for each such item, since the person may refuse one of them.
  The facts are the service's own, read on its pages, and the user confirms who their contract is with: with an office suite the company differs by the kind of account, a paid one or a free one, so ask which.
  How far 제3호 reaches what is held under a law's duty (the register, the wage ledger) is not plain from its text: say so with the plan.
  Where a service names no single country or address for questions, the notice gives the countries and the contact page it publishes.
- Giving data to a third party: 제17조.
- Handing payroll to an outside firm (제26조) and destroying what is no longer needed (제21조) are duties the act sets: read them for what the notice must say, and promise no more in the paper.
  The contract with the firm, and its name shown on the company's site or posted at the office, are the company's to do: said at the delivery.
- A photo, a personal phone for the staff list, an emergency contact, a certificate for a support program: ask the user which they really use, and leave the rest out.
  An emergency contact is someone else's data: the employee's line says that the company may hold one and for what, the name and number are handed over apart where the set has no personnel card, and the employee tells that person.

## Duties the paper need not repeat

[clauses.md](clauses.md) "What the company promises" is applied here to, among others:

- Harassment: looking into a report and acting on it is the employer's duty by law, 직장 내 괴롭힘 from five employees up (근로기준법 제76조의3, outside 별표 1) and 직장 내 성희롱 at every workplace the act applies to (남녀고용평등법 제3조, 제14조; the decree's exceptions in its 제2조 were not read).
  A sentence that the company investigates and takes measures adds a promise and no protection.
- Data: a notice by email for each processor abroad, the name of each recipient before each disclosure, a new consent each time.
- Leave, statements of pay, insurance and safety "under the act": the terms 제17조 asks for stay, the rest is the act's.

## What the company does beside the papers

Said at the delivery, those that apply; the provisions were read in the official text on 2027-01-01, the one on the payroll firm on 2026-12-30, and who is left out of an insurance by age, hours or size was not read:

- A copy of the contract handed over (근로기준법 제17조 제2항).
- A wage statement with each pay, which gives the hours of overtime where the pay depends on them (제48조 제2항, 시행령 제27조의2 제5호), and a wage ledger, which may leave the hours out under five employees (제48조 제1항, 시행령 제27조 제1항, 제3항).
- The contract with the payroll firm, and its name posted (개인정보 보호법 제26조).
- The four social insurances: the pension (국민연금법 제21조 제1항), health within 14 days of joining (국민건강보험법 제8조 제2항), employment insurance (고용보험법 제15조 제1항);
  the business registers for employment and industrial accident insurance within 14 days of its start, and then reports each new employee by the 15th of the next month (고용산재보험료징수법 제11조 제1항, 제16조의10 제3항).
- The income tax kept back from the pay, paid in by the 10th of the next month, or twice a year where the decree lets a small employer (소득세법 제127조 제1항 제4호, 제128조); the yearly tax filings were not read.
- From ten employees, the work rules written and filed (근로기준법 제93조).

## Asked for, and not possible as asked

| Asked | Why not | What can be done |
|---|---|---|
| Damages fixed in advance, a multiple of the wage, a fine for leaving early | 제20조, at any size | The loss really caused by intent or gross negligence, claimed as it is proved; the handover, the return and the confidentiality written plainly |
| One sum that "includes all overtime" | The 2026 guideline; 제17조 and 제48조 ask for the items | Base pay and an allowance for a stated number of hours, the excess paid: `scripts/korean_wage.py` works out the split |
| A wage under the minimum for a probation | Outside the conditions of 최저임금법 제5조 | The full minimum, or ninety percent within them |
| No working for a competitor, with nothing paid for it | No act fixes the limits; courts weigh the interest, the period, the place, the work and what was paid (not confirmed in a ruling this time) | Confidentiality and return of materials; a short, paid and narrow restriction for a named interest, read by a professional |
| Every invention of the person is the company's | 발명진흥법 제10조 제3항 | Inventions on duty, with the compensation of 제15조 |
| A guarantor's signature by email | 민법 제428조의2: a guarantee in electronic form is void | Leave the guarantor out, or sign that paper by hand |

## The next contract with the same person

- The day of joining stays, and service counts from it, for leave, retirement pay and, from five employees up, the two years of a fixed term; the new terms start on their own day.
  Where the two years fill during the new term or at its end, the plan says so.
- The new contract replaces the earlier one from that day, named by its date; wages and leave earned before are settled by the earlier one.
  The monthly leave of the first year lapses when that year ends (제60조 제7항), often near the day the new term starts: say it with the plan, so that what is left is used.
- No probation, and no clause on how the person was hired: they work here already.
- What was agreed for good (confidentiality, works) is said to cover the time since joining.
- The papers whose terms did not change (the pledge, the consents) stay in force: make them again only where something changed.
  Ask whether they were given at hiring: a notice that never was is made now, even where the user asked for the contract alone.
  Where a consent is asked now for data already held, say what a refusal means for it: it is deleted, or taken off the service it covers.

## Wording that is this country's

`numbering` is `article` (제1조), sentences end in 한다, the parties are 회사 and 직원 or 갑 and 을 as the user's earlier contract had them, and a date is 2027년 3월 2일.
The heading 근로계약서 and the terms of the act (소정근로시간, 주휴일, 연차 유급휴가) are kept as the act has them.
