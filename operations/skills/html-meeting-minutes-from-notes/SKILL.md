---
name: html-meeting-minutes-from-notes
description: Writes the minutes of a client meeting as one HTML file and an A4 PDF from the notes a person brings back, for sending the same day. Use when a user asks for meeting minutes, a meeting record or a write-up of a meeting to send to a client or a partner, or wants minutes as a PDF rather than in a document tool. Sorts the notes into decisions, questions and answers, items to confirm, actions (who does what by when) and the next meeting, keeps what was said for the organization's own ears out, writes one minutes file (JSON), renders it in grayscale with the client's logo first, checks the wording against the declared house style, prints the PDF with a Chromium-family browser, looks at the render, and delivers the HTML and the PDF into the client's folder with what to confirm before sending. Plain prose, with no account of intentions or of how a decision was reached. Slides from the same meeting are html-deck-from-outline, not this skill.
license: MIT
compatibility: Needs a shell with Python 3 and a Chromium-family browser the agent can drive for the PDF (Playwright from Python with the Chrome or Edge already installed is what the helper script uses); without a browser the HTML is still delivered and the PDF is printed by the user. Works in any agent that can write files and run a shell.
metadata:
  author: skillcdn
  version: "1.4"
  tools: browser
skillcdn:
  include:
    - references/minutes-spec.md
  translations:
    ko:
      title: 회의 메모에서 HTML과 PDF 회의록
      description: 고객 미팅에서 가져온 메모(정해진 것, 확인할 것, 누가 무엇을 언제, 다음 회의)로 당일 보낼 회의록을 HTML 한 파일과 A4 PDF로 만듭니다. 메모를 결정사항, 질의와 답변, 확인사항, 조치사항, 다음 회의로 나누고 조직 내부용 발언은 걸러낸 뒤, 머리 표 4행과 번호 섹션으로 된 회의록 파일(JSON) 하나를 쓰고, 무채색 서식에 고객 로고를 조직 로고보다 앞에 두어 렌더링하고, 선언된 대외 문안 규칙(가운데점, 긴 대시, 원문자, 대괄호 머리말)을 검사하고, 크로미움 계열 브라우저로 PDF를 찍고, 렌더를 눈으로 확인한 뒤 고객 폴더에 HTML과 PDF를 두고 보내기 전 확인할 것을 알려 줍니다. 결정, 확인, 조치만 평문으로 적고 의도나 결정 과정은 적지 않습니다. 고객이나 파트너에게 보낼 회의록, 회의 기록, 미팅 정리가 필요할 때, 문서 도구가 아니라 PDF로 회의록이 필요할 때 쓰세요. 같은 회의의 발표 자료는 html-deck-from-outline의 몫입니다.
---
# Minutes of a client meeting, in HTML and PDF, from notes

