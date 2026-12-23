# A session in a working folder: picking up, closing, folding back

How a session goes on with work that an earlier session left in a working folder, and how it leaves the folder for the next: what is read at the start and how much, when a step's result is written, what the close writes and checks, where each thing a session learned goes, what a session on a schedule does, and the look at the whole plan.
The folder's start page carries this routine in a few lines of its own, so that a session with no pack at hand still follows it.
Read before a working folder's start page is written, and by a skill that runs the sessions of one kind of work.
The files are [layout.md](layout.md); where the folder lives is [places.md](places.md).

## Picking up

1. **Find the folder.**
   The working directory where the app opened in it, else the place the app's pointer names or the link this conversation already holds, else the conversation's own space where the folder is carried and still there, else the file the person attached ([places.md](places.md)).
   No folder found where the person says there is one: say so and ask for it, and never start a new one beside it.
   What the app remembers of the work by itself, in its memory or from a search of earlier conversations, is a pointer at most: it says that a folder exists and where, and the state of the work is read from the folder, never from there.
2. **Read the start.**
   `AGENTS.md`, then `profile.md`, `plan.md` and the last ten lines of `log.md`.
   Nothing else is read until a step needs it.
3. **Say where the work stands**, in two lines: the last session's line of the log, and the plan's "next".
   Then begin that step.
   What is due (rows whose `due` is today or earlier, a review day that has come) is said in the same message and done first.
4. **Ask nothing the files answer.**
   The goal, the level, the pace and the standing answers are in the profile; a session that asks for them again has not read it.

Where the last line of the log and the plan disagree, the files changed outside a session or a session ended before its close: say what differs, take the records as they are, and mend the plan before going on.

## While the work goes on

- **A step's result is written when the step ends**, into its record or its file.
  A session can end without notice (a window closed, a limit reached, a connection lost), and what stands only in the chat is then gone.
  A file the map names that is not there yet is made then, a record with its columns as the first row.
- **A record is read by a question** and a page when its step comes up ([layout.md](layout.md) "Records").
  The whole folder is never read.
- **What the person says about themselves or about how to work** is noted for the close; a correction that changes this session changes it at once.

## Closing

A session ends with these, in this order, and is not called done before the last:

1. Every record and file of the session is written.
2. `plan.md` is rewritten where the session moved it: "next" always, the stage and "open" where they changed.
3. What was learned is folded back (below).
4. One line is added to `log.md`: the day, what was done, what comes next.
5. **What was written is read back from the place**, not from the conversation: the new log line, and one row or file of each kind the session wrote.
   A write that cannot be read back is said to the person as not saved, with what it held.
6. In a carried folder, the folder is packed, the archive is opened again for the read back, and the new file is handed over ([places.md](places.md) "A carried file").

The last message says in a line what changed in the folder and what the next session starts with.

## Folding back

Each thing a session met goes to one place, in the sentence it bears on:

| What the session met | Goes to |
|---|---|
| A fact about the person: the goal moved, a level measured, a limit, a preference | Its line of `profile.md`, edited in place, a measurement with its day |
| A rule of the person's for how the work is done, or a correction given twice | A line under Rules in `AGENTS.md`, their words kept where the wording is the rule |
| Something about the subject or the method that the next session would learn again | The sentence it bears on in `notes/<topic>.md`; a new page only for a new topic |
| A choice someone might undo: a method dropped, a goal narrowed, a tool changed | One line of `decisions.md` |
| A thing the work will come back to | A row of its record, with the day it is due |
| A way of writing a record: how a key is formed, how a value not yet sure is written | That record's line in the map of the start page |
| A kind of thing kept for the first time, a new file or folder | The record or the file, and its line in the map |
| What was done today, and what comes next | The log's line, and the plan's "next" |
| A slip of one session | The last message, nowhere else |

A lesson replaces or sharpens the sentence it bears on.
It is never added under a date, and a fact lives in one file: every other file points there.

## A session on a schedule

Where the app has scheduled tasks and the work has a rhythm, a task can open the folder at a set hour: the day's due rows prepared as a quiz, a weekly look at the plan, a reminder that the review day came.

- **It reads the folder as any session does**, and it can only where the place is reachable with nobody at the app: a folder on a computer needs that computer on and its app open, a drive needs a connection that does not ask before each use, and a carried file cannot be read at all ([places.md](places.md)).
- **Where the place cannot be read, it only reminds.**
  A task that sends one line at a set hour reads nothing and works with any place, a carried file among them.
  Its wording changes from time to time, since a reminder that always reads the same stops being read.
- **It is set on the person's word**, with what it will do and when written in the start page.
  It makes something in their account, so it is asked on its own, never as part of a plan's "OK".
  Where the session has no tool that makes one, the person is given the line to say to their own app.
- **It decides nothing.**
  It prepares and reminds, or sends the first message of a session and waits: what follows the person's answer there is a session like any other.
  It changes neither the profile nor the plan's stages, and it sends nothing to anyone but the person.
  A task that made or changed something writes its log line, which keeps the `next:` of the line before it, since the task moved nothing; one that only prepares what the next session does again, or only reminds, writes nothing.
- **Nothing depends on it having run.**
  A task that did not run leaves the same due rows for the next session, which does them first.
  An app pauses a task it takes for inactive and skips a run at a usage limit, so a person whose reminders stopped looks at the app's list of scheduled tasks.

## Looking at the whole

On the plan's review day the session does one thing before any step: it measures again whatever the profile holds a measurement of, in the way its note has held since the first time, and sets the two side by side, or counts what the plan's review names where the work measures nothing;
it reads the log's lines since the last review for what was planned and not done; and it rewrites the plan with the person, the stage first.
What changed and why is a line of `decisions.md`.
A plan nobody looked at for two review periods is said so at the next pick-up.

## Keeping it small

A folder is used for months, and what a session reads at its start must not grow with it.
The bounds are layout.md's.
A page over its bound is split by topic, never trimmed of what is true; a record a session can no longer filter is split into the rows still in use and the finished ones; the log's old lines leave for a file no session reads.
The start page's map changes in the same session.
