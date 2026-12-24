# What the course writes into the folder

The text the course adds to its working folder, as templates: what it hands to the folder setup for the start page, the profile and the plan of a course, the two notes that carry the method (`notes/sittings.md`, `notes/measuring.md`), and the question and the lines of a reminder.
The folder's own files are written by [folder-ongoing-work-setup](/engineering/skills/folder-ongoing-work-setup/SKILL.md) from its own templates.

The notes are why a sitting needs no skill: a session that was handed only the folder reads the start page and `notes/sittings.md` and runs today's sitting.

- **Angle brackets** mark what is replaced, and none stays in a file.
- **The language** of every sentence is the folder's.
  What stays in English, since records and sessions find things by it: file and column names, the kinds (`read`, `write`, `build`, `speed`, `check`, `recall`, `level-check`) wherever they are written, and the headings of the two notes.
- **One home for a number.**
  The minutes of a sitting and the anchor are in the profile, the step in use, the round, the thread and the recall's cap in the plan.
  The notes point there and repeat none of them.

## Handed to the folder setup

For the start page's first section:

```text
<One sentence: what the learner studies.> Set up with the skill folder-english-self-study of the pack at https://skillcdn.ai/gh/skillcdn/skills. A sitting needs only this folder; the level check on the review day follows notes/measuring.md.
```

Under "Every session", after its numbered steps:

```text
What a session does here is a sitting. Read "Every sitting" in notes/sittings.md and the section of the kind that "Next" in plan.md names. The first message, in place of step 2's two lines: one line on where the work stands, then the recall as one list, or the task itself where nothing is due. A measurement that "Next" names as waiting comes before the recall. On the review day the level check is the whole sitting, as notes/measuring.md says, and the rows that are due wait a day. The close says what the next sitting starts with, not what changed in the folder.
```

For the map:

