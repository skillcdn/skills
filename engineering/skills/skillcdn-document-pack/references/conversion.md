# Conversion: from each format to Markdown

What converts a format is whatever the machine has; this page says how to look, what each format keeps, and what to do with what is lost.
Values here are discovered at run time; nothing is pinned.

## Finding a converter

Look before converting, in this order, and tell the user what was found:

1. A converter already installed: a document converter that reads many formats and writes Markdown (`pandoc --version`; it does not read PDF), a PDF text extractor with its companions (`pdftotext -v`;
   `pdftoppm` renders a page to an image and `pdfimages` pulls the pictures out, in the same poppler tools), the office suite's own command line (`soffice --version`), or a Python with the libraries that read PDF with the sizes of its text (PyMuPDF, `python3 -c "import fitz"`), Word and spreadsheets (`python3 -c "import ..."`).
   The host's own file reading often reads PDF, Word and spreadsheets too; when it does, it is the simplest path for a few documents.
   Where none of these is there, a Word file, a deck or a workbook of the XML formats (`.docx`, `.pptx`, `.xlsx`) is a zip archive of XML that the standard library of the runtime at hand reads: a heading by its paragraph's style, a tracked change by its insert and delete elements, a slide's notes in a part of their own, the pictures as files in the archive.
   For a PDF, this skill's scripts are the first path where Python is at hand ([pdf.md](pdf.md)); their libraries are permissive, where PyMuPDF is AGPL and the poppler tools GPL, which matters where tools are handed on with a setup.
2. Something installable without administrator rights, with the user's agreement: a package of the language runtime at hand (`pipx`, `npx`), named as the user's platform installs it that day.
3. For images and scans, the agent's own vision model: look at the image, write what it shows.
   A model that takes no pictures opens neither, nor a PDF: [no-vision.md](no-vision.md).

A format nothing converts is reported with the files that have it, and what would convert them, and left out of this run.

## The originals

