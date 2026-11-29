---
name: folder-ongoing-work-setup
description: "Sets up a working folder in which one person and an AI app keep a long piece of work going from session to session: a start page, the person's profile, a plan, a log and the work's own records. Use when a user says \"set up a folder so we can keep working on this\", \"keep track of where we left off\", \"remember my progress between chats\", \"make a folder for my study plan\", \"이 일 계속 이어서 하게 폴더 구조 잡아줘\". For work with no code and no team, such as a course of study, a research question, a book or a search; for a course of English folder-english-self-study, which makes its folder with this skill, for a team's repository git-repo-setup, for a console member's desk git-desk-setup. Finds a place a later session can open again (a folder on the computer, a cloud drive, or a file the person keeps), asks what the work is and where it should get to, shows the plan, writes the files, reads them back and says how the next session starts. Nothing is spent."
license: MIT
compatibility: Needs an agent that can write files where a later session opens them again, which is a folder on the person's computer, a cloud drive through the app's connection, or a file the person saves and brings back. A shell or a code sandbox helps to measure a page and filter a record and is not required. Works in a chat app, a desktop app or a coding agent.
metadata:
  author: skillcdn
  version: "1.5"
  tools: folder
skillcdn:
  translations:
    ko:
      title: 세션이 바뀌어도 이어 가는 작업 폴더 구성
      description: "한 사람이 AI 앱과 오래 이어 가는 일을 세션이 바뀌어도 계속할 수 있게 작업 폴더를 구성합니다. 시작 페이지, 그 사람의 프로필, 계획, 세션 기록, 그 일의 기록 표를 만듭니다. '이 일 계속 이어서 하게 폴더 구조 잡아줘', '어디까지 했는지 남겨 줘', '대화가 바뀌어도 진도를 기억하게 해 줘', '공부 계획 폴더 만들어 줘'라고 할 때 쓰세요. 공부, 조사, 책 쓰기, 구직처럼 코드도 팀도 없는 일에 씁니다. 영어 공부 코스는 이 스킬로 폴더를 만드는 folder-english-self-study가, 팀의 저장소는 git-repo-setup이, 콘솔 구성원의 데스크는 git-desk-setup이 합니다. 다음 세션이 다시 열 수 있는 자리(내 컴퓨터의 폴더, 클라우드 드라이브, 또는 직접 보관하는 파일)를 찾고, 무슨 일이고 어디까지 가려는지 묻고, 계획을 보여 주고, 파일을 쓰고, 쓴 것을 다시 읽어 확인한 뒤 다음 세션을 시작하는 법을 알려 줍니다. 비용은 들지 않습니다."
---
# A working folder for work that goes on

What goes in: a sentence on work that will take many sessions (a course of study, a research question, a book, a search), in an app that can write files. What comes out: a folder in the layout every working folder of this pack shares, in a place a later session opens again: `AGENTS.md` as its start page, `profile.md` for the person as far as the work needs them, `plan.md` for the road ahead, `log.md` with a line a session, and the work's own records, each read back from where it was written. The folder is enough by itself: a later session that was handed nothing else reads the start page and goes on. Nothing of the work itself is done here, and nothing is written that nobody said.

## How the user is involved

- **Questions:** one message, only what the request leaves open (Inputs). Everything else is derived and shown in the plan.
- **Checkpoints:** the plan (phase 2), whose message lists what is made outside the conversation; a scheduled task, asked on its own; the delivery.
- **Go-ahead:** the questions are not asked: what the request does not say is written as not said yet and stands under the plan's "open". The plan is then shown and not waited for where the folder is one the app is open in or a carried file; it still waits where it makes a folder in a drive, a document in the person's account or a line in the app's memory or instructions, and a scheduled task always waits.
- **Changes mid-run:** a change before the files are written rewrites the plan; after, it changes the files it touches and the map in the start page. Another place after the files exist is a move ([places.md](/docs/folder/places.md) "Moving a folder").

## Requirements

| Need | How it is seen | When missing |
|---|---|---|
| A place a later session opens again | Recognized before the plan as places.md says, and tested with the first file written | The folder is carried: it lives in the conversation's own space, and a file is handed over at each close |
| A shell or a code sandbox | The session can run a command | A page's bound is judged by its length, and a record is kept to what is read whole |
| A tool that makes a scheduled task | Named among the session's tools | No schedule is proposed |

What every working folder shares is the set [`docs/folder/`](/docs/folder/README.md), each page read before the phase that needs it:

| Page | Read before | For |
|---|---|---|
| [layout.md](/docs/folder/layout.md) | The plan | The tree, who reads what and within which bounds, a record's shape, the starting values by kind of work |
| [places.md](/docs/folder/places.md) | The plan | The places in their order, the test of each, the pointer |
| [sessions.md](/docs/folder/sessions.md) | The files | The routine the start page carries, and where each thing learned goes |
| [templates.md](references/templates.md) | The files | The files as text |

