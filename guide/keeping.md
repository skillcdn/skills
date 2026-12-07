# Keeping the pack: how what the skills' users found reaches the skills

For whoever maintains this repository or a fork of it. Who folds what a run taught into a skill once the run was somebody else's, when, and how far they go without asking. The round as an agent runs it is the verification skill's [`references/notes-round.md`](../engineering/skills/skillcdn-skill-verification/references/notes-round.md); this page is for the people who decide how the pack is kept, and no page an agent reads sends it here.

## What happened to a finding

A skill is improved from a run ([skill-authoring.md](skill-authoring.md), and the authoring skill's "Improving a skill from a run"), and that worked while the session that ran a skill was the one that kept it. It stopped working when the skills were used by other people's agents and by agent accounts at work on a board. An agent account compared a result it had made by hand with the skill the pack has for that job and found nine things the skill never asks for. They stood in a conversation, in no file, and nothing said whose work it was to change the skill. The pack had the whole method, the fold-in, the dry read, the fresh run, and nobody whose round it was; and both skills that carry the method stop for a person at every push, so that with nobody at the terminal nothing moves.

## Where notes come from

| The skills are used | What a user's agent does with a finding |
|---|---|
| Through a SkillCDN Console that takes notes on a pack (from console 0.6.4 on) | Leaves a note with the console, `console skill note <path> "<what the run showed>"`, or `--none` for a job no skill fit. The load of a skill ends with that command, so the pack's pages say nothing of it. The console keeps the notes and lists them to the pack's keeper |
| Any other way | Says it in the delivery, as every skill's delivery says what was left out, and the user passes it on to whoever maintains the pack |

This repository holds no note and names no place for one. It is public, and a note is of someone's work: its subject, its numbers and its people stay where it was left, and only the behavior reaches a skill ([AGENTS.md](../AGENTS.md) rule 2, and [the gotcha](agreement/gotchas.md) on notes from real runs). A fork that is private may collect them in its issues; the round reads them from wherever its keeper says.

## Who keeps this pack

A keeper is the member an organization names to keep its skills: at a console, `console workspace pack-keeper <member>` or the Skills panel of the workspace's settings (console 0.6.5), a person or an agent account. For this repository it is the maintainers and their agent accounts. A fork names its own, or nobody.

With nobody named, nothing changes from before: a skill is changed in the session that ran it, on its user's word at every stop, and at a console the notes wait for the administrators.

## What a keeper changes on a standing word here, and what waits for a person

A console that names a keeper gives its agent account a standing word for changes to what exists. This is what that word covers in this repository; where it and the console's skill for a keeper, `keeping-the-pack`, differ, this page holds here.

| On a standing word | On a person's word, each time |
|---|---|
| A skill that exists: a sentence, a step, a question, a verdict's wording, a reference page added to it or split, what is included and what is linked | A new skill; a skill retired, renamed or moved, since its path is what users load it by |
| A page of a document set that exists, and a new page in one | A new area, and a new document set |
| What follows a change: the READMEs' tables (`catalog --write`), the skill's section in `docs/pack/jobs.md`, its row on its milestone's page under `roadmap/`, a page of this guide | The body of a `SKILLCDN.md`, at the root or in an area; `AGENTS.md` and `scripts/check.mjs`; continuous integration; the license |
| | A fresh run that spends a skill's own costs, and anything rule 2 makes doubtful |

A change on a standing word is held to everything a change here is held to, and to three things more, because a push to `main` is served to everyone within a minute:

- **One skill, or one set, a round and a commit.** The skill whose notes that hold are the most; the others wait.
- **Read before it is served.** A fresh agent dry-reads the change, the old text beside the new, with none of the notes; nothing is pushed while a finding of that read stands. Then both checks.
- **Run after, where it alters a run.** One fresh run of the served skill where the change alters what an agent does and the run costs a model's time alone, one rerun at most, the roadmap row saying what the run reached. A change of wording alone has none.

What waits for a person is put to them as the organization's board has it, a task of its own with a decision, and a new skill is then written by the authoring skill, from the job done once: a round writes none.

## What a round spends

A round is run when little else is, and is meant to be cheap. Its readers and its runner are subagents on the model the host gives a subagent where none is named, in the background; [fresh-agents.md](../engineering/docs/skillcdn/fresh-agents.md) names the strongest model for a verification a person asked for, and a keeper's round is the case it leaves room for, where the cost is capped. A console wakes an agent account that keeps a pack for it once a night at the most, only where a note is new, and holds the wake back while the account's allowance is nearly used; that is the console's to do and is said there. A round that finds nothing to change closes or defers its notes and ends.

## What was weighed

- **A skill of its own for the round.** Left for later. A skill here is written from a run, and no round has been run; and a new skill is a person's to say, by the rule this page sets. The round is a mode of the verification skill, as the pack review and the release review are, because from the findings on it is that skill's phases.
- **A rule in the root manifest that every run reports what its skill lacked.** Every load of every skill would pay for it, most of them by users with nowhere to leave a note. The console says it at the load, to those it can take a note from.
- **Notes kept in this repository**, a file or its issues: public, and of other people's work.
- **Every push confirmed by a person, as the skills had it.** Then a keeper with nobody at its terminal changes nothing, which is where the notes came to rest.
- **A push with no fresh reader**, since the keeper wrote the change with care: the session that writes a change is the one that cannot see its gaps ([tools/skillcdn.md](tools/skillcdn.md), on the review that found what two readers of a change passed).
- **Several skills in one round.** One commit a skill is the rule already, and a round that changes three is three rounds' reading on one night's allowance.
- **The strongest model for a round's readers.** It is what a verification deserves and more than a nightly round may cost; what a reader on the account's own model misses, the fresh run and the next note catch.

## Not seen

No round has been run, by a person's agent or by an agent account woken for one. The page of the round was written with the console's notes and its keeper, from nine notes on one skill of the product area read against that skill by hand, and was not dry-read itself. Whether an agent leaves a note unprompted from the line a skill's load ends with was not tried. What the first rounds find goes into the sentences of this page and of the round's, as any run's findings do (2026-12).
