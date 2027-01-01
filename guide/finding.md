# Finding a skill: how it works and how it is kept working

For whoever maintains this repository or a fork of it.
How an agent that has just connected finds the skill for a request, what bounds that as the pack grows, what a description says because of it, and how it is checked.
The pages the agent reads are [`docs/pack/finding-a-skill.md`](../docs/pack/finding-a-skill.md) and [`docs/pack/jobs.md`](../docs/pack/jobs.md); this page is for the people who keep them true, and no page an agent reads sends it here.
A change to a description or to the finding page needs this page and the ones it names.
Whoever runs a check reads [finding-rounds.md](finding-rounds.md) as well: the method, the test sets, the latest results and what the rounds taught.

## What an agent does

A fresh agent with a request and the pack's connection goes by what the connection says: the areas' lines, which name the kinds of work, and the four tools.
It searches the area's folder with two or three English nouns of the job (`search_repo` with `path`), sometimes beside a `browse_repo` of the folder or a search of the whole pack in the same request, and loads the path of the result that makes what was asked for, in its second request as a rule.
[`finding-a-skill.md`](../docs/pack/finding-a-skill.md) is for the moment the search leaves a choice or finds nothing, and for whoever reads the pack through a console; no line of the connection sends a session to it.
A request that no skill does ends with the agent saying so, after a search or with none.

The root manifest names no `start` page: one that every session is told to read before a task stays in its conversation, and the areas' lines found the same skills without one for fewer tokens ([the numbers](finding-rounds.md#latest-results)).
A session with other tools or another connection at hand that passes the pack by is the reason to put one back, to a page of the 2,467 bytes measured.

## Through a console

