# Tool notes: what the helper and the browser did

How `scripts/render.py` and the browser behaved in this skill's own phases, by topic, as it holds now.
A fact that can go stale names where it was seen and the month.
What any skill that renders a page shares is in the repository's [`docs/browser/`](/docs/browser/README.md).

## The Python

- The helper needs a Python that has Playwright: `python3 -c "import playwright"` answers in it.
  Look in this order: the shell's own Python; a virtual environment the user or the host names; one the organization's records name for its documents.
- With none, the driver alone goes into a virtual environment in the run's folder (`python3 -m venv`, then `pip install playwright`, with no browser download), which is said in a line before it is done.
  The system Python is changed only on the user's word.
- With no Playwright at all the helper still checks the file and writes the HTML (exit 4), and [quote-spec.md](quote-spec.md) "Markup and style" is enough to write the HTML by hand.

## The browser launch

- Playwright from Python launches the installed Chrome by channel with no browser download; the helper tries `chrome`, then `msedge`, then Playwright's own Chromium, and the first that launches measures and prints.
  `--browser-check` runs that loop alone and names the channel (exit 0), or says what is missing (exit 1): no Playwright in this Python, which "The Python" settles, or no browser that launched, which the next line does.
  Left as it is, the render ends at exit 4.
- Each channel has 30 seconds to start.
  A browser that is installed and does not start in that time (a first-run prompt that waits for a person, a locked profile) is passed over like one that is not installed, so a check that takes a minute and then names no browser, or names Playwright's own Chromium, points at the installed one: a person opens it once on a screen, or Playwright's Chromium is installed on the user's word.
  On macOS the helper gives the browser alone a home of its own for its data as an app (`CFFIXED_USER_HOME`), without which Chrome waits for a person's approval on a screen in an account with no screen session ([headless.md](/docs/browser/headless.md)).
- A render with measuring, the PDF and the page pictures took about 18 seconds a version, of which the browser's start took about 6 and its close about 12 (macOS, Chrome 159, checked 2026-12).
  `vat: both` takes twice that.

## The files

- Through SkillCDN the helper comes in more than one page, some 39,000 characters in all, each page under a header that is no part of the file: save the text alone, the pages joined in order with nothing added between them (the reading command's JSON output gives a page's text by itself, and takes a limit that holds the whole file).
  The copy is whole when it has as many characters as the read says the file has; run with no argument, it prints its usage and exits 2.
- A file name with spaces, Hangul and parentheses, which the output-name pattern and `vat: both` produce, loads and prints: the helper passes the browser a percent-encoded file URL.
- Paths in the supplier record (`logo`, `seal`) are relative to the record, and a path in a supplier object written into the quote file is relative to the quote file.
  A file that is not there is reported and left out, and the render goes on: read the helper's output for the line.
- The pictures are taken of each page box at twice the page's pixel size, 1588 pixels wide, so that small type can be read; they show exactly what the PDF's pages show, the foot included.

## Measuring and the pages

- The helper measures in the browser, not from the file: a name that wraps makes its row taller, so the number of lines that fit a page is not a constant.
  A page fits when its last block ends 3 mm above the foot's rule.
- What one page held, in rows of one line, with the six rows of the supplier block (Chrome 159 on a Mac, checked 2026-12): 18 lines with no terms, 15 with two terms, 14 with three, and two fewer where the VAT is included, for its two closing rows more.
  A line with a description takes about a row and a half (12 lines with no terms, 10 with two), and an item with details takes its lines and two rows more, the head and the subtotal: two items of six details each with two terms, or four of two.
  A cover sheet holds as many items as one page holds lines.
  A count well past these is `split` from the plan on; one near them is rendered as `single` and measured.
- A one-page quote or a cover sheet that does not fit is still written, cut at the page's edge, and the helper exits 3 with how far it is over: the files are for a look, not for a delivery.
- A detail sheet that does not fit is continued: the rows that are over move to a further page with the title, the caption and the table's header row again, and without the table of 수 신, 건 명 and 견적일자.
  A group's head is never the last row of a page, and a subtotal and the closing rows never open one alone.
  The HTML is then written again from the pages as printed.
  A detail sheet of 54 lines in six groups came out as three pages (checked 2026-12).
- Without Playwright, or with no browser that starts, the helper writes the HTML, measures nothing and exits 4: a long detail sheet then prints cut.
  It says so in its output.

## The effort sheet

- Its eight columns are 9 mm, the rest, 10, 11, 19, 22, 20 and 12 mm wide, and the browser lays the table out by its content: a figure, a counter or a one-word role longer than its column widens that column and takes the width from the names.
  The helper then fixes the widths, so that a sheet continued on further pages keeps them.
- At those widths (Chrome 159 on a Mac, checked 2026-12): a counter of two Hangul letters stays on one line; a unit price of seven digits in an item's bold row fills 단 가, and 금 액 holds eight digits, so a larger figure widens its column by about 2 mm a digit;
  a role of six Hangul letters stays on one line in 직 무, a longer one of two words wraps at its space, and a longer single word widens the column.
  An item's name runs to a second line past 72 mm, about 23 Hangul letters with their spaces, and a line's past 68 mm, about 21.
- One page held an item's row and 23 lines of one row with the note on VAT under the table, 24 without it (Chrome 159 on a Mac, checked 2026-12).
  A longer sheet is continued as a detail sheet is: the note goes with the closing row, which never opens a page alone.
- The helper prints the M/M in all and by role, in a line that begins `effort:`, which the preview reads.

## The type

- The stack is the system's Korean sans: Malgun Gothic on Windows, Apple SD Gothic Neo on a Mac, Noto Sans KR or Noto Sans CJK KR on Linux.
  The form's widths hold in each; the weight and the width of the letters differ a little from one system to the next, so a quote and its later revision are printed on the same machine where they will be compared.
  An organization's own typeface goes in `theme`.
- A machine with no Korean font prints boxes in place of the letters.
  The page pictures show it; install a Noto CJK font on the user's word and render again.
- The title's letter-spacing is per title: 9 mm for 견적서, 4 mm for 견적내역서 and 산출내역서, with the same indent before the first letter so that the title stays centered over its rule.
- A group in parentheses in a name, as in 설치 (현장 조립 포함), is kept on one line: where a name wraps, it wraps before the parenthesis, never inside it.
  A group longer than 30 characters is left to wrap.
- A 규격 longer than its 28 mm column (about thirteen characters of digits and letters) wraps wherever it must.
  Keep in it what the request identifies the thing by (the model, where the customer named models) and move the rest to the gray line under the name.

## The seal and the logo

- The seal image is drawn 11 mm wide, centered on 인 after the representative's name, with `mix-blend-mode: multiply`: a scan on white paper needs no cutting out, since the white takes the color of the cell behind it, in the PDF as on the screen (Chrome, checked 2026-12).
  A seal on a colored or gray ground shows that ground as a square: ask for a scan on white.
- `"seal": false` in the quote file renders the quote with 인 alone, for a copy that is signed by hand or sealed on paper; `--no-seal` does it for one render and leaves the file as it is.
- The logo keeps its proportions inside 30 by 9 mm.
  SVG, PNG and JPG embed alike.

## The checks

- The amount checks run before anything is written, and each problem names its place in the file (`$.items[0].details[2].amount`), so that a fix is one edit.
  A quote file or a supplier record that is not there, or is not JSON, is a problem of the same kind (exit 1).
  The house-style check follows, over the strings the customer reads.
- `total` accepts either the supply total or the total with tax, since a person says whichever they have in mind.
