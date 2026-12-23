# Browser: what its skills share

The skills that read a website or render a page with a browser (the card-news study, research and build, the deck draft, the minutes draft, the two Meta Ad Library skills, and any skill that looks at a page it made) share how browsers behave for an agent:
what a browser the agent drives can do and how hosts differ, how a headless Chromium-family browser is launched from a shell, how a page is read in full and its images taken, what stops a reading and the ways around a wall of the host, how an HTML page the agent wrote becomes PNG or PDF, how frames of a public clip are captured, and how a clip is cut from a video and laid into a rendered page.
That lives here once, one file per topic, kept current in one place.
Each skill includes the page every run of it needs, links the rest from the phase that reads them, and carries its own workflow, checkpoints, verdicts and rules itself.
What one site does (its labels, its prompts, the keys of its JSON) stays with the skill or the family that reads that site.

| Document | Holds | Read |
|---|---|---|
| [`driven-browser.md`](driven-browser.md) | A browser the agent drives: the capabilities to look for and how to recognize them, the browser an agent account is started with, the window and the viewport, screenshots and zoom, real clicks against script clicks, prompts and walls, data embedded in a page, pace. | Before the first page is opened in a driven browser, or when a browser tool misbehaves. |
| [`signing-in.md`](signing-in.md) | An agent account's own sign-in at a service, beside the console's own way (`fill_secret` and `keep_secret`, the clipboard in `chrome`): what asks for one and what is asked of a person, the page first and a secret's host, a secret typed in each browser, a field in a frame, codes, a password changed, a token or an authenticator key a page shows, what can still be seen and what follows. | By an agent account that holds a service's sign-in, before the first secret is used. |
| [`headless.md`](headless.md) | A Chromium-family browser from a shell: `playwright-core` borrowed or installed and the browser found by channel, a browser download asked first, Playwright from Python, driving a page from a script with the capabilities of a driven browser, the bare browser with `--dump-dom`, waiting for a page, screenshots, PDF, long runs with a script's load log, output and cleanup, the check before the first message. | Before the first launch from a shell. |
| [`reading-pages.md`](reading-pages.md) | Reading a page in full: which tool reads what (a fetch tool, a driven browser, curl), the sign that the end was reached, walls, pages that render by script, the images on a page, downloading a file, pixel sizes. | Before the first article or site page is read. |
| [`walls.md`](walls.md) | What stops a reading and what follows: a page's wall; a check that the visitor is a person, carried through; a site's pause; the host's wall, how it is recognized and checked before the first message, the ways to the same material in their order with what each lacks, the go-ahead and the fall-through, saying which way was taken; a service with no other way. | When a page, a site or the host stops a reading; by the skills that read a site, from the check before the first message. |
| [`rendering-html.md`](rendering-html.md) | An HTML page the agent wrote, rendered: boxes at native size and an export mode, serving the page and the host's preview, PNG at the canvas size, PDF at a declared page size, fonts, the line check, looking at a render at native and phone size, a contact sheet of many pages. | Before the page is written, and again before it is rendered and looked at. |
| [`video-frames.md`](video-frames.md) | Frames of a public clip: a watch page in a headless browser, a direct media address with ffmpeg, a driven browser with a script or by hand, and what a frame records. | When a clip is a source or a subject. |
| [`video-clips.md`](video-clips.md) | A clip cut from a public video: ffmpeg and a downloader for page videos and how to recognize them, where the video comes from, the frame sheet, which range, the cut, the poster, a clip composited into a rendered page as mp4, the frame sheet of the result, and what a clip records. | When a slide or a page is to carry a moving clip. |

## Who reads this

What each skill reads here, and for which step.
Whether a page arrives with a skill or is read when its phase comes is the skill's own choice and moves as a skill is trimmed: the skill's phases say when each page is read, and `npx @skillcdn/cli@latest check` prints for every skill the shared pages returned with it.

- [`instagram-card-news-format-study`](/design/skills/instagram-card-news-format-study/SKILL.md) (design) steps carousels in a driven browser:
  `driven-browser.md` when a browser tool misbehaves, `headless.md` for a host with a shell and no browser tool, where a script of the run's own drives a headless browser the same way, and `walls.md` from the check before its first message, for the site's wall against some hosts; what Instagram itself does is in the repository's set [`docs/instagram/`](/docs/instagram/README.md).
- [`web-card-news-topic-brief`](/product/skills/web-card-news-topic-brief/SKILL.md) (product): `reading-pages.md` for its reading of the articles, `walls.md` for a source's site the host cannot reach, and `video-frames.md`, `video-clips.md` and `headless.md` for the phase that captures a clip.
- [`html-card-news-from-brief`](/design/skills/html-card-news-from-brief/SKILL.md) (design): `rendering-html.md` for the build of its page, `headless.md` for the export and `video-clips.md` for its video slides; it carries the helper that cuts a clip and composes a slide's mp4.
- [`html-card-news-batch`](/design/skills/html-card-news-batch/SKILL.md) (design): `rendering-html.md` for the contact sheet it makes of each post.
- [`html-design-variations`](/design/skills/html-design-variations/SKILL.md) (design): `rendering-html.md` and `headless.md` for the render of its looks.
- [`html-deck-from-outline`](/design/skills/html-deck-from-outline/SKILL.md) (design): `rendering-html.md` and `headless.md` for the print and the review.
- [`html-product-deck`](/design/skills/html-product-deck/SKILL.md) (design): `rendering-html.md` for the look at its render and `headless.md` for the driver its helper launches.
- [`html-meeting-minutes-from-notes`](/operations/skills/html-meeting-minutes-from-notes/SKILL.md) (operations): `rendering-html.md` and `headless.md` for the print and the review; its helper prints an A4 document with the browser's page numbers.
- [`html-korean-quotation-from-request`](/operations/skills/html-korean-quotation-from-request/SKILL.md) (operations): `rendering-html.md` and `headless.md` for the print; its helper measures each A4 page in the browser before it prints, and continues a detail sheet that is over.
- [`meta-ad-library-creative-research`](/marketing/skills/meta-ad-library-creative-research/SKILL.md) and [`meta-ad-library-rising-products`](/product/skills/meta-ad-library-rising-products/SKILL.md) (marketing and product) reach these pages through their own set,
  [`docs/meta-ad-library/`](/docs/meta-ad-library/README.md), which keeps what the library's site does and links here for what any browser does, and `walls.md` for the order of the ways when no route into the library works.
