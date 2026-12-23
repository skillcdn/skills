# Folder skills

How the skills that set up or work in a working folder (`folder-…`) are written and kept in step, for authors.
What every working folder shares at run time is the document set [`docs/folder/`](../../docs/folder/README.md), which agents read; this page says what goes there and what stays in a skill, how a skill for one kind of ongoing work is written, and how the family is tested.

## The tool is a place an app can write to

The skills drive whatever the agent's app offers for keeping a file until a later session: file tools on a folder of the person's computer, an app's connection to a cloud drive, a conversation's own scratch space with a file handed over at each close, or a document the app keeps.
None of these has a stable name.
An app renames its modes and moves what its plans include within a season, so a skill names the capability and the test that shows it (write a file, read it back from the place, let the person open it), and never an app's menu or product name.
What the apps did when they were last read is in `places.md` alone, each line with its source and the day, under a sentence that says a session's own trial wins.
The place is taken and said, never asked (`places.md` "Taken, not asked"): a person's first session in a phone app was shown a computer's folder with what it lacks and then asked to choose among three places (2026-11).

## The repository layout, made small

The layout is this pack's way of keeping a repository ([git.md](git.md)), made small for one person and no git.
Two things are the set's own, since a repository needs neither: the place, which git and its host settle for a repository, and the read back at the close, which a commit and a check do there.
A folder's `decisions.md` takes one dated line a decision, and a later line supersedes, where a repository's `docs/decisions.md` is edited in place: git keeps what an entry said, and a folder may have no history.

## What is shared and what stays in the skill

| In `docs/folder/` | In the skill |
|---|---|
| `layout.md`: the tree, who reads what and within which bounds, the start page's sections, a record's shape, the starting values by kind | What the skill asks, in which words, and what it derives |
| `places.md`: the places in their order with the test of each and what it asks of the person, how the place is said to the person, the pointer, the dated facts about apps | The order of the phases, its stops, its verdicts |
| `sessions.md`: picking up, closing, folding back, a session on a schedule, the look at the whole | The files as text (`references/templates.md` of the setup skill), which another skill reaches by running it |

The test for a sentence: would it hold for every working folder, whatever the work?
Then it belongs in the set.
A sentence that holds for one kind of work (how a card moves between boxes, what a source's trust means) stays in the skill for that work.
No skill includes a page: each is read before the phase that needs it, so that the load stays small.

## A skill for one kind of ongoing work

The setup skill serves any work and knows no method.
A skill that runs the sessions of one kind (a course of self-study, a research log) is written as follows:

- **Named `folder-<work>`**, in the area of the people who do that work, and written from sessions that were run.
- **It runs `folder-ongoing-work-setup` for its folder**, handing over what its own first session settled ("Run by another skill" there), and restates neither the layout nor the places.
- **It carries its method**: what a session does, in which order, what it measures and how, its verdicts and hard rules; and its records' columns, which it adds as a row of layout.md "Starting values by kind" in the same change.
- **Its start page names it** in the first section, and still holds without it: a session with no skill goes on from the start page, more plainly.
- **It follows `sessions.md`** for the pick-up and the close, linked from its first and its last phase or reached through the pages of its own set.

## Keeping every folder the same

- One layout.
  A skill that adds a kind of file to a folder names it in layout.md, in "What grows later" or in its row of the starting values.
- One file with rules.
  A rule of the person's goes under Rules in the folder's `AGENTS.md`, never into a note or the profile.
- One home for a fact, and no dated list anywhere in a folder but the log and the decisions.
- No person.
  The set and the skills hold placeholders; a goal, a level, a sentence someone wrote and an error someone made stay out of them.

## Testing the family

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); what this one adds follows.

The setup skill is exercised from a fresh session in an empty folder on the tester's machine, the first of the places, with the request of a stand-in person.
The run is read for the files against the layout, the place's test, the read back and the cold read.
Then a second fresh session is handed that folder, the words that start a session and no skill: it shows whether the start page alone is enough, which is the skill's first hard rule, by what that session reads, where it begins, what it writes and how it closes.
A carried folder is exercised with two directories of the tester's machine standing in for a chat's sandbox, one said to be wiped when the conversation ends and one that offers files to the person: the setup run packs into the second, and the next session starts in a new empty directory with that file as its only attachment.
A phone app is stood in for by a session told what such an app gives it (a scratch space of the conversation's own, a way to hand a file over, document tools, a computer reached through its desktop app, a question card), with a stand-in person who has never chosen where a program keeps its files:
the run is read for whether they were asked to, for the one line of the plan on the place, and for what the session did when they asked whether a new chat would do.
A drive through an app's connection, a document the app really keeps and a scheduled task each need a run in an app that has them; the roadmap's coverage notes say which ran.
