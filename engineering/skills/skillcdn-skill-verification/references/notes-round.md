# A round of notes: what the skills' users reported, folded in

For a pack that someone keeps. The people and agents who work with a skill are the ones who meet what it lacks, and where they can leave a word for the pack's keeper, the words collect. A round reads every note that waits, gives each a verdict, changes one skill by the phases of this skill, and closes each note with what became of it. It needs the checkout, the connection and a way to start fresh agents, as any verification does, and the place the notes are kept.

## Where the notes are

| The pack is read | The notes |
|---|---|
| Through a SkillCDN Console that takes notes on a pack (from console 0.6.4 on) | `console skills --notes`, whole, every page of it: under each skill or page its notes, the oldest first, then the jobs no skill fit. To whoever keeps the pack the list ends with the console's skill for a keeper, [`keeping-the-pack`](skill://gh/skillcdn/console/skills/keeping-the-pack/SKILL.md); read it before the first verdict, since it says what the keeper answers alone there. |
| Any other way | Where the keeper collected them: the maintainer lists of deliveries, the git host's issues, a file. Asked when the request does not say: "Where are the notes on the skills: issues of the repository, a file, or shall I take only what you tell me now?" |

A note is a pointer to a run, never the run. Where the run is at hand, its reports on a board or a transcript its author points to ([transcripts.md](/engineering/docs/skillcdn/transcripts.md)), read it as a run is read ([fresh-run.md](fresh-run.md) "Reading the run"); where it is not, the note says only what it says, and nothing is filled in.

## A verdict for each note

Read the skill's files at the served commit beside the note, the phase it bears on first. Where two rows fit, the upper holds.

| The note | Verdict | What becomes of it |
|---|---|---|
| Holds something that should not be kept: a secret, a customer's material, a person | Dropped at once | Closed saying only that it held such; its author is told |
| Says what the files already say, on this agent's own read of them | No change | Closed, with the phase or the page that says it |
| Cannot be told what happened, or which sentence it is about | Open | Its author is asked where they are reached; never guessed at |
| Asks for a skill that is not there, names a job no skill fit, or asks that a skill be taken out, renamed or moved | Not a round's | A proposal to whoever decides what the pack holds; a new skill is then made by `skillcdn-skill-authoring`, from the job done once |
| Is about a rule of the format or of a manifest | Not a round's | Reported, as the Verdicts of the skill say |
| Holds as behavior, and a sentence of one skill or of a page it reads mends it | Fix | A finding of the round, quoted from the file with its line, tagged by the phase a run meets it at |
| Fits only the subject of the run it came from | Generalized, or not made | What the next run on another subject would meet too becomes the finding; else closed with why |
| One slip of one run | No change | Closed; listed in the delivery's maintainer list |

Two notes from two runs on one sentence weigh as the dry read and the run stumbling on it do: the wording is fixed even where a careful read answers it. Several notes with one cause are one finding. A note is evidence of what a user's agent met, so no rule is made from one, and a number or a name a note carries is the run's and stays out.

## What a round takes

One skill: the one whose notes that hold are the most, the oldest note first where two are even; a page several skills include goes with the one whose notes brought it up. The other skills' notes keep their verdicts in the scratch record and wait for the next round, said so in the delivery. A round in which nothing holds changes nothing and is still a round: every note read is closed or said to wait.

## From the findings on

The findings stand where phase 2's would, and the round goes on as a change review of a local change:

1. **The fixes** are written into the sentences they bear on, as fresh-run.md "Where a finding goes" says, and the skill's version raised where a change alters a run.
2. **The change is dry-read** by a fresh agent given the old text and the new ([dry-read.md](dry-read.md) "The brief for a change"), and nothing of the notes: it reads the change as the next user's agent will. What it finds is fixed before the push.
3. **Phases 3 to 6** follow as written: the plan, the push, the fresh run where the change alters what an agent does, the fold-in of what that run found, the ship.

The stops are the skill's own. A keeper with the user in the conversation puts each to them. A keeper that works under a standing word, an agent account its console names the keeper with nobody at the terminal, or an agreement of the checkout that says so, answers what that word covers and no more:

| Stop | A standing word may answer it when |
|---|---|
| The plan | The fresh run costs a model's time alone. A run that spends the skill's own costs is planned to its cost checkpoint, left unanswered, or waits for a person |
| A push | The change is to a skill or a page that exists, the checks pass, and the dry read of the change left nothing unfixed |
| The run's own stops | The answer is the recommendation the skill gives; a stop nobody foresaw ends the run there, and is reported |
| A rerun | Once, and only where the fold-in alters the run |

Never under a standing word: a new skill or one taken out, a manifest's rule, a spend, and whatever the checkout's agreement keeps for a person. Under one, the fresh agents run on the model the host gives a subagent where none is named, not on a costlier one ([fresh-agents.md](/engineering/docs/skillcdn/fresh-agents.md) names the strongest only where nobody capped the cost), and in the background where the host can.

## Closing the notes

Each note the round answered is closed where it was kept, with what became of it in a sentence: the skill, the phase or the page that changed and its version, or why nothing did. Through a console, `console skill note <id> --done "<what changed, and where>"`, or `--drop "<why nothing was>"`; elsewhere, as the place has it. The outcome names the change and never repeats the note: a note's words, its subject, its people and its project stay where they were left, out of the repository, the commit and the outcome alike.

The delivery, after the skill's own: every note read, with its verdict in a few words; the notes that wait and for what; the proposals, each with the notes that ask for it counted; the maintainer list. Where the checkout is bound to a console the round is a task there, as any work is, and the delivery is its last report.
