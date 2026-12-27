# The layout every working folder of this pack has

The files a folder carries when one person keeps a piece of work going in it with an AI app, session after session: who reads each and when, how much a session reads, what a record looks like, what is added later and what stays out.
It is the layout of a repository of this pack made small, for work that has no code and no team: the same start page, the same rule of one fact in one file, the same habit of writing down what the next session needs.
Read when a working folder is set up, and before a skill adds a file to one.

## The tree

```
AGENTS.md           the start page: what the work is, how a session begins and ends here, the map, the rules
CLAUDE.md           one import of AGENTS.md, only where the app reads this name
profile.md          the person, as far as the work needs: the goal, where they stand, what limits them, their standing answers
plan.md             the road ahead: the stages, the one in progress, what comes next, what is open, when the plan is looked at again
log.md              one line a session: the day, what was done, what comes next
decisions.md        one dated line per choice someone might undo, with its reason
notes/<topic>.md    what the work has taught, by topic, as it holds now
records/<name>.csv  the work's own tables: what is kept of each thing, so that it is found again
<made>/             what the work makes, one file each, named by its day
```

`decisions.md`, `notes/`, a record and the folder of what is made appear with their first content; the map of the start page names each of them before that, since its line is where a session learns a record's columns, a file's naming and where a note or a decision goes.
The folder is written in one language, the person's, since they read it and correct it; the names of files and folders and the column names of a record stay in English.

## Who reads what