An agent that reads the pack through a console's command, an agent account in its desk or a person's agent in a checkout, connects to nothing, so nothing tells it what the pack is for: the connection instructions reach it only where it lists the whole pack (`console skills`).
It searches only where it expects a skill, and a search never says that there is none.
What works is one read of the pack's kinds of work (`console skills --kinds`), once in a conversation: a job of one of the kinds goes on to a search kept to the kind's folder and the load, and a job of none costs no read ([the round](finding-rounds.md#the-round-through-a-console), [its result](finding-rounds.md#latest-results)).

- The kinds are the areas' descriptions, each by its first sentence ([its bound](#what-bounds-it-as-the-pack-grows)).
- When the read is made is the console's to say: a take names it first of what to do next, its rules say that a job of a kind the pack has skills for begins with its skill, and a desk names it for a job that comes with no task ([its ADR-0176](https://github.com/skillcdn/console/blob/main/docs/adr/skills.md)).
  A repository's agreement says the same as an act, and sends no session to a page of the pack ([`agreement.md`](../engineering/docs/git/agreement.md) "The skills section").
- A take is read later and nearer the job than the agreement, and a session followed the take where the two differed: the pack's pages quote none of a take's words, which change with the console's version.
- `finding-a-skill.md` gives the commands in a few lines; sessions found their skill from the kinds without reading it.
- Where no skill fits, nobody is sent back to search: the work goes on, and a job that will come again is noted for whoever keeps the pack (`console skill note --none "<the job, and the words searched>"`, [keeping.md](keeping.md)).

Weighed and left aside, each for what it costs:

- A search before every job: some 4,000 characters for every job that has no skill, by an agent that learns that the search finds nothing.
- A search in place of the kinds: it answers with what is nearest (the title of a fix in a parser brought three skills), and is one read a job where the kinds are one read a conversation, even though it says `No close match` where nothing is close.
- The sentence among what a desk says of repositories, and not where the work arrives: no session read the pack for it.
- The pack's skills or areas listed in an agreement or a desk: a list that grows with the pack and is read by every session.
- The kinds in a session's first words: every session pays for them, and a long conversation has lost them by the time the job comes.
- A host's own connection in every repository: each person approves it in each tool, and a private pack asks each of them for access.
- A page of the pack read before the first job: some 7,700 characters against 1,800 for the kinds, when it was weighed.

## What bounds it as the pack grows

- **The connection instructions: 2,000 characters, and this pack fills them.**
  The areas' lines are cut first, the longest to one length ([Connection and prompt](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#connection-and-prompt)): with twelve areas at 89 characters, which takes the end of `design/`, `engineering/`, `operations/` and `product/`, and some 40 lower for the minutes in which a new commit is indexed, when the first line says so (2026-12).
  Every area added, and every word added to a line, moves the cut down for all.
  `npx @skillcdn/cli@latest check` prints the length and the lines much as a client gets them: it names the pack by the checkout's folder and says that the search matches words alone, where the service's line is longer, so the live cut is tighter than the one it prints (by 14 characters with eleven areas, 2026-12).
  Say in the change that adds an area what it then prints, and read the live instructions once the commit is served.
  The root description is cut at 240 characters of its own, and for the areas only last, after every other cut, which has not come here.
- **The kinds a console reads: 1,500 characters**, a line for each area that holds skills, the first sentence of its description.
  Once they do not all fit, every line is cut to one length, which hides what a long sentence names past the cut; the twelve stand whole at 976 characters, their sentences cut to nouns (2026-12).
  A skill that no described area holds is a line of its own, so an area with neither a manifest nor a README that describes it costs a line a skill.
- **What one host shows its model: 250 characters.**
  Codex 0.179 shows the first 250 of the connection's first line and nothing more until the model looks for the tools; that line begins with the pack's name and its description.
  Claude Code gives its model the whole instructions.
- **What a host lists of a mount itself: 4,000 characters of names and descriptions**, every skill or none ([serving.md](../engineering/docs/skillcdn/serving.md) "What each way of receiving a skill brings").
  This pack comes to some 52,000, so connected at its root it stands in no host's list and every session finds a skill through the tools, as every round of [finding-rounds.md](finding-rounds.md) does.
  The larger areas stay over the bound on purpose: a description short enough to fit gives up words the search needs.
  Seven of the twelve areas hold one skill and `marketing/` three, 2,815 characters: connected by its own address such an area is named whole (the check's line `Folders whose skills fit:` names `marketing` alone, since it leaves out a folder of one skill),
  and Claude Code (2.1.354) loaded a listed skill with its own skill tool in the first request of the task ([tools.md](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md), "What one host does with it").
- **`finding-a-skill.md`: under 3,000 bytes**, the method only ([how it and the jobs index are kept](../docs/pack/README.md)).
  Not in it: the pack's layout ([adding.md](adding.md), the root README), how results are ranked (the standard; [searching.md](../engineering/docs/skillcdn/searching.md) says what it means for a search), what the pack holds (the jobs index, the catalogs, the connection) and the evidence that the method works (this page).
- **`jobs.md` grows with every skill** and is searched and read a section at a time, so its size costs nothing until a search misses.

## What a description says

The root's, an area's and a skill's are each written for what reads it.
These sections are their rules, and no other page of the guide states them; the authoring skill carries a skill's in its `references/distillation.md` "The description", as a skill must, and the two change together.

### The root description

One short sentence says to people what the pack is; "Load a skill from here before you make any of these" and the jobs take the rest.
The host that shows 250 characters takes the pack's skills for the jobs named there and passes the pack by for every other, in 8 runs of 8 for three jobs a description did not name; named after that sentence, they and the minutes loaded their skill in 27 runs of 27.
A sentence wider than the jobs, a skill before anything a person will send or keep or before any job of the areas, sent it to the pack for a question on code in 8 runs of 8, at about twice the input tokens ([what was run](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#what-one-host-does-with-it)).
The pack has more jobs than the description has room for, so the words are chosen:

- All of it holds within 250 characters together with the pack's name and `: `, which leaves the description 235, since a job past the cut is a job not named.
- A job is named in the words a user asks with ("price quotes", not "operations").
- Where one word of a user's covers several skills, that word is named: "games" for the pixel art, the title loop, the design documents and the production, "market research" for the survey of markets, the idea review, the rising products and the report, "ads" for the ad, the ad research and the ad account.
  Such a word draws a little more than its skills, a small game to code or a line of ad copy, and is taken where the family is large.
- A word for one skill is no wider than the skill: "skin care plans", not "skin care".
- The words with the most skills behind them come first.
  After them come single jobs that a model finishes from the request alone: minutes, a quote, English study, a skin care plan, a news script.
  Nothing else names those, and nothing in the result shows that a skill was passed by.
- What is found another way is left unnamed: a skill that a named skill runs or hands over to, a job in a repository or a desk whose agreement says to begin with the skill, and an agent account's jobs, which its console's read of the kinds names.
- What is unnamed and has no other way (an app's names, a count of releases, a company's figures) such a host passes by, until a person names the pack or a line of the workspace's `AGENTS.md` sends the model there, which Codex followed in 7 runs of 7.
- A new skill whose job earns a word by these lines takes the place of the word with the fewest skills behind it.
- The Korean of it is read by people alone, on the pack's page: it keeps the roles, names the same jobs and says nothing to a model.

### An area's description

Two sentences at most; tool names and the list of skills belong in the area's README.
The first is the area's line, read alone by two readers: the connection, which quotes the front of each folder's description and cuts every line to one length, and the read of the kinds, which takes the sentence whole.
An agent decides from it whether a job has a skill there, and an author where a new skill goes.

- It names the jobs the area's skills do today, in the words a user asks with, and nothing that is only planned: a job it names that no skill does costs a search for a skill that is not there, and a job it leaves out is done by hand.
  What is planned stays in the area's README and the roadmap, and joins the sentence with the skill that does it; an area with no skill yet names its scope and says that the skills are to come.
  `scripts/check.mjs` holds the sentence of an area with skills to 200 characters; that each job in it has its skill is read in review, since no script can tell.
- Put the kinds of work first, the most asked before the fortieth character; for an area of many skills, name the kinds rather than the skills, so that none is hidden past the cut.
  A job named late in the sentence is the first one a new area hides.
- Nouns carry the line ("competitor ad research"), and what a skill works from or how it proves its result waits for the second sentence: the eleven sentences together went from 1,376 characters to 722, and a line that is short leaves its room to the long ones (2026-12).
- Shorter has a floor: "Customer lookup and reply drafts" drew the replies to App Store reviews, a job no skill does, to the support skill in two of six fresh sessions, and "A customer's records looked up, a reply drafted" in none of six.
- The next job a sentence names is paid for by words taken out of a sentence, and a clause that names no job goes first.

The second sentence begins "Use when" and draws the border: whose matter it is and what the result is, then what the area is not, said against the area a job could be mistaken for ("not to have a text written").
A job that two areas' borders fit equally is a finding about those sentences.

### A skill's description

It is what search ranks first, with the name the one text a search by meaning compares for the skill as a whole (`name: description`), and the whole of what a client sees of a skill before it loads it:
the connection's instructions quote none of it, a `browse_repo` listing shows its first 240 characters and a search result its first 160.
It is not cut short to fit a host's list, since the search reads it.
A host that lists the skills of a session itself may keep the names and drop the descriptions, so the name says the job as well: with this pack connected none of its descriptions reached Claude Code's model, which chose by the name (2026-12).

- The first sentence says what comes out from what, in the nouns a user would say (the job, the input, the result, with their common synonyms): the job within the 160 characters a search result keeps, and the sentence within 200, which `scripts/check.mjs` holds, since it is also the skill's row in its area's README (`skillcdn catalog`).
  How it is done comes later, never in that sentence.
- The second begins "Use when" and quotes the user's own phrases, formal and casual, in English, so that a listing cut short still says when.
- Then come which skill of the pack its input comes from and which takes its result, where one does; which neighbouring skill to use instead where their purposes overlap; how, in a clause or two; and what it costs where that is nothing ("Nothing is spent.").
- The `translations` description says the same in the other language, with the phrases as a user of that language says them, and changes in the same edit.
  A query written in another script than the pack's finds a skill by its translations, while a phrase of that script in the `description` is indexed in fragments and ranks the skill for unrelated queries that share one: one such description stood first for two of 38 Korean queries it does not answer (SkillCDN 0.6.5, checked 2026-12).
- A new skill's job is weighed against the words of the root description and against its area's line, as above.
- Where a word of the root description draws to a skill a job it does not do, its description says so: `godot-game-production` says that it is not for coding a small game.
  That moves the load and not the look: the host that goes by the root description then loaded the next game skill for the same request, so the word costs such a request one skill read whichever skill says so ([finding-rounds.md](finding-rounds.md#latest-results)).

## How it is checked

| Check | Run when |
|---|---|
| `node scripts/check.mjs`, which fails a skill with no section in `jobs.md` | Before every commit |
| [Search examples](finding-rounds.md#search-examples) | The search changes (a release of SkillCDN that changes ranking), or a skill is added, renamed or described anew |
| [The fresh-agent round](finding-rounds.md#the-fresh-agent-round) | `finding-a-skill.md`, the root description or an area's description changes, or an area is added |
| [The round through a console](finding-rounds.md#the-round-through-a-console) | The console changes what a take or a desk says of the pack |

A round or a search waits until the commit is served and embedded ([serving.md](../engineering/docs/skillcdn/serving.md) "How long serving takes"): a search in the first minutes after a push is not a finding.
