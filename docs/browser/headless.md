# A headless Chromium-family browser from a shell

A shell with Node.js or Python and an installed Chrome, Edge or Chromium renders pages, prints PDFs, takes screenshots and dumps a page's DOM with no window opening.
Skills that render their own HTML and skills that read a site that answers only a browser engine both launch it this way.
Nothing here costs money; a browser download is the one step that is asked first.

On macOS, every route below gives the browser process, and it alone, `CFFIXED_USER_HOME` set to `~/.cache/chrome-devtools-mcp/home`, made for its owner alone where it is missing, unless the variable is set already:
Playwright's launch option `env`, which replaces the browser's whole environment, so the script's own goes in beside the variable (`{ ...process.env, CFFIXED_USER_HOME }` in Node.js, `{**os.environ, "CFFIXED_USER_HOME": home}` in Python);
a subprocess's own environment; in a shell, before the browser's name in that one command (`mkdir -p -m 700 ~/.cache/chrome-devtools-mcp/home`, then `CFFIXED_USER_HOME="$HOME/.cache/chrome-devtools-mcp/home" "<browser>" ...`).
Chrome makes a folder for its data as an app in the account's home whatever profile it is given, and in an OS account with no screen session the system allows that only once a person at a screen approves it, so Chrome waits without a word until the launch times out; with the variable it keeps that data under the folder and starts (Chrome 159 on macOS 27, checked 2026-12).
The folder is the one a SkillCDN Console's runner gives its own browser tool.
Never export the variable to the shell or set it for the whole script: every other tool there would look for its own files and keychain in that folder.

## playwright-core from Node.js

- `playwright-core` is the driver without the browsers.
  Require it from where it is installed, in this order: a neighbouring project's `node_modules`, through `createRequire` of that project's `package.json`, named in the environment variable `PLAYWRIGHT_FROM` (no install);
  else `npm install playwright-core` once into a tools folder outside what is handed over, so that no `node_modules` lands in a deliverable, with `PLAYWRIGHT_FROM` pointing at its `package.json` (no browser download, a few seconds, said in a line rather than asked).
- Launch an installed browser by channel, `chrome` then `msedge`, and fall back to Playwright's own `chromium` where one is installed.
  A channel launch needs a `playwright-core` from the last year or so (checked 2026-10), and the launch is the test: when a borrowed copy fails to launch an installed browser by channel, leave it where it is and install the current `playwright-core` into the tools folder instead.
- Where no browser is installed at all, `npx playwright install chromium` downloads one, a few hundred megabytes: say so and run it only on the user's word.
- Check with one `require` from the shell before a skill's first message: `node -e "require('playwright-core')"` in the folder it is installed in, or with `PLAYWRIGHT_FROM` set.
- Write the scripts as ES modules (`.mjs`), so that they run whatever a neighbouring `package.json` sets as `"type"`; a CommonJS `.js` file fails with a reference error under `"type": "module"` (checked 2026-10).

```js
import { createRequire } from "node:module";
import { mkdirSync } from "node:fs";
import { homedir } from "node:os";
import { join } from "node:path";
const require = createRequire(process.env.PLAYWRIGHT_FROM || new URL("./package.json", import.meta.url));
const { chromium } = require("playwright-core");

// Chrome on macOS keeps its app data under this folder, so it does not wait for an on-screen approval in an account with no screen.
function browserEnv() {
  if (process.platform !== "darwin" || process.env.CFFIXED_USER_HOME) return undefined;
  const home = join(homedir(), ".cache", "chrome-devtools-mcp", "home");
  mkdirSync(home, { recursive: true, mode: 0o700 });
  return { ...process.env, CFFIXED_USER_HOME: home };
}

async function launch(args = []) {
  const env = browserEnv();
  for (const channel of ["chrome", "msedge", "chromium"]) {
    try {
      return await chromium.launch(channel === "chromium" ? { args, env } : { channel, args, env });
    } catch {
      // try the next one
    }
  }
  throw new Error("no Chromium-family browser found: install Chrome or Edge, or run npx playwright install chromium");
}
```

## Playwright from Python

`from playwright.sync_api import sync_playwright`, then `p.chromium.launch()` inside `with sync_playwright() as p`; `launch(channel="chrome")` uses the installed Chrome, with `env=` on macOS as the top of this page says.
`pip install playwright` installs the driver, and `playwright install chromium` downloads a browser: ask first.
Without Playwright, a skill that prints a PDF writes the HTML and says the PDF is printed from a browser's print dialog at the page size with background graphics on.

## Driving a page from a script

