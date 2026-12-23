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
A release of SkillCDN or of the console is a change under every skill of the family at once: the verification skill's release review reads the changelog and the spec diff against every sentence of the set and of the skills that states how the service behaves, folds each in with the version and the month, and runs the skill the release changes most;
the first release reviewed this way, 0.4.1, moved the originals and the pictures of a document pack into the format and the format's hygiene rule to the repository's visibility, which changed the document-pack skill's layout and its rule on what stays out.
The second, SkillCDN 0.5.1 with the console 0.5.0, brought derived documents with checked quotations, section fragments in links, the layout of a long original, a lighter skill boost in the ranking and identifier queries matched as written, which changed the three document skills and the searching page;
the console left the sentence a bound checkout carries as it was and raised both version floors to 0.5.0, which added the exit-4 outcome to the root rule.
A later one, SkillCDN 0.5.3 with the console 0.5.2, changed two texts an agent is handed, the connection's folder lines, which now share the room and lose words before a folder is left out, and a skill's pages, which end after a line, with later parts that do not say the skill's facts again;
and how a search reads a name joined by capitals, by its words where it names something (reading rules version 19).
It changed sentences of the searching and serving pages and of the authors' pages and no step of a skill of this family; the search examples of `guide/finding.md` returned the same under the new rules;
and the console's release left the sentence a bound checkout carries as it was, while its new setup of an agent account's machine reached the desk skill (`guide/tools/git.md`); the run that followed, of the question-answering skill on a public pack with a question on a name joined by capitals, met nothing the tools did differently from the pages.
The fourth, SkillCDN 0.6.1 with the console 0.6.0, brought pages that end between two blocks of Markdown and say how many follow, the check's `context:` line and its note on a large skill, a manifest's `start`, links to another pack by skill URI with `check --references`, `skillcdn catalog`, and a served digest that follows the content alone;
it rewrote `serving.md` and `searching.md` to what a skill acts on and moved the authoring skill's references out of its includes, and no fresh run followed it.
The fifth, SkillCDN 0.6.2 with the console 0.6.1, kept what waits for its embedding where its words place it, bounded a command's reads in bytes, with a part of a skill that ends in the command for the next, and noted in the check the skills served as a long document;
the console gave an agent account a browser of its own, let a command's own sign-in stay in the system's keychain and told a person of nothing they had not turned on.
The session that made the first release had folded it into `serving.md` alone, and the review found the same fact stale in `searching.md`, the route through a console's command in `docs/pack/finding-a-skill.md` written to sizes and words the release changed, and a command in the README that no one had run (an account named without its sign, a task left an idea).
A fresh reader given the changelogs and the spec diffs found ten sentences of the fold-in that said more than the sources and three stale ones the session had passed;
the mode is now its own page, and the skill gained the pack review, whose first run on the same day's push found three unsafe steps that both readings of the change had passed: a change is read for what it makes an agent do, by a reader with that question alone, and not only for whether it is true.
A session with nothing but the console's command found the payments skill by its first search and read all its parts to the last line (commit ad96837).
The sixth, SkillCDN 0.6.3 with the console 0.6.2 and 0.6.3, changed what a command prints and little of what the service does:
a listing of the skills alone with the documents counted, a page of a folder, an outline or a search that ends with the command for the next, a bare word read as the command's own in a directory bound to a pack, and a commit said to be embedding from the first search it answers;
the console put its help in layers, let a member offer an agent account a secret and a supervisor hand their say on, and shipped a skill for trying a console on one computer.
A fresh reader given the changelogs and the spec diffs found thirteen sentences, none that made an agent run a command the release broke, and two slips older than the release that no review had run: the finding page's console search with its words unquoted, where a second bare word is read as the folder and the search finds nothing, and a catalog check written with two files after one flag.
It changed one step of one skill, the desk skill's token (1.13), and the serving page's wait, which was measured on the push that added the folder skill with a search started before it (commit 1195fc1): served sixty-nine seconds after the push, the skill first for its own name and for words of its description in the first search the commit answered, the embedding over four minutes later.
The run that followed was that skill's own fresh run through the connection.
The seventh, SkillCDN 0.6.4 with the console 0.6.4, changed how a search reads and what a console's command takes:
a result says whether it is a close match and a search that finds none opens `No close match`, a skill result keeps 160 characters of its description where it kept 360, a pack says its kinds of work in one read (`skillcdn skills --kinds`, `console skills --kinds`), and the console's search takes every bare word as the query and a folder only by `--path`;
the console also took notes on a pack's skills for a keeper (`console skill note`, the skill `keeping-the-pack`), made an agent account in no project with its onboarding as a message, and let one be an administrator.
A fresh reader given the changelogs and the spec diffs found three sentences that would make an agent act wrongly, all of them in pages every session or every account meets:
the finding page's console search, which sent a folder in as a word of the query; the desk skill's onboarding task, which a new account no longer has; and the studio page's task for the pack's maintainers where a note now goes.
It changed the desk skill (1.14) and a sentence of each document skill, the finding page, the searching and serving pages, and the authoring guidance on a description, whose first sentence the check now holds to 200 characters for every skill as for every area.
The eighth, SkillCDN 0.6.5 with the console 0.6.5, changed how a query in another script than the pack's finds a skill, by the title and description the skill carries in that language, and wrote down what one host of the skills extension does with a pack;
the console named a member by login, handle or a handle alone, archived projects, let an account say where it listens and send its answers by a command, and started a Mac's runner with the machine, in no login.
Two fresh readers, one a release, found one sentence that the release contradicted in the page every session reads first, that translations are not searched, and others in the serving, searching, console and browser pages and the authors' pages;
a third, given the change with the release texts beside it, found five sentences of the fold-in that said more than their sources, one of them in the page every session reads, and a paragraph that sent an account to a window before saying that none opens.
It changed no step of a skill.
What it left for tasks of their own was taken up with SkillCDN 0.6.6 and the console 0.6.7 (2026-12): the sign-in follows the console's relay, the agent team set follows the release, and the route of a host that lists the skills itself was looked at once ([finding.md](../finding.md)).
The finding round that followed is in [finding.md](../finding.md).
The ninth, SkillCDN 0.7.0 with the console 0.7.0 (2026-12), grouped what the check does not serve by why, named a checkout's skills under `skill://local/`, ranked a search by words alone past what one client may ask, and refused more characters no reader sees, which `scripts/check.mjs` refuses too;
the console let a judge ask a person about a task with no run (`console ask --task`), listed a member's reviews in `console work --person`, copied a key's code and never the key (`--copy --code`), and began the 0.7 line of versions.
It changed pages of four document sets and the finding page, and two steps of skills, the sweep's look over reviews (`console-agent-team-operations` 1.5) and the work a member has in hand (`console-agent-task-assignment` 1.1);
a fresh reader of the change, old text beside new, found no wrong command and no dangling link, and five sentences that said more than their sources, among them two of the sign-in's that the console has not seen run.
No fresh run followed it.
The tenth, SkillCDN 0.7.1 with the console 0.7.1 to 0.7.4 (2026-12), bounded a document's links by their number alone, so that the map of a chapter lists every file of it and a document past the bound leaves the index whole, and named the documentation of the version installed;
the console moved what keeps a runner to a page per system, said in an account's line where a login keeps its runner and what the runner measures of its machine, let a runner run jobs by itself, passed a secret on at a supervisor's word, told a member once of a run it ended for silence, and put what a Mac desk's browser downloads into the desk.
A fresh reader per service, given the changelogs and the spec diffs, found no stale sentence for SkillCDN and nine for the console, in the agent-team set, the accounts skill and the browser set; a third, given the change beside its sources, found three sentences that said more than them and one that read as true of every system and was a Mac's alone.
It changed the plan of the accounts skill (`console-agent-accounts-setup` 1.4) and, with two proposals a fork had filed, the document-pack skill (1.12), whose cause for one of them the release had removed: a map's bound of two hundred files.
That skill was run after it, by a fresh agent on the route the change added.
The document research and the question-answering skills are exercised on a pack that is public, with a question in the pack's language, one in another, and one the pack does not answer, and the citations are opened.
A change to any of them is dry-read before it is pushed.
The round of notes, the verification skill's mode for a pack's keeper ([keeping.md](../keeping.md)), has not been run: its first run is the test of its page, with a keeper's own notes.
A run is read against the files as the verification skill's `references/fresh-run.md` says; what a host or the service did differently goes into the sentence of the set it bears on.
