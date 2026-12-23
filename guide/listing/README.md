# guide/listing/

What the pack is listed with in the directories of AI apps: one plugin, [`plugin/`](plugin/), in the two formats those directories take, and the words it is listed under.
It follows the listing of [SkillCDN Console](https://github.com/skillcdn/console/tree/main/listing), which was made first.
Nothing here is part of the pack: `guide/` stays on the git host, listed and searched for no agent.

The plugin is a connection and nothing else: the pack's public address, `https://skillcdn.ai/gh/skillcdn/skills`.
It reads, asks for no sign-in, and does no work itself; the AI that connects reads the first page the address names, finds the skill for the job and does the work with its own tools.
The pack's skills are not copied into the plugin: they are read through the connection as they stand.
It carries no skill of its own either, since the address tells every client on connect which page to read first.

## The plugin's files

| File | What it is |
|---|---|
| `plugin.json` | The portable manifest (Agent Plugins): the plugin's name and version, and under `extensions.com.openai` the listing's words, its starter prompts, the cases a review runs and the words in Korean. What ChatGPT and Codex read. |
| `mcp.json` | The connection, in that format's words (`streamable-http`), with what ChatGPT's directory asks of a package: that the address asks for no sign-in (`extensions.com.openai.auth.type`: `none`). |
| `.claude-plugin/plugin.json` | Claude's manifest: the same name, version and words, with the links and the icon (`assets/logo.png`) its directory shows. |
| `.mcp.json` | The same connection, in Claude's words (`http`). |
| `README.md` | The plugin's own page, which a directory shows: what to ask, what comes of it, what the connection does and does not do, what it sends, and the line that installs it in Claude Code. |
| `assets/` | The SkillCDN symbol from the package `@skillcdn/brand`, as that package gives it: `assets/logo.png` (`avatar.png`), `assets/logo-dark.png` (`icon-512.png`), `assets/icon.png` (`symbol.png`). Copied again when the brand changes, never redrawn. |

The three pictures are the only rendered files in the repository beside its banner (`AGENTS.md`, rule 3), and the check allows these three by name: a directory reads a plugin's folder by its path, and Claude's takes a plugin's icon from a square PNG in it, 512 to 2,048 pixels a side, at the first submission alone (`claude plugin validate`, Claude Code 2.1, checked 2026-12).
They are SkillCDN's marks, which the repository's license does not give away ([trademark policy](https://github.com/skillcdn/skillcdn/blob/main/TRADEMARKS.md)): a fork deletes this folder with its entry in `.claude-plugin/marketplace.json`, or lists its own pack under its own name and pictures.

## The words

| Word | Where it is written | A directory's limit |
|---|---|---|
| The name, `SkillCDN Pack` | `displayName` in both manifests | 30 characters |
| The subtitle, `Expert skills for your AI` | `shortDescription` | 30 characters |
| The description | `longDescription`; typed as it is into the form of a connection at Claude | 2,000 characters, the smaller of the two |
| The starter prompts | `defaultPrompt` | three, 128 characters each |
| The one line of a connection at Claude | here: `Expert skills for the AI you already use: say the job in your own words, and your AI finds the skill for it and makes the result the way an expert would.` | 200 characters |
| The use cases of a connection at Claude | the requests of [`plugin/README.md`](plugin/README.md) | three working examples at the least |
| The category | `category`: Productivity | one of the directory's own; one to five at Claude |

The name is the pack's, SkillCDN Pack, and a directory shows it as it is: a translation there holds a subtitle and a description, and the Korean description writes the name as the root manifest's Korean translation does.
The console's listing already sends its readers to the pack under that name, and [the page of the address](https://skillcdn.ai/gh/skillcdn/skills) has a person type `skillcdn-pack`, the plugin's own name, where an app asks for one.

The words are written the way [skillcdn.ai](https://skillcdn.ai) and [skillcdn.ai/start](https://skillcdn.ai/start) write, for a person who is not a developer:

- A word a stranger does not know is said in plain words where it first stands: a skill is the way an expert does one job, written down for an AI; a coding agent, an AI app that runs commands on your computer; card news, an Instagram carousel.
- The first paragraph says what the person gets, and the paragraph "Good to know" what the connection is: read-only, with no sign-in, and the AI's own tools doing the work.
  Which jobs a chat carries through and which take more (an app that runs commands, an account with another service) is said there by name, from each skill's `compatibility` line, and not left for the person to meet.
- The jobs named are jobs a skill of the pack does today, as [`docs/pack/jobs.md`](../../docs/pack/jobs.md) has them.
  A job is added to the words when its skill is, and taken out with it.
- A sentence about every skill says only what the root manifest's rules hold every skill to (what it asks, where it stops, what it hands over, that nothing is spent or leaves unasked).
  What some skills do, a review of each slide, is said of those, and an ad is never said to work or perform: the research skill itself may not say so.
- The starter prompts and the review's cases are jobs a chat app with a web search carries through, or answers plainly about, since a review tries them there.
  Card news stops where it finds no shell and no browser, so it is named among the jobs and is no starter.
- They name no price, compare with nothing, and claim nothing a person who connects cannot see: a directory refuses a listing that is there to advertise.
  That a skill was tried is said in the repository, skill by skill, and not in the listing.

## Where it goes

- **Claude.**
  Two submissions at its directory's portal: the connection, by its address, with the words above typed into the form; then the plugin, by this repository and the path `guide/listing/plugin`.
  The directory reads the plugin's listing from `.claude-plugin/plugin.json` and its `README.md`.
  An approved connection is listed once someone publishes it at the portal; a plugin's later versions go live by themselves unless that is turned off there, and this repository is pushed to often (the console's listing, read 2026-12).
- **Claude Code, with no directory.**
  The plugin is an entry of the repository's marketplace (`.claude-plugin/marketplace.json`), the one entry there that is no area, under the name its own manifest gives it: `/plugin install skillcdn-pack --marketplace skillcdn/skills`.
  An area of the pack installs beside it as a plugin of its own, with its skills copied.
  The console's plugin is no entry here: it installs from its own repository.
- **ChatGPT and Codex.**
  One ZIP of the portable files with the pictures, made from what is committed (`HEAD`, after a pull) into the folder the command is run in, and uploaded at the portal, which reads everything from `plugin.json`:

  ```sh
  git -C <checkout> archive --format=zip -o "$PWD/skillcdn-pack-plugin.zip" HEAD:guide/listing/plugin plugin.json mcp.json assets
  ```

## Checks

- `node --test guide/listing/listing.test.mjs`, which CI runs on every push:
  the two manifests say the same, the words are within the limits above and name no price, a review has its five cases and its three, each naming tools the address has and a skill that is in the pack, the jobs index still holds the skills the cases name, the pictures are square PNGs, the icon of a size Claude's directory takes, and the marketplace lists the plugin under its own name.
- `node scripts/check.mjs` holds the rest: no picture but these three and the banner, no marketplace entry but an area's and this plugin's, and this plugin's entry for as long as its folder is here.
- `claude plugin validate guide/listing/plugin` and `claude plugin validate .` (the marketplace, with this plugin's entry), where Claude Code is installed: its own reading of the manifest and the files, and a part of what its directory checks.
- A directory's portal validates what it is given, and has the last word.
  What it refuses that this page does not know is added here and to the test.

## When it changes

- **The words:** in both manifests and the marketplace's entry, with a version raised in both manifests.
  ChatGPT takes a new ZIP and reviews it; Claude's plugin follows the repository, and the words of its connection are typed into the form again.
- **The pack's address, a tool's name, the first page's path, a skill a review case names:** both connections and the review's cases name them; the test fails where a named skill is gone.
- **What the pack's skills say** changes nothing here: they are read through the connection as they stand.

## What is not here

Who submits and under which account, what a directory asks of that account and of what its listing reaches, the recording a review asks for, and the token a directory gives to prove the address's host are the organization's own and stay out of this repository.
What the address itself answers, its tools, their annotations and the proof of its host, is the main repository's, [`skillcdn/skillcdn`](https://github.com/skillcdn/skillcdn).