| File | Read | It holds | It never holds |
|---|---|---|---|
| `AGENTS.md` | At the start of every session, before anything else | What the work is in a paragraph, the session's routine, the map of the files, the rules, where the folder lives and the words that start a session | The person's facts and the goal (the profile's), the plan, anything that changes from session to session |
| `profile.md` | Every session | The goal with its day, where the person stands, what limits them (time, money, tools), their standing answers | What was done, the records, anything nobody said or measured |
| `plan.md` | Every session | The stages in order with the one in progress, this stage's plan, the next session's first step, what is open, the day the plan is looked at whole | What was done (the log's), a second copy of a record |
| `log.md` | Its last ten lines, every session | `2026-11-29 · <what was done> · next: <what comes next>`, newest last | Detail a record holds, a lesson (a note's) |
| `decisions.md` | Before a choice is reversed | `2026-11-29 · <decision> · <why>`, newest last; a later line supersedes, none is deleted, since a folder may keep no history | The debate |
| `notes/<topic>.md` | When the step it is about comes up | What holds now about one topic, a procedure in the imperative and a fact as a statement | A dated entry, an account of a session |
| A record | By a question, never whole once it is longer than a screen | One row per thing kept | Prose |
| What is made | When it is worked on again | The thing itself: a text, a draft, a sheet | |

What a session reads at its start stays small, because it is paid at every session: `AGENTS.md` within 8,192 bytes, `profile.md` and `plan.md` within 4,096 each, a page of `notes/` within 16,384.
A session that can run a command measures them; one that cannot judges by the page's length.
A page of `notes/` that outgrew its bound is split by topic; a start page that did moves the detail of a rule or of a record to a note and keeps the line that points there.

## The start page

`AGENTS.md` is the one file a session needs to go on with the work: an agent that was handed nothing but the folder reads it and knows what to read next, what to do, and how to leave the folder for the session after.
Apps that work in a folder read this name by themselves (coding agents do); elsewhere the session is pointed at it ([places.md](places.md) "The pointer").
Its sections, in this order:

1. **This folder.**
   One paragraph: the work and whom it is for; the goal is the profile's.
   Where a skill of a pack runs the sessions, its name and where it is read.
2. **Every session.**
   The routine of [sessions.md](sessions.md) in a few lines: what is read at the start, what is due first, that each step's result is written when the step ends, what the close writes, what the review day does.
3. **The map.**
   One line per file and folder the work uses, there or not yet: what it holds and when it changes.
   A record's line says what a row is, what each column holds and, where it has a `due`, the rule that sets it; the line of what is made says how its files are named.
4. **Rules.**
   The person's rules for how the work is done here, a line each with its reason, in their words where the wording is the rule.
   A rule enters when the person gives one or corrects the same thing twice, never in advance.
5. **When something changes.**
   The table of sessions.md "Folding back", less a row whose file this work will never have.
6. **Where this folder lives.**
   The place, the words that start a session, what the app's own memory or instructions hold, and what a scheduled task does where there is one.

`CLAUDE.md` is written only where the app is one that reads that name, and holds the import alone, as in a repository of the pack: a title, one sentence that the folder's start page is `AGENTS.md`, the line `@AGENTS.md`, and that rules go there.

## The profile and the plan

- **`profile.md` is the person, edited in place.**
  A fact that was measured carries the day and the way it was measured (a level, a baseline), so that a later session knows how old it is; one the person reported is written as reported, with the day they said it, and is not a measurement.
  How a thing is measured is written in a note the first time it is measured, since the review repeats it, and the profile's line points there.
  A standing answer is something the person decided once for every session: how long a session is, how blunt a correction may be, what they do not want.
  Nothing is written that the person did not say or a session did not measure with them, and nothing the work does not need.
- **`plan.md` is rewritten, never added to.**
  It has five headings: where this is going (the stages, the one in progress marked), now (what this stage does and how often), next (the first step of the next session, one line), open (what is undecided and who decides it), review (the day the plan is looked at whole, and what is measured then).
  A stage that ended leaves the plan; the log and a line of `decisions.md` keep it.
- **The two answer different questions.**
  The profile says who the work is for and changes when they do; the plan says what happens next and changes every session.

## Records

A record is a table of the things the work comes back to: the words to remember, the sources read, the candidates met, the measurements taken.

- **One table per kind of thing**, named in the plural (`cards`, `sources`).
  Its columns, in snake case, are said once with what each holds, in the start page's map, before the first row, so that every session writes the same row.
- **A row has a name that never changes** (the thing itself or a short slug) in its first column, which a later session finds the row by and never edits, so it is formed from what is sure (a slug of the subject) and a fact that may yet be corrected goes in another column;
  a day written `2026-11-29`, or the month alone (`2026-11`) where the day is not known, never a day made up; and one fact a cell, left empty where nobody can fill it yet.
- **A row the work returns to carries the day it is next due** (`due`), set by a rule the map states in a sentence, so that every session spaces the work the same way.
  What a session does today is then a filter on that column: the rows due today or earlier, and no others.
- **A table of what was done** (a practice log) begins with `day`, has no `due`, and is only added to.
- **A row is changed in place** when the thing's state changes; a table grows by rows, never by copies of itself.
- **It is read by a question**: the rows due today, the rows that hold a name, the count of a kind.
  A session with a shell or a code sandbox filters the file; a spreadsheet is filtered by its own ranges; a session with neither keeps the table to what it can read whole and moves finished rows to a second file.
- **The form follows the place**: a CSV file in UTF-8 with a header row in a folder of files, one tab per record in a single spreadsheet in a cloud drive, a table under the record's name in a document the app keeps ([places.md](places.md)).

What is made is a file of its own under a folder named for it (`writing/`, `drafts/`), `YYYY-MM-DD-<words-in-kebab-case>`, and a record's row points to it by that name where the two belong together.

## What grows later

| Added | When |
|---|---|
| A record, with its line in the map | The work first keeps a kind of thing it will come back to |
| `notes/<topic>.md` | A session learned something that the next would otherwise learn again |
| `decisions.md` | The first choice someone might undo |
| A folder of what is made | The first thing made |
| A line under Rules | The person gave a rule, or corrected the same thing twice |
| `log-<year>.md` | `log.md` passed two hundred lines: the lines before this year move there, and no session reads them |

Each addition gets its line in the map in the same session.
Nothing is added as an empty placeholder.

## What stays out

- **A secret**: a password, a key, a card or an identity number.
  The folder is plain files that a sync or a share may carry.
- **What only the conversation holds.**
  A session leaves nothing the next one needs in the chat: it is in a file or it is lost.
- **The records in the app's memory.**
  The app's own memory and instructions hold the pointer to the folder and nothing else; they are short, unstructured and not the person's to carry to another app.
- **A second copy of anything that has a home here.**

## Starting values by kind

The plan of a setup starts from the row that fits and changes it with the person.
The first two rows are shapes a fresh run set up and a later session went on from, the second as a carried folder; none has yet run for weeks, and the last two rows are derived from them.

| Work | The profile holds | "Now" in the plan holds | Records, with their columns | Made |
|---|---|---|---|---|
| A course of self-study (a language, an exam, a subject) | The goal and its day, the minutes a sitting and the days a week, the event in the day the sitting follows, the interests, each measurement with its day | The step of difficulty, the round (the kinds of sitting in their order), the thread of topics | `cards`: `item`, `meaning`, `own_example`, `source`, `box`, `due`. `errors`: `pattern`, `kind`, `own_example`, `corrected`, `count`, `last`, `box`, `due`. `practice`: `day`, `kind`, `what`, `measure` | `reading/`, `writing/` |
| Research toward a report or a decision | The question, who it is for, the day it is needed, what counts as an answer | The sub-questions this stage answers | `sources`: `name`, `address`, `read`, `gives`, `trust`, `options`. Where the work ends in a choice, `options`: `name`, `question`, `gap`, `status`, `last`, and a source names the options it bears on. Neither has a `due` | `drafts/` |
| A long piece of writing | The reader, the voice, the length and the day | The parts being drafted or revised this stage | `parts`: `name`, `state`, `words`, `last`. `facts`: `name`, `kind`, `value`, `first_said`. Neither has a `due` | `chapters/` |
| A search among candidates (a job, a home, a supplier) | What is wanted and what rules a candidate out | How many candidates are looked for and met in a week | `candidates`: `name`, `stage`, `last`, `next_step`, `due` | `letters/` |

Whatever the kind, the stages of the plan are the person's road from where they stand to the goal; the states of the things the work handles (a part drafted, a candidate met) are a column of a record.
What the less plain columns hold, and the rules of `due`, as the plan proposes them:

- `cards`: `item` is written as it was met, with the words next to it, `meaning` in the sense it was met in, and `own_example` is the person's own sentence, empty until the card first comes due.
  `box` counts how many times in a row the item was recalled, from 1.
  A new card is due the next day.
  A card recalled moves up a box and is due again after that box's days (1, 3, 7, 16, 35); recalled in box 5 it is known and its `due` is emptied; a card missed goes back to box 1 and is due the next day.
- `errors`: `pattern` is a short slug of a mistake that comes back, `kind` its class (an article, a verb form, a preposition), `count` how often it was met, `last` the day it was last met, `box` as for a card.
  A new pattern is due in three days.
  Produced right when it came due, it moves up a box and is due after that box's days (3, 7, 30); right in box 3 it is settled and its `due` is emptied; missed or met again, its `count` goes up and it is back in box 1, due in three days.
- `practice`: `kind` is the kind of sitting the round names, and `measure` what the sitting counted (words read, unknown words in a hundred, a score).
  No minutes: a session cannot see the clock.
- A course of self-study runs by the learning area's set [`/learning/docs/study/`](/learning/docs/study/README.md): the round, a sitting's frame, the recall and its cap, the level check on the review day.
  The skill for a subject brings its own kinds of sitting and measures.
- `sources`: `gives` is what the source gives and the gap it leaves, in a sentence, `trust` where it appeared or why it is believed, `options` the options it bears on.
  `options`: `status` is one of idea, reading, kept, dropped.
- `parts`: `state` is one of planned, drafted, revised.
  `facts`: a name, a date or a term that must stay the same through the text, `kind` which of these, `first_said` the part that first states it.
- `candidates`: `stage` is one of the stages the map names for this search, `last` the day of the last contact, and `due` the day the next step is to be taken, set when the step is agreed and moved when it is done.
