---
name: html-korean-quotation-from-request
description: Makes a Korean quotation (a price quote, an estimate) as an A4 PDF from a customer's request, on one page or as a cover sheet with a detail sheet, with VAT shown separately or included. Use when a user says "make the quote for this request", "write a quotation from this customer's mail", "a quote with a cover sheet and a detail sheet", "print it with VAT included as well", "move our spreadsheet quote to a PDF form" or "the customer wants the M/M (person-months) behind the quote we sent". A tax invoice, a transaction statement and a public tender's cost statement are other documents, which no skill of this pack makes; the minutes of a meeting are html-meeting-minutes-from-notes. Takes a line for each thing the customer asked to have priced, named as they or an earlier quote named it, asks for a price, a term or an M/M nobody stated and never invents one, recomputes every amount, renders a fixed grayscale form, looks at every page and delivers one version with what to decide before sending. Nothing is spent.
license: MIT
compatibility: Needs a shell with Python 3 and a Chromium-family browser the agent can drive for the PDF (the helper script uses Playwright from Python with the Chrome or Edge already installed); without them the amounts are still checked and the HTML delivered, and the user prints the PDF. Works in any agent that can write files and run a shell.
metadata:
  author: skillcdn
  version: "1.2"
  tools: browser
skillcdn:
  translations:
    ko:
      title: 고객 요청으로 만드는 한국 견적서 A4 PDF
      description: 고객이 보낸 요청으로 한국 견적서를 A4 PDF로 만듭니다. 한 장으로, 또는 갑지와 을지로, 부가세 별도나 포함으로 냅니다. "이 건 견적서 만들어 줘", "고객이 보낸 요청 메일로 견적 내 줘", "갑지 을지로 견적서 만들어 줘", "견적서 부가세 포함으로도 하나 뽑아 줘", "엑셀 견적서를 PDF 양식으로 바꿔 줘", "보낸 견적서에 외주 평가용 M/M 산출 근거를 붙여 줘"라고 할 때 쓰세요. 세금계산서, 거래명세서, 공공 입찰용 원가계산서는 다른 문서이고 이 팩에는 그 스킬이 없습니다. 회의록은 html-meeting-minutes-from-notes의 몫입니다. 고객이 값을 물은 항목마다 한 줄을 두고 고객이나 이전 견적서가 부른 이름을 그대로 쓰며, 아무도 정하지 않은 단가와 조건, M/M은 지어내지 않고 묻습니다. 금액을 모두 다시 계산하고 무채색 양식으로 렌더링해, 쪽마다 확인한 뒤 보낼 한 벌과 보내기 전에 정할 것을 드립니다. 비용은 들지 않습니다.
---
# A Korean quotation as an A4 PDF, from a customer's request

A customer's request goes in (a mail, a message, a list of what they want priced), with what the organization holds: its supplier details, an earlier quote to that customer, a price list, and the prices and terms its person decides.
Out come one quote file (JSON), one self-contained HTML file and one A4 PDF printed from it, on one page or as a cover sheet (갑지) with a detail sheet (을지), in the customer's folder, with a list of what the person still decides before it is sent.
Where the customer asks for the effort behind a quote they hold, the detail sheet is an effort sheet (산출내역서), with each line's role and M/M.
A Korean quotation (견적서) has no statutory form, so an old spreadsheet is copied forward with its blank rows, its 규격 column where nothing has one and its tax on every line.
This skill's form keeps what the receiver reads: who quotes to whom, for what, how much and on which VAT basis, the lines in units they recognize, and the terms.
The form is fixed and is the run's reference, so none is asked for; an earlier quote gives names and terms, never its layout.
Nothing is spent.

## How the user is involved

- **Questions:** one message, in the user's language, only for what nothing at hand answers: the request, when there is nothing to price; a unit price ("What is the unit price of <line>, per <unit>, before tax?"); the recipient company;
  for an effort sheet, each line's role and M/M; and once per organization the supplier block ("For the supplier block I need your business registration number, trade name, representative's name, address, a phone number and an email.
  A logo and a seal image are optional.
  Tell me too if the business does not charge VAT at 10 percent (a tax-exempt business, a simplified taxpayer).
  I will keep them in <the path of supplier.json> for the next quote.").
  The house-style question, where it is open, goes with this message, or with the preview when nothing else is asked.
  Everything else is derived and stated.
