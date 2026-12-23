# Browser skills

How the skills that read a website or render a page with a browser are written and kept in step, for authors.
What the skills share at run time is the document set [`docs/browser/`](../../docs/browser/README.md), which agents read; this page says what goes there, what stays in a skill or in a site's own family set, how the facts are dated, and how the family is tested.
The family spans areas (marketing's card-news skills and Meta Ad Library skills, design's deck draft, operations' minutes draft and quotation, engineering skills that look at a page they built), which is why the set sits at the root.

## The tool is a capability

A browser is not one product.
A skill's Requirements name what it needs (a browser the agent drives that can navigate, click with real input, zoom and run a script in the page; a shell with a Chromium-family browser `playwright-core` can launch; a fetch tool) and how to recognize each by what a tool does.
The browsing tools of every host are renamed and replaced within months: a product's tool name appears only as a dated example, and the set names a host only as "one host".
The `metadata.tools` value is `browser` for a skill whose tool is the browser itself (a page the agent wrote, rendered to PNG or PDF); a skill whose tool is a site it reads with a browser keeps the site as its family (`instagram`, `meta-ad-library`, `web`).

## What is shared and what stays where

| In `docs/browser/` | In a site's family set or a skill's `tool-notes.md` | In the skill |
|---|---|---|
| `driven-browser.md`: the capabilities and how to recognize them, the browser a console's runner starts an agent account with, the window and the viewport, screenshots and zoom, script clicks against real clicks, prompts and walls, embedded data, pace | What one site shows without signing in, where its controls sit, what its prompts look like, which keys its JSON carries, with the day (the Meta Ad Library set; the Instagram set) | Which pages the skill opens, in what order, and what it records |
| `signing-in.md`: what an agent account's own sign-in at a service needs beside the console's way of typing and keeping a secret, which it links and does not restate | What one service's sign-in screens ask, and which of them stop a run, with the day (the Instagram set) | Whether the skill signs in at all, and what it does where it cannot |
| `headless.md`: `playwright-core` borrowed or installed, the channel launch, the download asked first, Python Playwright, a page driven from a script with a driven browser's capabilities, `--dump-dom`, waits, screenshots, PDF, long runs with a script's load log, output and cleanup, the check | A site's own first-load check, which a browser passes by itself given time, and the flags that give it that time (the Meta set's `page-dump.md`) | The skill's scripts (`scripts/*.example.mjs`, `render.py`) and the environment they take |
| `reading-pages.md`: which tool reads what, read to the end, walls, pages that render by script, the images on a page, downloading, pixel sizes | | What counts as a source, where images are looked for and in what order, what an entry records |
| `walls.md`: a page's wall, a check that the visitor is a person, a site's pause, the host's wall and its check, the ways to the same material in their order with what each lacks, the go-ahead and the fall-through, saying which way was taken, a service with no other way | Where else one site's material is published and which way read it (the Instagram set's own site and portal channel page; the Meta set's hand-carried pages and its API) | The skill's own rungs in its own words, its check before the first message, what each way leaves out of its result |
| `rendering-html.md`: boxes at native size and the export mode, serving and the host's preview, PNG, PDF, fonts, the line check, looking at a render, a contact sheet | | The page's design: slide types, blocks, tokens, what the review looks for and the verdicts |
| `video-frames.md`: the routes, the watch page in a headless browser, ffmpeg from a media address, the driven browser, what a frame records | A platform's player facts that one script depends on, in that script's comments | The capture folder, which frames are kept and why, the entry's fields |
| `video-clips.md`: ffmpeg and a page-video downloader as capabilities, where the video comes from, the frame sheet, which range, the cut, the poster, a clip composited into a rendered page, what a clip records | A platform's bounds on a clip in one kind of post, with the day | Which slide takes a clip, the plan's fields, the review of the frame sheet and its verdicts |

The test for a sentence: would it hold for the next skill that opens a browser on another site or renders another page?
Then it belongs in the set.
A sentence about one site belongs with that site's readers; a sentence about one skill's artifact belongs in the skill.
The quotation skill's instructions are over the size a skill aims at for that reason: its composition rules and the preview's list are read on every run, so they stay in its `SKILL.md`.
A skill includes the page every run of it reads (`skillcdn.include`, root-relative) and links the rest from the phase that reads them; the included page is digested with the skill, so a change to it re-asks every host that verified those skills, as a manifest change does.
The scripts stay in the skills that use them, and the set links them by root-relative path; a skill mounted alone or copied has no linked page of the set, and its Requirements end with the one sentence on where it reads one.

## Facts are dated

A host's browser behaves differently from one month to the next and a site changes without notice.
A fact about a host (a screenshot that timed out in a background window, a zoom that cropped instead of re-rendering, a port that did or did not arrive in the environment) carries the month it was seen and says "one host";
a fact about a site carries the day and the way to find the value again, and lives with the site's readers; a fact about how a browser works (a synthetic click, `document.fonts.ready`, a clip at scale 1) carries no date and changes when a run finds it wrong ([skill-authoring.md](../skill-authoring.md) "Knowledge pages").
A fact about an agent account's browser also names the system it was seen on, and is not said of another until it is tried there, on a page of the run's own: the key chord that pastes on Windows did nothing on a Mac (2026-12).
What the console's own tools do (the relay's `fill_secret` and `keep_secret`, the clipboard's forms of `console secret`) is its skill running-an-agent's to say: `signing-in.md` links it with the console version it was read at, and is read again against a release whose changelog changes it.
No run narrative, no product, account, outlet or client from a run.

## Manners are part of the skill

No sign-in by a skill that only reads (a skill that works in an account says so in its hard rules, and the way is `signing-in.md`'s), nothing past a wall, a check that the visitor is a person carried through, one page at a time, a download only with consent, no window on the user's screen but one they agreed to, to pass a check in.
A wall of the host (a site that refuses the host's network from its first page, as some do to the sandboxes of chat assistants) is said so;
the ways around it in their order, with the go-ahead that takes the first the host allows, are written once in `walls.md`, each site's set names where else its material is published, each skill names its own rungs, and the root rule has the agent say which way was taken.
The set states them once for agents; each skill states what applies to it in its hard rules, because a copied or installed skill has only those.

## Testing

Each skill is exercised from a fresh session with the browser the host has:
a driven browser from an assistant that offers one, the headless route from an agent with a shell, and an agent account's browser by starting its product with that one server in the words the console's runner gives it, the command's relay before the program among them where a sign-in is tried, a profile folder of the run's own named beside them.
A change to a page of the set is read against every skill that includes or links it before it is pushed, and the included pages are checked with `npx @skillcdn/cli@latest check`, which prints them under each skill as "shared pages returned with the skill", with what the skill weighs.
What a fresh agent had to guess goes back into the files; what a host did differently changes the sentence of the set that it bears on, with the month.
