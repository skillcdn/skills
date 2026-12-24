# From the sheet to the design

How the evidence becomes a skill a fresh agent can run alone: what to ask, what to derive, where to stop, what to accept, what to forbid, what to include, and what to leave out.
The conventions of the layout (the skeleton, the style, the knowledge pages, the steps for an area or a family) are the checkout's `guide/`; this page is the method.

## The description

Search ranks the description first, a search by meaning compares it with the name as one text (`name: description`), and it is the whole of what a client sees of a skill before it loads it:
the connection's instructions quote none of it (only the pack's and each area's), a folder listing shows its first 240 characters and a search result its first 160, and its first sentence is the skill's row in a README table the `skillcdn catalog` command writes.
A host may list a session's skills by their names alone, so the name says the job too.
Write it in this order, as the newest skills of the pack do:
what comes out from what, in the nouns the user said (the job, the input, the result, with their common synonyms), the tool named but the job first ("Makes a vertical ad from a reference video and a product link" before "on Higgsfield"), in one sentence of at most 200 characters with the job inside its first 160, how it is done left for later;
then "Use when a user says ..." with three to five of the phrases the user actually used, formal and casual, quoted in the pack's language, a phrase said in another language in translation;
then the seam, which skill of the pack its input comes from and which takes its result, and when a neighbouring skill is the better choice, so that two skills with a shared word do not compete; then how, in a clause or two; then what it costs where that is nothing ("Nothing is spent.").
The `translations` description says the same in the user's language, in the same order, with the phrases as a user of that language says them, and changes in the same edit:
a query written in another script than the pack's finds the skill by its translations, and a phrase of that script left in the `description` can put the skill before others for a query that shares a fragment with it.
Before the draft is shown, write five sentences a user would say that must reach this skill and three that sound alike and must not, and read the description against each.

## Asked or derived

A skill asks for what the run could not have known, in one message, and derives the rest.
For each input the run used, decide:

| The run | The skill |
|---|---|
| The user gave it unasked in the request | An input; asked only when missing |
| The agent asked, and the answer could have been read from the request, the product, the reference or a sensible default | Derived, with the rule; stated at the first checkpoint, changed on request |
| The agent asked, and nothing at hand could have answered | Asked, as the written question |
| The user volunteered a preference the agent had not asked for | Derived, with that preference as the default |

Write the intake question as it will be asked.
Ask once; an answer stands for the run.

## Phases

A phase consumes an artifact and produces a named one, in the order the run met them.
Fold a step the user never saw into the phase it served; split a phase at a checkpoint.
Name every artifact the next phase reads, because the name is the handle the checkpoint uses.
The phase that reads a reference links it.
Two phases the run did in parallel are written in order, with a note that the second may start first.

## Where the user is consulted

| Condition | Choice | Why |
|---|---|---|
| The step costs money or credits | Stop, with the estimate against the balance and the cheapest setting | The repository's rule; consent never lapses, even on a go-ahead |
| The step is irreversible or public: a push, a publish, a send, a delete, a payment | Stop, one step at a time | Cannot be taken back |
| The step is a matter of taste: a story, a portrait, a design, a plan | Stop, with a recommendation and one alternative | The user's call; the skill still recommends |
| The step derives a setting | Report at the next stop | Changeable on request; no stop needed |
| Anything else | Report in a line and go on | A stop that teaches nothing costs the user a turn |

A go-ahead ends the stops of taste and of reporting, never the stops of spend or of irreversible acts.
"Takes are reported, not approved one by one" is the pattern: the unit the user judges is the plan and the result, not every intermediate.

What this table decides is written as the skill's "How the user is involved" section, four bullets in a fixed order: *Questions* (each question in the words it is asked, and the condition under which it is asked at all), *Checkpoints* (each stop with what its message holds), *Go-ahead* (what "go ahead alone" skips and what it never skips:
a spend, what leaves, a pick that is the user's), *Changes mid-run* (which phase a correction re-enters at, written from the corrections of the run: "too much text" re-enters at the plan and applies to every slide, not the one named).
A fresh agent reads this section before the workflow, so a stop the workflow names and this section does not is a finding.

