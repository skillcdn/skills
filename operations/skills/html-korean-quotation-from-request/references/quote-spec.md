# The quote file

One JSON file holds a quotation.
The helper `scripts/render.py` reads exactly this; an HTML written by hand follows "Markup and style" below.
The file is the only thing edited: the HTML and the PDF are rendered from it every time.
It is kept in the customer's folder under the name its `file` key gives, with `.json`, so that the next quote to this customer reads it as the earlier quote.

## Top-level keys

| Key | Meaning |
|---|---|
| `file` | The output name without an extension: `<file>.html`, `<file>.pdf`, `<file>-preview.png`. |
| `date` | The quote date, `YYYY-MM-DD`; printed as `2026년 1월 5일`. |
| `validDays` or `validUntil` | The validity, as a number of days from `date` or as a date. Printed as a date with 까지, never as a span ("30 days from the quote"), which leaves the receiver to count. With neither, the row is left out. |
| `layout` | `single`, one page (the default), or `split`, a cover sheet (갑지) and a detail sheet (을지). |
| `detailSheet` | With `split` only: `lines` (the default), a 견적내역서 of the lines and their subtotals, or `effort`, an effort sheet (산출내역서) that gives every line its role and M/M ([effort-sheet.md](effort-sheet.md)). |
| `vat` | `separate` (the default), `included`, or `both`, which writes two sets of files whose names end in ` (부가세 별도)` and ` (부가세 포함)`. |
| `supplier` | The supplier record: a path to its JSON file, relative to the quote file, or the object itself (below). |
| `buyer` | `{"name": "<the recipient company's official name>"}`; printed with 귀하 after it. No registration number and no address: the receiver does not read their own. |
| `attn` | The person the quote goes to, a name and a title with no honorific after it (`김예시 과장`, not `김예시 과장님 귀하`). Optional. |
| `title` | The job's name (건명), as the customer would name it: the earlier quote's where there is one, else the request's subject without its words for asking (견적 요청) and without the customer's own name. |
| `items` | The lines (below). |
| `terms` | The terms (견적 조건), a list of `{"label", "text"}` printed as `1. 납기 : …`: what the person decided, and what the request or the earlier quote states, in its own words, which the preview lists until the person confirms it. With none, the box is left out. |
| `seal` | Optional, `false`: the seal image is left out and 인 stands alone, for a copy that is sealed on paper. The flag `--no-seal` does the same for one render. |
| `total` | Optional: a total the person or an earlier quote stated, before tax or with it. The helper stops when the lines come to neither. |
| `totalMm` | Optional, on an effort sheet: a total M/M the person stated, or worked out from a price per M/M they stated. The helper stops when the lines come to another. |
| `formalNumerals` | Optional, `true`: the amount in words writes 일 before 천, 백, 십 and 만 (`일천이백만`), as the organization's earlier quotes do where they do. The default reads as spoken (`천이백만`). |
| `style` | The house style, with the keys the minutes and the deck files of this pack use (`usual`, `forbidden`, `no_bracket_heads`); left out when it is the usual set. The check reads `buyer`, `attn`, `title`, `items` and `terms`. |
| `theme` | `font`, a family name, and `font_css`, a stylesheet URL for it: an organization's own typeface. Without it the system's Korean sans is used (tool-notes.md "The type"). |

## The supplier record

