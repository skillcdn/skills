# Browser skills

How the skills that read a website or render a page with a browser are written and kept in step, for authors.
What the skills share at run time is the document set [`docs/browser/`](../../docs/browser/README.md), which agents read; this page says what goes there, what stays in a skill or in a site's own family set, and how the family is tested.
The set sits at the root because its readers are skills of several areas.

## The tool is a capability

A browser is not one product: a skill's Requirements name the capabilities it needs and how to recognize each, and a product's tool name appears only as a dated example (the set's README, "What every browser skill does the same way" and "How these pages are written").
The `metadata.tools` value is `browser` for a skill whose tool is the browser itself (a page the agent wrote, rendered to PNG or PDF), and its name begins `html-`; a skill whose tool is a site it reads with a browser keeps the site as its family (`instagram`, `meta-ad-library`, `web`).

## What is shared and what stays where

| In `docs/browser/`, by page (the set's README says what each holds) | In a site's family set or a skill's `tool-notes.md` | In the skill |
|---|---|---|
| `driven-browser.md`: what any browser an agent drives does, and the one a console's runner starts an agent account with | What one site shows without signing in, where its controls sit, what its prompts look like, which keys its JSON carries, with the day (the Meta Ad Library set; the Instagram set) | Which pages the skill opens, in what order, and what it records |
| `signing-in.md`: what an agent account's own sign-in needs beside the console's way of typing and keeping a secret | What one service's sign-in screens ask, and which of them stop a run, with the day (the Instagram set) | Whether the skill signs in at all, and what it does where it cannot |
| `headless.md`: how a browser is launched and driven from a shell | A site's own first-load check, which a browser passes by itself given time, and the flags that give it that time (the Meta set's `page-dump.md`) | The skill's scripts (`scripts/*.example.mjs`, `render.py`) and the environment they take |
| `reading-pages.md`: how a page is read in full, its images and files taken | | What counts as a source, where images are looked for and in what order, what an entry records |
| `walls.md`: what stops a reading, and the ways to the same material in their order | Where else one site's material is published and which way read it (the Instagram set's own site and portal channel page; the Meta set's hand-carried pages and its API) | The skill's own rungs in its own words, its check before the first message, what each way leaves out of its result |
| `rendering-html.md`: how a page the agent wrote becomes PNG or PDF, and is looked at | | The page's design: slide types, blocks, tokens, what the review looks for and the verdicts |
| `video-frames.md`: how frames of a public clip are captured | A platform's player facts that one script depends on, in that script's comments | The capture folder, which frames are kept and why, the entry's fields |
| `video-clips.md`: how a clip is cut from a video and laid into a rendered page | A platform's bounds on a clip in one kind of post, with the day | Which slide takes a clip, the plan's fields, the review of the frame sheet and its verdicts |

The test for a sentence: would it hold for the next skill that opens a browser on another site or renders another page?
Then it belongs in the set.
A sentence about one site belongs with that site's readers; a sentence about one skill's artifact belongs in the skill.
The quotation skill's instructions are over the size a skill aims at for that reason: its composition rules and the preview's list are read on every run, so they stay in its `SKILL.md`.
No skill includes a page of the set (the indexer's check prints each skill's includes): each links the pages from the phases that read them, so an edit to the set changes no skill's served digest.
The scripts stay in the skills that use them, and the set links them by root-relative path.

## Facts are dated

The shape is [skill-authoring.md](../skill-authoring.md) "Knowledge pages" and the set's README, "How these pages are written": a host's fact carries the month and says "one host", and a site's fact carries the day and lives with that site's readers.
A fact about an agent account's browser also names the system it was seen on, and is not said of another until it is tried there, on a page of the run's own: the key chord that pastes on Windows did nothing on a Mac (2026-12).
What the console's own tools do (the relay's `fill_secret` and `keep_secret`, the clipboard's forms of `console secret`) is its skill running-an-agent's to say: `signing-in.md` links it, and is read again against a release whose changelog changes it.

## Manners are part of the skill

The conventions every browser skill keeps are listed once, for agents, in the set's README, "What every browser skill does the same way".
Each skill states what applies to it in its hard rules, because a copied or installed skill has only those.

## Testing

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); what this one adds follows.

Each skill is exercised from a fresh session with the browser the host has:
a driven browser from an assistant that offers one, the headless route from an agent with a shell, and an agent account's browser by starting its product with that one server in the words the console's runner gives it, the command's relay before the program among them where a sign-in is tried, a profile folder of the run's own named beside them.
A change to a page of the set is read against every skill that links it before it is pushed: no skill includes one, so the indexer's check does not print them, and a search of the checkout for `docs/browser/<file>` under the areas and `docs/` does.
