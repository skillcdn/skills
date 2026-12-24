---
name: html-game-design-pictures
description: "Draws a game's design as pictures a team corrects by pointing: flow and system pictures of labelled boxes, each marked built, decided, open or proposed, the built facts read from the game's own data. Use when a user says \"draw our game's design as pictures\", \"a visual game design document\", \"show what is built and what is still undecided\", \"diagram the game's flow and systems\", \"a plan I can point at instead of a long document\", \"show these three options side by side so I can pick\". The game on one page with its prototype's test plan is web-game-design-document-prototype-test-plan; how the team makes the game is godot-game-production, its art pixellab-game-pixel-art. Draws first the picture a choice needs, options side by side with only their difference marked, and the whole set once the game's core is settled. Sets up a small tool in the repository that draws each page of boxes to a PNG with a Chromium-family browser, and looks at every picture. Nothing is spent."
license: MIT
compatibility: Needs the game's repository or the folder of its design, a shell with Python 3 for the helper, a Chromium-family browser (an installed Chrome, Chromium or Edge) for the PNGs, and a way to look at an image. Without a browser the pages are still built and the user opens them; without Python the page format is enough to write the builder in the repository's own language. Works in any agent that can write files, run a shell and look at an image.
metadata:
  author: skillcdn
  version: "1.3"
  tools: browser
skillcdn:
  translations:
    ko:
      title: 게임 기획을 그림으로 (흐름도와 시스템도, 칸마다 번호와 구현·결정·미정·제안 표시)
      description: "게임 기획을 긴 글 대신 그림 여러 장으로 그립니다. 흐름 그림(플레이 한 번, 플레이 사이, 게임 전체)과 시스템 그림(캐릭터, 장소, 아이템, 규칙)으로 나누고, 칸마다 짧은 번호와 구현·결정·미정·제안 중 하나를 붙여서 번호만 짚어 고칠 수 있게 합니다. '우리 게임 기획을 그림으로 그려줘', '그림으로 된 기획서 만들어줘', '뭐가 구현됐고 뭐가 미정인지 보여줘', '게임 흐름과 시스템을 도식으로 정리해줘', '긴 문서 말고 짚어서 고칠 수 있는 기획서', '이 세 가지 안을 나란히 보여줘'라고 할 때 쓰세요. 핵심 플레이가 아직 바뀌는 동안에는 지금 정할 물음 하나에 그림 한 장(안 두세 개를 나란히, 다른 점만 표시)부터 그리고, 전체 세트는 핵심이 굳은 뒤에 그립니다. 원페이지 기획서와 프로토타입 검증 계획은 web-game-design-document-prototype-test-plan, 팀이 게임을 만드는 방식은 godot-game-production, 픽셀 아트는 pixellab-game-pixel-art입니다. 저장소의 데이터, 아트, 기획 문서를 읽고, 그릴 그림 목록을 정하고, 저장소 안에 작은 도구(그림마다 칸을 적은 페이지 하나, 스타일시트 하나, PNG로 그리는 명령 하나)를 만들고, 한 장을 먼저 그려 모양을 확인한 뒤 나머지를 그립니다. 이미 구현된 숫자는 그릴 때마다 게임 데이터에서 읽으므로 데이터가 바뀌면 다시 그리기만 하면 됩니다. 비용은 들지 않습니다."
---
# A game's design in pictures you can point at