- **Checkpoint:** one, the preview, after the render: the page pictures, the amounts, what was derived, and what to decide before sending.
  "OK" delivers the quote as shown: it confirms what the preview listed as taken from the request, the earlier quote or the price list, keeps the choices named there (the VAT basis, the last day of validity, the seal) and, where the house-style question went with the preview, the usual set.
  Where two versions were shown, the user names the one to send.
- **Go-ahead:** when the user says to go ahead alone, the preview stop is skipped.
  What the request or the earlier quote stated stays in and the delivery lists it as resting on them, with everything else to decide; no price or term is invented to close the list, and sending stays the user's.
- **Changes mid-run:** every correction goes into the quote file, and the whole quote is rendered and looked at again.
  A request to trim the form re-enters at the composition rules for the whole form, not for the line named; a changed term changes the terms alone; the detail sheet is dropped or added by `layout`, and its kind set by `detailSheet`; a choice of one version sets `vat` to it and removes the other's files, and the files kept carry no version in their name.

## Requirements

| What | Used for |
|---|---|
| A shell with Python 3, and Playwright in it for the PDF | The helper `scripts/render.py` in this directory checks the amounts and the house style, renders the quote file to HTML, measures the pages and prints the PDF. It runs with a Python that has Playwright (`python3 -c "import playwright"` answers); [tool-notes.md](references/tool-notes.md) "The Python" says where one is looked for and what is said before an install. Without Playwright the helper still checks and writes the HTML. |
| A Chromium-family browser the agent can drive | Measuring the pages and printing A4 with backgrounds on. The helper launches the Chrome or Edge already installed; `python render.py --browser-check` proves the launch. Another route to the same PDF is in [rendering-html.md](/docs/browser/rendering-html.md) "PDF at a declared page size" and [headless.md](/docs/browser/headless.md) "Playwright from Python" (a browser download is asked first). Without one, deliver the HTML and say the PDF is printed from the browser's print dialog at A4, with no margins and background graphics on. |
| The organization's records | The supplier record, the logo and the seal image, earlier quotes to this customer, a price list, the customer's folder, the house style: read where they exist, never asked for first. Look next to the request, in the customer's folder, in the folder that holds the customers' folders, in the organization's company and brand folders, and on the page or board it keeps for this customer where it has one. |

Check before the first message that a Python has Playwright and that Chrome or Edge is installed, so that the message can say what is missing; that check is of presence alone, and the launch is proven in phase 3.
Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

What stays internal, in a quotation: the organization's costs, hours and margin (an effort sheet shows each line's role and M/M on the user's word, and no more), the lowest price it would take, its price list, what another customer paid, and its remarks about this customer.
None of it enters a name, a description or a term; the plan lists what was held back, and phase 5 records it.

## Inputs

