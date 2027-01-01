# A round of notes: what the skills' users reported, folded in

For a pack that someone keeps.
The people and agents who work with a skill are the ones who meet what it lacks, and where they can leave a word for the pack's keeper, the words collect.
A round reads every note that waits, gives each a verdict, changes the skills the notes bear on one at a time by the phases of this skill, and closes each note with what became of it.
It needs the checkout, the connection and a way to start fresh agents, as any verification does, and the place the notes are kept.

## Where the notes are

| The pack is read | The notes |
|---|---|
| Through a SkillCDN Console | `console skills --notes`, whole, every page of it: under each skill or page its notes, the oldest first, then the jobs no skill fit. To whoever keeps the pack the list ends with the console's skill for a keeper, [`keeping-the-pack`](skill://gh/skillcdn/console/skills/keeping-the-pack/SKILL.md); read it before the first verdict. |
| Any other way | Where the keeper collected them: the maintainer lists of deliveries, the git host's issues, a file. Asked when the request does not say: "Where are the notes on the skills: issues of the repository, a file, or shall I take only what you tell me now?" |

A note is a pointer to a run, never the run.
Where the run is at hand, its reports on a board or a transcript its author points to ([transcripts.md](/engineering/docs/skillcdn/transcripts.md)), read it as a run is read ([fresh-run.md](fresh-run.md) "Reading the run"); where it is not, the note says only what it says, and nothing is filled in.

## A verdict for each note

Read the skill's files at the served commit beside the note, the phase it bears on first.
Where two rows fit, the upper holds.

| The note | Verdict | What becomes of it |
|---|---|---|
| Holds something that should not be kept: a secret, a customer's material, a person | Dropped at once | Closed saying only that it held such; its author is told |
| Says what the files already say, on this agent's own read of them | No change | Closed, with the phase or the page that says it |
| Cannot be told what happened, or which sentence it is about | Asked | Its author is asked, never guessed at |
| Asks for a skill that is not there, names a job no skill fit, or asks that skills be merged, or one taken out, renamed or moved | The keeper's to judge, unless the checkout's agreement keeps it for a person | Taken after the fixes: a new skill is made by `skillcdn-skill-authoring` from a run of the job, one the notes point to or one the keeper does where it costs a model's time alone, and one renamed, moved or taken out says why in its commit; an area a new skill needs is the keeper's only where a manifest's rule is, and is added as the checkout's guide says |
| Holds as behavior, and what mends it is a manifest's rule, the checkout's agreement or one of its checks, where that agreement leaves it to its keeper | Fix | Taken after the fixes to skills, as "A manifest's rule" below says |
| Is about a rule of the format, or about a manifest's rule, the agreement or a check that the agreement keeps for a person or says nothing of | Not a round's | Reported to the user, in the delivery where nobody is at the terminal |
| Holds as behavior, and a sentence of one skill or of a page it reads mends it | Fix | A finding of the round, quoted from the file with its line, tagged by the phase a run meets it at |
| Fits only the subject of the run it came from | Generalized, or not made | What the next run on another subject would meet too becomes the finding, or, where the agreement keeps the owner's own cases, what the owner's next run would meet; else closed with why |
| One slip of one run | No change | Closed; listed in the delivery's maintainer list |

Two notes from two runs on one sentence weigh as the dry read and the run stumbling on it do: the wording is fixed even where a careful read answers it.
Several notes with one cause are one finding.
A note is evidence of what a user's agent met, so no rule is made from one.
What it showed goes in as behavior, in the pack's own words, never the note's; a number or a case it carries goes in only as the checkout's agreement keeps such, and as a public pack's where it says nothing.
The console's floor, nothing of a run, is the run's record, the note's words and its people; what the agreement keeps as the owner's know-how, which that skill leaves to it, is not of a run.

## What a round takes

One skill at a time, each a commit of its own: first the one whose notes that hold are the most, the oldest note first where two are even; a page several skills include goes with the one whose notes brought it up.
Then the next, as far as the console's skill for a keeper lets a round go on, or the checkout's agreement where it sets a pace; it is the same round, with one delivery after the last skill, and the runs and the one rerun the hard rules count are counted for each skill.
The notes of the skills not reached wait for the next round, said so in the delivery.
A round in which nothing holds changes nothing and is still a round: every note read is closed or said to wait.