| File | Holds | Changes |
|---|---|---|
| `records/cards.csv` | A word or phrase to keep, a row each. `item` (as it was met, with the words next to it; never edited), `meaning` (in <first language>, in the sense it was met in), `own_example` (the learner's own sentence from the first time the card was recalled, put right where it needed it; empty until then, not replaced later), `source` (the file of the text it came from), `box` (from 1), `due`. New: `box` 1, due the next day. Recalled: `box` up one, due after that box's days (1, 3, 7, 16, 35); recalled in box 5: `due` emptied, the card is known. Missed: `box` 1, due the next day | A row when a word is kept; `box` and `due` at every recall |
| `records/errors.csv` | A mistake that came back, a row each. `pattern` (a short slug; never edited), `kind` (article, verb form, preposition, word order, word choice), `own_example` (the learner's wrong line), `corrected`, `count`, `last`, `box` (from 1), `due`. New: `count` 2, `box` 1, due in 3 days. Right when due: `box` up one, due after that box's days (3, 7, 30); right in box 3: `due` emptied, the pattern is settled. Missed, or met again in a text of a write sitting: `count` up one, `box` 1, due in 3 days | A row the second time a mistake is met; changed when it is met or recalled |
| `records/practice.csv` | What a sitting did, a row for each kind done, only added to. `day`, `kind` (read, write, build, speed, check, recall for a sitting of the recall alone, level-check), `what` (the text or the task), `measure` (what was counted) | A row at every close |
| `reading/` | The texts read, a file each, `YYYY-MM-DD-<words-in-kebab-case>.md` | When a text is read |
| `writing/` | What the learner wrote, a file each, named the same way: the first version, the marks, the revision, the model version | When a text is written |
| `notes/sittings.md` | How a sitting goes: every sitting, the step, each kind | When the learner changes how they want to work |
| `notes/measuring.md` | How each measurement is taken, to be repeated exactly | When a measure is first taken or its way changes |
| `notes/exam.md` | Only where the goal is an exam: its sections, tasks, timing and published criteria, with the pages they were read on and the day; the practice tests and sample questions found, each with its address and which of its tasks were used | When a task is used; when the test changes, checked on a review day |

## profile.md, for a course

The headings of the folder's template, with these under them:

- **The goal:** what they want to do in English and by when, in their words.
- **Where they stand:** one line a measure with its day and "see notes/measuring.md"; what they reported of themselves, as reported, with the day.
- **What limits the work:** minutes a sitting; days a week, as said or "Not said yet: five of seven is planned."; the anchor ("after <event>"); their answer on a reminder.
- **Interests:** what they like to read about.
- **Standing answers:** "None yet." until the learner gives one (aloud after a read, no stories, what does not show on their device).

## plan.md, for a course

- **Where this is going:** the stages, the first with the measurement that shows it is done and its day, the later ones a line each.
- **Now:** the step in use; the round in order (`read, write, read, build, speed, check`); the thread, with the story so far in three lines; the recall's cap.
- **Next:** the kind of the next sitting and its first step.
- **Open:** what is still to be measured or said, each as a question to ask when its sitting comes.
- **Review:** the day, "the level check, as notes/measuring.md says", and the sittings done since the last check of a round; where the goal is an exam, the day the next practice test is sat and where.

## notes/sittings.md

"Every sitting" is written whole, in the folder's language.
Every other section is written from the section of the same name in [practice.md](practice.md), whole and without its reasons: what is done in order, what is written, every limit and rule it states.
"Exam" is written only where the goal is one, from "A goal that is an exam": the task types of the test, that a task is said to be real or written for today, that no score is predicted, what the model version shows.
"Speaking" is written only where the goal is speaking, from "A goal that is speaking", whole but for its line on the plan.
A session reads only the section of today's kind, so "Write" then gains a step 4, "Then the saying aloud, as "Speaking" says", and "Read" and "Check" a first line, "The threads are those "Speaking" names".
"Aloud" is written where the learner chose it in the plan, from "Aloud, where the learner wants it"; chosen later, at the first check, it is a standing answer of the profile, and its section is written then.
A note that says less than its template has dropped a rule no later session will hear: once written, the note is held against the template, each line of "Every sitting" and each rule of a kind's section, and what is missing is written in.

```markdown
# Sittings

How a sitting goes in this folder. Read "Every sitting" and the section of today's kind before the first message.

## Every sitting

- Three parts inside the minutes profile.md names: the recall (about a quarter), one task of the kind "Next" in the plan names, the close.
- The first message: one line on where the work stands, then the recall as one numbered list, each item saying in plain words what to write (for a card in box 1: the expression in English, then a sentence of their own with it). Nothing else; where nothing is due, the task begins in that message. <The learner> answers by number in one reply.
- The recall takes the rows of cards and errors whose `due` is today or earlier, the oldest first, up to the cap in the plan. The form follows the row's box. A card: box 1, its meaning is given and they say the item, then a sentence of their own with it (this fills `own_example`); box 2, a gap in a new sentence; box 3, a short line of <first language> to put into English; box 4, a sentence of their own in a situation you name; box 5, the meaning alone. A mistake: box 1, a wrong line to put right; box 2, a line of <first language> to put into English; box 3, a sentence of their own that needs the form.
- The result comes back as a table of three short columns: the item, what they wrote in a word or two, right or missed with the right form. Recalled is the right item in a fitting form; a slip of spelling is recalled, and shown. A miss gets the answer there, they write it once in their next reply, and nothing more is said. A sentence of their own is judged on the item alone. What else is wrong in it is put right under the table, as a list of the sentences with the fewest changes, each in bold, with no remark and nothing to copy; it is not marked and not counted as a mistake. The sentence of the first recall in which the card was recalled, so put right, is what `own_example` keeps; a card that was missed keeps the field empty. Then set each row's `box` and `due` as the map says.
- The tutor: one task at a time, a task in one message, a few lines beside the material. Items of one kind are sent together and answered together. In a task, a hint after a miss and the answer after a second miss or when they ask. A correction is what is wrong, the right form and one line of why, and then they write it right. Nothing about the method, the plan or the files unless asked. No praise as filler. A question of theirs is answered at once, in two lines.
- On the screen: a text as a block quote under its title in bold; several items as one numbered list; a result, new words, and their numbers as a small table of three columns; bold for the one thing to look at. An answer never stands under its question: it comes in the next message. Where the app lets you ask with options to tap, use it every time for a choice between two and for a yes or a no, never for a recall. Where it opens a page beside the chat, use it for a timed text with a start and a done button. The first time, ask whether it showed; if not, send the plain form and note it under the standing answers.
- One small choice where the task has one: two options.
- Each part is written into its file when it ends. The close: a row of practice, "Next" in the plan (one kind further in the round when the kind that was due today was done; the same kind again when it was not, because they had five minutes or asked for another), the log's line, all read back. The close is the last line or two of the last message: what the next sitting starts with, and nothing about files. A kind put off two sittings running because they asked for another is raised there in one line: keep it, change its form, or take it out of the round.
- Time left over: you cannot see the clock, so size the sitting by the minutes in the profile. Where the task held plainly less than that, offer one more short task of the same kind once before the close, as a yes or a no. Never pad, and close once.
- Five minutes only: the recall alone, whatever the day, and it counts. A task far too hard is swapped at once for an easier one of the same kind.
- A measurement that "Next" names as waiting comes before the recall, as notes/measuring.md says.
- A day or a few missed: nothing is said and nothing is doubled. A week or more away: the recall and a read, and the review day moves later by the days away, also when it fell in the gap or is today; say the new day in a clause of the first message and add a line to decisions.md. A month or more: the level check first. A learner who asks for the level check gets it that day.

## The step

<from practice.md "The steps": what a step is, how a text is written at one, the rule that moves it down and up>

## Read

<from practice.md>

## Write

<from practice.md>

## Build

<from practice.md>

## Speed

<from practice.md>

## Check

<from practice.md>

## Exam

<only where the goal is an exam: from practice.md "A goal that is an exam">

## Speaking

<only where the goal is speaking: from practice.md "A goal that is speaking">

## New words

<from practice.md>

## Marking a text

<from practice.md>

## Aloud

<only where the learner chose it in the plan: from practice.md "Aloud, where the learner wants it">
```

## notes/measuring.md

Written at the setup from [level-check.md](level-check.md): for a measure taken, exactly what was done; for one that waits, the way it is to be taken.

```markdown
# Measuring

How each measurement is taken. The level check repeats it exactly, on a fresh text of the same kind, and sets the result beside the earlier one in profile.md.

## The reading step

<The text: its length, its step, its kind. What the learner does. What counts as an unknown word and what does not. How the number is worked out.>

## Writing

<The prompt's kind, the minutes, who times. What counts as a wrong place and what does not. How the numbers are worked out. On the day, <the learner> hears in a line what the text does for its reader and when its marks come; the counts go into the profile and are said only when asked. Where it waits: "Not taken yet: the next sitting begins with it, before the recall.">

## Speed

<The way for reading and for writing, from practice.md "Speed". "Not taken yet: the first speed sitting of each takes it.">

## On the review day

The whole sitting, with no recall and no task. The first message is one line that today is the level check, then the first text. Take each measure again as above; the reading counts as one read for the rule that moves the step. In one message show a table of the earlier value and today's with their days, two lines on what moved and what did not, then what the records count as plain counts: cards known, patterns settled, texts written, sittings done (the days in practice, each day once); never a share of the days planned or missed. Decide with <the learner>: the stage, the round, the step. Rewrite plan.md, write the new values into profile.md, add a line to decisions.md, set the next review day four weeks on. Where fewer than half the planned sittings happened, ask once after what in their day the sitting should come, without that number, and offer the reminder once unless the profile says no.
```

## The anchor and a reminder

One question, at the end of the first session.
Where the session has a tool that makes a scheduled task:

```text
After what in your day will you sit down to this: after lunch, on the way home? And do you want a short reminder then? If so, at what time?
```

Where it has none, only the first sentence is asked: a reminder the session cannot set is never offered as if it could.
The close then says once, in a line, how the learner sets one themselves: an alarm on their phone at that moment, and the line below only where their app is known to make scheduled tasks ([places.md](/docs/folder/places.md)).

The anchor goes into the profile, and so does their answer on a reminder, a no included, which is then not asked again.
A reminder is made only from what the learner said: their time, their days, else every day.
Where the session has a tool that makes a scheduled task, it is set with that tool; where it has none, the close names the alarm on their phone, and the line to say to the app only where the app is known to make scheduled tasks.
What was set is written under "Where this folder lives" in the start page, with when it runs.

The line, for any place:

```text
Every <days> at <time>, send me one short line that it is time for my English sitting, in different words each time, and nothing else.
```

Only where the folder is in a cloud drive that the app reads with nobody there, the task opens the sitting:

```text
Open the working folder at <place>. Read AGENTS.md, then "Every sitting" in notes/sittings.md, and send the first message of today's sitting as that section says: one line on where the work stands, then the recall as one list. Write nothing to the folder until I answer; when I do, go on with the sitting. If the folder cannot be opened, send only one line that it is time for my English sitting.
```