| Input | Source |
|---|---|
| The request | What the customer sent, as the user brings it. It stays as it is. |
| An earlier quote, a price list | The records, or the user. Read [sources.md](references/sources.md) before phase 1 when there is one, or when a quote that was sent is asked for again; and [effort-sheet.md](references/effort-sheet.md) when the customer asks for the M/M, the effort or the cost behind a price. |
| The lines | One item for each thing the customer asked to have priced, in their order, with the quantity and the counter (단위) the request or the user gives, else the price list's (its price is per that unit), else the earlier quote's; a price given for the whole of a thing is a lump, 1 식, and a counter is asked for only where a price per unit comes with none. A name is the one the earlier quote used where the same work was quoted before, word for word, so that the customer can set the two side by side; else the customer's own words for it. Where the user and the request differ on a quantity, the user's is written and the difference listed at the preview. |
| Prices | The user's word, or the organization's price list. They are taken as before tax unless the user or the list says otherwise, and the preview says so. An earlier quote's price for the same work is a proposal, used and listed for confirmation at the preview, except where the same quote is made again ([sources.md](references/sources.md) "The same quote again"). A price with no source is asked for, never estimated. |
| The supplier record | The organization's records, in whatever shape they hold it. Found in another shape, or asked once as above, it is written as `supplier.json` in the organization's company or brand folder, or, where it has neither, in the folder that holds the customers' folders, never inside one customer's folder, so that the next quote finds it. |
| The recipient | The customer's company name as the request's signature or the records give it; the person who asked, with the title they sign with, as the attention line. |
| Date and validity | Today. The validity is the one period the form supplies, since an offer with no last day stays open: thirty days, unless the user or the organization's earlier quotes show another. Its last day is named at the preview as the user's to change. |
| Terms | Delivery (납기), payment (결제 조건), warranty and the like: the user's word, or what the request and the earlier quote state, written as they state it and listed for confirmation at the preview. A date or an event the request says a thing is needed by is such a statement: it is written as 납기 for the item it names, in the request's words, with the year where the request leaves it out. An occasion the request only mentions (an opening next month) is no term. None is ever supplied by default. 하자보증 has rules of its own below the table. |
| House style | Found, asked once and kept as [house-style.md](/docs/writing/house-style.md) says. An organization with neither a handbook nor a brand folder keeps the answer in a notes file beside the supplier record, `house-style.md`. |
| Everything else | Derived by the composition rules, written per quote-spec.md, and stated at the preview: the layout, the VAT basis, the columns, the file name, the folder (the customer's, in the organization's records; beside the request when it has none). |

More on a row, by its first cell:

- **Terms**: a free response to defects after delivery is the term 하자보증, not 유지보수, which reads as a paid service, on a new quote and in a term asked to be revised; a quote made again keeps its sent terms word for word and asks before relabelling one.
  Where the customer's contract has such a clause, the term takes its name, period and starting day, the scope is the user's, and a clause that differs from the user's word, a scope nobody gave, or a 하자보증 spoken of without its period or starting day, is asked in the one message ([form-notes.md](references/form-notes.md) "하자보증, not 유지보수").

## Workflow

### Phase 1: Read the request and plan the quote

Produces the **plan**.
Read the request whole, then the earlier quote, the price list and the records.
Set the items with their names, quantities, units and prices by the composition rules, and sort what the user said into what the customer reads and what stays internal.
Ask, in one message, for what is missing (a price, the recipient, the supplier block), and wait for the answer; a term nobody stated is not asked here, since the preview lists it, except the 하자보증 cases the Terms row names.
Then say the plan in a few lines and go on without waiting: the items with their amounts, the layout, the VAT basis, the terms, and what was held back as internal.

### Phase 2: Write the quote file

Produces the **quote file**, in the customer's folder.
Read [quote-spec.md](references/quote-spec.md) before this phase, and write the file as it says, within the house style.
Put a total the user stated in `total`, so that the helper checks the lines against it.
Write the supplier record the first time, with nothing that was not given or found.

### Phase 3: Render and check

Produces the **render**.
Read [tool-notes.md](references/tool-notes.md) before this phase.
The run has a folder of its own in the host's scratch or temporary space, outside the organization's records, with a `draft` folder in it for every render, so that no draft and no picture is written where the quotes are kept.
The helper is run from where it is when this skill is on disk; through SkillCDN, read `scripts/render.py` to its end at its path and save it whole in the run's folder.
Run it with the Python that has Playwright, after `--browser-check` once (an exit of 1 there: tool-notes.md "The browser launch"):

```
python render.py <quote.json> --out <draft folder> --png
```

It prints the amounts it worked out and the quote amount in words, then writes `<file>.html`, `<file>.pdf` and a picture of each page (`<file>-preview.png`, or `-preview-1.png` and on).
Its exit says what to do:

| Exit | Meaning | Then |
|---|---|---|
| 0 | Checked, rendered, every page fits | Phase 4 |
| 1 | An amount in the file differs from the helper's own, a key or a file is missing, or a string is outside the house style; nothing was written | Fix the quote file at the path it names. Where the difference is in what the user said (a total that the lines do not come to), ask which is right |
| 2 | A wrong command line; the usage was printed and nothing written | Run it as above |
| 3 | Written, but a page is over by the millimetres it says | The composition rules: a one-page quote becomes `split`. The files are not for delivery |
| 4 | The HTML alone was written: no Playwright, or no browser that starts, so no page was measured | The Requirements' other routes; say that the pages were not measured |

### Phase 4: Look, and show the preview

Open every page picture and fix through the quote file until the verdicts hold.
Then show the preview (checkpoint): the pictures, attached or by path; the quote amount with its VAT basis, the supply total and the tax; what was derived (the names and descriptions taken from the request or the earlier quote, the layout, the date, the file name and folder); what of an earlier quote's form is gone, and why; and **what to decide before sending**:

- each price and term taken from the request or the earlier quote and not from the user's own word, and each figure read from a picture; the prices of a price list in one line, with the list's file and its tax basis;
- that the prices were taken as before tax, and the VAT basis where the request did not say, with both totals;
- 납기 and 결제 조건 where nobody stated them, and anything the request asked that the quote does not answer, each named as open with no wording proposed;
- the last day of validity; whether the seal is on; which version to send where two were made;
- a requested thing that is not quoted for want of a price, and a line of the supplier block that is missing;
- the recipient's company name, the person's title or the job's name (건명) where it rests on the request alone.

An effort sheet's preview also carries what [effort-sheet.md](references/effort-sheet.md) "What the preview adds" says.

### Phase 5: Deliver

Apply the answers in the quote file; where they change `file`, the quote file is renamed with it.
One version is delivered: where two were made, set `vat` to the one the user picked, so that the files take the name without a version.
Render once more into the draft folder with `--png`, look at every page, and copy the PDF and the HTML into the customer's folder, beside the quote file; a file already there is not written over without the user's word.
Deliver, by path, the PDF, the HTML and the quote file; say what was derived, what differs from the earlier quote and why where a column of theirs is gone ([form-notes.md](references/form-notes.md)), what is still open, and that the PDF alone is what is sent.

