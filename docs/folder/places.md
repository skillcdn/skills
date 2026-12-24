# Where a working folder lives

A working folder is only worth its files where a later session can open them again.
This page says what a place must do, the places in the order they are taken with how each is recognized and tested and what it asks of the person, how the place is said to the person, how a session finds out what its app offers, the pointer the app itself keeps, what the apps did when they were last checked, and how a folder moves.
Read before a working folder is set up, and when one is moved.
The layout of the folder is [layout.md](layout.md).

## What a place must do

Three things, and a place that fails one is not the folder's home:

1. **The agent writes a file there** in this session, with its own tools.
2. **A later session reads that file and changes it**, with nothing uploaded again.
3. **The person opens it themselves**, without the app, so that the records are theirs and go with them to another app.

A conversation's own scratch space passes the first test, passes the second for that conversation alone and for as long as the app keeps it, and fails the third until a file is handed over.
An app's memory passes the second for a few lines and fails the third.
Among the places that pass all three, the one that asks least of the person at the next session comes first: nothing to leave running, nothing to carry, nothing to allow at every write.
So the place is looked for in the order below, from the device the person is on, and the first that is open is the folder's home.

## The places, in their order

| Place | It is recognized by | Its test, made with the first file once the plan is approved | What it asks of the person, and what it lacks |
|---|---|---|---|
| A folder the person keeps, with the app open in it | The session has file tools on a path the person chose, on the device they are at: a working directory, a folder they connected or opened | Write the file, read it back by its path, and ask the person to look for it where it is not plain that the path is theirs | Nothing at the next session but the app opened there. The app must be the one on that computer: a session on a phone or on the web does not begin here |
| A folder in a cloud drive, through the app's connection to it | The tool list has tools that create and edit documents and spreadsheets in the drive, not only search and read | Create the folder and the document in it, then find it again by a search of the drive and read it | Every write is a tool call, which the app may ask the person to allow each time; Markdown becomes the drive's documents and a record a spreadsheet's tab; a connection that asks before each use stops a session nobody watches |
| A carried file, in the conversation's own space | The session has a scratch space where it writes files and runs commands, and can hand a file to the person | The archive opened again before it is handed over: the person then holds the file | The person goes on in the same conversation; in a new one, or where the app emptied the space, they attach the latest file. No app says how long it keeps the space, so the file is handed over at every close. A scheduled task cannot read it |
| A document the app keeps in the person's account | Tools that create and edit a document which the person finds in their own list in the app and which a later conversation edits | Create the document with its first tab, and read it back through the tools | A session pays for it at every step: each read and write goes through the document tools and their own instructions, and a record is a table in a text, which no command filters. A later conversation needs the document's link. Taken where the session has no space of its own, where a conversation's space was found emptied, or where the person says they will begin in a new conversation each time |
| A folder on the person's computer, reached from a phone or the web | Tools that reach a computer of the person's through the app left open on it | As for a folder the app is open in | That computer on with its app open at every session, and a prompt to allow the folder. Taken only where the person names it |
| The app's own files that only the app shows | The app says a later session can write to them: a project the session is in whose files the agent may write | Write a file; only a later session that reads it back and changes it proves the place | The person may not be able to open or export it; another app cannot read it |

The first place in this order that is open is taken, for the device the person is on now, since that is where they came to work.
A lower one is taken while a higher one is open only where the person picks it, said so, or where its own row says when.
Nothing is written to find a place out: it is recognized by what the session has, and tested by the first file of the folder after the person agreed to the plan.
A test that fails stops the writing, and the next place is taken and said in a line.

Why a file in the conversation's space comes before a document the app keeps: the folder is files, and a session reads a start page, filters a record by its `due` and changes one row of it with a command and a few lines of context, where a document costs a tool's long instructions and a call for every block.
The document's one strength, that it outlasts the conversation, is what the file handed over at each close gives.

### A folder the person keeps