## From the findings on

The findings stand where phase 2's would, and for each skill in turn the round goes on as a change review of a local change:

1. **The fixes** are written into the sentences they bear on, as fresh-run.md "Where a finding goes" says, and the skill's version raised where a change alters a run.
2. **The change is dry-read** by a fresh agent given the old text and the new ([dry-read.md](dry-read.md) "The brief for a change"), and nothing of the notes: it reads the change as the next user's agent will.
   What it finds is fixed before the push.
3. **Phases 3 to 6** follow as written: the plan, the push, the fresh run where the change alters what an agent does, the fold-in of what that run found, the ship.

The stops are the skill's own.
A keeper with the user in the conversation puts each to them.
A keeper that works under a standing word, an agent account its console names the keeper with nobody at the terminal, or an agreement of the checkout that says so, answers what that word covers and no more:

| Stop | A standing word may answer it when |
|---|---|
| The plan | The fresh run costs a model's time alone. A run that spends the skill's own costs is planned to its cost checkpoint, left unanswered, or waits for a person |
| A push | The checks pass, and the dry read of the change left nothing unfixed |
| The run's own stops | The answer is the recommendation the skill gives; a stop nobody foresaw ends the run there, and is reported |
| A rerun | Once, and only where the fold-in alters the run |

Never under a standing word: a spend, a costlier model than the keeper's own, a license, the checkout's or a skill's, and whatever the checkout's agreement keeps for a person.
A manifest's rule, the agreement itself and its checks are the keeper's only where that agreement leaves them to it: each one it says nothing of is a person's.
Under a standing word the fresh agents run on the model the host gives a subagent where none is named ([fresh-agents.md](/engineering/docs/skillcdn/fresh-agents.md) names the strongest only where nobody capped the cost), and in the background where the host can.

## A manifest's rule

A manifest's rule is no sentence of a skill: a finding about one is reported to the user.
A session the user tells to change it does so under any agreement; a keeper does so unasked only where the checkout's agreement leaves manifests to it.
Either changes it after the fixes to skills, by the steps of "From the findings on" with these differences:

- **The change** is the rule and the pages outside the skills that repeat the rule, found by searching the checkout for its words: one commit, apart from any skill's.
  A skill that states the rule in a form of its own is changed after it, in that skill's commit.
  The manifest's commit raises no skill's version; a skill changed after it follows the usual rule.
- **The dry reader** is briefed as [dry-read.md](dry-read.md) "The brief for a change" says for a rule.
- **The fresh run,** only where the rule alters what an agent does in a run, is of the skill the rule bears on most: the one whose note or run showed the rule wrong, else the one whose phases meet the rule most, and of two the one whose run costs a model's time alone.
  It is the rule's own run, with one rerun at most, beside what that skill had in the round.
  A rule that alters no run is pushed after its dry read.

The note is closed with the manifest and the rule that changed.
In a round the stops are answered as a skill's are; reached from other work, a release review, a verification or the authoring skill, the change waits at that work's own stops, answered as that work has them.
The agreement itself and its checks, where the agreement leaves them to the keeper, go the same way with no fresh run, and by what more that agreement says of them.

## Closing the notes

Each note the round answered is closed where it was kept, with what became of it in a sentence: the skill, the phase or the page that changed and its version, or why nothing did.
Through a console, `console skill note <id> --done "<what changed, and where>"`, or `--drop "<why nothing was>"`, and one whose answer waits for a person as its skill for a keeper says; an issue a fork sent, by the commit that mends it; elsewhere, as the place has it.
The outcome names the change and never repeats the note: a note's words, its people and its project stay where they were left, out of the repository, the commit and the outcome alike, and its subject too wherever the agreement does not keep the owner's own cases.

The delivery, after the skill's own: each commit, with the notes it answered and the checks that ran; every note read, with its verdict in a few words; the notes that wait and for what; the questions before a person, each with the notes that ask for it counted;
where the checkout's agreement has its keeper tell the pack this one came from of a fault anyone would meet, which were told there, or that there was none; the maintainer list.
Where the checkout is bound to a console the round is a task there, as any work is, and the delivery is its last report.
