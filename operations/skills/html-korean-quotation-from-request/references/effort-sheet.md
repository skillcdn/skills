# The effort sheet (산출내역서): a detail sheet with each line's role and M/M

A customer who holds a quotation sometimes asks what stands behind its price: a more detailed quote, the M/M (투입 공수, person-months), "the cost basis".
Often someone on their side must review the purchase, as when a contractor passes part of its own job on and has that outsourcing judged against doing the work itself.
What answers it is the quotation that was sent, as the cover sheet, with a detail sheet titled 산출내역서 behind it: every line of the cover and the lines that make it up, each with its quantity, unit, unit price and amount, and beside every amount the role that does the work and its M/M.

Read this page before phase 1 when the request asks for M/M, effort or the cost behind a price.
It holds what is asked, what the sheet shows and never shows, what the preview adds, and the reasons with where each was read, so that a run does not research the form again.

## What is asked

In the one question message, and only for what the person has not said:

- **The effort.**
  "For the 산출내역서 I need, for each line, the role that does the work and its M/M in all, for the line's whole quantity and not per unit: <the lines with their amounts>.
  If you have one total M/M or one price per M/M instead, tell me that and I will divide it over the lines by their amounts; I still need each line's role."
  A role or an M/M is never estimated, from the amount, from a published wage or from an earlier job: it says how the organization staffs its work, and the reviewer sets it against the work period.
  Where the person named the roles but not their lines, the question may offer a line for each role for them to confirm; nothing goes on the sheet until they do.
- **What the customer asked to see**, where the request as the person brings it does not say: "Did they ask for M/M alone, or did they say which kinds of cost to show or leave out?"
  Where they ruled a kind in or out, the sheet follows them; where they said nothing, it shows the work that makes up the cover's items and nothing more.
- **A free response to defects after delivery** (하자보증, which a customer or the person may call 무상 유지보수), where one is spoken of and its period, its starting day or its scope is not on the quote that was sent: "From which day and for how long does the 하자보증 run, and what does it cover?"
  It is a term on the cover, named and worded as [form-notes.md](form-notes.md) "하자보증, not 유지보수" says.

With a go-ahead and no M/M, the question is still asked: the sheet cannot be made without it.
Where the person gives no figure after it, per line, in all or per M/M, the sheet is not made: say so in one line and offer the cover as sent, and never estimate an M/M to fill it, since it would be the organization's staffing stated on nobody's word.

## The plan

- **The cover is the quote that was sent.**
  Read it as [sources.md](sources.md) "The same quote again" says: the recipient, the items, the prices and the terms are its own, the terms word for word even where one calls a free response to defects 유지보수 ([form-notes.md](form-notes.md) "하자보증, not 유지보수"), the date is today's.
  Write `layout: split` and `detailSheet: effort`; put each item's unit price and amount as sent in its `unitPrice` and `amount` and the sent total in `total`, so that the helper stops when the lines under an item no longer come to the line the customer holds.
  Where no quote was sent yet, the cover is the quote this run makes, by the skill's own rules.
- **The lines under an item** are the parts it was priced from: the sent quote's own details where it had them.
  An item sent as one line stays one row, with its own role and M/M, unless the person gives its parts with their prices.
  A row carries one role, never two joined in one string, so that each M/M stands against one kind of work.
  An item sent as one line that two roles work on is not split by the agent, which would invent the parts' prices: the person is asked, "<item> was sent as one line of <amount>.
  Which parts make it up, with the price of each, so that each part has one role?
  They must come to <amount>."
  Until they give them, the sheet is not made.
- **M/M from a total.**
  With one total M/M (or one price per M/M) and the person's word to divide it: the price per M/M is the supply total divided by the total M/M, a line's M/M is its amount divided by that price, to two decimals, and what rounding leaves goes to the line with the largest amount.
  Given a price per M/M, the total M/M is the supply total divided by it, to two decimals.
  Only lines priced above zero are divided over, and where a discount line stands, the supply total here is their sum.
  Put the total in `totalMm`.
  The preview lists every M/M worked out this way, the total too.
  - A figure the person gives before it is asked is that word: they gave it for the sheet.
    A figure given as approximate (정도, 쯤, about) is stated in the plan as the exact total that will be used, for the person to confirm or correct, since the sheet prints it exactly.
  - A line that comes to 0.00 M/M is given no value to pass the helper: the person is asked for that line's M/M, or whether it merges into another line, since an M/M is theirs to state.