Notes go in: what the person who sat in the meeting wrote down or remembers, in any shape (bullet points, a chat message, a transcribed voice memo), plus the facts the organization already holds about the meeting (its date and place, who attended, the project's name, the previous minutes).
Out come one minutes file (JSON: the header table and the sections), one self-contained HTML page and one A4 PDF printed from it, in the folder where the organization keeps this client's minutes, after a preview the agent has looked at.
The minutes are a working document the client's own people use after the meeting, not a formality: decisions, questions and their answers, items to confirm, actions and the next meeting, each in one plain sentence, and nothing about why or how.
The HTML opens anywhere and is what the next edit is checked against; the PDF is what gets sent.
Nothing is spent.

## How the user is involved

- **Questions:** only for the notes, when the request has nothing to draw on, and once per organization for the house style, when neither the request nor the organization's records say: asked with the split checkpoint, in the user's language, as "Does your organization ban any characters or heading forms in external documents?
  The usual set is middle dots, em and en dashes, circled numbers and bracketed heads; one word keeps that set."
  The usual set is the default, and the answer is written into the organization's records (a `notes.md` in the brand folder, or the organization's handbook where it has one), so that the next run, for any client, finds it.
  Everything else (the meeting's facts, the language, the sections, the logos, the file name, the folder, what stays internal) is derived from the notes and the organization's records and stated at the first checkpoint.
- **Checkpoints:** the split (what goes into the minutes and what stays in the organization's own record) before the minutes file is written, and the preview after the render.
  Each is one message, as short as the split allows; "OK" continues.
- **Go-ahead:** when the user says to go ahead alone, both checkpoints are skipped; the delivery still lists what stayed internal and what to confirm, and the sending stays the user's word.
- **Sending and sharing:** the minutes leave the organization only when the user says they are final.
  Emailing them and posting them to a shared board or a project document are the user's explicit steps, never done on the way; the skill ends with the files in the folder and a note of what to send where.
- **Feedback rounds:** every note on a draft goes into the minutes file, and the whole page is rendered, looked at and delivered again as HTML and PDF.
  A note on the look (a colored title, a logo too large, a section that reads as a label) is a note on the whole document: [review-notes.md](references/review-notes.md) keeps the notes reviewers give with the move that answers each.

## Requirements

| What | Used for |
|---|---|
| A shell with Python 3, and Playwright in it for the PDF | The helper `scripts/render.py` in this directory runs the house-style check, renders the minutes file to HTML and prints the PDF. The Python it runs with is the one that has Playwright: a virtual environment the organization or the host keeps counts and is preferred to any install; without one, `pip install playwright` into a virtual environment of the run's own (the driver, no browser) is said in a line, and the system Python is touched only on the user's word. Without Playwright at all, the HTML is still written, and [minutes-spec.md](references/minutes-spec.md) "Markup and style" gives the markup, enough to write it by hand. |
| A Chromium-family browser the agent can drive | Printing the HTML to A4 with backgrounds on. The helper launches the Chrome or Edge already installed, so that no browser is downloaded; `python render.py --browser-check` launches and closes it and names the channel that answered, which is the check. Any browser the agent can drive with a print-to-PDF call does the same, as [rendering-html.md](/docs/browser/rendering-html.md) "PDF at a declared page size" and [headless.md](/docs/browser/headless.md) "Playwright from Python" say (a browser download is asked first). Without one, deliver the HTML and say the PDF is printed from the browser's print dialog at A4 with background graphics on. |
| The organization's records of the client | The project's name, the meeting's place, the attendees' names and titles, the previous minutes, the folder where this client's documents live, the house style, and the two logo files: read where they exist and never asked for first. Look next to the notes and in the folder they came from, in the organization's client and brand folders, and in the meeting's own entry on the organization's board or calendar where it keeps one; a path a project page gives is read from the folder that holds the records. When nothing is found, the facts come from the notes alone, and the delivery says which ones to confirm. |

Check the Python, Playwright and the browser before the first message.
Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| Notes | What the user brings back from the meeting. Asked only when the request has nothing to draw on. The notes stay as they are: nothing is written into them. |
| Meeting facts | Date, time, place, attendees with their titles, the project's name, the previous minutes: from the organization's records and the meeting's own entry; from the notes where the records are silent. The author is the organization's attendee who brought the notes. |
| Language | The language the client reads, which is the notes' unless the records say otherwise. Everything in the file (the headings, the header labels, the columns, the kind) is in it, in the terms the organization's earlier minutes use; with none, the terms minutes-spec.md "Terms" gives. |
| Audience | Always external: the client and anyone between (an intermediary, another contractor). The house-style check is always on. |
| House style | The characters and heading forms the organization bans in external documents, from the request or the organization's records, asked once as above when nothing says; the usual set is the default. Left out of the minutes file when it is the usual set, which the helper then applies whole; written into the file's `style` only when the organization's set differs, in the same shape the deck skill (html-deck-from-outline) uses, so that an organization declares it once. |
| Logos | The client's logo and the organization's wordmark, from the organization's brand folder and the partner assets it already holds. The client's first. A logo the organization does not hold is not fetched: the one held stands alone, and with neither the header carries the organization's name in type. |
| What stays internal | Derived by the split in phase 1 and listed at its checkpoint. |
| Output names | Derived: `YYMMDD <project> <minutes>`, with the organization's word for minutes in the minutes' language (`260101 Example Project Minutes`), or the organization's own pattern where its earlier minutes show one. No meeting kind in the name, since the date tells meetings apart, and no client name, since the client reads it. In the minutes folder of this client's project folder; next to the notes when the organization has none. |

## Workflow

### Phase 1: Split the notes

Before the split, read the writing set's pages for a text the client reads: [readers.md](/docs/writing/readers.md), [sentences.md](/docs/writing/sentences.md), [facts.md](/docs/writing/facts.md), [outside-readers.md](/docs/writing/outside-readers.md) and [house-style.md](/docs/writing/house-style.md); the composition rules below are the minutes' sharper form and win where the two differ.
Read the notes whole, then sort every statement into the sections it feeds: a decision (both sides agreed to it), a question and its answer, an item to confirm (left open, to be checked), an action (someone does something by some time), the next meeting, or internal (stays in the organization's own record).
A statement may feed two: a decision that is also an action goes to both, an answer with an open end to the questions and to the items to confirm.
A figure the organization quoted in the room crosses under the question it answered or, when no noted question asked for it, under the items to confirm, and the checkpoint names it so that the user can strike it.
An action the other party does on its own (getting an internal approval, booking a room) is not listed; what both sides wait on is.

Apply the composition rules below while splitting.
Show the split (checkpoint): the derived facts in one line (the title, the date, the place, the attendees, the file name and folder, the logos, the language), then the decisions in one line each, the questions and answers, the items to confirm, the actions with their owners and planned dates, the next meeting, and what stays internal, with the house-style question at the end when it is open.
The user corrects anything; the corrected split is written, not argued.

### Phase 2: Write the minutes file

Write the minutes file as [minutes-spec.md](references/minutes-spec.md) defines it: `file`, `lang`, `kind`, `title`, `logos`, `style` only when the house style is not the usual set, `meta` (four rows: date and time, place, attendees, author; no distribution row and no subtitle), then `sections`, numbered in their headings and in this order:
overview (two sentences at most, what the meeting went through), decisions, questions and answers, a reference table where the room was given several figures (unnumbered, "Reference."; one figure stays in its sentence), items to confirm, actions (a table of item, owner, planned), next meeting.
A section with nothing in it is left out.
Every string is final text in the minutes' language.
Nothing listed as internal at the checkpoint enters the file.

In the same run, write the organization's own record: what stayed internal, and what the meeting taught about the client that the records did not hold (the next meeting's date and place, a name, a title, an end time).
It goes to the meeting's entry on the organization's board where there is one, else to the client's project page as a dated note, else to a Markdown file beside the minutes named `<file>-internal.md`; the notes themselves stay untouched.
The delivery names where it went.

### Phase 3: Render and check

Run the helper, or write the HTML by hand from minutes-spec.md "Markup and style".
The helper is `scripts/render.py` in this skill's directory: on disk in a copy or a plugin, and through SkillCDN read with `read_repo_file` at its path and saved in the run's folder.
The run has a folder of its own in the host's scratch or temporary space, outside the organization's records, with a `draft` folder in it for every render, so that no draft, no picture and no helper is written where the client's documents are kept; the minutes file alone is written in the client's folder, where its logo paths resolve.
Run it with the Python that has Playwright:

```
python render.py <minutes.json> --out <draft folder> --png
```

It refuses a file that fails the house-style check and lists each offending string with its path in the file (`$.sections[2].items[0].body`) and the character's name; fix the minutes file and run again (`--check-only` runs the check alone; `--no-check` renders a draft for a look, and the delivery never uses it).
It writes `<file>.html` with the stylesheet inline and the logos embedded (paths relative to the minutes file;
a missing file is reported and renders no mark), prints `<file>.pdf` at A4 with the page number in the foot and says how many pages it has, and with `--png` saves `<file>-preview.png`, a full-page image of the HTML, beside them; `--sheet` tiles the PDF's pages into `<file>-pages.png` where PyMuPDF is installed.
What the helper did in runs is in [tool-notes.md](references/tool-notes.md).

### Phase 4: Look and deliver

Look at the preview, then at the PDF page by page (the host's PDF reader, or the sheet) for the page breaks.
Fix in the minutes file and render again until these hold:

- No table row is cut across pages and no heading sits alone at a page's foot.
- Nothing but black, grays and white in the document's own type, rules and cells; the logos keep their own colors, a line of text's height, the client's first.
- The header table has its four rows; every decision is one sentence, with its actor where one side does it; every action has an owner and a planned date or event; a figure from the room carries its caveat.
- Nothing internal, and nothing the notes and the records do not say.
- Every line broke at a space, never inside a word (Korean with `keep-all`); no owner or planned value in the actions table wraps, which the table's `widths` fix.

Show the preview, by its path or attached where the host attaches files (checkpoint).

Copy the HTML and the PDF from the draft folder into the client's folder, beside the minutes file; a file already there that this run did not write is not written over without the user's word.
Deliver the two by path, the minutes file beside them, the page count, the house-style verdict, the list of what stayed internal and where the organization's record was written, and what the user should confirm before sending: an attendee's title or a missing name, the place's official name, a date the notes left open, a time or a figure that rests on the notes alone.
The preview, the sheet and the drafts stay in the run's folder: they are working files, not something sent.
Then stop: sending and sharing are the user's word, as separate steps.

## Composition rules

What reviewers send minutes back for.
Apply them in phases 1 and 2, not after; [review-notes.md](references/review-notes.md) keeps the notes in their general form with the move that answers each.

- **Grayscale only.**
  Black type, gray rules, a light gray header cell; no colored title, side bar or accent, which read as machine-made.
  The logos are the one color on the page.
- **A section title is bold text over a thin rule**, not text beside a vertical bar.
- **Logos small, client first**, a hairline between them, on the top rule; the document kind ("Minutes") at the right in small gray type.
- **The header table carries four rows**: date and time, place (its official name), attendees (the confirmed names with titles, then "and others" when the room was fuller), author (a name, no date).
  No distribution row, no subtitle under the title.
- **Prose, not labels.**
  Numbered items; a table only for the actions and for figures given in the room.
- **Open items are "items to confirm"** (Korean 확인사항), not "pending" or "under discussion".
- **Actions carry "planned"**, not "due": a date, "the next meeting", "on delivery".
- **Firm where it is a decision** (who owns what, what is delivered).
- **One to three pages.**
  Longer minutes are cut, not shrunk.

## Hard rules

- Content comes from the notes and the organization's records.
  No decision, figure, name or promise the notes do not contain; where the notes are silent, the minutes are silent or say the item is to be confirmed.
- Nothing internal crosses: no contract amounts, no partners or terms of the organization's own contracts, no costs or staffing, no remark about the client, nothing said for the room's own ears.
  The split checkpoint lists what stayed out, and it is written into the organization's own record in the same run.
- The minutes pass the declared house-style check before they are delivered.
  A client's logo is used only when the organization already holds it as an asset.
- The HTML and the PDF are rendered from the minutes file, never edited by hand; every change goes through the minutes file, and both files are delivered every time.
- The preview and the PDF's pages are looked at before the delivery.
  A render the agent has not seen is not delivered.
- The minutes are sent and shared only on the user's word, as separate steps; the skill never emails, posts or publishes them.

## Terminology

- **Minutes file**: the JSON that holds the minutes, the header and the sections; the single source the HTML and the PDF are rendered from.
- **Split**: the sorting of the notes into decisions, questions and answers, items to confirm, actions, the next meeting, and internal.
- **Items to confirm**: what the meeting left open and someone checks; a section, never "pending".
- **Planned**: the column that says when an action is meant to happen: a date, the next meeting, delivery.
- **House style**: the characters and heading forms the organization bans in external documents, checked before the render; declared in the minutes file's `style` only when it differs from the usual set.
- **Usual set**: the default house style: middle dots in every form, the em and en dashes and the horizontal bar, circled numbers, and bracketed heads.
- **Internal record**: the organization's own note of the meeting (a board entry, a project page, a file beside the minutes), where its judgments and what stayed out of the minutes go.
- **Preview**: the full-page image of the rendered HTML, and the PDF's pages, looked at before the delivery and removed after it.