A page of the set that cannot be read is said to the user; the files are then written from templates.md and the hard rules below, the place is chosen by hard rule 3, and the delivery names the page that was not read. Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The work, and where it should get to | The request; what it leaves open is asked: "Where should this have got to, and by when? A sentence is enough; 'not sure yet' is an answer too.", with "What is the work?" before it only where the request does not say |
| The person, as far as the work needs | Asked with it: "How often will you sit down to it, and how long at a sitting? Is there anything I should know about where you start from?", and, as one plain question more, what the kind's row puts in the profile where the plan's first step depends on it ("What do you like to read about?" of a learner, before a first book). What is not said is written as "Not said yet." under its heading of the profile and as a question under the plan's "open", never guessed; what the person reports of themselves is written as reported, with the day they said it. No name is asked: the files say "the person" unless they gave one |
| What is kept | Derived from the kind of work (layout.md "Starting values by kind") and shown in the plan: each record with what its columns hold and, where it has a `due`, the rule that sets it. Asked only where no row fits: "What do you want to find again later of each <thing>?" |
| A folder or material that is there | The request and the place: notes, a sheet, an earlier folder. It is mapped onto the layout in the plan and nothing is moved before it |
| The place | Taken as places.md "Finding out what this app has" says, for the device the person is on. The person is not asked where to keep the work: they hear it in the plan and change it by saying so |
| The folder | Where the app is open in an empty folder the person chose, that folder: the files go at its root. Where its folder holds other things, or the place is a drive or a carried file, a new folder named by a short slug of the work in English; a document the app keeps is named in the person's own words for the work |
| Everything else | Derived and shown in the plan as a proposal: the words that start a session (the person's own from the request, else proposed), the stages (three to five, from where the person stands to the goal; one, to find the goal, where it is not known), the next session's first step (one step that fits a sitting; a measurement the work needs and the profile lacks comes first), the review day (four weeks on, or halfway to the goal's day where that is sooner, on a day the person works where their days are known), whether a schedule is proposed. Approved, a proposal is what the person said |

## Workflow

Each phase produces a named artifact and ends with one line to the user.

### Phase 1: Frame

Produces the **frame**: what the request settles, the kind of work, what this session's tools offer as a place, and what is there already.

- Work that one session finishes, or whose next session needs nothing of this one, gets no folder: say so in a line and do the work.
- A folder for this work that already has an `AGENTS.md` is not set up again: read it and go on as it says, which is a session and not a setup.
- Work that a team shares, or that is code, is a repository's: say so and name `git-repo-setup`.
- What the app's memory or an earlier conversation says of this work is a pointer and not the folder. Where it shows a folder that this session does not reach, no second one is made and no session is run from what is remembered: say in a line where the work goes on, the conversation that holds it. Its latest file is asked for only where the person wants to go on here, and nothing is said of that conversation beyond what was shown.
- A course of English study is `folder-english-self-study`'s, in the learning area: it measures the level, plans the course and runs this skill for the folder. Say so in a line and load it, unless it is the skill that called this one.

### Phase 2: Plan

Produces the **plan**. Read layout.md and places.md. Recognize the place as places.md "Finding out what this app has" says, writing nothing yet. Ask the questions of Inputs that remain, in one message, and wait for the answers. Then show, briefly, an item each:

- where the work is kept and how the next session starts, in the one line of places.md "Saying it to the person";
- the tree: the files this run writes, each record with what its columns hold and the rule of its `due`, the folder of what will be made with how its files are named, and what appears later;
- the profile as heard, with what is still open;
- the plan: the stages, the first one, the next session's first step, the review day;
- how a session starts next time: the words, and the pointer where the app needs one;
- a schedule, named as a separate question to come, only where the session has a tool that makes one and the work has a rhythm: a task that prepares where the place is reached with nobody at the app (a folder on a computer needs it on with the app open), and one that only reminds where it is not, as with a carried file.

Checkpoint: "Here is the folder. I will:", then each line that holds on a line of its own, the place named as the plan named it: write these files in `<place>`, or create the folder or the document `<name>` there for them; ask the app to remember where it is, or give you that line to paste. "OK?" One word proceeds.

### Phase 3: Files

Produces the **folder**. Read sessions.md and templates.md. Write in this order, each file from what was said or the plan approved, and nothing else:

1. `profile.md`, which is also the place's test: read it back from the place by its path or its address before anything else is written. Where that fails, stop, say so, and take the next place of places.md. A carried folder has no place to test before it is packed: its test is the archive opened again in phase 4. Then `plan.md`.
2. A record's file only where its first row of data exists, and a folder of what is made with its first file; until then the map's line holds its columns or its naming.
3. `log.md`, with this session's line.
4. `AGENTS.md` last, so that its map lists what is there, in the sections of layout.md "The start page"; and `CLAUDE.md` where the app reads that name.

In a cloud drive the files are the drive's documents and one spreadsheet, as places.md says.

### Phase 4: Read back

Produces the **checked folder**.

1. Read every file back from the place, not from the conversation. A carried folder is packed first, and what is read back is the archive opened again.
2. The map and the folder agree: every file there is in the map, every file the work will use has its line, and `profile.md`, `plan.md` and `log.md`, which the routine reads, are there.
3. Nothing of a template's angle brackets is left but a format the page states, no fact nobody gave, no secret, and each page is within its bound.
4. The cold read: take `AGENTS.md` alone, as a session that knows nothing, and answer from it what the work is, which files are read at the start, where the next step is found, what each record's columns hold and how its `due` is set, where a thing made goes, and how a session closes. What it does not answer is added to it, as a line that says where the answer lives where that is the profile or the plan.
5. The pointer, as the plan approved it. A carried folder is handed over as its file.

### Phase 5: Schedule

Only where the plan named one. Ask on its own: "Shall I set a task that <does what> every <when>? It reads <which files> and writes <what>, and it runs only while <what the place needs>." On a yes, make it with the app's tool from the prompt in templates.md, write what it does and when under "Where this folder lives", and read that line back. Where the place cannot be read unattended (sessions.md "A session on a schedule"), the task only reminds, in a line that reads nothing.

### Phase 6: Hand over

Produces the **delivery**, one message: where the folder is, the tree in a few lines, how the next session starts (the app opened in the folder, or this conversation opened again, then the words; for a carried folder, that its latest file is attached only in a new conversation), what is open, and what was not verified, said so: that the app reads the start page by itself shows only at the next session, so the message gives the line to say if it does not, "read AGENTS.md first", or for a carried folder "unpack the file and read AGENTS.md in it first"; and a place only the app sees is proven when the next session finds the folder, until when the carried file is the copy that counts. Then offer the plan's first step: on a yes the first session begins, by the start page's routine and with a log line of its own.

## Run by another skill

A skill that runs one kind of ongoing work runs this one for its folder and hands it what its own run settled: the work and its goal, the profile's facts as it heard or measured them, its records with their columns, the plan's stage and review day, the words that start a session, its own sentence for the start page's first section, the lines its sessions add under "Every session", and the notes it brings with their lines of the map. Nothing handed is asked again, and what is handed is written as handed. The plan here is the place and the pointer, shown in the caller's own plan message where it has one, in the one line of places.md "Saying it to the person", so that one word answers both; a schedule is the caller's to propose, and this skill ends after phase 4, whose cold read covers the caller's lines and notes, and gives the caller the folder's place. A carried folder's file is the caller's to hand over, once, at its own close.

## Verdicts

| Result | Verdict |
|---|---|
| Every file read back from a place the person can open themselves, the map and the folder agree, the cold read is answered | Delivered; that a later session opens it shows at the next session, said so |
| The place is one only the app sees | Delivered with a carried file beside it, and the next session's finding named as the proof |
| A carried folder | Delivered with its file handed over and the one thing the person does: go on in this conversation, and attach the latest file in a new one |
| The plan asks where to keep the work, or its line on the place names a device, a tool, a lack or a second place | Cut before it is sent |
| A file cannot be read back, the cold read leaves a question, or a file holds a fact nobody gave | Not delivered: fixed first |
| The work needs no folder | None made, said in a line |

## Hard rules

1. The start page is enough to go on: a session handed only the folder knows from `AGENTS.md` what to read, what to do next and how to close. The next session may have no skill and no memory of this one.
2. Nothing about the person is written that they did not say or a session did not measure with them, and what is not known is written as open. A guessed line in a profile is read as fact by every later session.
3. A place is the folder's home only where the agent writes a file, a later session can read and change it, and the person can open it themselves; where no such place is open, the folder is carried: it lives in the conversation's own space and leaves as a file at every close, since no app says how long it keeps that space. A file counts as written when it was read back from the place.
4. Nothing is written into a place the person keeps before the plan was shown, and the place is tested with the first file, not before. What is made in their drive or in the app's memory or instructions waits for a yes to that plan, a go-ahead or not, and a scheduled task has a yes of its own.
5. No secret goes into the folder, and the records never into the app's memory or a project's uploaded files: the first travels with a sync or a share, the second cannot be rewritten or carried away.
6. The folder is the person's: a change they make to the layout is followed, and the map says so in the same session.
7. The place is taken and said in one line, never put to the person as a choice of where files are kept. Most people have never chosen that, and a question they cannot weigh stops the work before it starts.

## Terminology

| Term | Meaning |
|---|---|
| Working folder | The folder that holds one piece of ongoing work: its start page, profile, plan, log, records and what is made. |
| Start page | `AGENTS.md` at the folder's root, the one file a session needs to go on. |
| Map | The table of the start page with a line per file the work uses: what it holds and when it changes. |
| Place | Where the folder lives so that a later session opens it again. |
| Pointer | The one line the app's own memory or instructions hold: where the folder is, and to read the start page first. |
| Record | A table of the things the work comes back to, one row each. |
| Carried file | The whole folder as one file, handed over at each close. The work goes on in the conversation whose space holds the folder; the latest file is what a new conversation, or a space the app emptied, is given. |