Every source file goes into the pack as it is, but for one the user kept out at the layout checkpoint, copied unchanged into `sources/` of the document set its documents belong to ([layout.md](layout.md) "Document sets"), before anything is converted from it, and the document names it in its front-matter `source`.
Its name is kept, letters of any script with it, except that spaces and the characters a link or an LFS pattern cannot carry are replaced with hyphens, and the set's map names the original by the name it had.
It is what an agent opens when the converted text is not enough: a figure described in a sentence, a table flattened, a scanned page transcribed.
A result names it with the document and says where its bytes are; the hosts send it as a download, so a place in it is said in words ("page 12 of the original").
A file over what the host takes as it is (100 MB at GitHub, checked 2026-10) goes through Git LFS (`git lfs track "<pattern>"`, with the user's word), and a reader of the pack is sent to where the host serves the file.
Nothing is stripped from an original and nothing is edited in it; a file that cannot be in the pack is a file for a private repository.
An encrypted original goes into `sources/` as it is: SkillCDN opens no original and takes no password, so converting it needs what the user gives to open it on this machine, which stays out of the pack, its commit and the notes.

## What each format keeps

| Format | What survives conversion | What to check |
|---|---|---|
| Word (`.docx`) | Headings by style, lists, tables, footnotes, embedded images (`pandoc --extract-media=<dir>` writes them out) | Headings made by hand (bold text on its own line) arrive as paragraphs: promote them. Tracked changes are accepted or rejected before converting (`pandoc --track-changes=accept`, or `reject`), as the layout checkpoint settled, the default being to accept them; comments are dropped, since they are the editors' words and may name people. |
| PDF, text-based | The text in reading order, mostly (`pdftotext -layout` keeps columns apart); headings only from a reader that gives the sizes of the text (pdfplumber's characters, PyMuPDF's `page.get_text("dict")`), since plain text extraction carries no sizes; pictures stored as images with `pdfimages -png`, and none of those drawn with lines, which [pdf.md](pdf.md) renders | Two-column layouts interleave: convert by region or fix by hand. Hyphenation at line ends. Running headers and footers repeat on every page: strip them. |
| PDF, scanned | Nothing; the pages are images | Render each page to an image (`pdftoppm -r 150 -png`, or PyMuPDF's `get_pixmap`), read it with the vision model and write the text, page by page, with a heading per page or per chapter. The page images are not kept, since the original in `sources/` is the image; a figure on a page is kept as a figure is. |
| Slides | Titles as headings, bullets as lists, notes when exported | One slide per section, the deck as one file or one per part; speaker notes under the slide's bullets as a paragraph. Pictures described. |
| Spreadsheets | Sheets as tables | One document per workbook, a heading per sheet, a table per sheet; a sheet too wide for a table is described in a paragraph and its columns listed. Formulas become values. |
| HTML, a wiki export | Headings, lists, tables, links | Navigation, menus and footers come along: cut them. Relative links to other pages of the export become links to the files they became. |
| Chat and email exports | Messages in order | One file per thread or per day, a heading per message with who and when, the body as paragraphs; attachments listed, not embedded. Personal data is the first thing to point out at the layout checkpoint, with the repository's visibility. |
| Plain text, Markdown | Everything | Add the front-matter and the headings the text supports. |

More on a row, by its first cell:

- **PDF, text-based**: in a specification with numbered sections and no bookmarks, the headings are numbered lines ("1.", "5.2.1") that a numbered list imitates: take the source's table of contents as the outline and make a line a heading only where its number and its first word match an entry of it, joining a heading broken over two lines before the match.
  A ruled table with merged cells (a bit layout) extracts with the merged cells empty: a field's range is read from the line below the table in the body, where the source spells it out; a table without rules comes in as lines, one per row.

## Keeping the structure

- Headings keep their levels; the file's title is a level-one heading or the front-matter title, and the sections start at level two.
- Tables stay tables where they have a handful of columns; a wide table becomes a paragraph per row or a list, and the note says the source has the table.
  A long table stands in sections of a few dozen rows, each under a heading that names the table and its first and last row, the header repeated ([layout.md](layout.md) "Headings").
- What the original sets in a fixed-width font (a definition in a notation, a table, a hierarchy or a bit layout drawn with characters) is a fenced code block with its indentation and alignment, every character at its column, a blank cell a run of spaces, one block across a page break; never rewritten as a Markdown table.
  Where a PDF places each word by position, every common extractor, `pdftotext -layout` too, joins the words with one space: every later cell moves left and nothing looks wrong.
  Take such lines from the script of [pdf.md](pdf.md).
- Footnotes go to the end of the section they belong to, or to a "Notes" section at the end of a short document, as text; a reference-style footnote is a link to its own note.
- Cross-references become links to the file that holds them, root-relative (`/docs/billing.md`) when it is in another set, with the section as the fragment: the words its heading begins with, in lower case, joined by hyphens (`040-4.2.7-to-4.2.8-carrier-loss.md#4.2.7`).
  A reference to a section of the same file names the file too; one to a document the pack does not hold stays text.
  The check reports a fragment that names no section (`fragment_not_found`).
- Invisible characters a text layer carries (a Hangul filler, a zero-width space) are taken out, from the body as from the front-matter: a document's title or description that holds one is dropped, a heading that holds one loses its name in the outline, and the check says at most that the document has no title, never why.
- Page numbers, running headers and footers, and the source's own table of contents are dropped, the table of contents once it has served as the outline where the headings need restoring ("What each format keeps"): the maps and the headings replace them.
- Equations, forms and diagrams that do not survive are marked with one line where they were, in words, since the hosts send an original as a download and a link into a page of it does nothing: "A diagram of the payment flow is on page 12 of the original."

## Figures and images

An image an agent cannot see is a hole in the document, and a picture is part of the document it belongs to.
For every image that carries meaning:

- Keep the image file beside the document, in an `images/` folder of the set, and link it from where it was with alternative text that says what it shows in one sentence.
  The index searches those words and embeds no picture; the check reports a picture without any words, and a picture that is not there.
- Under a figure that carries meaning (a chart, a diagram, a screenshot of a setting), write a caption paragraph with what the figure says: the values a chart shows, the steps a diagram draws, the labels of a screenshot.
  This is what a search finds and an agent reads; the picture is for a person, and the outline of the document names it with its words.
- A decorative image (a logo, a divider, a stock photograph) is dropped with no note.
- A scanned page or a photograph of text is transcribed in full, as text, with a line that says it was transcribed from an image, so a reader knows to check the original for a doubtful character; the page image itself is not kept, since the original in `sources/` is the image, and a figure on the page is kept as any figure is.

The server runs no vision model: what the agent writes at conversion is all a search will ever know of a picture.

## Checking a conversion

For a PDF, the page check of [pdf.md](pdf.md) where the scripts run: it finds the page that went missing, which a reading of three files does not.
Then open three converted files against their sources and compare: the headings, a table, a list, a passage in the middle.
Count the sections `npx @skillcdn/cli@latest check` reports for a document against the headings of the source.
Where a document lost something the agent cannot restore, the note in the file says so and names the source.
