---
name: web-game-design-document-prototype-test-plan
description: "Writes a one-page game design document and a prototype test plan for an indie game before production: what the prototype must show, how each thing is measured, and the pass marks. Use when a user says \"write a one-page game design document for our idea\", \"a GDD for this game\", \"what should our prototype prove\", \"a playtest plan with pass marks\", \"go or no-go criteria for the prototype\". The design of a game already being built, drawn as pictures, is html-game-design-pictures; how a team makes the game week by week is godot-game-production; whether a genre sells on a store is web-store-release-count. Reads what the person has said, opens the nearest games on the store, writes the page with every line marked decided, proposed or open, and a test plan of stages that each close a question, its pass marks fixed before a build is seen, with the rule for going on, fixing or stopping. Nothing is spent."
license: MIT
compatibility: Needs a web search tool and a way to read a page in full (a fetch tool or a browser the agent drives) for the nearest games and any benchmark a pass mark cites, and a file tool for the pages. Without search the user names the nearest games. Works in any agent that can search the web and write files.
metadata:
  author: skillcdn
  version: "1.1"
  tools: web
skillcdn:
  translations:
    ko:
      title: 게임 원페이지 기획서와 프로토타입 검증 계획 (무엇을, 어떻게 재고, 통과 기준은 어디인지)
      description: "제작에 들어가기 전의 인디 게임 아이디어로 원페이지 기획서(GDD)와 프로토타입 검증 계획을 씁니다. 프로토타입이 무엇을 보여야 하는지, 각각을 어떻게 재는지, 통과 기준이 어디인지 담습니다. '우리 게임 원페이지 기획서 써줘', '이 게임 GDD 만들어줘', '프로토타입에서 뭘 확인해야 해?', '통과 기준이 있는 플레이테스트 계획 짜줘', '프로토타입을 계속할지 말지 기준 잡아줘'라고 할 때 쓰세요. 이미 만들고 있는 게임의 기획을 그림으로 그리는 일은 html-game-design-pictures, 팀이 게임을 주 단위로 만드는 방식은 godot-game-production, 그 장르가 상점에서 팔리는지는 web-store-release-count입니다. 지금까지 나온 이야기를 읽고, 상점에서 가장 가까운 게임들을 열어 보고, 줄마다 결정·제안·미정을 표시한 한 페이지를 쓰고, 단계마다 확인할 질문이 있는 검증 계획을 씁니다. 통과 기준과 진행·수정·중단의 규칙은 빌드를 보기 전에 정합니다. 비용은 들지 않습니다."
---
# A game on one page, and what its prototype must show

An idea for a game goes in, as a few lines, a conversation or a folder of notes, and three files come out.
The page (`one-page.md`) holds the hook line, the opening scene, the loop with its lengths, the rules a first session needs, the scope by counts, what the game will not do, the nearest games and the risks, each line with a code to point at and a mark: decided by the person, proposed by the run, open, or, once a build was played, built.
The test plan (`prototype-tests.md`) holds the prototype's stages, each a build that closes a named question, the rows that test the risks, what follows a miss, and the rule for going on, fixing or stopping.
The notes (`notes.md`) hold what both rest on.

## How the user is involved

- **Questions:** in one message at the end of phase 1, only what the reading leaves open; the run waits for the answers once. "What is the game in a few lines: what does the player do, on what, and what should a stranger notice in its first seconds?" where there is no idea yet. "Who decides what the game is, and who will play each build and say whether it is good: you, or someone else?"
  "How long do you give the prototype before you decide whether to go on (weeks, and hours a week), and who builds it?" "How many people who have not seen the game could try it, friends and strangers apart?" And, where the idea does not show it: "Could a round be played out with no screen, on paper or by a program, as a card game's can? 'Don't know' is an answer."
- **Checkpoints:** the page, with the nearest games and the proposals that wait for a yes; the test plan, whose pass marks and rule are the person's commitment; the delivery.
- **Go-ahead:** "go ahead alone" asks nothing that has a default, shows the page and the plan and waits for neither. Every proposal stays proposed and the plan says its pass marks are not agreed.
- **Changes mid-run:** a change to the hook, the scene or the loop re-enters at the page, edited in place, and the plan's rows are derived again from its risks. A change of the means (fewer weeks, no players) re-enters at the plan. Any other change given at a checkpoint is made, said at the top of the next message, and the run goes on. A word after a build was seen is phase 6.

## Requirements

| What | Used for |
|---|---|
| A web search tool | Finding the nearest games on the store the game will sell in, and a public benchmark a market row cites. Recognize it by its action: a query in, titles and links out. |
| A way to read a page in full: a browser the agent drives, or a tool that returns the page's own text and not a summary of it | Each nearest game's store page, and a benchmark at its source. [reading-pages.md](/docs/browser/reading-pages.md) says which tool reads what, and what to do at a wall. |
| A file tool | The three files. Without one, the page and the plan go in the reply, the notes summarized under them. |
| Optional: a shell, or any calculator | The chance that a pass mark is met by luck; worked by hand otherwise. |
| Optional: the game's folder, repository or team pages | What has been said and decided so far. |