The agent works in the folder with its file tools and a session begins by opening the app in it.
Where the app is open in a folder the person chose that is empty or holds only this work's material, that folder is the working folder and the files go at its root, so that the app finds the start page by itself.
Where its folder holds other things, the working folder is a new folder inside it, named for the work, and the app is opened there from then on: the delivery says so, since nothing in the folder above points to it.
Where the session's context does not say whose the working directory is, ask once: "Is `<path>` a folder on your computer that you chose, and will it still be there next time?"
A temporary directory, a session's scratch folder and a path under the app's own data are not the person's folder, whatever they hold now.
A folder on their computer that a session on a phone or on the web reaches through an app left open there is this place at a price the person pays at every session, so it is theirs to name and never the default.

### A folder in a cloud drive

One folder named for the work.
The pages of [layout.md](layout.md) are documents of the drive under the same names without the extension (`AGENTS`, `profile`, `plan`, `log`), `notes` and what is made are subfolders, and the records are the tabs of one spreadsheet named `records`.
The folder's address goes into the start page and the pointer, since a later session finds it by that address or by a search for its name.
What a session writes it reads back through the connection before it says the session is over.

### A carried file

The folder lives in the conversation's scratch space, where a session reads and changes it as files with its own tools, and leaves as one file at each close.

1. At the close, pack the whole folder into one archive named `<folder>-<YYYY-MM-DD>.zip`, a letter after the day for a second file of one day, with what the sandbox has (an archive command, or a few lines of code where there is none);
   open it again to read back what the session wrote; and hand it to the person with one line that says each time what it is ("today's notes, needed only in a new chat").
   They need not save it each time: it stays in the conversation, and the latest one is what a new conversation is given.
   Where the session cannot make an archive, write one Markdown file that holds each file under a heading of its path, `## file: <path>`, in the tree's order.
2. The next session is the same conversation, opened again.
   Look for the folder in the scratch space first, and where it is there, go on from its start page, read again and not remembered.
   Where it is not, because the app emptied the space or the conversation is a new one, ask for the latest file in one line, unpack it, check that the last line of `log.md` is the session the person remembers, and go on.
3. After a step the person would not want to do again, hand a new file without waiting for the close, since nothing else is sure to outlast the session.
4. A space found emptied in its own conversation does not last in this app.
   Say so in a line, and where the session has tools for a document the app keeps, offer once to move the folder there, as what it saves the person: no file to attach each day.

The start page says, under "Where this folder lives", that the folder is carried, that the work goes on in the conversation that holds it, that the latest file is the one with the latest day in its name, and these steps in a line.
The pointer, where the app keeps one, says to unpack the attached file and read `AGENTS.md` in it.

### A document the app keeps

One document named for the work, in the words the person would look for it by.
The pages of [layout.md](layout.md) are its tabs under the same names without the extension (`AGENTS` first, then `profile`, `plan`, `log`), a note is a tab named `notes: <topic>`, the records are tables in one tab `records`, each under a heading of its name, and what is made has a tab for each kind, the newest piece first under a heading of its day and name.
The document's link goes into the start page and the pointer, since a later conversation reaches the document by its link and the tools may not find it by its name.
A new conversation is given the link and the words that start a session, and nothing else: the first tab is the start page.
A session reads a tab's outline and the part it needs, never a long tab whole, and reads back what it wrote through the tools before it says the session is over.
The person opens the document from their own list in the app, so no copy is handed beside it.

### The app's own files

Taken only where the app itself says a later session can write to them.
Until a later session has read a file back, the first session also hands the folder over as a carried file at its close, in one line that says it is a copy to keep.
Files a person uploads to a project as its knowledge are read by the app and not rewritten by it: they are no place.

## Saying it to the person

The person came for the work, and many have never chosen where a program keeps its files.
The place is the session's to settle and the person's to change:

- **Taken, not asked.**
  The session takes the first open place and says so in the plan.
  It does not ask where the work should be kept, and it does not lay the places out.
- **One line, as what they will do.**
  Where the work is kept, by the name the person knows it by ("this folder", "this chat", "your drive", "a document in this app called `<name>`"), and how the next session starts ("open this chat again and say `<the words>`").
  Not in that line: a path they did not choose, a device's name, a tool, the words sandbox, connection or permission, what the place lacks, a place that was not taken.
