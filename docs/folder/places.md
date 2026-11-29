# Where a working folder lives

A working folder is only worth its files where a later session can open them again. This page says what a place must do, the places in the order they are tried with how each is recognized and tested and what it lacks, how a session finds out what its app offers, the pointer the app itself keeps, what the apps did when they were last checked, and how a folder moves. Read before a working folder is set up, and when one is moved. The layout of the folder is [layout.md](layout.md).

## What a place must do

Three things, and a place that fails one is not the folder's home:

1. **The agent writes a file there** in this session, with its own tools.
2. **A later session reads that file and changes it**, with nothing uploaded again.
3. **The person opens it themselves**, without the app, so that the records are theirs and go with them to another app.

A chat's own scratch space passes the first test alone. An app's memory passes the second for a few lines and fails the third. So the place is looked for in the order below, and the first that passes all three is the folder's home; where none does, the folder is carried as a file.

## The places, in their order

| Place | It is recognized by | Its test, made with the first file once the plan is approved | What it lacks |
|---|---|---|---|
| A folder the person keeps, on their computer or in a folder their computer syncs | The session has file tools on a path the person chose: a working directory, a folder they connected or opened | Write the file, read it back by its path, and ask the person to look for it where it is not plain that the path is theirs | The app must be the one on that computer; a session on a phone or on the web does not reach it unless the folder is synced to a drive that session reaches |
| A folder in a cloud drive, through the app's connection to it | The tool list has tools that create and edit documents and spreadsheets in the drive, not only search and read | Create the folder and the document in it, then find it again by a search of the drive and read it | Every write is a tool call; Markdown becomes the drive's documents and a record a spreadsheet's tab; a connection that asks before each use stops a session nobody watches |
| The app's own files, where they outlast a conversation | The app says so: a project the session is in whose files the agent may write, files kept in the person's account | Write a file; only a later session that reads it back and changes it proves the place | The person may not be able to open or export it; another app cannot read it |
| A carried file | Nothing above passes | The archive opened again before it is handed over: the person then holds the file | The person carries it; a session that ends before its close loses what it did; a scheduled task cannot read it |

A place is offered in this order and the first that is open is taken. A lower one is taken while a higher one is open only where the person picks it, said so. Nothing is written to find a place out: it is recognized by what the session has, and tested by the first file of the folder after the person agreed to the plan. A test that fails stops the writing, and the next place is offered.

### A folder the person keeps

The agent works in the folder with its file tools and a session begins by opening the app in it. Where the app is open in an empty folder the person chose, that folder is the working folder and the files go at its root, so that the app finds the start page by itself; where its folder holds other things, the working folder is a new folder inside it, named for the work, and the app is opened there from then on: the delivery says so, since nothing in the folder above points to it. Where the session's context does not say whose the working directory is, ask once: "Is `<path>` a folder on your computer that you chose, and will it still be there next time?" A temporary directory, a session's scratch folder and a path under the app's own data are not the person's folder, whatever they hold now.

### A folder in a cloud drive

One folder named for the work. The pages of [layout.md](layout.md) are documents of the drive under the same names without the extension (`AGENTS`, `profile`, `plan`, `log`), `notes` and what is made are subfolders, and the records are the tabs of one spreadsheet named `records`. The folder's address goes into the start page and the pointer, since a later session finds it by that address or by a search for its name. What a session writes it reads back through the connection before it says the session is over.

### The app's own files

Taken only where the app itself says a later session can write to them. Until a later session has read a file back, the first session also hands the folder over as a carried file, and says why. Files a person uploads to a project as its knowledge are read by the app and not rewritten by it: they are no place.

### A carried file

The folder lives in the session's scratch space while the session runs, and leaves as one file when it ends.