- **Effort that belongs to no line** (managing the project, meetings with the customer) is inside the lines' M/M.
  Where the person gives it as a figure of its own, spread it over the lines by their amounts and say so at the preview.
- **What crosses, and what stays internal.**
  The role and the M/M cross on the person's word, since the customer asked for them.
  Who the people are, what they are paid, the margin, the tools, where the data comes from, how the work is done and why the price is what it is stay internal, here as on any quotation; the plan names what was held back.

## What the sheet shows, and what it never shows

| Rule | Why |
|---|---|
| An item's row is the cover's row: the same quantity, unit, unit price and amount. The lines under it add up to it, and every row has an amount | The reviewer ticks each amount of the cover against this sheet. A sheet of roles, M/M and amounts with no quantity or unit price gives them nothing to tick, and leaves the cover priced per unit and the sheet not |
| M/M is the total for the row's whole quantity, under the header 총 투입 공수. Never M/M per unit | Beside a quantity and a unit price, an M/M under a header such as 투입 인력 reads as M/M per unit. The SW사업 대가산정 가이드 closes its effort tables in 총 투입공수 (below) |
| No working out of a cost: no monthly wage column, no 직접인건비, 제경비 or 기술료, no section on the basis of the figures, no price per M/M, no ratio to published rates | Comparing is the reviewer's work. A benchmark the supplier chose and the reviewer does not use becomes the thing argued about; and those rates price other kinds of job (below) |
| No row without an amount: no row for project management, none for a free warranty or maintenance marked as included | Such a row answers nothing the reviewer adds up. Management is inside the lines' M/M; a free response to defects is the term 하자보증 on the cover, with its period, its starting day and its scope |
| No note under the table, except the one the helper writes where the cover's amount includes VAT: that this sheet's amounts are before tax | A note that says again what the cover or the table's header says (that M/M is a total, that defects are fixed free as the terms say) is read twice and adds nothing |
| Nothing of how the work is done: no tool, no source of data, no procedure, no reason for a low price such as assets reused | The customer asked what effort the price buys, not how the organization makes it; the rest is its know-how |

## The quote file and the page

The keys are in [quote-spec.md](quote-spec.md): `detailSheet`, `totalMm`, and `role` and `mm` on every line with a price of its own.
Example: [quote-effort.example.json](../assets/quote-effort.example.json), the quote of the other example a week later.

- **In the file.**
  An item with details has no `role` of its own; an `mm` stated beside its details is checked against their sum, as its `unitPrice` and `amount` are against their prices.
  The sheet has neither a 규격 nor a 비고 column: on an item they are drawn on the cover alone, and on a detail the helper stops.
  The helper also stops at a line with no role or no M/M, and at a `totalMm` the lines do not come to.
- **On the page,** where it differs from the detail sheet of quote-spec.md "Markup and style", for a reviewer and for writing the HTML by hand.
  The title 산출내역서, its letters 4 mm apart; on the cover, 산출 내역은 을지 참조 in the caption.
  수 신 and 견적일자 in one row, 건 명 under them.
  The caption 세부 내역과 투입 공수, with 단위 : 원, M/M.
  A header of two rows: NO, 품명 / 세부 작업, 수 량, 단 위, 단 가 and 금 액, each over both rows, then 총 투입 공수 over 직 무 and M/M.
  Widths of 9 mm, the rest, 10, 11, 19, 22, 20 and 12 mm, in a table laid out by its content (`table-layout: auto`), so that a longer figure widens its own column.
  Type of 9.3 pt, the roles 8.6 pt, M/M with two decimals.
- **The rows.**
  An item's row is the cover's line again, in bold: its quantity, unit, unit price and amount, the sum of its lines' M/M, and its role where it has no lines.
  Its lines follow, indented, and no subtotal.
  One closing row: 합 계 over the first five columns, the supply total, an empty cell, the total M/M.
  Where the cover's amount includes VAT, one line under the table in 8.5 pt, `※ 금액은 공급가액(부가가치세 별도).`, and nothing else there.

## What the preview adds

For the person alone; none of it goes on the sheet.

- **The M/M by role,** which the helper prints, and what it means over the work period: a role's M/M divided by the months of the period is the people it takes at full time (1.2 M/M over four months is one person at 30 percent).
  The period runs from the start the person names to the 납기; where neither is stated, give the totals and say that the period decides how they read.
  The person judges whether headcount, months and share explain each figure beside the same people's other work in those months: a share that passes the whole of a person with that other work cannot be defended in a review.
