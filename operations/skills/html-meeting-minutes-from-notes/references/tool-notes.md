# Tool notes: what the helper did in runs

How `scripts/render.py` and the browser behaved in this skill's own phases, by topic, as it holds now.
A fact that can go stale names where it was seen and the month; a fact about how the tools work carries no date and changes when a run finds it wrong.
What any browser skill shares is in the repository's [`docs/browser/`](/docs/browser/README.md).

## The browser launch

- Playwright from Python launches the installed Chrome by channel (`chromium.launch(channel="chrome")`) with no browser download, the driver installed with `pip install playwright` into a virtual environment; the helper tries `chrome`, then `msedge`, then Playwright's own Chromium, and the first that launches prints the PDF (Windows, Chrome, checked 2026-10).
  `--browser-check` runs that loop alone and names the channel.
  On macOS the helper gives the browser alone a home of its own for its data as an app (`CFFIXED_USER_HOME`), without which Chrome waits for a person's approval on a screen in an account with no screen session ([headless.md](/docs/browser/headless.md)).
- The whole render, check to PDF and preview, took about five seconds for two pages (checked 2026-10).

## The files

- A file name with spaces and Hangul, which the output-name pattern produces, loads through the `file:///` URL the helper builds from the absolute path and prints.
- The page count is read from the PDF's own page objects by a regular expression; Chromium wrote them in the clear, so the count matched the pages (checked 2026-10).
  When it reads zero, the helper prints no count, and the pages are counted in the PDF reader.
- The preview is a full-page screenshot of the HTML at A4 width, 794 pixels, before the print: it shows the content and the composition, not the page breaks, which the PDF shows.

## The type

- Without Pretendard on the machine, the system fallback (Malgun Gothic on Windows) set the same minutes wider and heavier, and a reader who knew the organization's minutes saw them as less finished than the originals (checked 2026-10).
  The helper therefore loads Pretendard from its documented stylesheet by default, which needs the network at print time; offline, the fallback prints and the delivery says so.

## The style check

- The check walks every string of the file except the skipped keys and reports each offending string with its path, so that the fix is one edit in the minutes file; a file whose `style` lists only a few characters replaces the usual set, which is why `style` is left out when the usual set is meant, or starts with `usual: true`.
