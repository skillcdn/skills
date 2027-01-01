# SkillCDN skills

How the skills that work on a repository in the SkillCDN Format (`skillcdn-…`) are written and kept in step, for authors.
What they share at run time is the document set [`engineering/docs/skillcdn/`](../../engineering/docs/skillcdn/README.md), which agents read; this page says what goes there, what stays in a skill, and how a skill is tested, of this family and of every other.

## The tool is the repository and its service

The skills drive a checkout (git, Node.js and the repository's own check), the SkillCDN connection to the same repository, and a way to start an agent with none of the session's context.
They name the connection's tools by their exact names (`browse_repo`, `search_repo`, `load_skill`, `read_repo_file`, and `search_packs` at a deployment's root) and the rest as capabilities (a shell, a subagent tool, a second session the user starts); a host's tool name appears only as a dated example.

## What is shared and what stays in the skill

| In `engineering/docs/skillcdn/` | In the skill |
|---|---|
| `serving.md`: the default branch, the served commit and how to see it, how long serving takes, what each way of receiving a skill brings, the two checks | When the skill pushes, what it confirms first, what it checks before a commit |
| `fresh-agents.md`: what fresh means and what still reaches an agent, a subagent, a second session, its stops | The brief's request, what the agent is asked to report, how its stops are answered |
| `transcripts.md`: where a host keeps a session's record and memory, their shape, reading them as data | What is taken from them: the evidence sheet, the run record |
| `searching.md`: what a search does and how it ranks, the words that match, what to change when a search finds nothing, reading what was found | The frame, how many searches end a question, what is read before a quote, how a finding is cited in the delivery or in the note |

The method that tests a skill (the dry-read brief, reading a run, where a finding goes, the rounds) is written twice on purpose: in the authoring skill's `references/testing.md`, and in the verification skill's `references/dry-read.md` and `references/fresh-run.md`.
It is each skill's workflow, which a skill mounted alone or copied must still have; a change to it in one skill is made in the other in the same round.

The test for a sentence: would it be true in the next skill that works on a repository in this format?
Then it belongs in the set.
The set sits in the area's `docs/` because every skill of the family is an engineering skill: it travels with the engineering mount and plugin.
Who includes and who links each page is the set's README, "Who reads this", and `npx @skillcdn/cli@latest check` prints each skill's includes.
A change to an included page changes the served digest of every skill that includes it, as a change to a manifest does, and a push that touches none of a skill's sources leaves its digest as it was: edit an included page deliberately.

The set's pages and the skills name the standard's pages by skill URI (`skill://gh/skillcdn/skillcdn/docs/specs/...`), with the git host's address beside it where a person reads the page, never by a restated sentence with a version, which goes stale without anyone touching it.
`npx @skillcdn/cli@latest check --references` asks whether each such file is still there.
Placeholders in the set and the skills are `<slug>`, `<session id>`, `<address>` and `<path>`; this repository's own address and paths are written as they are.

## Testing

For a skill of any family:

- **A change is dry-read before it is pushed.**
  A fresh agent reads the changed files, the old text beside the new, and reports where it would have to guess, as the verification skill's `references/dry-read.md` says ("The brief for a change").
- **A skill is exercised by a fresh run.**
  A fresh agent that gets only the user's request and the facts of its environment loads the served skill through SkillCDN and runs it with the real tool, its stops answered as the user would; the run is read against the files as `references/fresh-run.md` says.
- **A finding changes the sentence it bears on.**
  What the agent had to guess goes into the skill; what the tool or the service did differently goes into the family's set or the skill's `references/tool-notes.md` ([agreement/docs.md](../agreement/docs.md), the row on what a run taught about a tool).
- **What a run reached is the roadmap's.**
  A skill's coverage notes on its milestone's page say what a fresh run reached and what none has ([roadmap.md](../roadmap.md)).

A family's page says only what its own testing adds.
This family:

- The authoring skill is exercised by making a skill from a job and having its fresh agent run it.
- The verification skill is exercised by verifying a skill that is already served, with a request that costs nothing to run where one exists, to the end.
- The question-answering skill is exercised on a pack that is public, with a question in the pack's language, one in another, and one the pack does not answer, and the citations are opened.
- The round of notes, the verification skill's mode for a pack's keeper ([keeping.md](../keeping.md)), is exercised with a keeper's own notes.
- What a run has reached of each skill is in the coverage notes of [M0](../roadmap/m0-making-skills.md) and [M4](../roadmap/m4-engineering-documents-and-continuous-development.md).

### A release review