- [`instagram-post-scheduling`](/marketing/skills/instagram-post-scheduling/SKILL.md) (marketing): `driven-browser.md` for the capabilities of the signed-in browser, and `signing-in.md` for an agent account that holds the sign-in; what the site's own dialogs do is in [`docs/instagram/`](/docs/instagram/README.md).

A page a skill includes is declared in its `skillcdn.include` by its root-relative path (`/docs/browser/<topic>.md`) and arrives with the skill wherever SkillCDN serves it; the rest are read with `read_repo_file` at `docs/browser/<file>` through the repository connection when the phase that links them comes.
A mount below the root, a plugin and a copy of a skill lack the linked pages, and each skill's Requirements say in one sentence where a file of the pack is read then.
What a skill cannot work without (its workflow, its checkpoints, its verdicts, its hard rules) stays in the skill.

## What every browser skill does the same way

- **The tool is a capability, not a product.**
  A skill names what it needs (a browser the agent drives that can navigate, click with real input, zoom and run a script in the page; a shell with a Chromium-family browser; a fetch tool) and how to recognize it by what a tool does, never by a product's tool names, which every host renames within months.
  A product appears only as a dated example.
- **Reading is signed out, nothing past a wall, and a check carried through.**
  A skill that reads a site signs in nowhere; one that works in an account says so in its own rules, and an agent account's own sign-in is [`signing-in.md`](signing-in.md)'s.
  A prompt that only covers a page is closed by its own control; a login, a paywall, a consent the content needs or an age gate ends the reading, with no form filled.
  A check that the visitor is a person (a CAPTCHA, a browser check) ends nothing: the agent passes it where it can and a person where it cannot ([`walls.md`](walls.md)).
  A browser the user already signed in is theirs: read what the skill needs and touch nothing else.
- **A site the host cannot reach is said so, and the ways around it are taken in their order.**
  A site that refuses the host's network from its first page is a wall of the host, not of the page:
  the skill says so when it happens, takes the first of the ways in [`walls.md`](walls.md) that the host allows (a browser of the user's own, an agent where the site answers, the material where its owner publishes it,
  material the user carries, a substitute), in its own rungs, falling to the next when one fails, and says in the step's message and in the delivery which way was taken and what the result lacks.
- **One page at a time, at a person's pace.**
  A couple of seconds between loads, nothing in parallel, retries counted as loads where a skill sets a budget.
- **A download is asked first.**
  `playwright-core` installs without a browser; a browser download (`npx playwright install chromium`, Python's `playwright install`) is said and agreed to before it runs.
  A borrowed install is preferred to any install.
  The two programs an agent account's browser needs are its own to keep ([`driven-browser.md`](driven-browser.md)).
- **No window on the user's screen but one they agreed to.**
  A headless run opens none.
  The bare browser is never started without a profile folder of the run's own, which on Windows otherwise opens a window in the user's own browser session, nor without `--headless=new` but for a window the user agreed to, to pass a check in ([`walls.md`](walls.md) "A check that the visitor is a person").
- **A render or a screenshot that was made and not looked at was not read.**
  The review names the file it read, at the size its reader will see it.
- **Site facts carry their day and the way to find them again.**
  What a site shows, where a control sits and what a label says change without notice; a host's behavior carries the month it was seen.
- **Screenshots and downloads stay in the run's folder.**
  Nothing rendered or downloaded enters this repository; a frame, a photo or a clip is cited by its address and time.

Each skill states what applies to it in its hard rules, in the form its workflow gives them, so that they hold where these pages do not travel.

## How these pages are written

Each page is organized by topic and says what holds now, so that an agent finds a fact where it would look for it, not where it was learned.
A fact about a host's browser or a site that can go stale carries the month it was checked, at the end of the sentence, and names the host only as "one host": hosts rename their tools and the fact is about the behavior.
A fact about how a browser works carries no date and changes when a run finds it wrong.
The evidence that makes a fact credible (what a screenshot showed, an error text, a size) sits in the sentence it supports.
No chronological log, no run narrative, no product, account, outlet or client from a run.

## Adding what a run taught

A browser or a host that behaved differently for any skill that uses it (a tool that timed out, a click that did nothing, a wait that was not enough): the topic section of the page it bears on, the sentence changed rather than a note appended.
What one site did (a label, a prompt, a key, a limit): the set of the family that reads that site, or the skill's own `references/tool-notes.md`, with the day.
An edge of one skill's own phase (its own artifact, its own script): that skill's `tool-notes.md`, in the same shape.
An agent running a skill without the repository at hand reports the finding in its delivery, for whoever maintains the skill.
For authors, what belongs here and what stays in a skill is in the repository's guide, `guide/tools/browser.md`, on the git host.