## Verdicts

From every draft the run set aside and every retry: the condition that made it fail, the condition that would have passed it, and how many tries the run allowed.
Write them as a table (accept, accept with a change, redo) in a "Verdicts" section of their own between the workflow and the hard rules, which the agent reads before the costly step or the review, with the retry budget and who pays for a second retry.
Name what is close enough: a verdict that redoes everything imperfect spends without end, and one that accepts everything teaches nothing.
A result the user sent back is a row whose "redo" names what the run changed to pass.

## Hard rules

A rule is read before every costly step, so there are few and each is short.

| Source | A rule? |
|---|---|
| A correction the user made twice, or once with emphasis | Yes, in the form the correction gave it |
| A rule the user stated as a rule | Yes |
| A spend or a safety fact: what is priced before it runs, what is confirmed before the push | Yes, as the specific form a repository rule takes in this skill |
| A `feedback` note in memory about the job | Yes, as above |
| A single slip of one run | No; it goes in the report |
| A preference about language or tone | No; the repository's manifest says to speak the user's language |
| A value, a limit, a model | No; a discovery instruction in the phase |
| What the repository's or the area's manifest already says | No; it arrives with the skill |

Say why where the why is not obvious: a fresh agent keeps a rule it understands and works around one it does not.
Capitals and "never" carry no more weight than the reason next to them.

## Discovery in place of values

| The run used | The skill says |
|---|---|
| A model id | The catalog call, what the model must do, and how to choose when several qualify: the latest of a family, the lowest tier |
| A price | The cost call, once per distinct parameter set; a dated number only to show the shape, marked illustrative |
| A limit read from a tool's description | Where to read it, with the number and the month as a staleness mark |
| A parameter name | The name in backticks the first time, and where its parameters are listed |
| A route, a label, a selector on a website | The way to find it again, with the day it was checked; a website has no changelog |
| A capability every host offers under another name: a shell, a browser it drives | The capability and how to recognize it, never one product's tool name |

## Placement in this layout

Everything the skill cannot work without lives in its directory, because it may be mounted alone, installed as its area's plugin, or copied bare.

| What | Where | Why |
|---|---|---|
| The workflow, the checkpoints, the verdicts, the hard rules, the terms | `SKILL.md` | Read on every run |
| Anything longer than a paragraph that one phase reads | `references/<topic>.md`, linked from that phase as "Read ... before this phase" | Read when the phase comes; nothing of the load |
| A reference every run needs from its first phase on, or across its phases | Also in `skillcdn.include` | Arrives with the skill; an agent reads every included byte before it starts, so a page one phase reads is linked instead |
| How the tool behaved in this skill's own phases | `references/tool-notes.md`, by topic, dated where a fact can go stale | Found where an agent looks for it, not where it was learned |
| What would be true word for word in the next skill of the family | The family's document set (`docs/<family>/` at the root, or an area's `docs/` when every skill that includes its pages is in that area), once a second skill exists or is planned; the page every run needs included by its root-relative path, the rest linked | Written once, kept current in one place |
| A handover from another skill: which result it takes, how it chooses | This skill, in a sentence that links the other's `SKILL.md` by its root-relative path, once, where the body first acts on it | The skill that is used stays general; the link brings none of its rules, and its references stay its own |
| A file of another pack: a skill this one extends, a page of a standard | A link by its skill URI, `skill://gh/<owner>/<repo>/<path>`, in a sentence that says what the reader does with it | The agent is told how to read it at its own pack, and `check --references` fails when that pack no longer has it |
| Where a route that lacks a linked file reads it | One sentence that ends the Requirements, in the guide's wording with the pack's own address: "Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`<address>`) or at `<the repository on its git host>`." | A fresh agent on any route knows where a missing page is; the included pages are not listed, since they arrive and say their own path |
| The specific form a rule of the area takes in this skill (what "match what exists" or "evidence apart from inference" means here) | One sentence after the Requirements | The area's rule arrives with the skill; its form here does not |
| What the tools did in this skill's own phases, read before phase 1 | `references/tool-notes.md`, linked from the Requirements | A run meets the tool's edges before it meets them again |
| The sentence a user says, what comes back, the other phrasings, the look-alike skill | A section of `docs/pack/jobs.md` | The index that says which of two skills that look alike a job is; the check fails without it |
| What a run reached and what stays untried, at which version | The skill's entry under its milestone's table, on the page under `guide/roadmap/` | The next maintainer's coverage notes |
| The title and the description in the user's language | `skillcdn.translations` in the front-matter | For people reading the page in that language, and for a query written in its script, which finds the skill by them |
| An example of a data file the skill reads or writes | `assets/<name>.example.json`, placeholder values | Small JSON is indexed and read; outputs are not committed |
| A helper an agent may run locally | `scripts/<name>.example.<ext>`, optional | Served as text, never run by the service; the skill works without it |

