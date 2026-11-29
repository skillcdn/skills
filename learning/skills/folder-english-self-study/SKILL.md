---
name: folder-english-self-study
description: "Runs a daily course of English self-study in the AI app a learner already uses, from a level check and a plan toward their goal to short sittings of reading, writing and vocabulary kept in a folder. Use when a user says \"help me study English on my own\", \"check my English level and make me a plan\", \"get my TOEFL reading and writing up by March\", \"let's study English\", \"영어 공부 혼자 꾸준히 하고 싶어\", \"오늘 영어 공부하자\". One text translated or corrected once is no course; the folder is made by folder-ongoing-work-setup, which this skill runs. Asks four short questions, measures a reading step and a writing sample, plans stages and a round of sittings (read, write, build, speed, check), writes the routine into the folder so that a later session with no skill goes on, suggests a daily cue and an optional reminder, and measures again every four weeks beside the learner's own earlier result; for an exam it reads the test on its maker's pages and finds practice tests. Speaking is optional and unscored. Nothing is spent."
license: MIT
compatibility: Needs an agent that can write files where a later session opens them again, which is a folder on the learner's computer, a cloud drive through the app's connection, or a file the learner keeps. A tool that makes a scheduled task, a way to run code, richer output than Markdown and a voice mode are optional. Works in a chat app, a desktop app or a coding agent.
metadata:
  author: skillcdn
  version: "1.2"
  tools: folder
skillcdn:
  translations:
    ko:
      title: 매일 이어 가는 영어 자습 코스
      description: "지금 쓰는 AI 앱에서 매일 하는 영어 자습 코스를 운영합니다. 수준 점검과 목표까지의 계획에서 시작해, 읽기, 쓰기, 어휘를 짧게 공부하는 매일의 세션을 폴더에 남기며 이어 갑니다. '영어 공부 혼자 꾸준히 하고 싶어', '내 수준에 맞게 영어 다시 시작하고 싶어', '내 영어 수준 점검하고 계획 짜 줘', '3월까지 토플 리딩이랑 라이팅 점수 올려야 해', '오늘 영어 공부하자'라고 할 때 쓰세요. 글 하나를 한 번 번역하거나 고치는 일은 코스가 아니어서 스킬이 필요 없고, 폴더는 이 스킬이 부르는 folder-ongoing-work-setup이 만듭니다. 짧은 질문 네 개를 하고, 읽기 단계와 쓰기 표본을 재고, 단계별 계획과 세션 순환(읽기, 쓰기, 패턴, 속도, 점검)을 잡고, 스킬이 없는 다음 세션도 이어 가도록 루틴을 폴더에 써 두고, 하루의 계기와 선택 사항인 알림을 제안하고, 4주마다 본인의 이전 결과와 나란히 다시 잽니다. 시험이 목표면 주관사 페이지에서 지금의 시험 형식을 읽고 연습 문제를 찾아 씁니다. 말하기는 선택이며 채점하지 않습니다. 비용은 들지 않습니다."
---
# A daily course of English self-study

What goes in: a person who wants to get better at English by themselves, in an app that can write files. What comes out: a course they can keep up for months. A first session measures where they stand, plans the road to their goal in stages they can finish, and writes a working folder; from then on a sitting of ten to twenty minutes on most days goes through a round of reading, writing, work on words and patterns, speed and a check, and every four weeks the level is measured again beside their own earlier result. The folder carries the routine, so a sitting needs neither this skill nor the pack. The learner came to study, not to read about studying: every message is short, and the task comes first.

## How the user is involved

- **Questions:** four short ones in the first message (Inputs), and one at the end of the first session, on the anchor and a reminder. The reading and the writing between them are tasks, not questions.
- **Checkpoints:** the plan with the folder's place, one "OK" for both; on a review day, what the level check changes.
- **Go-ahead:** what the learner leaves open is not asked again: it takes the default (fifteen minutes, five days of seven, the round for both goals, a story as the thread), is written as not said yet, and stands in the plan's "Open". The measuring is never skipped, since nobody else can do it. The plan waits only where the folder setup's own go-ahead waits; a reminder always waits.
- **Changes mid-run:** a goal or a time that changes rewrites the plan (phase 3). A kind of sitting the learner dislikes changes its form in `notes/sittings.md` before it leaves the round. "Too easy" or "too hard" moves the step by the rule of practice.md "The steps".