Where a skill names this route for a host that offers a shell and no browser tool, a headless browser driven by a script of the run's own stands in for the browser the agent drives.
Every capability in [driven-browser.md](driven-browser.md) "Capabilities, and how to recognize them" is a Playwright call, and what that page says about the viewport, real clicks, prompts and walls, and pace holds unchanged.

| Capability | In Playwright from Node.js (Python: the same calls in snake case, options as keyword arguments, `page.url` a property) |
|---|---|
| Navigate, and report the URL | `page.goto(url, { waitUntil: "domcontentloaded" })`; `page.url()` after a click, which is how a step is confirmed |
| Read the page's text | `page.innerText("body")` |
| Run a script in the page | `page.evaluate(() => ...)`, which returns the value |
| Take a screenshot | `page.screenshot({ path })`: the viewport, to a file the agent reads |
| Zoom into a region | `page.screenshot({ path, clip: { x, y, width, height } })` in a context made with `deviceScaleFactor: 2` or `3`: the region is rendered at that scale (twice the width and the height for a clip at 2), not cut from a smaller image |
| Click and hover with real input | `page.mouse.move(x, y)`, then `page.mouse.click(x, y)`: input to the browser itself, so that a control that shows on hover appears and a carousel's arrow advances, which a `click()` run from `page.evaluate` does not do (driven-browser.md "Clicks that script cannot make") |
| Scroll with real input | `page.mouse.wheel(0, dy)` |
| Set the tab's viewport | `browser.newContext({ viewport: { width, height }, deviceScaleFactor })`, before the first page |
| Save a screenshot to a file | Every screenshot above is a file |

