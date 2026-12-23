# SkillCDN skills

How the skills that work on a repository in the SkillCDN Format (`skillcdn-…`) are written and kept in step, for authors.
What they share at run time is the document set [`engineering/docs/skillcdn/`](../../engineering/docs/skillcdn/README.md), which agents read; this page says what goes there, what stays in a skill, and how the family is tested.

## The tool is the repository and its service

The skills drive a checkout (git, Node.js and the repository's own check), the SkillCDN connection to the same repository, and a way to start an agent with none of the session's context.
They name the connection's tools by their exact names (`browse_repo`, `search_repo`, `load_skill`, `read_repo_file`, and `search_packs` at a deployment's root) and the rest as capabilities (a shell, a subagent tool, a second session the user starts), because every host names its subagent and shell tools differently and changes them; a host's tool name appears only as a dated example.

## What is shared and what stays in the skill

| In `engineering/docs/skillcdn/` | In the skill |
|---|---|
| `serving.md`: the default branch, the served commit and how to see it, how long serving takes, what each way of receiving a skill brings, the two checks | When the skill pushes, what it confirms first, what it checks before a commit |
| `fresh-agents.md`: what fresh means and what still reaches an agent, a subagent, a second session, its stops | The brief's request, what the agent is asked to report, how its stops are answered |
| `transcripts.md`: where a host keeps a session's record and memory, their shape, reading them as data | What is taken from them: the evidence sheet, the run record |
| `searching.md`: what a search does and how it ranks, the words that match, what to change when a search finds nothing, reading what was found | The frame, how many searches end a question, what is read before a quote, how a finding is cited in the delivery or in the note |

The method both skills use to test a skill (the dry-read brief, reading a run, where a finding goes, the rounds) is written in each: the authoring skill's `references/testing.md`, and the verification skill's `references/dry-read.md` and `references/fresh-run.md`.
It is the skills' workflow, which stays inside each so that a skill mounted alone or copied still has it; a change to it in one skill is made in the other in the same round.

The set sits in the area's `docs/` because every skill of the family is an engineering skill: it travels with the engineering mount and plugin, and each skill's Requirements end with the one sentence on where a route that lacks a linked file reads it.
The test for a sentence: would it be true in the next skill that works on a repository in this format?
Then it belongs in the set.
A page of the set is reached by a root-relative path.
The verification skill reads `serving.md` and `fresh-agents.md` from its first two phases on, in every run, so it includes both; the authoring skill always runs in a checkout and includes nothing, reading each of its references and both pages at the phase that names them;
the document-pack skill reads `serving.md` at its push; the two reading skills follow `searching.md` in every search and include it; `transcripts.md` is read at the phases that link it.
The indexer's check prints each skill's includes, so this paragraph says when a page is read and the check says what is included.
A change to an included page changes the served digest of every skill that includes it, as a change to a manifest does, and a push that touches none of a skill's sources leaves its digest as it was: edit an included page deliberately.

The set's pages and the skills name the standard's pages by skill URI (`skill://gh/skillcdn/skillcdn/docs/specs/...`), with the git host's address beside it where a person reads the page, never by a restated sentence with a version, which goes stale without anyone touching it.
`npx @skillcdn/cli@latest check --references` asks whether each such file is still there.

## Facts are dated

A host's paths, tool names and limits, and the service's endpoints and timings, change without notice.
A sentence that states one names its source and the month it was checked; a sentence about how the service works carries no date.
When a run finds one wrong, the sentence changes ([skill-authoring.md](../skill-authoring.md) "Knowledge pages").

## Examples name no one

Paths, sessions, addresses and requests in the set and the skills are placeholders (`<slug>`, `<session id>`, `<address>`, `<path>`), apart from this repository's own address and paths.
No run's subject, person or customer, and no path of anyone's machine.

## Testing

The authoring skill is exercised by making a skill from a job and having its fresh agent run it; the verification skill by verifying a skill that is already served, with a request that costs nothing to run where one exists, to the end.
The document research and the question-answering skills are exercised on a pack that is public, with a question in the pack's language, one in another, and one the pack does not answer, and the citations are opened.
A change to any of them is dry-read before it is pushed.
The round of notes, the verification skill's mode for a pack's keeper ([keeping.md](../keeping.md)), is exercised with a keeper's own notes: its first run is the test of its page.
A run is read against the files as the verification skill's `references/fresh-run.md` says; what a host or the service did differently goes into the sentence of the set it bears on.
What a run has reached of each skill is in the roadmap's coverage notes ([M0](../roadmap/m0-making-skills.md), [M4](../roadmap/m4-engineering-documents-and-continuous-development.md)).

### A release review

