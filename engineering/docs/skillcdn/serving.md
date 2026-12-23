# Serving: from a push to what an agent gets

What a skill of this pack acts on between a push and a fresh agent's first call: which commit is served and how to see it, how long to wait, what each way of receiving a skill brings, and how the two checks are read.
Read before a push, and before a fresh agent loads what was pushed.
How the service works is SkillCDN's own specification and is not restated here: each section names the page that holds it by its skill URI, a file of the pack `skillcdn/skillcdn`, read over a connection to `https://skillcdn.ai/gh/skillcdn/skillcdn` or with `skillcdn file gh/skillcdn/skillcdn <path>` in a shell, and at `github.com/skillcdn/skillcdn/blob/main/<path>` on the git host.

## The default branch is what is served

A push to the default branch is a release: to everyone for a public repository, to the people the git host shows it to for a private one.
Nothing in a checkout, committed or not, reaches an agent until it is pushed and served.
A fork is served at its own address the same way, and an address that pins a commit (`skillcdn.ai/gh/<owner>/<repo>@<commit>`) keeps answering from that commit whatever is pushed later ([the address](skill://gh/skillcdn/skillcdn/docs/specs/address.md)).

## Which commit an agent gets

- Over HTTP: `https://skillcdn.ai/api/v1/mounts/<address>`, the address without the host (`gh/skillcdn/skills` for this pack).
  `commit` is the commit the mount answers from.
  `newest` is `null` when that is the branch's newest commit, and otherwise names the newer one with its `status`, `indexing` or `failed`, and an `errorCode` when it failed.
  `index.status` is `ready` when the skills can be loaded ([the REST API](skill://gh/skillcdn/skillcdn/docs/specs/rest.md), the `mounts` route).
  A private repository's route answers only a request that carries a token the deployment issued, and `404` otherwise.
  A request whose `User-Agent` names a crawler, with no token or session, starts no look-up or indexing: it gets what is indexed already, or `403` with `mount.not_read`, so the route is read by a client that names itself otherwise (SkillCDN 0.6.5).
- On the connection: every result's `Source` line names the commit it was read from, with one clause more while another commit is the newest: `newest <commit> indexing`, `newest <commit> failed (<code>)`, `being reindexed`, or `reindexing failed (<code>)`.
  The mount then answers from the last indexed commit, so an agent that loads a skill meanwhile gets the previous text.
  The instructions an agent received when it connected name the commit of that moment and are not refreshed ([the tools](skill://gh/skillcdn/skillcdn/docs/specs/tools.md), "Indexing and trust").
- Against the checkout: `git status -sb` says whether the branch is ahead of its remote, and it is read first, because a commit that was never pushed looks from the mount like a served one, with `newest` still `null`.
  `git diff <served commit> HEAD -- <paths>` says whether what an agent gets differs from the checkout, for a skill's directory, the manifests above it and the shared pages it reads; `git show <served commit>:<path>` prints a file as it is served.

## How long serving takes

On the hosted service a push is indexed within about a minute and the time its index takes, a minute or a few, without anyone asking; a deployment that is not told of pushes looks the branch up again when a request finds its last look-up older than a minute (checked 2026-11).
Read the mount route before a fresh run instead of assuming the push is served: about once a minute, from a background command or between other work, since a host may block a foreground sleep (Claude Code does, checked 2026-10).
A `newest` that says `failed` names the code to fix; one that still says `indexing` after ten minutes is reported to the user.

A commit is embedded for the search by meaning after it is served.
What a fresh run waits for beside the served commit:

- **Nothing**, where the run is told the skill, or finds it by its name or in words of its text.
  From the first search a served commit answers, the ranking line says `embedded so far` (the find route's `ranking.embedding`) and what is not embedded yet stands where its words place it ([the tools](skill://gh/skillcdn/skillcdn/docs/specs/tools.md), "Words and meaning"):
  a skill added by a push stood first for its own name and for words of its description in the first search after its commit was served, sixty-nine seconds after the push, with 230 of 240 sections embedded (hosted service, SkillCDN 0.6.3, 2026-11).
- **The embedding**, where the finding is what is tested, since what waits may stand higher than it will, and where the request shares no word with the new text (one left in another language than the pack's), which until then is answered only by the sections that kept theirs, and for a skill by the translation it carries in the request's script (SkillCDN 0.6.5).
  It is over when a search in plain words is ranked `Ranked by words and meaning.` with no `embedded so far` behind it (the find route's `ranking` without `embedding`):
  under twenty seconds for a page with one rewritten section, three and a half minutes for thirteen changed files, four for a skill added with a set of four pages, five for a renamed skill whose every section changed (hosted service, 2026-11).
  One that has not ended in ten minutes is said in the report, and the run goes on.
- **Its own name**, on a deployment older than SkillCDN 0.6.3: one of 0.6.2 placed what waits only from its first search that said `embedded so far`, a few seconds after the commit was served, and an older one may leave it out, so the run waits until a search for the skill's name finds it first.
  Which release a deployment was built as is the `version` of its MCP server info, from 0.6.4 on ([the tools](skill://gh/skillcdn/skillcdn/docs/specs/tools.md), "Connection and prompt"); the image of 0.6.3 itself says `0.0.0`.

Push nothing while an agent is loading a skill: a long skill continues with a cursor into the served commit, and the cursor stops matching once another commit is served.

## What each way of receiving a skill brings

| The agent receives the skill through | It gets |
|---|---|
| The connection at the repository root | The rules of the manifests above the skill, the skill and the files its `skillcdn.include` lists, in `load_skill`; any other served file with `read_repo_file`, a linked page and another skill of the pack among them |
| The connection at an area | The same, except that `read_repo_file` reads only inside the area: a page of the area's `docs/` is read, a page of the root `docs/` only where the skill includes it |
| The connection at one skill | The rules, the skill and its included files; nothing it only links outside its directory |
| The MCP skills extension, or the REST listing (`/api/v1/listing/<address>`) | Each `SKILL.md` as one document with the rules and the included files inside, and every file of the skill's directory, each with a digest; no page it only links outside its directory. `skills/list` names a mount's skills while their names and descriptions come to 4,000 characters together at most, and none over that (SkillCDN 0.8.0); each still answers by its address, and the REST listing names them all |
| The area's Claude Code plugin | The area's `skills/` and `docs/` as files, without the rules of the manifests and without the root `docs/` |
| A copy of the skill's directory | That directory alone |

More on a row, by its first cell:

- **The MCP skills extension, or the REST listing (`/api/v1/listing/<address>`)**: a host does with it what it does: Claude Code lists what a server names in an interactive session alone, takes the document whole up to 1,000,000 bytes, normalizes its text before the model reads it (NFKC, control characters out, `<` and `>` escaped),
  and may list a skill by its name alone where the session's descriptions are over its budget (2.1.333, 2026-12; [the tools](skill://gh/skillcdn/skillcdn/docs/specs/tools.md), "What one host does with it").

A link that starts with `/` names a file of the pack by its path from the repository root; each skill's Requirements say in one sentence where a route that lacks such a file reads it.
A skill is read in pages of 16 KiB, and a page that is not the last says how many follow: an agent reads every page before it acts on any ([the tools](skill://gh/skillcdn/skillcdn/docs/specs/tools.md), "Loading a skill").
The digest of a served skill changes only when its `SKILL.md`, a file it includes or a manifest above it changes, so a push that touches none of them leaves the digest a host approved as it was ([the format](skill://gh/skillcdn/skillcdn/docs/specs/skill-repo.md), "What the skills extension serves"); when a host asks its user again is the host's to say.

## The two checks

`node scripts/check.mjs` in the checkout is this repository's own check, the one its CI runs first: the manifests, the front-matter, the listings, the links, the includes and the text.
It prints `ok:` with the counts when it passes, and each problem when it does not.

`npx @skillcdn/cli@latest check` in the checkout is the indexer's own reading, with the parser and the limits the service uses ([the format](skill://gh/skillcdn/skillcdn/docs/specs/skill-repo.md), "Checking a repository before pushing").
Name `@latest`: without it `npx` runs whichever copy its cache holds, and an older one reads the pack by older rules; the first line of the report names the command's version and the reading rules it applied.
It needs npm, the network and Node.js 24 or newer.
Read in the report:

| Line | What it says, and what to do |
|---|---|
| `context: N bytes, read in P pages (rules R, instructions I, included C)`, under each skill | What an agent reads before it starts. Over 16,384 bytes of instructions and included files, one line more lists the included files with their sizes, the largest first: cut the body, or link from its phase a page not every run needs. |
| `page N ends inside a table`, `a code block` or `a line`, with the file and the line the next page begins at | A block an agent must read in one piece is shortened or split under a heading of its own: a page keeps a table or a code block whole up to 4,096 bytes. |
| `extension: listed`, or `not listed (<reason>)` | Whether the skills extension answers the skill by its address, and why not. Whether a host shows it in its own list is the mount's to decide, by the 4,000 characters above: the line `Skills extension:` under the count of the skills says so for the root, and a folder within it is named when connected by its own address. Over it the skills are found through the tools; a description is not cut short for the list alone, since the search reads it. |
| `shared pages returned with the skill, outside its directory:` | The pages of a `docs/` set the skill includes: a copy of its directory lacks them. |
| `References to other packs:` | The files the pack links by skill URI. `check --references` asks the deployment whether each is there: one its pack does not have fails the check, and one that could not be asked about is `not known`. |
| `The kinds of work it has skills for, ... (N of 1500 characters):` | A line a folder that holds skills, the first sentence of its description, as `skillcdn skills --kinds` and a console's `console skills --kinds` print them (0.6.4), which end with the two lines a job of one of the kinds goes on with, a search kept to the kind's folder and a load by the path of its `SKILL.md`, each to be typed with its placeholders filled (0.6.6): an agent reads them once to tell whether a job has a skill here. A folder's first sentence names what its skills do today, and nothing that is only planned; over 1,500 characters the lines are cut to one length. |
| `What a client is told on connect (N of 2000 characters ...)` | The connection instructions much as a client gets them, a little shorter than the service's, which names the pack by its address and says more of the search: the root description, the page the manifest's `start` names in place of the README, a line per folder, and beside the length whether the folder lines were shortened or some left out. |
| `Not served:` | The files no agent reaches, grouped by why (SkillCDN 0.7.0): one meant for agents among them goes where the format serves it. |
| `Index diagnostics:` and `Notes:` | A diagnostic (a link or a `start` that names no file, a fragment that names no section, a picture without words, a quotation of a derived document not found in its source) fails the check with exit `1`: fix it in the file it names. A note fails nothing. |

More on a row, by its first cell:

- `extension: listed`, or `not listed (<reason>)`: after `listed`, `N bytes as served, in one piece: over ...` (the note `served_large` counts these skills) says that a host that shows the skill in its own list is handed more at once than any one tool result holds.
  What its model gets of that is the host's to decide: Claude Code gave it whole (2.1.333, 2026-12), and a client that reads the document with a tool of its own cuts what is past its bound.
  What shortens the context shortens the document.

The report ends `ok: no index diagnostics` when it passes.
`npx @skillcdn/cli@latest catalog --check <README>`, with `--check` said again before each further file, says whether the skill tables of those READMEs, between `<!-- skillcdn:catalog -->` and `<!-- /skillcdn:catalog -->`, are what `catalog --write` would make of the pack, and exits with `1` when one is not.