- One run of the script is one page, or one post with its slides: it opens the page, acts, writes its screenshots and what it read into a folder of the run's own under the host's scratch folder, never the folder of what is delivered and removed when the skill's run ends, closes the browser and ends;
  the agent reads the files and gives the next run what it found on them (where a prompt's close control sits, where a carousel's next control sits).
  The first run on a page of a new kind records in that one load what a later step may need (a screenshot, each dialog's controls with their names and positions, the links, the page's embedded data), and a step the agent already knows is written as a condition (press a prompt's close control where one is there), so that a page is loaded again only for what that record did not show.
  A control is addressed by its role and name where it exposes one (`page.getByRole("button", { name })`), else at coordinates read from a screenshot.
  A `chromium.connect` to a `launchServer()` endpoint does not keep a page across shell calls: a client's contexts close when it disconnects.
- The cookies go from run to run in a state file beside the screenshots (`context.storageState({ path })` before the browser closes, `storageState: path` in the next `newContext`), so that the site sees one visitor through the skill's run, as it sees a person's browser; a prompt that returns after some navigations returns here too and is closed the same way.
  Playwright's own temporary profile folder goes when the browser closes; a run cut by a timeout can leave one (`playwright_chromiumdev_profile-*`) in the system's temporary folder: remove the one this run made.

## The bare browser with --dump-dom

One run per URL prints the page as the browser built it, with the page's embedded JSON inside; two to nine seconds a page, and a site that answers only a browser engine answers this.

```sh
"<browser>" --headless=new --disable-gpu --no-first-run --user-data-dir="<a folder kept for the run>" --dump-dom "<url>"
```

- Never start the browser without `--headless=new` and that folder, not even to ask its version: on Windows the bare command, `--version` included, opens a window in the user's own browser session (checked 2026-10).
  On macOS the browser's command alone carries `CFFIXED_USER_HOME`, as the top of this page says.
- One profile folder per run: the site's cookies live there.
  Remove it when the run ends; the browser leaves read-only files that Windows will not delete as they are, so clear the attribute first.
  A profile path near 260 characters makes no profile on Windows and every load runs to the timeout: keep the path short, or put the profile in the system's temporary folder.
- A timeout of about a minute per run.
  Quote the URL: it carries `&` and brackets.
- `--virtual-time-budget=<milliseconds>` lets the page's own scripts finish before the dump, as they would in a window, for a page that is still running when a plain dump returns; on ordinary pages the flag made three runs in twenty hang until killed, against none in a hundred without it, so it is added to such a load only.
  It gives a page time and nothing else: a check that does not pass on its own in that time ends the dump, and the page is read in a browser where the check can be carried through ([walls.md](walls.md) "A check that the visitor is a person").
- Chrome and Chromium print the page; on Windows, Edge printed nothing in the same test (checked 2026-10).
  When the output is empty for every URL, try another browser or a driven browser.
- Find the binary by the `CHROME` environment variable, then the names on the path (`google-chrome`, `chromium`, `chromium-browser`), then the usual install paths of each system.
  A restricted shell may refuse a look at the disk while it allows the run: the run is the test.

## Waiting for a page

- Before a screenshot or a PDF: wait for the network to go idle (`waitUntil: "networkidle"`, Python `wait_for_load_state("networkidle")`), then for `document.fonts.ready`, then about 300 milliseconds for images to finish decoding.
  Without the fonts wait a web font falls back and the render is wrong.
  The wait resolves for a font that failed to load too: how an export finds that out is [rendering-html.md](rendering-html.md) "Fonts".
- A page that loads its content by script: wait for an element the content has (`waitForSelector`), never for a fixed time alone.

## Screenshots

- A screenshot clipped to a rectangle at `deviceScaleFactor: 1` is exactly that many pixels: set the viewport to the canvas and clip to it for a render.
  At 1.5, a 1280 by 720 clip gives a 1920 by 1080 file: set the scale for a frame.
- PNG for a render whose pixels are measured; JPEG at a quality around 90 for frames of a clip.

## PDF

`page.pdf({ path, width: "13.333in", height: "7.5in", printBackground: true, preferCSSPageSize: true })` in Node.js, `page.pdf(path=..., width=..., height=..., print_background=True, prefer_css_page_size=True)` in Python, after the waits above.
The CSS declares `@page { size: <w> <h>; margin: 0 }` and gives every page element that size with `break-after: page`.
Background graphics are off by default: set them on, or every tint disappears.
Without a driver, the bare browser prints too: `"<browser>" --headless=new --disable-gpu --no-first-run --user-data-dir="<a folder kept for the run>" --no-pdf-header-footer --print-to-pdf="<file>" "<file url>"` honors the CSS page size (Chrome and Edge on Windows printed 13.333in by 7.5in pages at 960 by 540 points;
checked 2026-11), and `--screenshot="<file>" --window-size=<w>,<h> --hide-scrollbars` takes the page at that window size; neither runs a script in the page, so a measurement of the layout needs one of the drivers above.
The last rows of such a screenshot are not to be trusted: in most of some twenty shots of one page, the last 45 CSS pixels or so came out blank or, at times, filled with a second copy of the page's top, whatever the scale factor (Chrome 159 on macOS, checked 2026-12).
Shoot a window some 200 pixels taller than what is wanted and cut the image back to its rows.
A skill that prints takes the first route its host has ready, in this order: the driver of its helper's own language, the other driver, the bare browser; it says which it took.
A skill that needs only the PDF and its page count takes the bare browser before a driver is installed for it: the count is read from the file's own page objects, which Chromium writes in the clear, and only a measurement of the layout needs a driver.

## Long runs

A capture of a clip of several minutes runs for minutes: run it in the background and read its output when it ends.
A shell tool's timeout cuts a foreground run; pass a few URLs per call to a script that dumps pages (about eight; sixteen took one to three minutes).

- A script that loads pages for a skill with a budget appends one line per browser run to a log of the run's own (the time, the bytes returned, the address), the retries included: the log is the count the budget is held against.
- Take a script's whole output: a reader that closes the pipe early (`head`, `Select-Object -First`) stops it between pages, and the pages after that are not loaded.
- A script that prints text from pages writes UTF-8 (`sys.stdout.reconfigure(encoding="utf-8")` in Python), or a Windows console stops it at the first character outside its code page, an emoji or a Korean syllable.
- A script that makes a browser profile removes it itself at the end, the read-only files included, so that a shell allowed to run the script needs no other permission to delete; a restricted shell that refuses a change of directory or a variable inside the command takes the same line with the script and its files by their full paths.

## The check before the first message

A skill that needs this names it in its Requirements and checks before its first message: Node.js or Python; `playwright-core` or Playwright, by one `require` where the skill will launch it; and a Chromium-family browser (an installed Chrome or Edge, or Playwright's own), by a launch.
Where the driver resolves, launch by channel and close at once (`chromium.launch({ channel: "chrome" })`, then `msedge`); where it does not yet, run the bare browser once on an empty page, `"<browser>" --headless=new --disable-gpu --no-first-run --user-data-dir="<a folder for the check>" --dump-dom about:blank`, and remove the folder.
On macOS both launches carry `CFFIXED_USER_HOME` as the top of this page says, or in an account with no screen session the check waits and finds no browser.
Without a browser, stop and say what to install (Chrome or Edge, or the download above with consent); without `playwright-core`, borrow or install it as above.
A browser looked for on the disk and not found proves nothing: the launch is the test.