Write what the run learned into the organization's records: the supplier record; the house style, where its page says;
and what was held back as internal with what the run learned of the customer (its official name, the person's title), on the page or the board the organization keeps for this customer, else in `<file>-internal.md` beside the quote file, written only when there is something to record and never sent with the PDF.
Remove the run's folder, and stop: sending is the user's own step.

## Composition rules

The judgments of the form.
Apply them in phase 1, not after; the layout alone is settled by the render, which sends an overfull page back here.
[form-notes.md](references/form-notes.md) holds the reasons at length.

| When | Choice | Why |
|---|---|---|
| A line is a service | No `spec`; the scope goes in `desc`, in the request's own words for it | 규격 is a dimension or a model, and an empty column reads as habit |
| A line is goods | Its dimension, model or grade in `spec`: the one the request identifies it by | The receiver orders by it |
| A name for an item | A unit of work or a thing the customer asked for and can check on delivery, never the organization's own steps. An earlier quote's name stands as it is | They match the quote against their request |
| An item is priced from several parts | `details` under the one item: the parts as the user priced them, each named so that the customer can tell what it covers | The customer sees one line for each thing asked, and what makes its price |
| The request lists goods under headings (a room, a phase, a kind), or asks for an amount per heading | Each heading is an item of 1 식, named as the request heads it, with its goods as `details`, on one page too | The customer reads a 소 계 for each heading they made |
| No cover and detail sheet was asked for | `layout: single` first; `split` at once only where the rows are well past what a page holds (some 15 with two terms; tool-notes.md "Measuring and the pages") | Nothing to turn to |
| It does not fit (exit 3), or the user asks for a cover and a detail sheet | `layout: split`; a flat list of goods is grouped by kind as items of 1 식 with `details` | The cover carries one line an item; type is never shrunk and names never cut to fit |
| The customer asks for the M/M or the cost behind a quote they hold | `layout: split` and `detailSheet: effort`: the quote as it was sent on the cover, an effort sheet behind it, by [effort-sheet.md](references/effort-sheet.md) | Their reviewer sets the cover's amounts against the sheet |
| The request does not say the VAT basis | `vat: separate`, named at the preview with both totals as the user's to change | The lines are priced before tax, and the mark is always printed |
| The user asks to see both | `vat: both` until they pick | Two are for choosing; one is sent |
| A term nobody stated | Left out, and listed to decide | It binds the organization |
| A price the user leaves open when asked | The line is left out, and the preview names the requested thing that is not quoted | A line is not drawn without a price, and the customer is told |

## Verdicts

Read before the preview and before the delivery; an effort sheet has its own as well, in [effort-sheet.md](references/effort-sheet.md).

| Result | Verdict |
|---|---|
| Every page fits; the VAT basis stands beside the quote amount and in the table's closing row; the amount in words, the figure and the table agree; each line is one the customer asked for; nothing internal; nothing invented | Accept |
| A 규격, a quantity or an amount wraps; a cell's text touches a rule; a description runs to three lines | Accept with a change, made in the quote file: the description shortened, part of a 규격 moved to the gray line under the name. A name that wraps cleanly to two lines is accepted as it is: the name the customer knows stays |
| A column with no entry, an empty row, a line that says the rest is blank, a term nobody stated, a page number on a single page, or the earlier quote's columns, title or boxes carried over | Redo through the quote file, from the composition rules; the delivery says what of the earlier form was dropped and why |
| A page over after `split`: the cover holds too many items or terms | Redo: fewer, larger items on the cover with their lines as details; a term cut to its sentence |

## Hard rules

- No price, discount or term is invented: not a payment schedule, not a delivery date, not a warranty.
  A quotation is an offer the customer can accept as written, and what it says binds the organization.
  What nobody stated is left out and listed.
- An effort sheet gives the cover's rows, their lines, and each line's role and M/M for its whole quantity, from the user and never estimated.
  It works no cost out: no wage or rate, no overhead, no price per M/M, no comparison, no note of its own.
  The customer's reviewer compares, and a benchmark the organization picked becomes the thing argued about.
- Nothing the receiver does not use: no blank rows, no line saying the rest is blank, no 규격 for a service, no tax per line, no doubled honorific, no registration number of the recipient, no trace of a spreadsheet.
  Each is the mark of a form filled in by habit, and the receiver reads the sheet as one nobody looked at.
- Every amount is worked out again from quantity and unit price, and the tax once from the supply total.
  A difference stops the run; it is settled in the quote file or by the user, never in the HTML.
- The VAT basis is printed beside the quote amount and in the closing row of the table.
  An amount with no mark is taken by law as including the tax (부가가치세법 제29조 제7항, checked 2026-12), and the organization would bear the tenth.
- The seal is the organization's signature.
  It is drawn only from the image the user gave for it, the one the supplier record names, and never redrawn, generated or lifted from an earlier PDF.
- The HTML and the PDF are rendered from the quote file, never edited by hand, so that what is sent is what was checked and the next change has one place; a page the agent has not looked at is not delivered.
- One version is delivered, and the user sends it.
  The skill never mails, posts or shares a quotation.

## Terminology

- **Quote file**: the JSON the HTML and the PDF are rendered from; the one thing edited.
- **Supplier record**: the organization's own details, logo and seal path, written once as `supplier.json`.
- **Item, detail**: a line of the quotation's table (a thing the customer asked to have priced, or a heading of their request that gathers several), and a line that makes up its price.
- **갑지, 을지**: the cover sheet, which is the quotation, and the detail sheet (견적내역서) behind it.
- **Effort sheet, M/M**: a detail sheet titled 산출내역서 with each line's role (직무) and person-months (투입 공수), the total for the line's whole quantity.
- **공급가액, 부가가치세, 견적금액**: the supply value before tax, the value-added tax of 10 percent on it, and the quote amount, in figures and in words (일금 … 원정).
- **VAT basis**: whether the quote amount is before tax (부가세 별도) or with it (부가세 포함).