- **The price per M/M the sheet implies,** the supply total divided by the total M/M, and the same figure of an earlier 산출내역서 to this customer where the records hold one, since the reviewer may set the two side by side.
  With the total fixed, fewer won per M/M means more M/M to explain within the period.
  The average wages by role that 한국소프트웨어산업협회 publishes for SW기술자, which the guide below applies to 직접인건비, may serve this talk with the person; they never go on the sheet.
- **To decide before sending:** each M/M that was divided from a total, with the line it stands on.

The preview proposes no question to put to the customer about their review.
The sheet answers what was asked.

## Verdicts

Read with the skill's own, before the preview and before the delivery.

| Result | Verdict |
|---|---|
| Each item's row equals the cover's; every row has an amount, and every priced line a role and an M/M; the header reads 총 투입 공수; under the table nothing, or the helper's one line on VAT | Accept |
| A name or a description takes a line more than on the cover, or a role wraps at its space | Accept: the name column is narrower here, and the words are the ones the customer holds |
| A rate, a cost worked out, a comparison, a row with no amount, a note of the agent's, M/M per unit, or a word on how the work is done | Redo from the rules above |

## What the sheet is not

| The customer or the person asks for | Then |
|---|---|
| Headcount, period and utilisation as columns (투입인원, 투입기간, 투입률) | The sheet has no such columns. Give the person the preview's figures by role, and ask whether the sheet with M/M answers the customer or which columns they will agree with them. Nothing with other columns is made on the skill's own word |
| A cost statement (원가계산서: 직접인건비, 제경비, 기술료), as a public tender asks | Another document, which this skill does not make. Say so, and never fold its figures into the 을지 |
| A discount, a line priced below zero | It has no role and no M/M, and the helper leaves it out of the M/M sums. Ask the person how the customer is to see it before writing the sheet |
| M/M for a line that is no work of the organization's (goods, a licence passed on) | The sheet gives every line a role and an M/M and has no place for such a line. Name the line and ask the person how the customer wants it shown before writing an M/M for it |

## Why the sheet is as it is

What was read, and where, so that each can be found again.
A later edition of the guide may number its tables otherwise.

- **Cover and detail.**
  A 갑지 carries the total, the quote's conditions, its validity, its date and the parties, and the 내역서 behind it the specification, quantity, unit and the material and labour cost of each trade: so Seoul's guidance for home-repair quotes lists a construction quote's sheets (서울시 집수리닷컴, "견적서 작성 방법", 2018; read 2026-12).
  It speaks of construction, not of services.
  That the lines under an item add up to the item's row on the cover is this form's own rule, inferred from what the two sheets are for; no source read states it.
- **M/M as a total.**
  The SW사업 대가산정 가이드 (한국소프트웨어산업협회, the 2024-05 edition) lays effort out as work, role, headcount, months, utilisation and M/M, and closes the table in "총 투입공수 (투입인원 x 투입기간 x 투입률)": its 표 4-22 on page 214, an example for operating a system, where one 응용SW개발자 for 12 months at 50 percent is 6 M/M.
  Nowhere in that edition is M/M given per unit of a deliverable (its text searched, 2026-12).
  The sheet borrows the header and the total, not the headcount, month and utilisation columns.
- **No rates.**
  In the same guide's 표 1-4 on page 16, the method that adds 제경비 (144 to 154 percent of 직접인건비) and 기술료 (20 to 40 percent of the two) prices planning (ISP, ISMP, security consulting), operation and security monitoring; software development is priced by function points, with a profit within 25 percent of the development cost.
  The guide is written for public bodies working out what an SW project should cost (its section 1.2).
  An M/M column on a supplier's quote borrows the guide's way of writing effort and is not a costing by it, so its rates have no place on the sheet.
- **The name.**
  A public engineering service's 산출내역서 is a cost statement: 직접인건비 by grade and period, then 제경비, 기술료 and VAT (one published example read, of a city's planning service, 2026-12).
  That is the document of the same name this sheet is not: shaped after it, a quotation's detail sheet argues the price where the customer asked for the effort.
- **하자보증 as a term.**
  A form site's guide to IT service quotes says to write the period and the scope of free defect handling after delivery, and not to fold maintenance, a paid service, into the development line (비즈폼, IT 용역 견적서 guide; one source, read 2026-12).
