# guide/listing/

What the pack is listed with in the directories of AI apps: one plugin in the two formats those directories take, each format in a folder that holds what its directory takes and nothing else, and the words it is listed under.
It follows the listing of [SkillCDN Console](https://github.com/skillcdn/console/tree/main/listing), which was made first.
Nothing here is part of the pack: `guide/` stays on the git host, listed and searched for no agent.

The plugin is a connection and nothing else: the pack's public address, `https://skillcdn.ai/gh/skillcdn/skills`.
It reads, asks for no sign-in, and does no work itself: what it returns is text, the instructions of a skill, and the AI that connects follows them with its own tools.
The pack's skills are not copied into the plugin: they are read through the connection as they stand.
It carries no skill of its own either, since the address tells every client on connect which page to read first.

## The plugin's files

[`plugin/`](plugin/) is what Claude's directory is given, by this repository and that path.
Its directory reads that folder alone, keeps the repository and the path a plugin was submitted with, and refuses a folder for a file that is not its own to take: the other format's connection was one (its portal, 2026-12).

| File | What it is |
|---|---|
| `.claude-plugin/plugin.json` | Claude's manifest: the name, the version and the words, with the links its directory shows and `icon`, a path from the plugin's folder. |
| `.claude-plugin/icon.png` | The picture its directory shows, where its portal looks for one: the `logo.png` of the portable files, under the name that place takes. |
| `.mcp.json` | The connection, in Claude's words (`http`). |
| `README.md` | The plugin's own page, which its directory shows: what to ask, what the skills cover, what the connection does and does not do, what it sends, and the line that installs it in Claude Code. |

[`chatgpt/`](chatgpt/) holds the portable files (Agent Plugins), what ChatGPT and Codex read, which go to their directory as one ZIP.

| File | What it is |
|---|---|
| `plugin.json` | The portable manifest: the plugin's name and version, and under `extensions.com.openai` the listing's words, its starter prompts, the cases a review runs and the words in Korean. A path in it is one from the ZIP's root. |
| `mcp.json` | The connection, in that format's words (`streamable-http`), with what ChatGPT's directory asks of a package: that the address asks for no sign-in (`extensions.com.openai.auth.type`: `none`). |
| `assets/` | The SkillCDN symbol from the package `@skillcdn/brand`, as that package gives it: `assets/logo.png` (`avatar.png`), `assets/logo-dark.png` (`icon-512.png`), `assets/icon.png` (`symbol.png`). Copied again when the brand changes, never redrawn, and `logo.png` again to Claude's icon. |

The four pictures are the only rendered files in the repository beside its banner (`AGENTS.md`, rule 3), and the check allows them by path: a directory reads a folder it is given and takes no link, and Claude's takes a plugin's icon from a square PNG, 512 to 2,048 pixels a side, at the first submission alone (`claude plugin validate`, Claude Code 2.1, checked 2026-12).
They are SkillCDN's marks, which the repository's license does not give away ([trademark policy](https://github.com/skillcdn/skillcdn/blob/main/TRADEMARKS.md)): a fork deletes this folder with its entry in `.claude-plugin/marketplace.json`, or lists its own pack under its own name and pictures.

## The words

Each directory has words of its own, for what its app does with the connection, and what is one fact is the same in both.

| Word | Where it is written | A directory's limit |
|---|---|---|
| The name, `SkillCDN Pack` | `displayName` in both manifests | 30 characters at ChatGPT |
| The publisher, KDX Labs | `author` in both manifests, `developerName`, and the marketplace's `owner` | |
| The links, the license and the keywords | both manifests | 25 keywords |
| The category | `category` of `chatgpt/plugin.json`: Productivity; at Claude's portal, the nearest of its own list to it | one of the directory's own; one to five at Claude |
| Claude: the plugin's description | `description` of `plugin/.claude-plugin/plugin.json`, and [the plugin's page](plugin/README.md) | a page of 40 words at the least, a block of code not counted |
| Claude: the one line, the description and the use cases of a connection | "What is typed at Claude's portal", below | 200 characters; 2,000; three working examples at the least |
| ChatGPT: the subtitle, `Expert skills for your AI` | `shortDescription` of `chatgpt/plugin.json` | 30 characters |
| ChatGPT: the description | `longDescription`, and `description` | 4,000 characters; 1,024 |
| ChatGPT: the starter prompts | `defaultPrompt`, each the prompt of a case a review runs | three, 128 characters each |
| ChatGPT: the words in Korean | `publication.translations` | as the words they translate |

The name is the pack's, SkillCDN Pack, and a directory shows it as it is: a translation there holds a subtitle and a description, and the Korean description writes the name as the root manifest's Korean translation does.
The console's listing already sends its readers to the pack under that name, and [the page of the address](https://skillcdn.ai/gh/skillcdn/skills) has a person type `skillcdn-pack`, the plugin's own name, where an app asks for one.

The words are written the way [skillcdn.ai](https://skillcdn.ai) and [skillcdn.ai/start](https://skillcdn.ai/start) write, for a person who is not a developer:

- A word a stranger does not know is said in plain words where it first stands: a skill is the way an expert does one job, written down for an AI; card news, an Instagram carousel.
- **What the connection returns is told apart from what is done with it.**
  The connection returns text, a skill's instructions, checklists and templates.
  The AI does the work with the tools its app has, and a video or a game's pixel art is generated by another service, in the person's own account there.
  No sentence says the connection makes, sends, books or publishes a thing, or that a job always comes out finished: a directory reads a listing for what its connection itself does, and a reader must not take a skill's result for the connection's.
- Which jobs a chat carries through and which take more (an app that runs commands, an account with another service) is said by name, from each skill's `compatibility` line, and not left for the person to meet.
- The jobs named are jobs a skill of the pack does today, as [`docs/pack/jobs.md`](../../docs/pack/jobs.md) has them.
  A job is added to the words when its skill is, and taken out with it.
- A sentence about every skill says only what the root manifest's rules hold every skill to (what it asks, where it stops, what it hands over, that nothing is spent or leaves unasked).
  What some skills do, a review of each slide, is said of those, and an ad is never said to work or perform: the research skill itself may not say so.
- A starter prompt, a use case and a review's case ask for what a chat reaches with the connection and a web search alone, or answers plainly about, since a review tries them there.
  The outline of a deck and a draft of minutes came out so, each saying once what the finished files take (a session with those two tools and no other, 2027-01).
  Card news stops where it finds no shell and no browser, so it is named among the jobs and is no starter.
- They name no price, compare with nothing, and claim nothing a person who connects cannot see: a directory refuses a listing that is there to advertise.
  A request a person types is no word of the listing's own: the figure a person's own product sells at, in a starter prompt or a use case, is no price of the listing.
  That a skill was tried is said in the repository, skill by skill, and not in the listing.
- Claude's words name no app that is another directory's, and no paragraph of one description is copied into the other.
- ChatGPT's description opens with what the person gets, and its paragraph "Good to know" says what the connection is: read-only, with no sign-in, and the AI's own tools doing the work.

## What is typed at Claude's portal

The form of a connection takes words that no file of the plugin holds.
They are written here, each in a block the test reads by its name.

The one line:

```text claude-one-line
Find step-by-step instructions for outlining a presentation, testing a business idea or drafting meeting minutes.
```

The description:

```text claude-description
SkillCDN Pack gives Claude read-only access to public skill instructions and templates. No SkillCDN account is required. Claude uses the tools available in the conversation to follow the steps. Some workflows, including video and pixel art, require a separate service and account.

A skill is the way an expert does one job, written down as steps: what to ask you, what to check, and where to stop for your decision. Claude searches the pack for the skill that fits your request, reads it and follows it.

What you can ask for:

- A presentation: the outline of the slides, shown to you for approval before the deck is made.
- A business idea: a review from public sources, with a first test of demand planned.
- Meeting minutes: a draft from your notes, with what to confirm before you send it.
- More: market research, product names, competitor ad research, a web app, a customer quotation, daily English study.

What this connector does and does not do:

- It returns text: instructions, checklists and templates. It makes no file, picture, video or sound, and it runs nothing.
- Claude does the work with what the conversation has. A chat with web search writes outlines, reviews and drafts. A finished deck as a PDF, or a web app put online in your own Cloudflare account, takes an app that runs commands, such as Claude Code, and ad research a browser Claude can drive.
- A video ad or a drama episode is generated by Higgsfield, and a game's pixel art by PixelLab, each in your own account there, which you connect yourself. The skill holds the steps, and has an estimate of what a job uses there shown to you before anything is generated.

Good to know:

- Read-only: four tools that search, list and read the pack.
- No SkillCDN account and no sign-in.
- It sends the words of a search and the path of a page it asks for, and nothing else of your conversation.
- Every skill tells Claude to ask you before anything is spent, posted or published.
```

The use cases, each a request a skill of the pack answers, and the first three of the plugin's page:

```text claude-use-cases
Outline a presentation for investors from this idea, and show me the outline before you write any slide: a bakery that opens on Thursdays only.
Look into this business idea and plan a first test of demand: a laundry pickup service for students.
Draft the minutes of today's client meeting from my notes, and list what I should confirm before I send them.
```

Their skills: the outline, `design/skills/html-deck-from-outline`; the idea, `product/skills/web-business-idea-deep-dive`; the minutes, `operations/skills/html-meeting-minutes-from-notes`.

What a person needs before connecting is nothing, no account and no set-up; what the connection does with data is read it, and write nothing.
The form lists the address's tools and its one prompt as they are synced from the server: sync them again after the address changes, and see that the prompt is among them.

## Where it goes

- **Claude.**
  Two submissions at its directory's portal: the connection, by its address, with the words of "What is typed at Claude's portal" typed into the form; then the plugin, by this repository and the path `guide/listing/plugin`.
  The directory reads the plugin's listing from `.claude-plugin/plugin.json` and its `README.md`.
  An approved connection is listed once someone publishes it at the portal; a plugin's later versions go live by themselves unless that is turned off there, and this repository is pushed to often (the console's listing, read 2026-12).
  Its directory tells versions apart by the manifest's `version`, which is raised with every change to the folder.
- **Claude Code, with no directory.**
  The plugin is an entry of the repository's marketplace (`.claude-plugin/marketplace.json`), the one entry there that is no area, under the name its own manifest gives it: `/plugin install skillcdn-pack --marketplace skillcdn/skills`.
  An area of the pack installs beside it as a plugin of its own, with its skills copied.
  The console's plugin is no entry here: it installs from its own repository.
- **ChatGPT and Codex.**
  One ZIP of the portable folder, made from what is committed (`HEAD`, after a pull) into the folder the command is run in, and uploaded at the portal, which reads everything from `plugin.json`:

  ```sh
  git -C <checkout> archive --format=zip -o "$PWD/skillcdn-pack-plugin.zip" HEAD:guide/listing/chatgpt
  ```

  The recording a review asks for is named at the portal alone: its address is never written in this repository.

## Checks

- `node --test guide/listing/listing.test.mjs`, which CI runs on every push:
  each folder holds the files of its directory and no other;
  what is one fact is the same in both manifests and the marketplace;
  the words are within the limits above, and the listing's own name no price;
  Claude's description, its manifest, its page and the marketplace's entry say that the connection only reads, asks for no sign-in and returns text, and name the separate service a video or pixel art takes;
  Claude's words and the questions of its page name no other directory's app, and neither its description nor its page copies a paragraph of the other description;
  the use cases are the first questions of the plugin's page, with a skill of the pack for each;
  a review has its five cases and its three, each case that passes naming tools the address has, and every skill a case names is in the pack and in the jobs index;
  the pictures are square PNGs, Claude's icon the portable logo and of a size its directory takes;
  and the marketplace lists the plugin under its own name.
- The checks of words are a net of known forms and no proof: before a submission a person reads the listing's words, and types each use case in the directory's own app with the connection added.
- `node scripts/check.mjs` holds the rest: no picture but these four and the banner, in a hidden folder either, no marketplace entry but an area's and this plugin's, and this plugin's entry for as long as its folder is here.
- `claude plugin validate guide/listing/plugin --profile directory` and `claude plugin validate .` (the marketplace, with this plugin's entry), where Claude Code is installed: its own reading of the manifest and the files, and a part of what its directory checks.
  It passes a folder the portal refuses, the other format's connection in it, and measures no picture: after a change of files the portal is asked again.
- A directory's portal validates what it is given, and has the last word.
  What it refuses that this page does not know is added here and to the test.

## When it changes

- **Claude's words:** in its manifest, the plugin's page, the marketplace's entry and the words of the portal's form above, with the manifest's version raised.
  Its directory follows the repository; the words of a connection are typed again at the portal.
- **ChatGPT's words:** in `chatgpt/plugin.json`, with its version raised, and a new ZIP uploaded, which is reviewed.
  A version that was submitted is not changed in its words: the next words are the next version, written from the ZIP that was submitted, since this folder is no record of it (the publisher was corrected here under the number 1.0.0).
  A ZIP is made of a version that was not submitted before.
- **What both say,** the name, the publisher, the links, the license, the keywords: in both manifests, which the test holds equal.
- **The pack's address, a tool's name, a skill a use case or a review's case names:** both connections, the use cases and the review's cases name them; the test fails where a named skill is gone.
- **A file added or moved:** into the folder of the directory that takes it, and the test's list of that folder.
  The path `guide/listing/plugin` stays: a submission names it.
- **What the pack's skills say** changes nothing here: they are read through the connection as they stand.

## What is not here

Who submits and under which account, how a submission stands at a directory, what a directory asks of that account and of what its listing reaches, the recording a review asks for and its address, and the token a directory gives to prove the address's host are the organization's own and stay out of this repository.
What the address itself answers, its tools, their annotations and the proof of its host, is the main repository's, [`skillcdn/skillcdn`](https://github.com/skillcdn/skillcdn).