Without search, say so and ask for the nearest games by name or link; the page then says who named them and which pages were not opened.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rules take this form here: the marks keep what the person said apart from what the run proposes; what was read about another game stands with its address and the day it was read; the proposals and the open questions are the page's assumptions in writing; and the hook line and the opening scene keep the person's own words where they gave them.

## Inputs

| Input | Source |
|---|---|
| The idea | The request, and whatever it names or the session is in: a folder of notes, a repository's documents, the team's pages, an earlier design page. Read whole before anything is asked. With no idea at all, asked (above). |
| Who decides, and who plays | The request or what was read; else asked. Unanswered: the user decides and plays every build. People are written by name where one is known, else by role ("the user", "the partner"). |
| The means | The weeks and the hours a week the prototype has before it is judged, who builds it, the people outside the team within reach, whether the rules can run with no screen. A time the request gives without saying what it is for is taken as the prototype's, proposed. Unanswered: four weeks (proposed), the hours a week (open, the plan sized on a number the run assumes and says), the builders the request names, nobody outside, no simulator and "not known" whether the rules could run with no screen, each written on the plan as an assumption. |
| The store | The request; else the store where most games of the idea's platform and kind are sold, the platform a personal computer where none is said, both named in the first message as assumptions. |
| The working title | The person's; else two or three words the run proposes, marked proposed. |
| Where the files go | The place the user names; else `<working title>-design/` in the working folder, or in a scratch folder when the working folder is a checkout of something else. Said in the first message. |
| Everything else | Derived, and marked as the run's own: the rest of the page, and the plan's stages, rows, pass marks and rule. |

## Workflow

Each phase produces a named artifact in the files' folder.
The shapes of the three files are in [pages.example.md](assets/pages.example.md).

### Phase 1: Frame

Produces the **frame**, the first section of `notes.md`, by reading alone: every statement the person has made about the game, in their words, with where and when it was said (the request counts, as "the request, <day>"); which parts of the page nobody has spoken to yet;
the means; the store; and the **working sentence**, the game as the run reads it: what the player does (its verb), on what (its object), and what makes that this game (its twist: the limit, the tool or the consequence no near game has).
A line of an earlier design page counts as decided only where the person's own word stands behind it and nothing later replaced it.
Then one message: "I read the game as: <the working sentence>.
Say so if not.", the questions still open, the store and the working title taken, and where the files will go.
The run waits for the answers, which go under "Questions asked and answered" in the notes; on a go-ahead each takes its default from Inputs.

### Phase 2: Nearest games

Read [page-parts.md](references/page-parts.md) "Finding the nearest games" before this phase.
Produces the **nearest games**, the second section of `notes.md`: three to five games whose store pages were opened, found by the words of the working sentence as well as by tags, each written as that section says, with its address and the day read.
A game whose own sentence has the working sentence's verb, object and twist is a **twin**: it is named first at the page's checkpoint, never left for the person to find.
They are said at the page's checkpoint.

### Phase 3: The page

Read [page-parts.md](references/page-parts.md) whole before this phase, and for its sentences [sentences.md](/docs/writing/sentences.md) and [facts.md](/docs/writing/facts.md) of the pack's writing set; this skill's forms win.
Produces **`one-page.md`**, in the person's language, part by part as page-parts.md orders them, each part held to its test there and the page to its size, its lines carrying their codes and marks.
What the person did not say is proposed or left open by page-parts.md "Propose or leave open", the reason of each proposal in `notes.md`; the run invents no decision.
Where the idea leaves the scene or the loop open, the page proposes one and the checkpoint names one alternative.
The risks' rows, and the stage each rule marked "later" comes back at, stay blank until phase 4.

Checkpoint: "Here is <working title> on one page: <path>.
From your own words: <what, in a line>.
Proposed by me, each waiting for your yes: <one line each, the most consequential first>.
Open, yours to answer: <questions, those that block the first build first>.
Nearest games: <names, and what ours shows that they do not>. <The twin and what it means, where there is one.> Change anything by its code ("R2: three, not four"), accept by code or with "yes to all", or answer what you can.
A plain OK goes on to what the prototype must show and leaves the proposals proposed."

### Phase 4: The test plan

Read [test-plan.md](references/test-plan.md) before this phase.
Produces **`prototype-tests.md`**, from the page's risks and the means:

1. **Stages**: the builds in the order they will be seen, the most dangerous question first, each with its week, what is seen, the question it closes, who judges and how it is shown.
2. **Rows**: for each risk, at the stage that tests it, either a look (who plays, the question they are asked, and the answers that count as a pass and as a miss) or a measure (its way, its pass mark, how often luck passes it), each with what a miss leads to. A risk with no row goes under "Not tested in this prototype" with what would make it testable.
   Rows for the market are written only where the person asks for them, and stand outside the rule.
3. **What measuring needs**: what must be built into the build or arranged, each a task with its owner and the stage it must be ready for.
4. **The rule**: which rows must pass, and what result means go on, fix and test once more, or change direction or stop.
5. **The record**: an empty table, a line a stage.

Then the page is completed from the plan: each risk ends with its row or "not tested", each rule marked "later" with its stage, and a number a pass mark needed that the page lacked is added as proposed.
The page is held to its size once more.

