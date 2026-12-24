---
name: html-deck-from-outline
description: Drafts a slide deck as one HTML file and a PDF from notes, a meeting plan or an idea, as a corporate report or an external proposal, each register with its own cover, page frame and blocks. Use when a user asks for a deck, a presentation, slides or "a proper PPT" from notes, a plan or an idea, or wants slides as HTML or PDF. A deck that sells a product is html-product-deck, and slides added to an existing Figma deck are figma-slides-from-content. A report is a business plan, a plan for investors, a company presentation or an internal report; a proposal a kickoff, a proposal or a status report. Turns the outline into a deck file (every slide a type and its blocks, a statement beside facts, a table, sourced figures, a schedule, a diagram), confirms the register on the cover and one body slide, renders at 16:9 in the organization's tokens, prints the PDF with a Chromium-family browser, measures the layout for overlaps, cuts and empty pages, checks the house style and reviews a contact sheet. Nothing is spent.
license: MIT
compatibility: Needs a shell with Python 3 for the helper and a Chromium-family browser (an installed Chrome or Edge, or Playwright's) for the PDF, the layout report and the contact sheet; the helper prints with Playwright from Python, with Node.js and playwright-core, or with the browser's own print, whichever the host has, and says which. Without any browser the HTML is still delivered and the PDF is printed by the user. Works in any agent that can write files, run a shell and look at an image.
metadata:
  author: skillcdn
  version: "1.11"
  tools: browser
skillcdn:
  include:
    - references/deck-spec.md
  translations:
    ko:
      title: 내용 개요에서 HTML과 PDF 발표자료
      description: 사업계획서, 투자자용 기획안, 회사 소개 PT, 내부 보고 같은 기업 보고서형과 착수회의 발표, 제안서, 현황 보고 같은 외부 제안형, 두 형식 중 하나로 메모, 회의 계획, 아이디어, 내용 개요에서 슬라이드 덱을 HTML 파일 하나와 PDF로 만듭니다. 개요를 슬라이드마다 유형과 블록 목록(한 문장 강조와 정의 목록, 표, 출처가 붙은 수치 패널, 일정, 절차 띠가 붙은 구성도, 실제 로고를 쓰는 브랜드 패널, 인력 소개)으로 적은 덱 파일 하나로 옮기고, 전체를 렌더하기 전에 표지와 본문 한 장을 두 형식으로 보여 형식을 확인받고, 조직의 디자인 토큰으로 16:9 고정 크기로 렌더링해 크로미움 계열 브라우저로 PDF를 찍고, 글자 겹침, 잘림, 빈 페이지를 재서 보고하고, 덱 파일에 선언한 문안 규칙을 검사하고, 전체 페이지 축소판을 검토한 뒤 전달합니다. 메모, 기획안, 아이디어에서 발표자료, 슬라이드, "퀄리티 높은 PPT"를 만들어 달라고 할 때, 디자인 도구가 아니라 HTML이나 PDF로 슬라이드가 필요할 때 쓰세요. 제품을 구매자에게 파는 소개 덱은 html-product-deck의 몫이고, 기존 Figma 덱 안에 그 덱의 디자인으로 슬라이드를 추가하는 일은 figma-slides-from-content의 몫입니다. 비용은 들지 않습니다.
---
# A deck in HTML and PDF from an outline

A content outline goes in (a meeting plan, a document, notes in chat, an idea in a few lines); out come one deck file (JSON, one slide after another, each a type and its blocks), one self-contained HTML file in which every slide is one 16:9 page, one PDF printed from it, a layout report that is empty, and a contact sheet the agent has looked at.
The deck takes one of two registers ([registers.md](references/registers.md)): a proposal, spoken over in a room and left to a designer to polish or presented as it is, or a report, read as a document and written to be sent as it is, its figures sourced and its pages measured.
The only tool beyond the shell is a browser.

## How the user is involved

- **Questions:** one first message, only for what nothing at hand answers: the outline, when the request has nothing to draw on (an idea in a few lines is an outline);
  what the register's slides need that the outline lacks or leaves ambiguous (the problem, the features, the figures and their sources, who pays whom, the team, the amount asked, the months, the author and the organization), listed so that "to be confirmed" answers any item;
  a finished deck of the organization's to match, where the request names none ("Is there a finished deck of yours to match, a PDF or a Figma file?"); the house style, when the deck goes outside the organization and nothing says ("Does your organization ban any characters or heading forms in external documents?
  The usual set is middle dots, em and en dashes, circled numbers and bracketed heads; one word keeps that set."), the usual set being the default; a photograph, where a report's cover calls for one and the organization's files hold none.
  Everything else is derived and stated.
- **Checkpoints:** the plan with the look sheet, before the deck renders: one line per slide (title, section, block types; for an external proposal, what the outline said for the room's own ears and the deck leaves out) and one image with the cover and one body slide in the recommended register and in the other.
  "OK" takes the recommendation, the other register's name takes it instead.
  Then the contact sheet, with the layout report's count.
  One short message each.
- **Go-ahead:** both checkpoints skipped, the recommended register taken; the delivery still shows the sheet and names what was fixed after looking at it.
  An answer that leaves the gaps to the agent ("use your judgment") is not a go-ahead.
- **Changes mid-run:** a note on the whole deck's look or register re-enters at the register, chosen again from its words and shown on the look sheet first (registers.md "Mid-run notes", [reviewer-notes.md](references/reviewer-notes.md)), a note on composition at the design floor for every slide,
  a note on density ("a wall of text", "let it breathe", "too thin") at the plan for every slide, a note on one slide at its entry in the deck file.
  Every round edits the deck file, renders the whole deck, measures it, reviews the sheet and delivers HTML and PDF again; neither is ever edited by hand.

## Requirements

| What | Used for |
|---|---|
| A shell with Python 3 | The helper `scripts/render.py` in this directory: HTML, PDF, the layout report, the sheets. Without it, [layout.md](references/layout.md) gives the geometry and the markup of every block, enough to write the HTML by hand. |
| A Chromium-family browser | The PDF, the report and the sheets, through the first route the host has: Playwright from Python; Node.js with `playwright-core`, through `PLAYWRIGHT_FROM` from a project that has it, else installed by the helper on its first run into a tools folder in the user's cache, or the folder `DECK_TOOLS` names (said in the first message); the installed browser's own print and screenshot, which gives no layout report, said in the delivery. Without any browser, deliver the HTML and say the PDF is printed from the browser's print dialog with background graphics on. |
| A way to look at an image | The look sheet and the contact sheet are looked at by the agent; without an image reader, stop and say so. |
| The organization's tokens and logos | From its brand file, a previous deck or its site, written into the deck file; the defaults in layout.md otherwise, said in the delivery. |

Check the shell, the browser and the image reader before the first message.
How the helper and the browsers behaved in runs is in [tool-notes.md](references/tool-notes.md), read before phase 1.
Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| Outline | The user's content; an idea in a few lines is one. Figures come from it or from the user's answers: this skill does no research; a figure the user wants found is a research skill's job first, on their word, and where the pack has none for the subject the agent searches the web itself, keeps a figure two sources agree on with its source, and tags the rest to be confirmed. |
| Register | Derived from the request's and the outline's words (registers.md "Which register"), recommended on the look sheet, written into `meta.register`. |
| Audience, house style | Internal or external, from the outline; external turns the style check on, with the organization's banned characters from the request or its documents, else asked once, into `meta.style` where they differ from the usual set, which the helper applies when it is absent. |
| A finished deck to match | The reference: the organization's finished deck (a Figma Slides file, an exported PDF), its cover, closing and one body page read first and matched; asked where the request names none. A look of the user's own beyond the two registers is [html-design-variations](/design/skills/html-design-variations/SKILL.md) on the cover and a body slide, run before phase 2 on the user's word, its looks the cover and one body slide rendered with this skill's helper rather than that skill's page skeleton, its pick written into `meta.theme` and the blocks. |
| Theme and logos | From the organization's files or the matched deck; a second brand color is `accent`; the client's logo only from an asset the organization holds. |
| Tool marks | A named product's mark from its brand page (search its name with "brand assets") or a public brand-icon set, named in the delivery; never a generic icon; where none is found or the request forbids it, the name in type. |
| Photographs | For a report's cover or a slide: files the organization or the user holds; asked once where the register calls for one and none is at hand; a slide without one takes a definition list. |
| Cover, closing, footer | Title lines, one tagline; a report's kind label, meta rows (the author from the first message, the date of the meeting the deck is for, else today's, in the deck's language, the classification from the audience; a row nobody gave a value for is left out and listed in the delivery, never printed as "to be confirmed") and document name; contact lines as the organization's decks carry them, else the thanks line and the mark. A product without a name is named by what it does. |
| People | The organization's own profile cards; nothing a record does not say; without records, the name and the role from the outline, the rest marked to be confirmed. |
| Output names | `YYYY-MM-DD-<client>-<subject>` for the three files, short lowercase ASCII slugs, `<client>` dropped where there is none; where the organization keeps such documents, else next to the outline, else a folder named for the subject under the working directory. |
| Everything else | Derived and shown at the plan checkpoint: the sections, the slide types and blocks, the file names, what was left out. |

## Workflow

### Phase 1: Read the outline into slides

Read the whole outline, then, before the first slide's text, the writing set's [readers.md](/docs/writing/readers.md), [sentences.md](/docs/writing/sentences.md) and [facts.md](/docs/writing/facts.md), and for an external deck [outside-readers.md](/docs/writing/outside-readers.md) and [house-style.md](/docs/writing/house-style.md); the deck's own forms win.
Derive the register and plan the slides with that register's composition rules and block table in registers.md, as many slides as the outline fills and no more (registers.md "Rules for both"):
every slide a type and one to three blocks, so that nothing has to shrink; no two consecutive slides share a layout; a report opens with its contents (that slide carries no section label) and carries a section label on every other body slide.
A section the outline gives nothing for is one slide that says what is to be confirmed, or is dropped and listed at the checkpoint.
Keep the outline's own words.
Apply the design floor while planning.

Produce the **slide plan** (one line per slide: title, section, block types) and the **look sheet**: write the deck file of phase 2 far enough for the cover and the body slide that carries a table, a schedule or the figures, and run the helper's `--look` (`--look-slide <index>` picks another body slide, 0 being the cover, while `--page` counts from 1;
no style check), which prints the two slides in each register's frame, the blocks the recommended register's in both.
Show both (checkpoint).

### Phase 2: Write the deck file

Write the deck file as [deck-spec.md](references/deck-spec.md) defines it: `meta` (register, client, date, brand, document name, logos, `external`, `style`, `theme`), then `slides`; the cover and the closing are their own types, a report's contents is a `toc` block.
Every string is final presentation text, in the forms of its "Writing the strings"; a proposal carries nothing the outline said for the room's own ears (registers.md).

### Phase 3: Render and check

Run the helper, or write the HTML by hand from [layout.md](references/layout.md).
The helper is `scripts/render.py` in this skill's directory, through SkillCDN read in sections with `read_repo_file` and saved beside the deck file.
Run it with `python` (`python3` where `python` is not Python 3):

```
python render.py <deck.json> <out.html> --pdf <out.pdf> --report <out.report.json> --sheet <out.sheet.png>
python render.py <deck.json> <look.html> --look <look.png>
```

It refuses an external deck that fails the style check and lists each offending string with its path: fix the deck file and run again (`--no-check` renders a draft anyway; never a delivery).
It writes the HTML with the images embedded, sets a content slide whose blocks end short of the page larger until they use it (up to 1.3 times, said in a line),
prints the PDF through the first browser route the host has and says which, writes the layout report when a driver is there, and tiles the sheet (layout.md "Printing, the layout report and the contact sheet").

### Phase 4: Review

Read the layout report first: every finding (a block beyond the page, text cut in its box, two texts that overlap, a lone word on a last line, a value that wraps, a box four times taller than its text, a slide filled under the threshold) is fixed in the deck file and rendered again until the report is empty.
Then look at the contact sheet, and at any suspect page at full size (`--page <n> <png>`), for what the report does not measure (layout.md "Review"): a line broken inside a word, elements that touch, a mark recolored, a section label that is not the contents' entry, a figure without its source or tag, the design-floor defaults; the titles, the cover, the closing and the count as planned.
What a reader calls the AI feel beyond this floor is in [not-ai.md](/docs/variation/not-ai.md), read when a slide passes the floor and still reads as a default.

Show the contact sheet, by its path or attached, with the report's count (checkpoint).

### Phase 5: Deliver

Deliver the HTML and the PDF by path, the deck file beside them, the slide count, the register, the house-style and layout-report verdicts, and which browser route printed.
Say what was derived (theme source, slide types, what was matched, which marks and photographs were used and where from) and, for a proposal, what the designer would take over.
List what the user should confirm: a figure tagged to be confirmed, a name or version taken as spoken, a split the outline left open, a line left out on purpose.
The report and the sheet stay beside the deck file as the review's record; the look files, the sheet's page and the full-size pages are removed; the helper stays.
The next change is made in the deck file.

## Verdicts

| Result | Verdict |
|---|---|
| The layout report is empty and the sheet shows no design-floor default | Delivered |
| A slide in the default look that reads flat: a title and a short list on the gradient | The register's blocks applied, the slide rebuilt |
| A business plan or a report composed as a poster: one photograph, big type, no figures | Rebuilt in the report register |
| A report slide whose table, figures or schedule fills the page, every figure with its source or tag | Pass |
| The report names an overflow, a cut, an overlap, a lone word, a wrapped value or a padded box | Fixed in the deck file (fewer words, a split slide, a wider column, a shorter label, a block the content fits or a smaller `row_h`), rendered again; never in the CSS, never by hand |
| A content slide filled under the threshold after the helper set it larger, or one whose blocks end in the upper half though the report passed it | The outline has more for it: a second block joins it. It has no more: the slide is merged into its neighbour of the same section, and the deck is a page shorter. Never a fact repeated from another slide to fill one, and never a slide left thin; `valign: "center"` only moves it and is for a slide that is one statement; rendered again |
| "A wall of text", "let it breathe" | Fewer words on every slide before a smaller type: a sentence to a phrase, a cell to a number, the detail a reader can do without cut and listed in the delivery; a slide that still holds three full blocks is split. The fill threshold still holds: air is larger type and wider rows, not an empty half |
| A figure in a report without its source or its tag | Tagged before the render |
| A note on the whole deck's look | The register chosen again from its words (a company presentation is a report), the look sheet shown, every slide rebuilt; a second such note goes to the user with both look sheets |

## Design floor

Rejected on sight in both registers; registers.md adds each register's own.
Checked on the sheet in phase 4.

- Same-size cards of icon plus heading plus text as the page structure, and nested cards.
- Big-number tiles with small labels as the way to show figures; a report's `kpi` carries its source or tag and a sentence, one to three figures per deck beside the ask's own panel.
- A label above a heading other than a report's section label from its contents; section numbers where the sequence carries no information.
- Gradient text, decorative blur, thick colored left borders, emoji or glyphs standing in for icons, a generic icon standing in for a named product.
- Line breaks inside words, a lone word on a second line, a value that wraps in a list, a tile or a cell.
- A page whose blocks sit in its upper half or one corner and leave the rest empty, whatever fill the layout report measured.
- A box far taller than its text (one sentence centered in a tall tile): a block the content fits, or a smaller height.

## Hard rules

- Content comes from the outline and the user's answers.
  No figures, names, prices or promises they do not contain; a figure computed from theirs alone shows its formula and is listed in the delivery; where they are silent, the slide stays silent or says what is to be confirmed; an undated milestone sits after the last dated step, said to be undated.
  A license, a version or a package name is read from the repository, not recalled.
- An external deck passes the declared house-style check before delivery, and never carries another party's document text, screenshots or prices unless the outline supplies them for that purpose.
  A client's logo only from an asset the organization holds; a tool's mark from its official assets.
- The HTML and the PDF are rendered from the deck file, never edited by hand; every change goes through the deck file, and both files are delivered every time.
- The layout report is read and the contact sheet is looked at before the delivery.
  A deck with findings on the report, or a render the agent has not seen, is not delivered; a finding the full-size page shows to be false is named in the delivery instead.
- A photograph comes from the organization or the user.
  Nothing is generated by a model and nothing is spent.

## Terminology

- **Register**: `proposal` or `report`, each with its own cover, page frame, blocks and rules (registers.md).
- **Section label**: a report slide's section number and name above its title, as in the contents.