- **A lack is weighed, not told.**
  What a place lacks decides the order above.
  It is said only where the person must do something about it, and then as the thing to do: a file to attach in a new chat, a computer to leave on.
- **A prompt of the app is announced when it comes**: one line before the step that raises it ("the app will now ask you to allow this; once is enough"), never in the plan.
- **A question is answered, and the place stays.**
  A person who asks what is possible ("can I just open a new chat tomorrow?") gets the answer in a line, the easiest way first: "Yes.
  Opening this chat again is easiest, since nothing has to be attached; in a new chat, attach the notes file I give you at the end."
- **An objection moves the place.**
  A person who does not want what a place costs them ("my computer is not always on", "I start a new chat every time") is given the next place without that cost, in a line, and the work goes on: "Then I will keep the notes in this chat; open it again tomorrow."
  No list of places follows.
- **The choices, only when asked for.**
  Where the person asks what the choices are, they get two at most, each as what they do at the next session and neither as how it works.
  Where they name a place this session cannot reach, say what would reach it (the app opened in that folder on their computer, the drive connected to the app) and go on in the place at hand: the folder moves later.

## Finding out what this app has

Look, take, and decide before the plan is shown; the test comes after it:

1. Read the session's own tools and context: where the person is (the app on a computer, open in a folder; or a phone or the web, with a scratch space that is the conversation's own); a working directory or a connected folder;
   tools that create and edit files in a drive; a scratch space and a way to hand a file over; tools that create and edit a document the app keeps; a computer reached through the app left open on it; a project the session is in; a tool that makes a scheduled task.
2. Take the first place of the order that is open.
   Nothing is asked about the place but the one question of "A folder the person keeps", where the session cannot tell whose its working directory is.
3. Test the place with the first file, after the plan is approved.
   A write that was refused, or a file that cannot be read back, closes that place for this session.

The plan says where the work is kept and how the next session starts, as "Saying it to the person" has it.

## The pointer

The app's own memory, a project's instructions or its custom instructions hold one line and nothing else of the work: where the folder is, and to read `AGENTS.md` there first.
"The work on `<name>` is kept in `<place>`.
Begin a session by reading AGENTS.md there."
It is written on the person's word, since it changes their app, by asking the app to remember it or by giving the person the line to paste where their app keeps instructions.
An app that opens in the folder and reads `AGENTS.md` by itself needs no pointer.
An app that remembers by itself, or searches earlier conversations, may bring a new conversation a summary of the work: that is a pointer nobody wrote, and no more than one.
A carried folder needs none while the work goes on in the conversation that holds it.
A document the app keeps is reached by its link, which that conversation holds too, a scheduled task carries in its instructions, and the app's memory holds on the person's word.
A session that goes on in an earlier conversation still begins from the start page: what a conversation holds of earlier days is cut short by the app and goes stale.
The words that start a session ("let's study", "back to the book") are the person's own and are written in the start page beside the place.

## What the apps did when last checked

These change without notice.
Each line names its source, and the way to find it again is the app's own help: its pages on working in a folder, on the files it creates and on scheduled tasks.
What a session meets when it tests its place wins over this section.

- **Claude, a folder on the computer.**
  On the desktop app Claude reads and writes files in the folders the person connected, and in no other; a session on the web or on a phone reaches such a folder through that desktop app while it is open, a file at a time (Get started with Claude Cowork; Use Claude Cowork on web, desktop and mobile, support.claude.com, checked 2026-11-29).
- **Claude, a cloud drive.**
  The connectors for Google Drive, Docs and Sheets create and edit files there on every plan, on the web and the desktop app, and ask before each write unless set otherwise (Use Google Workspace connectors, support.claude.com, checked 2026-11-29).
- **Claude, its own files.**
  A session runs in an isolated environment on the service's side and its files are saved to the person's account; a project keeps its own files, instructions and memory.
  A file made in a chat stays downloadable through that conversation, and the help page says nothing of a later one (Get started with Claude Cowork; Create and edit files with Claude, checked 2026-11-29).