What an organization writes once and every quote names: `regNo` (the business registration number), `name` (the trade name, the one key the helper requires), `ceo` (the representative), `address`, `phone`, `email`, `taxpayer` (optional, read by no helper:
the person's own words where the business does not charge VAT at 10 percent, so that the next run says so and does not ask), and two optional paths relative to the record, `logo` (a wordmark for the top left) and `seal` (the seal image the person gave, drawn over 인).
A key that is absent leaves its row out, so a line the person does not give is left out and listed to decide; a path that names no file is reported and the image left out.
A logo or a seal image handed over in the conversation is saved beside the record, and the record names it; one found beside the record that the record does not name is added to it, and the preview says so.
Example: [supplier.example.json](../assets/supplier.example.json).

## Items

An item is one line of the quotation's table: a thing the customer asked to have priced, or a heading of their request (a room, a phase) that gathers several as its details.
A line carries:

| Key | Meaning |
|---|---|
| `name` | What the customer recognizes, in the words of their request or of the earlier quote for the same work. |
| `desc` | One gray line under the name: the scope, a length or a count the request gave, what is included. Optional. |
| `spec` | A dimension, a model or a grade (규격): goods only, and the one the request identifies the thing by; a second goes in `desc`. The 규격 column is drawn only when a line of the table has one. |
| `qty`, `unit` | The quantity and the counter the request or the person used for it: 개, 대, 부, 세트, 쪽, 명, 편, 회, 일 and the like, and 1 식 for a lump. The unit says what the quantity means, so it is never left out. |
| `unitPrice` | Whole won, before tax. A discount the person decided is a line of its own with a negative price. |
| `note` | 비고, a few words. The 비고 column is drawn only when a line of the table has one. |
| `amount` | Optional: the line's amount as someone stated it. The helper stops when quantity times price differs. |
| `role`, `mm` | On an effort sheet, for every line with a price of its own (a detail, or an item with no details) but a discount, which has neither: the role that does the work, in the person's word for it (직무), and its M/M for the line's whole quantity, above zero, with two decimals at most. Four of a thing at 0.2 M/M each is `0.8`. Not drawn on any other sheet. |
| `details` | For an item priced from parts: the lines that make it up, each with the keys above. The item then needs no `unitPrice`: its amount is the sum of its details, and its own `qty` and `unit` (1 and 식 when left out) must divide that sum into a whole unit price, which the cover sheet prints. |

On one page, an item with details is drawn as a bold head, its lines indented under it, and a subtotal (소 계).
On a cover sheet it is one line with its quantity, unit price and amount, and the detail sheet carries the head, the lines and the subtotal.

Examples, of an invented supplier, customer and job: [quote.example.json](../assets/quote.example.json), and the same quote a week later with an effort sheet, [quote-effort.example.json](../assets/quote-effort.example.json).

## Amounts

- A line is quantity times unit price, in whole won; an item with details is their sum.
- The supply total (공급가액) is the sum of the items.
  The tax is 10 percent of the supply total (부가가치세법 제30조, checked 2026-12), rounded down to the won, worked out once and never per line.
  The total is the two together.
- `separate`: the quote amount (견적금액) is the supply total, marked (부가세 별도), and the table ends in one row, 합 계 (부가가치세 별도).
  `included`: the quote amount is the total with tax, marked (부가세 포함), and the table ends in three rows, 공급가액, 부가가치세 and 합 계 (부가가치세 포함).
  Unit prices and line amounts are before tax in both.
- The quote amount is also written in words, `일금 이백사십육만 원정`, beside the figure with the won sign.
- A supply that is tax-exempt or zero-rated has no place in this form: say so instead of printing a tax that is not owed.
  A supplier record with no `taxpayer` key is a general taxpayer's.

## Output names

`YYMMDD <customer> <job> 견적서`, as the minutes skill of this pack names its files: the quote date, the customer by the short name the organization uses (the name of its folder, or the one its earlier files carry), and the job as `title` names it, cut to its head words where it is long.
The organization's own pattern comes first where its earlier quotes show one.
The quote file, the HTML and the PDF share the name.
No version in the name: `(부가세 별도)` and `(부가세 포함)` are added by the helper only while both are made, and the one that is kept loses it.
A name already taken in the customer's folder is never written over without the person's word ([sources.md](sources.md) "The same quote again").

## Markup and style

What the helper renders, for a reviewer and for writing the HTML by hand where the helper cannot run.

- **Page.**
  A4 with no page margin (`@page { size: A4; margin: 0 }`); each page is a box of 210 by 297 mm with 13 mm of padding at the top, 15 mm at the sides and 12 mm at the bottom, and `break-after: page`.
  One self-contained file: the stylesheet inline, the logo and the seal as data URLs.
- **Colors and type.**
  Black type and gray rules only: `#111` text, `#444` cell borders of 0.25 mm, a 0.5 mm `#111` frame round each table, `#f3f3f3` in the header cells and the grand total row, `#555` for labels and descriptions.
  The logo and the seal keep their own colors.
  Body 9.5 pt; `word-break: keep-all` in every cell that holds a sentence or a name.
- **Head, 21 mm.**
  The logo at the top left, 30 mm wide at most.
  The title 견적서 centered, 21 pt bold over a double rule of 0.7 mm, which reads as one heavy line at page size, its letters 9 mm apart; on a detail sheet 견적내역서, 4 mm apart.
  Under it, on a split quote only, `(갑 지)` or `(을 지)` in 8.5 pt.
- **Recipient and supplier, side by side.**
  Left: the recipient's name in 13.5 pt bold with 귀하 after it in regular weight, over a rule; then 참 조, 견적일자 and 유효기간 as a small list; then, at the foot of the block, 아래와 같이 견적합니다.
  Right, 99 mm wide: a table with 공급자 written down its first cell and the rows 등록번호, 상 호, 대표자 (with 인 after the name, the seal over it), 주 소, 전 화, 이메일.
- **Job and amount.**
  A two-row table: 건 명 and the job's name in bold; 견적금액, the amount in words with the VAT basis after it, and the figure at the right in 13 pt bold.
- **The lines.**
  A caption row, 견적 내역 at the left and 단위 : 원 at the right (on a cover sheet, 세부 내역은 을지 참조, 단위 : 원).
  Columns: NO 9 mm, 품 명 the rest, 규 격 28 mm where shown, 수 량 13 mm, 단 위 13 mm, 단 가 25 mm, 공급가액 28 mm, 비 고 18 mm where shown; amounts right-aligned in tabular figures.
  No empty rows after the last line.
- **Terms.**
  A table with 견적 조건 in its header cell and the numbered terms beside it.
- **Foot.**
  The supplier's name in 7.8 pt gray over a hairline, 10 mm from the bottom; a page number `1 / 2` at the right on a split quote only.
- **Detail sheet.**
  The head; a table of 수 신, 건 명 and 견적일자; the caption 세부 내역; the full table with heads, lines, subtotals and the same closing rows as the cover.
  No supplier block and no terms.
- **Effort sheet.**
  The detail sheet, with the differences [effort-sheet.md](effort-sheet.md) "The quote file and the page" lists.