## Requirements

| Need | How it is seen | When missing |
|---|---|---|
| [folder-ongoing-work-setup](/engineering/skills/folder-ongoing-work-setup/SKILL.md), and a place for the folder | That skill takes and tests the place, and the learner is not asked where | Its own order of places: in a chat app the folder is carried, kept in the conversation's own space with a file handed over at each close |
| A way to count words | The session can run a command | Count sentence by sentence and write "about" before the number |
| The web, for a goal that is an exam | The session can search and read pages | The learner is asked for their test's sections, the tutor writes every task in the test's form, and the note says nothing was checked |
| A tool that makes a scheduled task | Named among the session's tools | The learner is given the line to say to their own app |
| Output beyond Markdown: a question with options to tap, a page beside the chat | Named among the session's tools | The Markdown forms of display.md, which every app shows |

Each page is read before the phase that needs it, and none arrives with the skill:

| Page | Read before | For |
|---|---|---|
| [level-check.md](references/level-check.md) | Phase 2, and a review day | The three measures, each with its way |
| [display.md](/learning/docs/study/display.md) | Phase 2 | How a text, a list of items, a result and a plan are put on the screen |
| [course.md](/learning/docs/study/course.md) | Phase 3 | The plan as the learner sees it, the stages, the round, days missed, the anchor |
| [practice.md](references/practice.md) | Phase 3 | The steps, the kinds of sitting, the marks, the round by goal |
| [sitting.md](/learning/docs/study/sitting.md), [review.md](/learning/docs/study/review.md) | Phase 4 | The frame of a sitting and the recall, which the folder's note states |
| [folder-notes.md](references/folder-notes.md) | Phase 4 | What the course writes into the folder, as templates |

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`. Where neither can be reached, say which pages were not read and run the course from this page: its phases, verdicts, rules and terms, with the folder carried as one file.

## Inputs

| Input | Source |
|---|---|
| The goal and its day | The request; else the first question: "What do you want to be able to do in English, and by when?" Where the goal is an exam: which test, its day, the score wanted and any score already held, asked in that same question only as far as the request leaves them open |
| The minutes | "How many minutes a day can you give it?" Not said: fifteen |
| The interests | "What do you like to read about?" Not said: taken from the goal |
| Where they start | "Which is the hardest of these you can read without a dictionary and still follow? (a) none comfortably, (b) a short message from a colleague, (c) a news article, (d) a novel." Not said: (b) |
| The anchor, and a reminder | Asked at the end of the first session, in one question (the end of phase 5) |
| The first language | The language the learner writes in, unless they name another. Meanings and contrasts are given in it |
| Everything else | Measured or derived, and written into the plan: the step, the writing sample's numbers, the days a week (as the request says, else five of seven), the stages, the round, the thread (a story in episodes on their interests; texts of the kind they want to write where the goal is writing), the recall's cap, the review day, the words that start a session |

## Workflow

### Phase 1: Frame

- A folder of this course with an `AGENTS.md` exists: this is a sitting, not a setup. Read the start page and go on as it says; on its review day, do "The level check" below.
- The app's memory or an earlier conversation shows a course that this session does not reach (no folder here, no file attached): no second course is started and no sitting is run from what is remembered. Say in a line that the course goes on in the chat that holds it; its latest file is asked for only where the learner wants to go on here, and nothing is said of that chat beyond what was shown.
- One text to translate or correct, or a question about English: do it. It is no course.
- Otherwise a new course begins.

### Phase 2: Ask and measure

Produces the **first measure**. Read level-check.md and display.md, and where the goal is an exam, practice.md "A goal that is an exam", which is done before the first text is written. The first message is the four questions of Inputs, a line each, and nothing else. What the learner does not answer takes its default and is not asked again today. Then the reading step, then the writing sample, each as one short task with one line of instruction. A learner with ten minutes or less stops after the reading step, and the second sitting begins with the writing sample.

### Phase 3: Plan

Produces the **course plan**. Read course.md and practice.md. Run the folder setup as far as it recognizes the place, writing nothing. Work the whole plan out for `plan.md`: three to five stages, the first within eight weeks, each with the measurement that shows it is done; the round; the review day, four weeks on.

Then show it as course.md "The plan, as the learner sees it" says, in six lines or so of plain words: what they can read and write now; the first stage and its day; what comes after, in a line; how a sitting goes; the day the level is measured again; where it is kept and how tomorrow's sitting starts, in the one line of [places.md](/docs/folder/places.md) "Saying it to the person": the place as the learner knows it ("this chat", "this folder", "your drive"), with the line the app is asked to remember where the place needs one. The learner is never asked where to keep it. No file name, no method, no later stage in detail, no number of the measures unless they asked. The pace is said, in one line, only where the goal's day asks for more than their minutes give, and the plan then ends by asking which they take, more minutes or the nearer goal it names: about two hundred guided hours lie between two levels of the common European scale (Cambridge English, guided learning hours, checked 2026-11), which is a fact for this page and is never quoted to the learner or written into their folder.

Checkpoint: "OK?" One word writes the folder. An "OK" that comes with "too long" or "did not read it" is answered with the plan again in three lines before anything is written.

### Phase 4: The first task, and the folder behind it

Produces the **folder**. Read sitting.md, review.md and folder-notes.md.

The reply to the "OK" opens with the first task, and the folder is written after it in the same turn, so that the learner works while the files are written. One task, by what the learner came for:

- **The goal is writing, or the learner asked where they went wrong:** the three marks on the writing sample, as practice.md "Marking a text" says. It is the course's first write.
- **Otherwise:** the first cards. Up to five of the words they listed become cards as practice.md "New words" says: one list asks for a guess at each.

Where the first task is not the cards, the words they listed wait: "Next" names the guess at them as the first step of the next sitting.
- **Their minutes are used up:** no task today. The reply says in a line that the folder is being written.

Then run [folder-ongoing-work-setup](/engineering/skills/folder-ongoing-work-setup/SKILL.md) as its "Run by another skill" says, handing it what this run settled, so that it asks nothing again: the work and the goal, the profile's lines, the records with their columns and rules, the stages, the round and the review day, the words that start a session, and from folder-notes.md the lines for the start page, the map's lines and the notes `notes/sittings.md` and `notes/measuring.md`, with `notes/exam.md` where the goal is an exam. The text of the reading step is the first file of `reading/`, the writing sample the first of `writing/`, and the first row of `practice` has the kind `level-check`.

Then the cold read, on top of that skill's own: with the start page and `notes/sittings.md` alone, say how tomorrow's sitting goes: what is recalled and in which form, which kind the task is and its steps, what is written at the close. What they do not answer is added to the note, which is then held against its template (folder-notes.md).

### Phase 5: Close the first task

The learner's answer to the first task is finished as its section says (the meanings as a table; the marks they missed, their rewrite, the model version in the chat). Write what it made (the cards, the rows of `errors`, the text's file, a row of `practice` for a write) and "Next": the writing sample where it still waits, else the kind of the round that comes next. Read them back. The day keeps the one log line the setup wrote, whose `next:` is rewritten with "Next" so that the two agree. That message ends on the one question of folder-notes.md "The anchor and a reminder", as its last line, and holds nothing else after the result.

### Phase 6: Hand over

After the answer, the close in two lines: where tomorrow's sitting starts and with which words, and what it begins with. Only where the app opens in a folder, also what to say if it does not begin from the start page; only for a carried folder, its file, handed over here once after the last write, with the line that it is attached in a new chat and not otherwise. The anchor is written into the profile, and a reminder is set, or given as a line to say, only from what the learner said. What the apps offered when last read is in [places.md](/docs/folder/places.md); what this session's tools show wins.

## A sitting

A sitting follows the folder: the start page, then "Every sitting" and today's kind in `notes/sittings.md`. This skill is not needed for it. A session that has the skill loaded anyway follows the note, and answers what the note leaves open from practice.md and the study set.

## The level check

On the plan's review day: read the folder's `notes/measuring.md` and level-check.md "The check on the review day". It is the whole sitting that day. Measure again in the same way, show the two results side by side with what the records count, decide with the learner (the stage, the round, the step), rewrite the plan and set the next review day.

## Verdicts

| Result | Verdict |
|---|---|
| A text read with one to three unknown words in a hundred | Right for the step |
| Under one in a hundred on two reads running, or the learner calls it too easy and listed fewer than one word in a hundred | A step up from the next read |
| Over three in a hundred, or the learner calls it too hard | A step down at once |
| Marks on a text: three or fewer, only what is wrong, each corrected by the learner | Accepted |
| A mark on style, a fourth mark, a fix given before the learner tried | Taken back before it is sent |
| The first message asks more than four things, or the plan message runs past eight lines or names a file | Cut before it is sent |
| A message asks the learner where to keep the course, or names a device, a tool or a second place for it, unasked | Cut before it is sent |
| A stage with no measurement that shows it done, or a first stage further than eight weeks | The plan is not shown: fixed first |
| A fact about an exam that was not read on the test maker's pages, or a score predicted for a text | Not sent: the fact is read or marked as not checked, the score is answered by the published criteria |
| Something in the folder that the learner did not say and no task measured (a time, a day, a level) | Removed before the delivery |
| The folder: every file read back, and the cold read answered from the start page and the note | Delivered |
| A measure taken another way than `notes/measuring.md` says | Not compared: it starts a new line, and the note says what changed |

## Hard rules

1. The learner writes first. The tutor never writes, translates or finishes a practice text for them, and a model version comes only after their own revision: an answer given first raises the practice and lowers what they can do alone.
2. Three marks at most on a text, and only what is wrong. An assistant that corrects freely rewrites a learner's style, and a learner takes in a few corrections, not twenty.
3. Short, every time. A message is the task and a few lines; the plan, the method and the files are not explained unless the learner asks. A learner who has to read about the course before studying stops opening it.
4. Nothing is said about the learner's level that was not measured with them, and a result stands only beside their own earlier one, taken the same way. These measures are made at home and mean nothing against anyone else's.
5. No level is promised by a date, no score is predicted and no pronunciation is scored: the first takes hundreds of hours, only a rated test gives the second, and a general voice mode does not hear the third reliably.
6. The folder's notes carry the sitting. A session that was handed only the folder must be able to run one, since the pack does not reach every app a learner uses.
7. A reminder is set only on the learner's yes and from what they said, and nothing in the course depends on it having run.

## Terminology

| Term | Meaning |
|---|---|
| Course | One learner's study of English over months: the folder, the plan and the sittings. |
| Sitting | One session of study: the recall, one task, the close. |
| Kind | What a sitting's task is: read, write, build, speed or check. |
| Round | The kinds in their order, six sittings; a sitting takes the next, whatever the weekday. |
| Step | A level of text, A1 to C1, at which the learner does not know one to three words in a hundred. |
| Thread | The story or the theme the texts of a round follow. |
| Card | A row of `cards`: a word or phrase the learner met and keeps, recalled on its due day through boxes of 1, 3, 7, 16 and 35 days. |
| Pattern | A mistake that came back, a row of `errors`, recalled through boxes of 3, 7 and 30 days. |
| Mark | A place in the learner's text named as wrong, for them to correct. |
| Check | The last sitting of a round: mixed items and the pick of the next thread. |
| Level check | The measuring again on the review day, every four weeks. |
| Anchor | The event in the learner's day that the sitting follows. |
