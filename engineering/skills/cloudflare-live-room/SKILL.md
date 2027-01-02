---
name: cloudflare-live-room
description: "Builds and runs a live web room: one page where visitors with no account write and the answers of a language model appear for everybody at once, on Cloudflare. Use when the user says \"a live Q&A page for our event\", \"a wall where anyone can ask and an AI answers in front of everyone\", \"a support wall\", \"a chat for our game's lobby\" or \"everyone on the page should see it at the same moment, no sign-up\". An app with accounts and pages of its own is cloudflare-new-app; putting the finished room online is done here by cloudflare-deploy. A Worker, Durable Objects with sleeping WebSockets and KV hold the room; the model runs in a small program outside that connects out to it, so no door is opened to where it runs. Privacy is held by a test that compares two worlds, safety by code rather than by the prompt, and the day's requests, writes and awake time are counted before launch. Everything up to the launch runs on the user's own machine."
license: MIT
compatibility: Needs a shell with Node.js 24 or later, npm and git, and a folder for the project. The launch needs a Cloudflare account; the answers need a model the helper program can call from a machine that stays on. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.0"
  tools: cloudflare
skillcdn:
  translations:
    ko:
      title: 가입 없이 함께 쓰는 실시간 방 만들기
      description: "계정 없이 들어온 사람이 글을 쓰면 언어 모델의 답이 모두의 화면에 동시에 나타나는 한 쪽짜리 실시간 방을 Cloudflare 위에 만들고 운영합니다. 행사에서 쓸 실시간 질문 페이지 만들어 달라, 아무나 물어보면 AI가 모두 앞에서 답하는 벽 만들어 달라, 고객 응원이나 문의가 올라오는 벽, 게임 로비 채팅, 가입 없이 다 같이 보는 화면이 필요하다고 할 때 쓰세요. 계정과 여러 화면이 있는 앱은 cloudflare-new-app이 만들고, 다 만든 방을 올리는 일은 이 스킬이 cloudflare-deploy로 합니다. 방은 Worker, 잠드는 WebSocket을 쓰는 Durable Object, KV가 맡고, 모델은 바깥의 작은 프로그램이 방으로 먼저 연결해 답하므로 그 프로그램이 도는 곳에는 들어오는 문이 없습니다. 개인정보는 두 세계를 견주는 테스트로, 안전은 프롬프트가 아니라 코드로 지키고, 하루의 요청과 쓰기와 깨어 있는 시간을 출시 전에 셉니다. 출시 전까지는 모두 사용자의 컴퓨터에서 돕니다."
---
# Build and run a live room on Cloudflare

What goes in: who the room is for, what answers in it and what that may say, how long a text stays, the country the visitors are in, and a guess of how many come.
What comes out: a project with the page, the Worker, the room and the helper program; tests that prove the order, the privacy and the recovery; the room live at its address with a test room beside it; a health check that wakes a person; and a `RUN.md` that says how it is deployed, swapped, closed and read.

## How the user is involved

- **Questions:** one message at the start, written under "Inputs".
- **Checkpoints:** the plan with its count before any code; the room on the user's own screen, in two windows, before the real model is connected; the launch, whose stops are [cloudflare-deploy](/engineering/skills/cloudflare-deploy/SKILL.md)'s; the opening to the public after the test room has held.
  One short message each, and one word continues.
- **Go-ahead:** when the user says to go ahead alone, the plan and the screen are reported and not waited for.
  A cost, the launch and the opening wait in every mode.
- **Changes mid-run:** a change of look or words re-enters at phase 3, of what is kept or shown to whom at phase 2, since the count, the notice and the twin tests follow from it.

## Requirements

| What | Used for |
|---|---|
| A shell with Node.js 24 or later, npm and git | The project, its tests without a build step, the helper |
| Two browser windows, or two WebSocket clients of a script | The proof: a room is judged by what the second one sees |
| For the answers: a model the helper can call (an HTTP API with its key, a command-line program, a model on the machine), and a machine that stays on | Phase 4; until then a stand-in answers |
| For the launch: a Cloudflare account | Phase 7 |