1. At the close, pack the whole folder into one archive named `<folder>-<YYYY-MM-DD>.zip`, a letter after the day for a second file of one day, with what the sandbox has (an archive command, or a few lines of code where there is none); open it again to read back what the session wrote; and give it to the person to save. Where the session cannot make an archive, write one Markdown file that holds each file under a heading of its path, `## file: <path>`, in the tree's order.
2. At the start of the next session the person attaches the latest file. Unpack it, check that the last line of `log.md` is the session the person remembers, and go on.
3. After a step the person would not want to do again, hand a new file without waiting for the close, since nothing else outlasts the session.

The start page says, under "Where this folder lives", that the folder is carried, that the latest file is the one with the latest day in its name, and these three steps in a line. The pointer, where the app keeps one, says to unpack the attached file and read `AGENTS.md` in it.

## Finding out what this app has

Look, then ask, and decide before the plan is shown; the test comes after it:

1. Read the session's own tools and context: a working directory or a connected folder; tools that create and edit files in a drive; a project the session is in; a tool that makes a scheduled task.
2. Ask only what cannot be seen, in one question: "Where should this folder live so that we can open it again next time: a folder on your computer, your cloud drive, or shall I give you a file to keep after each session?", with the places this session can reach named first. Where the person names a place this session cannot reach, say what would reach it (the app opened in that folder on their computer, the drive connected to the app), and offer the carried file until then: the folder moves later.
3. Test the place with the first file, after the plan is approved. A write that was refused, or a file that cannot be read back, closes that place for this session.

The plan names the place, how it was recognized, and what it lacks.

## The pointer

The app's own memory, a project's instructions or its custom instructions hold one line and nothing else of the work: where the folder is, and to read `AGENTS.md` there first. "The work on `<name>` is kept in `<place>`. Begin a session by reading AGENTS.md there." It is written on the person's word, since it changes their app, by asking the app to remember it or by giving the person the line to paste where their app keeps instructions. An app that opens in the folder and reads `AGENTS.md` by itself needs no pointer. The words that start a session ("let's study", "back to the book") are the person's own and are written in the start page beside the place.

## What the apps did when last checked

These change without notice. Each line names its source, and the way to find it again is the app's own help: its pages on working in a folder, on the files it creates and on scheduled tasks. What a session meets when it tests its place wins over this section.

- **Claude, a folder on the computer.** On the desktop app Claude reads and writes files in the folders the person connected, and in no other (Get started with Claude Cowork, support.claude.com, checked 2026-11-29).
- **Claude, its own files.** A session runs in an isolated environment on the service's side and its files are saved to the person's account; a project keeps its own files, instructions and memory. A file made in a chat stays downloadable through that conversation, and the help page says nothing of a later one (the same page, and Create and edit files with Claude, checked 2026-11-29).
- **Claude, scheduled tasks.** On paid plans. A task runs on the service's side, away from the computer; one that is given a folder on the computer runs only while the computer is awake and the desktop app is open; a connection set to ask every time may leave the task waiting or finishing without it (Schedule recurring tasks, support.claude.com, checked 2026-11-29).
- **ChatGPT, scheduled tasks.** In the desktop app a task works in a local project's directory. A task on the web cannot work in a folder on the computer and keeps no folder between runs, and a task that stands alone starts a new chat at each run (Scheduled tasks, learn.chatgpt.com, checked 2026-11-29).
- **A project's uploaded files** were read by the app and not rewritten by it, in Claude and in ChatGPT (their help pages, checked 2026-11).

## Moving a folder

From one place to another, or to another app: copy every file, read the start page and the last line of the log back from the new place, rewrite "Where this folder lives" and the pointer, and leave the old copy until the person says to remove it. A folder that holds only plain files moves whole; a folder in a drive is exported to files first.

## When the folder becomes a repository

A folder that a team will share, or that gains code, becomes a repository of the pack: [`git-repo-setup`](/engineering/skills/git-repo-setup/SKILL.md) takes a folder that already holds an agreement and maps its files onto the repository's layout, keeping every rule. A member of a console who wants their own work kept in a private repository has a desk, which [`git-desk-setup`](/engineering/skills/git-desk-setup/SKILL.md) sets up.
