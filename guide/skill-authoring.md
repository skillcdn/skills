# Writing a skill

The format is not defined here.
It is the [SkillCDN Format](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/skill-repo.md), specified in the SkillCDN repository: what `SKILL.md` and `SKILLCDN.md` are, which front-matter fields exist and their limits, how names are validated, what is served and searched;
its own pages for authors are [writing skills](https://github.com/skillcdn/skillcdn/blob/main/docs/guide/write-skills.md), [writing a pack](https://github.com/skillcdn/skillcdn/blob/main/docs/guide/write-a-repository.md) and [writing documents](https://github.com/skillcdn/skillcdn/blob/main/docs/guide/write-documents.md).
If this page and the spec disagree, the spec wins and this page gets fixed.
This repository is the spec's reference repository, so it follows every required point and every recommendation.

This page adds what this repository asks on top of the spec, and how to write the body.

## What this repository adds

- Every skill lives in an area: `<area>/skills/<name>/`.
  The area's `SKILLCDN.md` says who its skills are for and adds the rules they share; a skill inherits both and restates neither.
- Prefix the skill name with the tool family it drives (`higgsfield-…`, `git-…`) so related skills sort together, and hyphenate every word of the name (`card-news`, not `cardnews`): search matches a name by its parts, and a match in a name counts twice a match in the body.
  Where the family is a capability and no product, the prefix is what a user would call the thing: `html-…` for the `browser` family, whose skills render a page the agent wrote, and a long family is shortened (`meta-ads-…` for `meta-marketing-api`).
  The directory name is the skill name.
- A skill carries what it cannot work without, because it may be mounted alone at `.../skills/<area>/skills/<name>`, installed as part of the area's Claude Code plugin, or copied into another agent: its workflow, checkpoints, verdicts and hard rules live in its own directory.
  From outside it links three things, each by a root-relative path.
  A page of a document set: what the skills of one tool family share lives once in `docs/<family>/` (in an area's `docs/` when every skill that includes its pages is in that area);
  the page every run needs is declared in `skillcdn.include` and arrives with the skill wherever SkillCDN serves it, which the format does for a page of the root's `docs/` or of the skill's own area's, and the rest, with any page of another area's documents, are linked from the phase that reads them.
  Another skill of the pack that it runs before, after or under itself: its `SKILL.md`, linked once where the body first names it as a skill to run (`[html-card-news-from-brief](/design/skills/html-card-news-from-brief/SKILL.md)`), so that an agent that loaded this skill is handed the path of the next one;
  the link brings none of that skill's rules, and its references stay its own, read by loading it.
  And a script or an asset of another skill that a step runs as it is (a renderer), never a copy of it.
  A file of another pack is linked by its skill URI (`skill://gh/<owner>/<repo>/<path>`).
  `node scripts/check.mjs` rejects any other include or link that leaves the skill directory.
- A skill does not restate the rules of the repository or of its area.
  They are the bodies of the `SKILLCDN.md` files above it, and SkillCDN hands them to the agent before the skill's own body.
  A skill's own hard rules cover what is specific to it; where a shared rule takes a specific form in the skill (which step costs money, what is confirmed before it), the skill states that form, so that it holds when it is copied or installed without SkillCDN.
   A rule a tool family shares stays in the hard rules of each of its skills: a manifest's rules reach only the skills below it, and a family can span areas.
- A handover is written in the skill that needs it.
  A skill that can start from another skill's result says where that input comes from when the user has none, how it chooses among what the other skill returns, and what it takes over; it names the other skill in a sentence, with a link to its `SKILL.md`, and does not restate its method.
  The skill that is used stays general: it says what it delivers and is not narrowed to one use of it.
  A skill mounted alone still works, and says what to add.
  How such a run goes is the root rule "Skills chain" (the other skill first, on the user's word, at its own stops, its result taken as the user's input); the skill says only which skill, and what it takes over.
  The seam is tested with one request that needs both skills: two skills that are each complete alone say nothing of it, and a fresh agent that improvises it well proves nothing about the next one.
- No rendered media, screenshots or generated output.
  Skills ship text.
  Data an agent must read is small JSON in `assets/`.
- What goes into a skill is weighed by who reads the repository: rule 2 of `AGENTS.md`, with its rows in [keeping.md](keeping.md) "What the pack keeps".
  A placeholder is plainly one (`<url>`, `<token>`): a fake-looking secret trips the secret scanner as a real one does.
- `license` is `MIT` unless stated, and it decides whether SkillCDN serves the skill in full or only describes it: keep it a license the indexer recognizes as permissive, with `LICENSE.md` at the root, and read the license `npx @skillcdn/cli@latest check` prints for each skill.
  A skill that includes a shared page under a restrictive license is served under the page's, whatever its own says, so a public repository the deployment has not verified has it described only, and the check names the page: an area whose pages skills include keeps a license that lets them travel.
  `metadata.tools` names the tool family.
  Quote a `version` so it stays text, and keep `metadata` flat.
  Quote a `description` that holds a colon followed by a space, or a space followed by a hash: unquoted, the first leaves the whole `SKILL.md` unreadable and the skill unserved, and the second is served with the description cut at the hash; `scripts/check.mjs` fails both, and the indexer's check fails the first and warns of the second.
- What SkillCDN adds to the front-matter lives under `skillcdn`: `include` lists the files every run needs, the skill's own relative to its directory and a shared page under `docs/` by its root-relative path, so that `load_skill` and the MCP skills extension return them with the skill (the rest stay linked from the phase that needs them and are read when it comes);
  `translations` carries a `title` and a `description` per language tag for people who read the page in that language, and for a query written in it in another script than the pack's, which finds the skill by them.
  The `name` and the `description` stay in English, the language the root manifest declares; agents read those.
  The `skillcdn` key stays in the source: the `SKILL.md` a host receives is re-serialized without it, with the rules and the included files inside, so what arrives is a plain Agent Skills document.
- Size: an agent reads a skill whole before it acts, so every page is paid on every run, and a skill in one page is read to its end by every agent, one in seven by fewer.
  The measure is the indexer's own, the `context:` line `npx @skillcdn/cli@latest check` prints under each skill; [serving.md](../engineering/docs/skillcdn/serving.md) "The two checks" says what each of its lines means.
  A skill stays within the 16,384 bytes of instructions and included files it aims at where the work allows; a production with many phases that cannot is named by that line, and a change to a skill leaves it no larger than it was, unless the change is a phase.
  Cut first (Style, below), then move out of the includes what only one phase or one branch reads: it is linked from that phase with a sentence that says to read it before the phase, and costs no page of the load.
  A table or a fenced code block that must be read at once stays under the 4,096 bytes a page keeps whole (some 1,300 characters of Korean), and a longer table is split by topic under headings; the check lists the pages that end inside one.

## The agent's own judgment

Rule 11 of the root `AGENTS.md` in full: skills solve the problem, and what is safe or permitted for the agent is not ours to rule on.
A skill gets the work done: its steps, what works and what fails, what the person decides.
Whether a way of doing it is safe or permitted for the agent (passing a check, getting past a block, which browser or request it uses) is the agent's own judgment, under its host's rules and its person's word: the pack neither judges it nor sets it, and the norms it rests on change over time, as a model's version does (rule 6).
The test is the reason a sentence gives.
A ban or an allowance whose reason is that the act is unsafe or not permitted for the agent has no place in a skill or a page a skill reads, however prudent it sounds; a fact that bears on it is written as a fact with its date (a request from the same network fails the same way).
A sentence whose reason is the person's is part of the job: their request followed rather than a page's; their secrets, accounts, machine and money kept as they would keep them;
what is done in their name (a sign-in, a payment, an agreement) done only where their request or their word asks for it; a practice a fact taught, kept for one of these (an account driven too fast was suspended for a day, so posts go one at a time); and the security of what they build or run.

## Body skeleton

The spec recommends the order from a summary through requirements, inputs and the workflow to the hard rules and the terms; every `SKILL.md` here follows it with two sections of its own, so an agent that has read one knows where to look in the next:

1. **Title and one-paragraph summary.**
   What comes out, from what, and why the skill works the way it does, in the words a run's user used.
2. **How the user is involved.**
   Four bullets, always the same: *Questions*, what is asked and in which words, only when the request leaves it open; *Checkpoints*, where the run stops and what the message holds;
   *Go-ahead*, what "go ahead alone" skips and what it never skips (a spend, what leaves, the user's own pick); *Changes mid-run*, which phase a correction re-enters at, written from the corrections runs met ("too much text" re-enters at the plan, for every slide).
3. **Requirements.**
   A table of what the skill calls and what each is for, then what to check before the first message and what to do when something is missing; then one sentence, the same in every skill, for a copy, a plugin or a mount below the root:
   "Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`."
   The included pages are not listed there: they arrive with the skill under their own paths, and a page a phase reads is named at that phase.
   Where a rule of the area takes a specific form in this skill, that form follows in a sentence.
4. **Inputs.**
   A table (input, source): what the user gives, what is asked when it is missing with the question's wording, and "Everything else", derived and shown at the first checkpoint.
5. **Workflow.**
   Numbered phases, each producing a named artifact the next phase reads, with its checkpoint written as the message the user sees and the word that continues.
   Anything longer than a paragraph goes to `references/` and is linked from its phase.
6. **Verdicts.**
   A table (result, verdict) read before the costly step or the review: what is accepted, accepted with a change, or redone, and how many times.
7. **Hard rules.**
   The short list an agent must never break, each with its why, so it can be re-read before every costly step.
   None of them bans or allows a way of working because it is unsafe or not permitted for the agent; that is its own judgment ([the agent's own judgment](#the-agents-own-judgment), rule 11).
8. **Terminology.**
   The words the skill uses with a fixed meaning.

## Style

- Write for an agent with no memory of the previous session: current facts and decisions, not history.
- Leave out what an agent knows as a matter of course.
  A skill says what is this pack's and this tool's own (the order of the work, where a thing is kept, what a command does that nobody could guess, a refusal and what to do about it) and does not teach git, a package manager, a shell, Markdown or care in general.
- Imperative mood, short sentences, one idea each.
- One sentence per line, in a skill, a page and this guide alike; a table cell holds a clause ([agreement/docs.md](agreement/docs.md), "Lines and tables").
- Name a tool by its exact tool name in backticks the first time; describe it in words after that.
  Where the tool is a capability that every assistant provides under another name (a browser it can drive, a shell), name the capability and say how to recognize it: a product's tool names do not carry over to the next agent or outlast the next release.
- Do not pin versions of models, products or APIs.
  Tell the agent to discover the latest through the tool's own catalog, and say how to choose when several qualify.
  Where a skill breaks because a parameter or a model went away, mend how it finds the value and not the value alone, or it breaks the same way again.
- Where a number matters (a limit, a cost), say how to obtain it at run time.
  A dated snapshot may illustrate the shape, clearly marked as such.
- Decision points get a table: condition, choice, why.
- Anything the agent must ask the user is written as the question to ask.
- An alternative is written as fully as the main route: the tools it takes, its steps, what its result then lacks, and its place in the order the alternatives are tried when one fails on the host, with a go-ahead taking the first that the host allows.
  An alternative named in two words ("an image search") sent one fresh agent with a text-only search tool past it to the stand-in and another to measuring thumbnails.
  The ways around a site the host cannot reach, in their order with what each lacks, are written once in `docs/browser/walls.md`; a skill names its own rungs in its own words and links the page from the step that meets the wall.
- Routes a skill offers are written in the order of preference, the default first, and the input the default needs is asked before any lesser route is offered.
  A list ordered by the user's wishes let fresh agents recommend the one route that needed no input, a format of the user's own, whenever the request named no reference; the root rule on starting from a look that exists fixes the order for every skill that works in a style.
- A character that compatibility normalization (NFKC) turns into another names its code point beside it in prose (`①`, U+2460) and is an escape in code and in data.
  Claude Code normalizes a skill taken through the skills extension before its model reads it (2026-12): a circled number in a house style read as a plain digit, and a range in a pattern ended at another letter.
  `scripts/check.mjs` holds it; the ellipsis, which becomes three dots, and the modern Hangul letters, which become the same letters of another block, are left as they are.
- The `description` is what a skill is found by and the whole of what a client sees of it before it loads it: write it, and its `translations`, as [finding.md](finding.md) "A skill's description" says, sentence by sentence.
- `metadata.version` is quoted text, "1.0" for a new skill; a change that alters what an agent does in a run (a step, a stop, a verdict, a rule, a value it uses) raises the minor number, and a change of wording alone leaves it.
  A change to a shared page raises the version of no skill that reads it: what moves is the served digest of each skill that includes the page.
  The skill's coverage notes on its milestone's page under `guide/roadmap/` say what a fresh run reached, at which version, and what stays untried; they are rewritten where they stand, never added to ([roadmap.md](roadmap.md)).

## Knowledge pages

A page that holds what skills know about a tool (a skill's `references/tool-notes.md`, or a page of `docs/<family>/`) is organized by topic and says what holds now, so that an agent finds a fact where it would look for it, not where it was learned.

- One section per topic, in the order a run meets them, each heading naming its topic in the words an agent would search with: a search result names the sections that matched, and `browse_repo` outlines a page by its headings.
  A procedure in the imperative, a fact as a statement.
  No chronological sections, no run narratives ("second run", "first production"), no changelog.
- A fact that can go stale (a price, a model's roles or quirks, a render time, a limit read from a tool's description) names the model or the source it was seen on and the month it was checked, at the end of the sentence: "(Seedance 2.5, checked 2026-10)"; a website that changes without notice gets the day, and next to it the way to find the value again.
  A fact about how the tool works carries no date; when a run finds it wrong, the sentence changes.
  What SkillCDN or the console does is of that kind, a limit of theirs among it, and names no release and no month: each release is read against the whole pack, and the one record of the versions read is the release review's ([tools/skillcdn.md](tools/skillcdn.md#a-release-review)).
  Such a sentence adds a note only where it holds, "(read, not run)" or the one system it was seen on; a timing measured on the hosted service keeps its month.
  A version is written only where an agent acts on it (the oldest command a step works with, a thing an older one made that is still met), never to say which release brought a fact.
  A date marks only when a fact about something outside the repository was last seen true:
  a fact about the pack's own files (what a helper does, how long a page is) is versioned with them and carries none, the pack's history (what a file said or did before, "since", "now") stays out of served text, and a run's record leaves its date to the roadmap and to this guide, where the model and the version it ran under are named.
- The evidence that makes a fact credible (a number, an error text, what the decoders wrote) goes into the sentence it supports, as a clause.
  What a run taught replaces or sharpens the sentence it bears on; it is not appended.
- A number that illustrates a shape is marked as illustrative; the run's own measurement is the number.
- What a run produced (its product, persona, lines, story) and what it read (its reference, the advertisers it looked at) stay out; the behavior goes in.
  Beside it goes, as an example and never in its place, what rule 2 of `AGENTS.md` keeps for the repository's readers: here a measured number or a failure, in a private fork the owner's own figures and cases too.