- **Claude, its own documents.**
  A document made with the app's document tools holds tabs of text and tables, is listed by its title among the person's artifacts and opens in the phone apps;
  a later conversation reads and edits it through the same tools once it has the document's link, and the tools do not look a document up by its name; it exports to Word, PDF and Markdown and copies to Google Docs, and it cannot be put in a project.
  The tools' own guide, which a session reads before its first call, runs to some fifty thousand characters with its pages on tabs and on editing, and an edit names its block or its cell by an id taken from a read (the document tools' own guide, read 2026-11-29).
- **Claude, the phone app.**
  A session there said of its scratch space that it lasts for its conversation, that a new conversation does not see it and that the person cannot open it; no help page says for how long it is kept.
  It reached a folder on the person's computer only through the desktop app left open on it, after a prompt to allow the folder, and it put a question as a card with options to tap and a skip (a first session of a course in the phone app, 2026-11-29).
- **Claude, scheduled tasks.**
  On paid plans, set from any conversation on the desktop, the web or a phone: the person describes it, Claude shows its name, schedule and instructions, and the person confirms.
  A task runs on the service's side as a session of its own and notifies the phone; one that is given a folder on the computer runs only while the computer is awake and the desktop app is open; a connection set to ask every time may leave the task waiting or finishing without it (Schedule recurring tasks, support.claude.com, checked 2026-11-29).
- **ChatGPT, scheduled tasks.**
  On every plan, the free one with three active tasks that run once a day at most.
  Set by asking in a chat or from the list of scheduled tasks; a task set in a chat comes back to that chat, one that stands alone starts a new chat at each run, and both notify by push or email.
  In the desktop app a task works in a local project's directory; on the web it cannot work in a folder on the computer and keeps none between runs, and a task in a project cannot read that project's files.
  A task pauses by itself when it is inactive or its chat is archived or deleted (Scheduled tasks in ChatGPT, help.openai.com; Scheduled tasks, learn.chatgpt.com, checked 2026-11-29).
- **ChatGPT, its own files.**
  A file uploaded to a chat or made in one is saved to the account's library, and the person adds it to a later chat; the page does not say the assistant rewrites one, so the library holds a carried file and is not a place (Using Library to manage files in ChatGPT, help.openai.com, checked 2026-11-29).
- **Gemini, a cloud drive and scheduled tasks.**
  Its task mode creates and edits documents and spreadsheets in the person's drive.
  A schedule is set by a prompt that says when and how often, ten active in a chat, and is turned off after inactivity (Scheduled actions and tasks in Gemini, support.google.com, checked 2026-11-29).
- **A project's uploaded files.**
  Neither Claude's nor ChatGPT's help page says the assistant writes a project's files: the person uploads them (their help pages on projects, checked 2026-11-29).
- **Where a pack's skill reaches.**
  Claude takes an uploaded skill and a custom connection to a pack on every plan; ChatGPT takes skills and custom connections on its plans for organizations, and a personal plan is left with a project's instructions; Gemini takes an uploaded skill on every tier.
  A folder's start page is what carries the work in an app the pack does not reach (Use Skills in Claude; Skills in ChatGPT; Skills in Gemini, checked 2026-11-29).

## Moving a folder

From one place to another, or to another app: copy every file, read the start page and the last line of the log back from the new place, rewrite "Where this folder lives" and the pointer, and leave the old copy until the person says to remove it.
A folder that holds only plain files moves whole; a folder in a drive is exported to files first.

## When the folder becomes a repository

A folder that a team will share, or that gains code, becomes a repository of the pack: [`git-repo-setup`](/engineering/skills/git-repo-setup/SKILL.md) takes a folder that already holds an agreement and maps its files onto the repository's layout, keeping every rule.
A member of a console who wants their own work kept in a private repository has a desk, which [`git-desk-setup`](/engineering/skills/git-desk-setup/SKILL.md) sets up.