Without the model or the account the run stops after phase 6 with a room that works on the machine, and says so.
Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The room: who writes, about what; who answers, under what name, from which facts, and what it leaves alone | The request, else asked |
| What answers: a model, or only the visitors to each other | The request, else a model. With none, phase 4 is left out, and a text goes on the wall as soon as the checks in code pass it (room.md "A room without a model") |
| How long a text stays, and whether "deleted" must mean gone that day | Asked |
| The country and the languages of the visitors | Asked: the helpline, the patterns and the notice follow from them |
| Where the page is seen: a link, a frame inside a site or a game, a screen in a hall with everybody on one Wi-Fi | The request, else asked: who may frame it and how reports are counted follow from it |
| The look: the site, the game or the brand it belongs to | The request, else asked |
| The guess: visitors at the same time, for how many hours, texts a day | Asked; without one, 50 for three hours and 200, marked as a guess |
| Who is woken when it stops answering, and where | Asked at the opening |
| Everything else (names, limits, the folder) | Derived and shown in the plan |

The question, each part left out when the request answers it:
"Before I plan the room: who will write in it, and about what?
Who answers, under what name, and where are the facts it may use?
Where will people see it: a link, a frame in your site or game, a screen in a hall? And whose look should it have?
How long should a question stay on the page, and when somebody deletes theirs, must it be gone that day?
Which country are your visitors in, which languages do they write, and about how many are there at once, for how long?"

## Workflow

Platform facts (how long an object remembers, when it sleeps, what a deploy does, where a class is declared, which numbers count) are in [durable-objects.md](/engineering/docs/cloudflare/durable-objects.md): read it before phase 2, and [tool-notes.md](references/tool-notes.md), what went wrong before, with it.

### Phase 1: The room sheet

Produces the **room sheet**, half a page: who writes, who answers, what each of three people sees (the writer, somebody else in the room, somebody who comes later), when a text leaves, what is never shown.
Write those three views as sentences; every later choice is held against them.

### Phase 2: Plan and count

Produces the **plan**: the table of what lives where, the promise of the notice, the count.

1. Give every piece of state one home from durable-objects.md "What an object remembers", and say what a deploy and ten quiet seconds do to it.
   Where a deleted text must be gone that day, the texts go to KV with an expiry; else the object's own storage is simpler, has no small daily write limit, and can be held to a region.
2. Write the **notice** before the code: what is kept, where, for how long, who reads it, that a model answers, and what the model's provider keeps of a text, by its terms of the day.
   Keep only promises that a test, a line of code or those terms hold.
   What the country's law wants beside it (a privacy page, an imprint, an age) is read at the official source that day, and what needs the user's own details is asked; neither is written from memory.
3. Count one day at the guess and at ten times the guess, and how long the last one waits when it is full, by [running.md](references/running.md) "The count", against the numbers of both plans as their pages give them today.
   Say which number runs out first and what a visitor sees then.
4. Choose where the model is called from, by [helper.md](references/helper.md) "Why outside", and read in the model's terms whether they cover answers given to the public.
5. Choose how reports are counted, by [guards.md](references/guards.md) "Reports".

Stop: "<the three views>. Kept: <what, where, how long>. On the free plan <number> runs out first, at about <n> texts a day; <what it costs beyond, or that it fits>.
When it is full, the last one waits <n> minutes.
The model runs <on your machine, which must stay on / inside Cloudflare, with its key there>. OK?"

### Phase 3: The room and its page

Produces a **working room on the machine**, answered by a stand-in that writes three fixed sentences.
Read [room.md](references/room.md) before this phase: the parts, the rows, the messages, the order, joining in the middle, the page, and the code of a room that ran, to start from.
From the code: copy all of it, see its tests and its proof hold before anything is changed, then make it this room: the limits of the plan, the store of the texts, the words, the page.
The helper and the guards are in it already; phases 4 and 5 then are their page read, this room's choices made, and each guard broken once.
From the page alone: the test rig first, then the rows and the one alarm, `ask` with its resend, the snapshot, the pieces of an answer, the page, each with its test.
Then `npm run dev`, the stand-in helper beside it, two windows, and the user looks: "Write something in one window and watch the other.
Is this the room you meant?"

### Phase 4: The helper

Produces the **helper**: a program on a machine that stays on, which connects out to the room, takes one text at a time and sends back an answer in pieces.
Read [helper.md](references/helper.md) before this phase.
Build it with the stand-in first, prove the takeover and the swap, and only then put the real model behind the same function, with the prompt helper.md "The prompt" describes.
Ask it ten ordinary questions of the room, three it must leave alone and three that try to change its orders, and show the user the answers.

