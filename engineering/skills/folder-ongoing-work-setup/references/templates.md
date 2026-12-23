# The folder's files, as templates

The files phase 3 writes, each as a template to fill from the plan.
What each file is for is [layout.md](/docs/folder/layout.md), and the routine the start page carries is [sessions.md](/docs/folder/sessions.md); this page is their text.

- **Angle brackets** mark what is replaced or removed.
  Nothing in them stays in a file, except a format the page itself states for a line or a name still to be written: the log's line, a decision's line, a note's path, a file's naming by its day.
- **The language** is the folder's, for every heading and sentence of a template, the pointer among them.
  Where the routine names a heading of another file (the plan's "Next"), it names it as that file writes it.
  File names, column names and the word `next:` of a log line stay as they are here.
- **"The person"** is a plain word for them in the folder's language, or the name they gave.
  No name is asked.

## AGENTS.md

```markdown
# <the work, in a few words>

The start page of this folder, for every session and for the person whose work this is. Keep it short and true: when a line here turns out wrong, change it in the same session.

## This folder

<One paragraph: what the work is and whom it is for. The goal and its day are in profile.md.>
<Only where a skill set the folder up or runs its sessions: the sentence that skill handed over, else: Sessions here follow the skill `<name>` of the pack at <address>; this page holds for what it does not say.>

## Every session

1. Read `profile.md`, `plan.md` and the last ten lines of `log.md`. Read nothing else until a step needs it.
2. Say in two lines where the work stands and what today's step is: the log's last line, and "Next" in the plan. Do first what is due: <only where a record has a `due`: rows whose `due` is today or earlier, and> the plan's review day once it has come. Where the log's last line and the plan disagree, say so, take the records as they are and mend the plan.
3. Write each step's result into its file when the step ends, not at the end of the session. A file the map names that is not there yet is made with its first content, a record with its columns as the header row.
4. To close: rewrite "Next" in `plan.md`, put what was learned where the table below says, add one line to `log.md`, then read back from this folder what was written. A write that cannot be read back is said as not saved. <Only for a carried folder: Then pack the folder into a new file and hand it over, as "Where this folder lives" says.>

<Only where a skill that runs this work handed over what its sessions do: its lines, as handed.>

On the review day, before any step: <where the profile holds a measurement: measure it again in the same way and set the two side by side; where it holds none: count what "Review" in the plan names>, read the log since the last review for what was planned and not done, and rewrite the plan with the person. <Only where a thing is measured: The way a thing is measured is written in a note the first time it is measured, and the profile's line points there.>

Ask nothing these files answer. Write nothing about the person that they did not say or the work did not measure. Read a record by a question (the rows due, the rows with a name), never whole once it is long. This page, the profile and the plan are read every session: keep them short.

## The map

| File | Holds | Changes |
|---|---|---|
| `AGENTS.md` | This page | When a rule, a file or the place changes |
| `CLAUDE.md` | The import of this page, for the app that reads that name | Never |
| `profile.md` | The person: the goal, where they stand, what limits the work, their standing answers | When they change, edited in place |
| `plan.md` | The stages, the one in progress, next, open, the review day | Every session: rewritten, never added to; a stage that ended leaves it |
| `log.md` | One line a session, newest last: `<day> · <done> · next: <next>` | Every session, at its end |
| `records/<name>.csv` | <What a row is.> Columns: `<column>` (<what it holds>; the row is found by it, so it is not edited once written), `<column>` (<what it holds>)<only where the work returns to a row on a day: , `due` (the day the row is next worked on). How `due` is set, in one sentence.> | <When a row is added, and when one is changed in place> |
| `<made>/` | <What is made>, a file each, named `<YYYY-MM-DD>-<words-in-kebab-case>` | When one is made or revised |
| `notes/<topic>.md` | What the work has taught, one page a topic, as it holds now: a way that worked, how a thing is measured | When a session learned what the next would learn again |
| `decisions.md` | One line per choice someone might undo: `<day> · <decision> · <why>` | When such a choice is made |

## Rules

None yet.

## When something changes

| What a session met | Goes to |
|---|---|
| A fact about the person: the goal moved, a level measured, a limit, a preference | Its line of `profile.md`, edited in place, a measurement with its day |
| A rule for how the work is done, or a correction given twice | Rules, above, with its reason |
| Something the next session would otherwise learn again | `notes/<topic>.md`, in the sentence it bears on |
| A choice someone might undo | One line of `decisions.md`: `<day> · <decision> · <why>` |
| A thing the work comes back to | A row of its record, with the day it is due |
| A way of writing a record: how a key is formed, how a value not yet sure is written | That record's line in the map |
| A new kind of file | The file, and its line in the map |
| What was done today, and what comes next | The log's line, and "Next" in the plan |
| A slip of one session | The last message, nowhere else |

## Where this folder lives

- Place: <the place, with its path or address>.
- To start a session: <for a folder the app opens in: open the AI app in this folder, then say "<the words that start a session>". If the session does not begin from this page by itself, say "read AGENTS.md first".> <for a carried folder: open the conversation that holds this folder, the one its last session ran in, and say "<the words>"; a session's close names this way and no other. In a new conversation, or where the session says the folder is gone, attach the latest file first, the one with the latest day in its name; if the session does not unpack it and begin from this page, say "unpack the file and read AGENTS.md in it first".> <for a document the app keeps: open the conversation that made it and say "<the words>"; a new conversation is given the document's link and the words, nothing else.>
- The app remembers: <the pointer line, and where it is kept; or "nothing: the app opens in this folder"; or "nothing: the words above are said at each start">.
- <Only where there is one: Scheduled: <what the task does>, <when>; it runs only while <what the place needs>.>
- <Only for a carried folder: Carried: this folder lives in its conversation's own space and travels as one file, `<the folder's name>-<YYYY-MM-DD>.zip`. A session looks for the folder in that space first and reads this page again, not from what the conversation remembers; where the folder is not there, it asks for the latest file in one line, unpacks it and checks that the log's last line is the session the person remembers. It hands a new file at its end and after any step the person would not want to do again. A new file is the whole folder packed under its own name with what the session has (an archive command, or a few lines of code), named by the day, a letter after the day for a second of one day, and opened again to see that what was written is in it before it is handed over; where no archive can be made, one Markdown file with each file under `## file: <path>`.>
```

Which lines the map holds: one for each file the work uses, there or not yet, since a line is where a session learns a record's columns, a file's naming and where a note or a decision goes; a file that is not there yet is made with its first content.
`CLAUDE.md` has its line only where it was written.
The table under "When something changes" keeps its rows, less one whose file this work will never have.
A rule, when the first comes, replaces "None yet." with a line of its own and its reason.

## CLAUDE.md

Only where the app reads this name:

```markdown
# CLAUDE.md

The start page of this folder is [`AGENTS.md`](AGENTS.md). It is imported here so that the app reads it as its own:

@AGENTS.md

Write rules there, not here.
```

## profile.md

```markdown
# Profile

## The goal

<What they want to reach, in their words, and by when.>

## Where they stand

<What they said of their starting point, as reported, with the day they said it. A measurement: what was measured, the day, and how, or the note that says how.>

## What limits the work

<How long a sitting is and how often, money, tools, what they cannot or will not do.>

## Standing answers

<What they decided once for every session, a line each.>
```

A heading the person was asked about and did not answer holds "Not said yet.", and its question stands under "Open" in the plan; a heading nobody asked about at the setup (the standing answers) holds "None yet.".
What the kind of work adds to a profile (a learner's interests, a book's reader) goes under the heading it fits, or under one more heading named for it.

## plan.md

```markdown
# The plan

## Where this is going

1. <stage> (in progress)
2. <stage>
3. <stage>

## Now

<What this stage does, how often, and what shows that it is done.>

## Next

<The first step of the next session, in one line: one step that fits a sitting.>

## Open

- <What is undecided or not said yet, who decides it, and when it is asked.>

## Review

<The day the plan is looked at whole, and what is measured or counted then; where a thing is measured, the note that says how.>
```

## log.md and decisions.md

```markdown
# Log

<YYYY-MM-DD> · Set the folder up: the profile and the plan<, and the records that have rows>. · next: <the plan's "Next">
```

```markdown
# Decisions

<YYYY-MM-DD> · <decision> · <why>
```

`decisions.md` is written with its first line, not before.

## A record

A CSV file in UTF-8 whose first row is the columns the map names, in snake case (`own_example`), one row per thing, a day as `YYYY-MM-DD` or the month alone (`YYYY-MM`) where the day is not known, a cell that holds a comma in double quotes, and a cell nobody can fill yet left empty.
A table of things the work returns to on a day begins with the thing's name and ends with `due`; a table of things kept and looked up (sources, facts) begins with the name and has no `due`; a table of what was done begins with `day` and has none:

```csv
<name>,<column>,<column>,due
```

```csv
day,<column>,<column>
```

In a cloud drive the same columns are the first row of a tab named for the record, in the one spreadsheet `records`.

## The pointer

The line the app's memory or instructions hold, and nothing else of the work:

```text
The work on <name> is kept in <place>. Begin a session by reading AGENTS.md there.
```

For a carried folder:

```text
The work on <name> is carried as a file named <the folder's name>-<YYYY-MM-DD>.zip, which I attach. Unpack it and begin by reading AGENTS.md in it.
```

## A scheduled task's prompt

```text
Open the working folder at <place> and read AGENTS.md, then follow its routine for every session ("<that heading, as the page writes it>") for this one step only: <the step: list the rows of records/<name>.csv whose due day is today or earlier and prepare <what>>. Change nothing in profile.md and nothing in plan.md. <Only where the task makes or changes a file: Add one line to log.md in the log's own format that says what you did, with the same "next:" as the line before it.> If the folder cannot be opened, say so and stop.
```

Where the place cannot be read with nobody at the app, the task only reminds:

```text
Every <days> at <time>, send me one short line that it is time for <the work>, in different words each time, and nothing else.
```

## A carried folder as one file

Where the session cannot make an archive, the whole folder as one Markdown file, each file under a heading of its path, in the tree's order:

```markdown
# <folder>, carried <YYYY-MM-DD>

## file: AGENTS.md

<the file's text>

## file: profile.md

<the file's text>
```