A release of SkillCDN or of the console is a change under every skill of the family at once; its review is the verification skill's `references/release-review.md`.
The session that folds a release in is the one that cannot see the gaps of its change, so every fold-in gets a fresh reader: each such reader found sentences that said more than their source, and a review found stale sentences the session had passed, the same fact on a sibling of a page it had brought up to date, and commands no one had run.
The pack review keeps its second reading apart (`references/pack-review.md`, "The two readings"): steps that were unsafe were found only by a reader asked what the change makes an agent do and nothing else.
Read first the pages that sessions and accounts meet whatever their job, `docs/pack/finding-a-skill.md`, the desk skill and the studio pages: the sentences that made an agent act wrongly stood there.
The `skillcdn` command's help ends with the address of the documentation of the version installed, a pack for `skillcdn find` or a connection.
The last release reviewed is SkillCDN 0.9.0 with the console 0.9.0 (2027-01): the next review reads from those versions on.

What a release changes in this pack, by kind, each with the pages it lands in:

- **What a pack of documents may hold**: originals and pictures, a document made from others, a section fragment in a link, the layout of a long original, how many links a file may hold, what stays out by who may see the repository.
  It lands in the document-pack skill's `references/layout.md`, a sentence of the question-answering skill, and `searching.md`.
- **The words a client is told on connect**: how the folders' lines are shortened, the page a manifest's `start` names, the kinds of work.
  It lands in `serving.md` "The two checks", `searching.md` "What a search does", [finding.md](../finding.md) "What bounds it as the pack grows" and "An area's description".
- **Where a page of a skill ends**: between which blocks, how many pages it says follow, what a part read through a command ends with, what a skill includes and what its served digest follows.
  It lands in `serving.md` "What each way of receiving a skill brings", [skill-authoring.md](../skill-authoring.md) on size, `docs/pack/finding-a-skill.md`, and the set's README, "Who reads this".
  A part after the first names the skill, its source and where its relative paths start, and says neither its description nor the rules above it again (`skillcdn skill` on a checkout, 0.8.0, 2026-12).
- **How a search reads a query and ranks**: a skill's lift over a document, identifiers matched as written, a name joined by capitals, a close match and `No close match`, a query in another script, what waits for its embedding.
  It lands in `searching.md`, `serving.md` "How long serving takes", a sentence of each document skill, `docs/pack/finding-a-skill.md`, and the [search examples](../finding-rounds.md#search-examples), asked again.
  A skill is boosted over a document once, where the ranks are fused into one order (SkillCDN's ADR-0095, `docs/adr/search.md`, read 2026-12).
- **What the indexer's check prints or refuses**: the `context:` line and its notes, what is not served and why, references to other packs, characters no reader sees, the folders whose skills fit a host's list.
  It lands in `serving.md` "The two checks", [skill-authoring.md](../skill-authoring.md), [adding.md](../adding.md), [gotchas.md](../agreement/gotchas.md), and `scripts/check.mjs` where this repository's check holds the same rule.
- **How a license is read**: which texts and names count as restrictive, and what a skill takes from a shared page it includes.
  It lands in [skill-authoring.md](../skill-authoring.md) on `license`, the root README's "Make it yours", and the document-pack skill's `references/layout.md`.
- **A key a manifest gains**: `listings`, a pack's pages in the directories of AI apps.
  It lands in the manifest that takes it once the pack has such a page, and in [listing/README.md](../listing/README.md).
- **What a deployment bounds**: how much index it keeps, how much it embeds of a repository its operator does not list.
  It lands in `serving.md` "How long serving takes" and `searching.md` "What a search does".
- **What a command prints and takes**, `skillcdn` and a console's reads of a pack: a listing with the documents counted, a page that ends with the command for the next, how a bare word is read, `--path`, `--kinds`, `skillcdn catalog`.
  It lands in `docs/pack/finding-a-skill.md` "Through a console's command", [finding.md](../finding.md) "Through a console", and every command a README or `AGENTS.md` shows, each run again.
  `skillcdn skills` lists every skill and counts the documents outside them without listing them.
- **What a host does with the skills extension**: what it lists, how much of a long document its model gets.
  What one host was seen to do is the specification's to keep ([the tools](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#what-one-host-does-with-it)); what an author does about it lands in [finding.md](../finding.md) "What bounds it as the pack grows".
- **The console's version floor and the sentence a bound checkout carries**: exit `4`, a new line of versions, a floor raised within a line.
  It lands in the first rule of the root `SKILLCDN.md` and in the git set's `console.md` and `agreement.md` ([git.md](git.md) "One console shape").
- **The console's commands and what it gives an agent account**: its machine, desk and browser, its secrets and sign-ins, its messengers, whose word instructs it, its runner, how it stands, whom a comment tells, a keeper's notes, a task's reviews.
  It lands outside this family: the desk skill and the git set ([git.md](git.md)), the agent-team set and the console skills ([console.md](console.md)), the browser set ([browser.md](browser.md)), the round of notes ([keeping.md](../keeping.md)).