### Phase 5: Privacy and safety in code

Produces the **guards** and the **twin tests**.
Read [guards.md](references/guards.md) before this phase.
In this order: the marks, the checks before a text is stored, the card for a person in danger, the model's verdict and the check of what it wrote, reports, the flood counters, the close switch.
Then the twin tests for each thing the room sheet says nobody learns; a guard without a test that fails when it is removed is not finished.

### Phase 6: The proof on the machine

Produces the **proof record**: each line of running.md "The proof", with what was seen.
Two clients, a sleep, a restart in the middle of an answer, a helper killed in the middle of an answer, a swap, a flood, against `wrangler dev` and not the rig, since only the real runtime sleeps and cuts.
A line that fails goes back to its phase.

### Phase 7: Launch

Produces the **live address**, closed for writing, by [cloudflare-deploy](/engineering/skills/cloudflare-deploy/SKILL.md), handed the configuration, the secrets (the helper's key, the mark key and the keeper's key, all generated; `WORDS`, where there is a list) and the domain.
Deploy from a clean tree with the tests first (running.md "Deploying"), and close the writing of the real room at once.
Connect the helper with the stand-in, run the proof in the live test room (`ROOM_URL=<address> node proof/proof.mjs`: the lines that stop nothing), then start it with the real model and ask the test room one question.

### Phase 8: The health check and the opening

Produces the **health check**, **`RUN.md`** and the open room, by running.md "Health", "A change goes live" and "RUN.md".
Ask: "Who should be woken when it stops answering, and where: a mail, a chat, a phone?"
The check runs elsewhere than the helper, and it is proved once by stopping the helper and seeing that person woken.
Then: "The test room answers at <address>, and <person> is woken when it stops.
This closes it at any time: <the command>.
Open the real one now?"

### Verdicts

| Result | Verdict |
|---|---|
| Both clients end with the same items in the same order after every line of the proof, each twin test passes, and removing its guard makes it fail | Accepted |
| An answer starts again from its beginning after a restart or a lost helper, and ends whole | Accepted: that is the design |
| A text is answered twice, lost without a word to its writer, or seen by others before its checks | Redone in phase 3 or 5; the room is not opened |
| A test passes on a second try | Redone: a wait for a condition replaces the guessed pause |

## Hard rules

1. What one visitor receives is made by one function that is given who they are, and nothing reaches a socket by another way.
   A second way out is where a name, a mark or a hidden text leaks.
2. A text is checked by code before it is stored and before the model sees it, and what the model wrote is checked by code before anybody sees it.
   A prompt asks; it does not hold.
3. Nothing lives in a field of an object without a timer beside it or a row it can be made from again, because the object forgets after ten quiet seconds and at every deploy.
   The flood counters are the one exception: losing them loses a minute's count.
4. The helper's model has no tools, no files and no memory of other texts, because strangers write its input.
5. No visitor's words in a log, an address, a health answer or a message to a third party.
   The address of a page is logged by everything between, so a visitor's number travels in a message and never in an address.
6. The Worker goes live before the helper, and both old and new must read what the other says while they overlap.

## Terminology

| Term | Meaning |
|---|---|
| Room | The object that holds the wall and the visitors' sockets; one for each name in a fixed list |
| Line | The object the helper is connected to; it gives out work and passes the pieces to the rooms |
| Helper | The program outside Cloudflare that runs the model and connects out |
| Item | One visitor's text with its answer |
| Piece | One or a few whole sentences of an answer, numbered |
| Notice | The short text on the page that says what is kept, where and for how long, and that a model answers |
| Mark | A one-way value made from a visitor's number and one item, which says "the same browser" for that item and nothing for another |
| Seat | A named place for one helper, `a` or `b`; the second takes the work while the first is away |
| Shape | The number of the message form that the line and the helper share |
| Twin test | A test that runs two worlds that differ only in what must stay hidden, and fails on any difference in what others receive |
| Stand-in | A program in the model's place that answers fixed sentences and, by a word in the text, is slow, silent, wrong or broken |
| Test room | A second room of the same code, with nothing written outside its own object and a small day of its own |
