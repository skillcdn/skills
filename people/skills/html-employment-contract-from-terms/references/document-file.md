# The document file

The shape of the JSON a paper is rendered from, one file a paper, read by `scripts/render.py`; [document.example.json](../assets/document.example.json) shows most kinds of block, and its clauses are there for the shape alone.
Without the helper the same content is written as HTML by hand, numbered and checked by reading.

## The head

`file`, `place`, `lang`, `title`, `signing` and `blocks` are in every file.

| Key | Says |
|---|---|
| `file` | The name of the output, without an extension or a folder |
| `place` | `KR`, `US-TX`, `US-CA`, or with a city's rows in the table its code (`US-CA-LA`): the same as the law table's. It sets the paper size (Letter in the United States, else A4; `page` overrides) |
| `lang` | `ko` or `en`: the words the helper adds, the letters of a sub-list, the font |
| `title`, `footer`, `number` | The heading; the foot's left (the title when left out); the document number in the foot, once the signing gave one |
| `numbering` | `article` (제1조, paragraphs 1. 2., sub-items 가. 나.; Korean), `section` (1., 1.1, (a); English, and a Korean notice, whose parts are then cited by their titles) or `none` (a letter: headings and paragraphs, and a mark that names a clause becomes its title) |
| `density` | `normal`, `dense` or `compact`: another is tried when the signature stands alone on the last page, which the helper says with `--png`; where that does not help, `keep` the last clause and the signature together |
| `signing` | `paper` or `electronic` |
| `consents` | Each consent's key with `true`, `false`, or `null` until the person has answered: a final paper signed electronically stops on a `null`, and on paper both boxes print empty for the person's hand |
| `signed` | Only for the filled copy: `{"company": "2027-03-02 13:58:41", "employee": "..."}`, the times the signing recorded, by the `as` of the signature block, written into a copy of this file; with no `--law`, since nothing is decided anew. The output is then `<file>-signed-fields.pdf` |
| `style`, `font` | The house style where it is not the usual set (`{"usual": true, "forbidden": {"~": "tilde"}}`), and the organization's own typeface |

## Blocks

`blocks` is a list, in the order of the page:

| Block | Is |
|---|---|
| `{"key", "title", "basis", "body"}` | A clause. `basis` lists ids of the law table, or `"agreed"`. `body` holds strings, `{"text", "items"}` for a paragraph with a sub-list, and any block below |
| `{"heading", "body"}` | A heading with no number, for a part that is no clause |
| `{"plain"}`, `{"lines": [...]}` | A paragraph with no number (`"small": true` for a note); lines kept as lines, for an address |
| `{"quote": [...]}` | A law's own words, set in from the margin; a list inside the list is one step further in. It keeps the law's characters: the house style is not asked of it |
| `{"table": {"head", "rows", "widths", "align", "th", "sum"}}` | `widths` in percent, `align` a letter a column (`l`, `c`, `r`), `th` the columns that are headings, `sum` the column whose last row must be the sum of the rows above |
| `{"confirm": {"title", "lead", "name", "rows"}}` | The table of terms the person confirms: `[["@wage@", "what it says"]]` |
| `{"signature": {"date", "parties", "to"}}` | `date` and `to` stand above and below the parties, where they are given. Each party has `as` (`company`, `employee`), `heading`, `name`, `label`, `rows`; in Korean also `mark` (`(인)`) and `printName` |
| `{"keep": [...]}`, `{"break": "page"}` | Blocks held on one page; a new page |

A cell is a string, `{"consent": "<key>"}`, or `{"text", "th": true, "span": [columns, rows]}`.

## Marks inside a string

| Mark | Becomes |
|---|---|
| `@wage@`, `@leave.payout@` | The number of the clause with that `key`, or of the paragraph `{"key": "payout", "text": ...}` in it; in Korean a paragraph of the same clause is written 제2항 alone. A clause of one paragraph gives it no number. A `key` is a letter and then letters, digits or `_`: `job_title`, no hyphen |
| `[?start date]` | A value nobody has given yet, or a whole sentence the user is to confirm: marked in a draft, and stops a final render. Never `""` in its place: a cell beside its heading, a party's name or its row left empty stops a draft too |
| `[_]` | A blank to write in by hand, on paper only |
| `**words**` | Bold |

A number of a clause or a paragraph typed by hand is a mistake waiting for the next edit: always the mark.
A mark written almost right (`@job-title@`, `[ ?day]`) stops the render, in the footer and the number too; an email address is none.

## Running it

```
python render.py contract.json pledge.json --law law.json --out <folder> --draft --png
```

| Exit | Meaning | Then |
|---|---|---|
| 0 | Written. The lines above it are for the review: clauses that rest on a row nobody read in full or that depends, and rows that apply and no clause cites | Phase 6 |
| 1 | Nothing written; each problem with its file | Fix the file. An open value is asked for, never filled in |
| 2 | A wrong command line | Fix the command |
| 4 | The HTML alone: no Playwright in this Python, or no browser that starts | See [headless.md](/docs/browser/headless.md), or print it from a browser: the paper size of the place, margins of 17 mm (22 at the sides on Letter), background graphics on. It has no foot: turn the browser's page numbers on, write the footer, the document number and, in a draft, the word into a `plain` line at the top, and say so |

- All papers of the set are given in one command, so that a rule carried by one of them is not reported as missing.
- A row reported as cited by no clause may be right: a rule on what is kept, or on what is handed over beside the set. Say which.
- It runs with a Python that has Playwright, and launches the Chrome or Edge already there; `--browser-check` tries it, and PyMuPDF, which gives the page pictures. With neither, a virtual environment in the run's folder (`python3 -m venv`, `pip install playwright pymupdf`, no browser download), said in a line before it is made.
- `scripts/korean_wage.py --annual <won> --minimum <won> --overtime <hours>` splits a Korean wage into base pay and an allowance, and holds it against the minimum; `--help` says the rest.