Budget: the instructions and the included files within 16,384 bytes, read on the skill's `context:` line in `npx @skillcdn/cli@latest check`; a production with many phases that cannot fit is named by that line of the check, and a later change leaves it no larger unless the change is a phase.
The repository's rules and the area's arrive with the skill; restating them costs every run and drifts.
A table or a code block an agent must read in one piece stays under 4,096 bytes (some 1,300 characters of Korean), since a page of a skill keeps a block whole only within that reach; a longer table is split by topic under headings of its own.

## Folding a run in

A finding changes the sentence it bears on; nothing is appended as a log.
A step the fresh agent guessed: the phase gains the sentence it lacked.
A tool that behaved differently: the sentence in `tool-notes.md` or the family page changes, with the source and month where the fact can go stale.
A word the agent did not understand: the term joins the terminology.
A correction the user made for the second time: a rule.
The run's product, persona, lines and references stay out; the behavior goes in.
With the change: the minor version raised when a run would go differently (a step, a stop, a verdict, a rule, a value) and left for wording; the `translations` changed where the description changed;
the README tables written again with `catalog --write` where the description's first sentence changed, and the jobs section only where its summary changed; the skill no larger on its `context:` line unless the change is a phase; the roadmap row's coverage notes saying what this run reached and what stays untried.

## Before the draft is shown

Read the draft as a fresh agent, and fix:

- A value where a discovery instruction should be, or a dated fact without its source and month.
- Instance material that hard rule 2 does not let in: a product, a person, a line, a reference, a customer, a number that was paid.
- A sentence that restates the repository's or the area's manifest.
- A tool name that is one product's and will not carry over to another host, where a capability was meant.
- A link that leaves the skill's directory for anything but a page of the repository's document sets (the root's or any area's) or another skill of the pack; another skill named as a step to run and not linked; a link into another skill's references; an include of a page outside the root's and the skill's own area's sets; a link to a page that does not exist.
- A step a fresh agent must guess: an artifact used before it is named, a choice without its rule, a question without its wording.
- A checkpoint that stops for nothing, or a spend without one.
- A rule without its why, or in capitals.
- The description's first 240 characters without the job, "Use when" missing anywhere in it, a phrase in another language than the pack's in it, or a `translations` description that says something else.
- A section of the skeleton missing: "How the user is involved" with its four bullets, "Verdicts" where the run set anything aside, a phase whose artifact is not named, a checkpoint whose message is not written.
- The Requirements without their last sentence on where a route that lacks a linked file reads it, or with a paragraph that lists pages in its place.
- No section in `docs/pack/jobs.md`, or a roadmap row without what stays untried.
- The `context:` line over the target with a page one phase reads still included; a table or a code block over 4,096 bytes that must be read in one piece.

## What not to do

- Fit the skill to the run: a rule that makes sense only for this product, a phase order that only this reference required.
- Write past the run: a threshold, a branch or a phase the run never met is a guess every later run inherits.
  Where the run is silent the skill has the value derived at run time and shown, and a short job makes a short skill.
- Shout: "always", "never" and "must" in capitals in place of the reason.
- Narrate: "in the second run", "the first time"; a knowledge page says what holds now.
- Assume the authoring session's knowledge: a fresh agent did not see the run.
- Open the description with the tool, or leave "Use when" out.
- Add a language rule, a tone rule, or a rule for one slip.