A release of SkillCDN or of the console is a change under every skill of the family at once: the verification skill's release review reads the changelog and the spec diff against every sentence of the set and of the skills that states how the service behaves, folds each in with the version and the month, and runs the skill the release changes most.
Its steps, with the fresh readers it asks, are the skill's `references/release-review.md`.
The `skillcdn` command's help ends with the address of the documentation of the version installed, a pack for `skillcdn find` or a connection (0.8.0, 2026-12).
The session that folds a release in is the one that cannot see the gaps of its change: each fresh reader of a fold-in found sentences in it that said more than their source, and a review found stale sentences the session had passed, the same fact on a sibling of a page it had brought up to date, and commands no one had run.
Steps that were unsafe were found only by a reader asked what the change makes an agent do and nothing else, the second reading of the skill's pack review (`references/pack-review.md`).

What the reviews so far show a release changes in this pack, by kind, each with the pages it lands in:

- **What a pack of documents may hold**: originals and pictures, a document made from others, a section fragment in a link, the layout of a long original, how many links a file may hold, what stays out by who may see the repository.
  It lands in the document-pack skill's `references/layout.md`, a sentence of each reading skill, and `searching.md`.
- **The words a client is told on connect**: how the folders' lines are shortened, the page a manifest's `start` names, the kinds of work.
  It lands in `serving.md` "The two checks", `searching.md` "What a search does", [finding.md](../finding.md) "What bounds it as the pack grows" and the rules for an area's description ([gotchas.md](../agreement/gotchas.md)).
- **Where a page of a skill ends**: between which blocks, how many pages it says follow, what a part read through a command ends with, what a skill includes and what its served digest follows.
  It lands in `serving.md` "What each way of receiving a skill brings", [skill-authoring.md](../skill-authoring.md) on size, `docs/pack/finding-a-skill.md`, and the includes named above.
  A part after the first names the skill, its source and where its relative paths start, and says neither its description nor the rules above it again (`skillcdn skill` on a checkout, 0.8.0, 2026-12).
- **How a search reads a query and ranks**: a skill's lift over a document, identifiers matched as written, a name joined by capitals, a close match and `No close match`, a query in another script, what waits for its embedding.
  It lands in `searching.md`, `serving.md` "How long serving takes", a sentence of each document skill, `docs/pack/finding-a-skill.md`, and the [search examples](../finding-rounds.md#search-examples), asked again.
  A skill is boosted over a document once, where the ranks are fused into one order (SkillCDN's ADR-0095, `docs/adr/search.md`, read 2026-12).
- **What the indexer's check prints or refuses**: the `context:` line and its notes, what is not served and why, a checkout's skills under `skill://local/`, references to other packs, characters no reader sees.
  It lands in `serving.md` "The two checks", [skill-authoring.md](../skill-authoring.md), [adding.md](../adding.md), [gotchas.md](../agreement/gotchas.md), and `scripts/check.mjs` where this repository's check holds the same rule.
- **What a command prints and takes**, `skillcdn` and a console's reads of a pack: a listing with the documents counted, a page that ends with the command for the next, how a bare word is read, `--path`, `--kinds`, `skillcdn catalog`.
  It lands in `docs/pack/finding-a-skill.md` "Through a console's command", [finding.md](../finding.md) "Through a console", and every command a README or `AGENTS.md` shows, each run again.
  `skillcdn skills` lists every skill and counts the documents outside them without listing them (0.8.0, 2026-12).
- **What a host does with the skills extension**: what it lists, how much of a long document its model gets.
  It lands in `serving.md` "What each way of receiving a skill brings" and [finding.md](../finding.md) "What bounds it as the pack grows".
- **The console's version floor and the sentence a bound checkout carries**: exit `4`, a new line of versions.
  It lands in the first rule of the root `SKILLCDN.md` and in the git set's `console.md` and `agreement.md` ([git.md](git.md) "One console shape").
- **The console's commands and what it gives an agent account**: its machine, desk and browser, its secrets and sign-ins, whose word instructs it, its runner, a keeper's notes, a task's reviews.
  It lands outside this family: the desk skill and the git set ([git.md](git.md)), the agent-team set and the console skills ([console.md](console.md)), the browser set ([browser.md](browser.md)), the round of notes ([keeping.md](../keeping.md)).
  A member whose run the console ended, not heard from for twelve hours, is told so once (the console's `docs/specs/runner/the-boards-wakes.md`, 0.8.0, read 2026-12).

Read first the pages that sessions and accounts meet whatever their job, `docs/pack/finding-a-skill.md`, the desk skill and the studio pages: the sentences that made an agent act wrongly stood there.

The last release reviewed this way is SkillCDN 0.7.1 with the console 0.7.1 to 0.7.4 (2026-12): the next review reads from those versions on, though some sentences of the pack already name a later one.
The account of each review that this section once carried is git's: `git show 411ebaf:guide/tools/skillcdn.md` prints it.