A game that is being made goes in: its repository, with the data its build reads, its art, and whatever says what is planned.
What comes out depends on where the game stands.
While its core still changes, one picture a question that is being decided now: two or three options side by side in the same frame, only their difference marked, for the person to pick from; a set drawn then is thrown away at the next change.
Once the core is settled, a set of pictures, from a handful to a dozen: the flows (how one session goes, what lies between sessions, the player's whole way) and the systems (one for each kind of content and each set of rules, one for the premise and the principles).
A box carries a label such as `D4` in its corner, so that a correction is one line that names it, and a mark that says where it stands: built, decided, open or proposed.
A number that is in the game is read from the game's data each time a picture is drawn, and the art shown is the game's own, so when the data changes the pictures are drawn again and no page is edited.
The pictures are small pages of boxes in a tool folder of the repository, drawn to PNG by one command, with a README on how to redraw and how to change a box.
A design in prose is answered in paragraphs; a picture is read in a minute and corrected with a label.

## How the user is involved

- **Questions:** in one message at the end of phase 1, with the list of pictures, only what the reading leaves open.
  "Who decides the game's design: whose word makes a box decided?"
  "Where is what was decided and is not built yet written down: a design page, a task board, a channel?"
  "Which language are the pictures in?" where the documents do not settle it.
  "Is the core of the game settled, or still changing?" where neither the request nor the documents show it; unanswered, it is taken as still changing.
- **Checkpoints:** the list of pictures; the first picture, for the look, how much a box says and the labels; the delivery.
  A choice picture is its own checkpoint, and it asks one thing: which option.
  People answer in their own words ("the second, but cheaper"); the run finds the label, and no message asks for an answer by label.
- **Go-ahead:** "go ahead alone" asks nothing that has a default and shows the list and the first picture without waiting.
  No box becomes decided on the run's own reading: what no record of the person's word supports is open or proposed.
- **Changes mid-run:** a correction by label is phase 6, at any time.
  A note on the look changes the stylesheet and every picture is drawn again.
  A system or a flow the list lacks re-enters at the list.

## Requirements

| What | Used for |
|---|---|
| The game's repository, or the folder of its design where nothing is built yet | The data the build reads, the art, the documents of the design. With no build, nothing is marked built and the pictures show the design alone. |
| A shell with Python 3 | The helper [`scripts/pictures.py`](scripts/pictures.py): the pages filled from the data, the labels kept, each picture shot. Without it, [pages.md](references/pages.md) "What a builder does" is enough to write one in the repository's own language. |
| A Chromium-family browser (Chrome, Chromium or Edge) | The PNGs, and the findings read back from the laid-out page. Checked before the first message by one empty launch ([headless.md](/docs/browser/headless.md) "The check before the first message"). This skill goes on without one: on macOS WebKit shoots the built pages (pages.md "The draw"); else they are built as HTML for the user to open, and the delivery says that nothing was shot or checked. |
| A way to look at an image | Every picture is looked at before it is shown ([rendering-html.md](/docs/browser/rendering-html.md) "Looking at a render"). |
| Optional: the engine's command line | Art that exists only inside the engine (an atlas, a shape drawn by code), exported to image files first. |

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rules take this form here: the marks keep what the build holds apart from what was decided and from what the run proposes; a built fact is read from its file at the commit the picture names; the open boxes and the proposals are the design's assumptions and questions in writing; and a box keeps the team's own names for things.

## Inputs

| Input | Source |
|---|---|
| The game | The repository the session is in, or the one the request names. Its own agreement (an `AGENTS.md`, a contributing page) is read first and wins on where tools live and what is committed. |
| What is built | The data files the build reads, found by reading how the game loads them, and the art folders. Never the documents, which say what was meant. |
| What is decided, open, proposed | The documents of the design (a design page with its marks, as [web-game-design-document-prototype-test-plan](/product/skills/web-game-design-document-prototype-test-plan/SKILL.md) writes one), a task board's decisions, the notes the request names; else asked. |
| Who decides | The repository's agreement or the request; else asked. Unanswered: the user. |
| The language | The language of the design documents; the labels stay capital letters and digits. |
| The tool folder | Where the repository keeps its tools (`tools/design-pictures/` where it has no such place; beside the design where there is no repository). The pictures go to an output folder that git ignores (`out/design-pictures/`), said in the first message. |
| Everything else | Derived: the list of pictures, the boxes, the labels, the look. |

## Workflow

Each phase produces a named artifact.
What is drawn is in [pictures.md](references/pictures.md), how it is drawn in [pages.md](references/pages.md).

### Phase 1: Read, and list the pictures

Read [pictures.md](references/pictures.md) before this phase.
Produces the **list of pictures**: each with its name, its kind (choice, flow or system), the one question it answers, its label letter, the data files and documents it reads, and about how many boxes it has.
While the core still changes, or where the request is a choice, the list is the choice pictures for what is being decided now and at most the flow inside one session; the rest of the set is named as waiting for the core, not drawn.
The game's scales give the flow pictures, its kinds of content and sets of rules the system pictures.
For every box-to-be, where its truth is settles its mark (pictures.md "The four marks").
The phase ends with one message, which is the first checkpoint.
A choice picture alone waits for no list: it is drawn at once, as phase 2 draws a first picture, and sent with "<The question>? A: <what it is>. B: <what it is>. I would take <one>, because <why>."; phases 3 to 5 wait for a set.

Checkpoint: "I would draw <the game> as <n> pictures.
Flows: <name: its question, one line each>.
Systems: <name: its question>.
Built is read from <the data files>; decided from <the documents>. <What I found in no file and would mark open or proposed, in a line.> <The questions still open.> The tool goes in <folder>, the pictures in <folder>, which git ignores.
OK, or change the list?"

### Phase 2: The tool, and the first picture

Read [pages.md](references/pages.md) before this phase.
Sets up the tool folder (the helper saved there as `pictures.py`, its `init`, then `pictures.json`: the title, the data files by name, the marks' words in the pictures' language) and writes the page of the flow inside one session, which is usually the densest picture.
Draws it with `--small`, clears every finding the draw prints, then looks at the PNG at full size and at the small copy, which is the width a chat shows it at.
Produces the **first picture**.

Checkpoint: the picture itself, attached or by its path, with "This is the look of all <n>.
<The counts by mark.> Say what to change in your own words; the label in a box's corner is there if you want to point. Can you read it at the size you see it, and does a box say about as much as you want?
OK draws the rest."

### Phase 3: The rest of the set

Produces the **set**: a page for each picture of the list, in the list's order, each drawn, cleared of findings and looked at.
A system's members are drawn by a loop over the data, so that a member added to the game appears at the next draw with a label of its own.
A number of the build is an expression over the data, never a typed digit; a claim in words that the data could contradict is wrapped in `holds`; a member whose art the game lacks gets an empty frame that says so.
A picture past about twenty-five boxes is split along a line the game itself draws, and the list says so.
After the last page the whole set is drawn once more, so that every picture is of the same data.

### Phase 4: The README, and the repository

Produces the tool's **README** from [README.example.md](assets/README.example.md): the pictures and their questions, how to draw, how to change a box, the marks, what a draw does not refresh.
Where the folder is a repository, the output folder goes into its ignore file, and where the repository has a check that runs before a commit or in its pipeline, the helper's `check` is proposed as a step of it: it needs no browser and fails on the day a change of data breaks a picture's sentence.
The step is added, and the tool folder committed, on the person's word: the repository and its history are theirs.

### Phase 5: Deliver

Produces the **delivery**, in one message: the pictures with their paths, attached where the host can; the counts by mark over the set, as the last draw printed them, with the marked lines inside boxes it counted apart; the open boxes by label, as the questions the person can now answer one by one;
the proposals by label, each waiting for a yes; where the build and a recorded decision differ, by label; the facts a draw does not refresh; the command that draws again; what was not verified (a picture not looked at at reading size, art not exported, a document not found, no browser, or WebKit's draw).

### Phase 6: A correction, or a change

Entered on its own, whenever someone names a label or the game moves.
Reads the tool's README and `labels.tsv` first.
Produces the changed pictures: the box found by its label, its words or its mark changed as pictures.md "Corrections" says, the picture drawn again, looked at and shown, with one line a label saying what it said and what it says now.
A change of data or art alone is a draw and a look, and whatever the draw stops on or reports is fixed in its page.

## Verdicts

Read before each checkpoint and before the delivery.

| Result | Verdict |
|---|---|
| A number of the build typed into a page | Replaced by an expression over the data; where no file holds it, listed under what a draw does not refresh |
| A box marked decided with no record of the person's word | Marked proposed, or open where it is a question |
| The build and a recorded decision differ | The box shows the build's value, built, and a `wanted` line with the decided one; said in the delivery, changed in the game by nobody here |
| A box with no label or no mark, or a label on two boxes | The build stops; fixed before anything is drawn |
| A label taken from a box that went and given to another | Never: the old label is retired and the new box takes the next number |
| The draw prints a finding (text that spills, boxes that overlap, an arrow or its words across a box, art that did not load) | Fixed in the page and drawn again until it prints none |
| A box that needs a paragraph | Cut to its name, its numbers and one line; the reason stays in the design documents |
| A picture that cannot be read in its small copy | Split in two, or its boxes cut; never smaller type |
| Art the game does not have yet | An empty frame that says so; nothing is drawn to fill in for it. In a choice picture about a look, a picture the person or the art's maker supplied is shown, framed and tagged as temporary |
| A full set asked for while the core still changes | The choice pictures and one flow are drawn; the rest is listed as waiting, and the person may still say to draw it |
| A choice picture whose options differ in more than the thing being chosen | Redrawn on one example, the same in every option, with what does not change said in a line |
| A picture drawn and not looked at | Not delivered |
| A system the data holds and no picture shows | Added to the list, or named in the delivery as left out and why |

## Hard rules

1. A fact of the build is read from the game's data and art when a picture is drawn, and is not written into a page by hand: a number written by hand is right on its day, and nobody can tell when that ended.
2. Every box has a label and a mark, and a label means one box for good.
   People correct by label, in messages that are read weeks later; a label that moved makes every old message point at the wrong box.
3. Decided is the word of the person who decides, with a record.
   The run marks nothing decided on its own reading, and built does not mean agreed.
4. No picture is shown that was not looked at as last drawn, at full size and at reading size.
5. A picture is corrected in its page and drawn again.
   A PNG is never edited and never committed: it is output, drawn from the commit it names.
6. The run shows the game's own art or an empty frame, and makes no art; a temporary picture someone supplied for a choice is shown tagged as temporary.
7. The run changes the pictures and their tool.
   A box that is built changes when the game does: that is a task for whoever makes the game, and the picture follows at the next draw.

## Terminology

| Term | Meaning |
|---|---|
| Picture | One PNG, drawn from one page: a choice, a flow or a system |
| Choice picture | Two or three options for one question, side by side on the same example, only what differs marked |
| Page | A file of `pages/` in the tool folder, written by hand (header lines, boxes, arrows), from which one picture is drawn |
| Box | One thing of the design: a step, a member of a system, a rule, a question |
| Label | A letter or two for the picture and a number (`D4`), unique over the set, never given to another box |
| Mark | Built, decided, open or proposed: where a box's truth is today |
| Empty frame | What a box shows where the game has no art for it yet |
| Finding | What a draw reports that a reader would trip over |
| Ledger | `labels.tsv`: every label ever given, with its page, its mark and whether it is retired |
| Tool folder | The folder that holds the pages, the stylesheet, `pictures.json`, the ledger, the README and the helper |