Checkpoint: "The prototype answers <n> questions in <k> stages over <weeks>. <Stage: what is seen, the question it closes, one line each.> Counted against a pass mark: <row: pass mark, its floor, and what a miss leads to>.
Judged by a look: <row: who answers what>.
Not tested: <risks, why, and what would make each testable>.
Measuring needs: <tasks and people>.
Assumed: <what you did not say>.
Added to the page: <lines, by code>.
It goes on if <...>, is fixed and tested once more if <...>, and changes direction or stops if <...>.
The pass marks, the looks' answers, the page's numbers they count and the rule are fixed from your OK, before the first build is seen.
OK, or change one?"

### Phase 5: Deliver

Produces the **delivery**, in one message: the three files with their paths; how many of the page's lines are decided, proposed and open, with the open questions that block the first stage; the stages and the week of the first look; the tasks for people; where the pass marks are not agreed, that nothing will be scored until the person's OK, which must come before the first build is seen;
what was not verified (a game named and not opened, a benchmark not read, a pass mark that is the run's own judgment, a page over its size);
and that, for a game built in Godot in a repository, [godot-game-production](/engineering/skills/godot-game-production/SKILL.md) sets up its production from the page and takes the plan's stages as what its weeks end with, and that once the game has data and art, [html-game-design-pictures](/product/skills/html-game-design-pictures/SKILL.md) draws its design with the same marks.
Files the run saved only to read them (a store page, a screenshot) are removed first: the notes carry what was read.

### Phase 6: A build was seen

Entered on its own, when a stage's build was played or its numbers came in.
Reads the three files from the folder the delivery named, or asks where they are.
Read [test-plan.md](references/test-plan.md) "After a look" before this phase.
Produces the **record** and the changed page: the stage's line of the record; each of the stage's rows set against its pass mark or its look's answers as written, a look's question asked in its own words where the report does not answer it; the rule applied; the page's marks moved, and what the look overturned rewritten the same day.
A pass mark is never moved after its result is known: a changed one is a new row with its date and its reason.
A result that came before the pass marks were agreed is recorded as seen and scored against nothing.

## Verdicts

Read before each checkpoint.

| Result | Verdict |
|---|---|
| A hook line that names a genre and no action | Redo: what the player does and what happens because of it |
| A scene whose lines lean on words the screen would have to print | Redo the scene; where it cannot be told without players, "is it read without words" is the first stage's question |
| More rules than a first session can hold (page-parts.md "Rules of the first session") | The rest proposed as "later", and the cut named at the checkpoint |
| A choice whose best answer is always the same | Left open as the question "when is the other option right?" |
| A session with no guaranteed end | An end rule proposed |
| Nearest games counted by tags and not opened, or fewer than three that could be opened | Open the pages; where fewer can be had, the page says how many were opened and adds none to fill the list |
| A twin | Said first; a hook proposed that leads with what that game lacks; the person decides whether to go on |
| A mark of decided with no word of the person behind it | Marked proposed |
| A page over its size | Cut in the order of page-parts.md "One page" |
| A row that any build would pass | Redo the pass mark, or cut the row |
| A pass mark on so few people that luck passes it one time in five or more | More people, a higher pass mark, or the row becomes a look |
| A must-pass question the means cannot test | Under "Not tested", and said at the checkpoint as what this prototype cannot tell |
| A row with no action on a miss | The action written, or the row cut |
| More rows than the stages can carry (test-plan.md "How many rows") | Ranked by risk and cut |

## Hard rules

1. Nothing is written as the person's decision that the person did not say. Everything on the page is decided (who, when), proposed or open: a team builds from this page, and a proposal read as a decision is built before anyone agreed to it.
2. Pass marks, a look's answers and the rule are written before a build is seen and are not moved after. A pass mark set once the result is known measures the wish to go on.
3. How the game feels is judged by people who played it. The run never enters its own opinion of the feel as a result, and never turns what a person said into a pass or a miss they did not say.
4. A row stays only if it can fail, can be carried by the means at hand, and changes what is done when it misses. A plan nobody can fill is dropped whole, and then nothing is judged.
5. A nearest game is one whose page was opened. A count of tags or search results does not show that nobody has made the game.
6. The page stays one page: reasons, research and history go to the notes it links.
7. The plan sets the tests out and the run carries out none: finding players, posting a clip and opening a store page are the user's acts, each on their word.

## Terminology

| Term | Meaning |
|---|---|
| Code, mark | On a line of the page: a letter and a number to point at (R2), and decided, proposed, open or built |
| Hook line | The one sentence that says what the player does and what happens because of it |
| Opening scene | What a stranger sees and hears in the first seconds of play with no caption: the input, the response, the consequence |
| Twin | A game on the store whose own description has the idea's verb, object and twist |
| Test plan | `prototype-tests.md`: the stages, the rows, the rule and the record |
| Stage | A build someone plays or a run of numbers, with what it shows and the question it closes |
| Look, measure | A row answered by a person in set words after playing; a row counted against a pass mark |
| Pass mark | The number, fixed beforehand, at which a measure passes |
