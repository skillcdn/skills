---
name: web-game-design-document-prototype-test-plan
description: "Writes a one-page game design document and a prototype test plan for an indie game before production: what the prototype must show, who judges each build, and when to go on, fix or change the core. Use when a user says \"write a one-page game design document for our idea\", \"a GDD for this game\", \"what should our prototype prove\", \"a playtest plan with pass marks\", \"go or no-go criteria for the prototype\". The design of a game already being built, drawn as pictures, is html-game-design-pictures; how a team makes the game week by week is godot-game-production; whether a genre sells on a store is web-store-release-count. Reads what the person has said, opens the nearest games on the store, writes the page with every line marked decided, proposed or open, and a test plan of stages that each close a question when the person who decides plays the build, with what is not made until the core passes; once a build exists, checks and tunes it and says what to do the day the core changes. Nothing is spent."
license: MIT
compatibility: Needs a web search tool and a way to read a page in full (a fetch tool or a browser the agent drives) for the nearest games and any benchmark a pass mark cites, and a file tool for the pages. Without search the user names the nearest games. Works in any agent that can search the web and write files.
metadata:
  author: skillcdn
  version: "1.3"
  tools: web
skillcdn:
  translations:
    ko:
      title: 게임 원페이지 기획서와 프로토타입 검증 계획 (무엇을 보이고, 누가 판단하고, 언제 방향을 바꾸는지)
      description: "제작에 들어가기 전의 인디 게임 아이디어로 원페이지 기획서(GDD)와 프로토타입 검증 계획을 씁니다. 프로토타입이 무엇을 보여야 하는지, 빌드마다 누가 해 보고 판단하는지, 계속할지 고칠지 핵심을 바꿀지의 규칙을 담습니다. '우리 게임 원페이지 기획서 써줘', '이 게임 GDD 만들어줘', '프로토타입에서 뭘 확인해야 해?', '통과 기준이 있는 플레이테스트 계획 짜줘', '프로토타입을 계속할지 말지 기준 잡아줘'라고 할 때 쓰세요. 이미 만들고 있는 게임의 기획을 그림으로 그리는 일은 html-game-design-pictures, 팀이 게임을 주 단위로 만드는 방식은 godot-game-production, 그 장르가 상점에서 팔리는지는 web-store-release-count입니다. 지금까지 나온 이야기를 읽고, 상점에서 가장 가까운 게임들을 열어 보고, 줄마다 결정·제안·미정을 표시한 한 페이지를 쓰고, 단계마다 정하는 사람이 해 보고 답할 질문이 있는 검증 계획을 씁니다. 핵심이 통과하기 전에는 만들지 않을 것과 진행·수정·방향 전환의 규칙은 빌드를 보기 전에 정하고, 빌드가 나온 뒤에는 빌드 점검과 수치 맞추기, 핵심이 바뀐 날 할 일을 안내합니다. 비용은 들지 않습니다."
---
# A game on one page, and what its prototype must show

An idea for a game goes in, as a few lines, a conversation or a folder of notes, and its files come out.
The page (`one-page.md`) holds the hook line, the opening scene, the loop, the first session's rules, the scope, what the game will not do, the nearest games and the risks, each line with a code and a mark: decided by the person, proposed by the run, open, or, once a build was played, built.
The test plan (`prototype-tests.md`) holds the rule for going on, fixing or changing the core, the prototype's stages, each a build the person who decides plays to close a named question, what follows a miss, and what is not made until the core passes.
The notes (`notes.md`) hold what both rest on and the record of what was decided; before the first build, `rules.md` holds its exact rules and first values.

## How the user is involved

- **Questions:** in one message at the end of phase 1, only what the reading leaves open; the run waits for the answers once. "What is the game in a few lines: what does the player do, on what, and what should a stranger notice in its first seconds?" where there is no idea yet. "Who decides what the game is, and who will play each build and say whether it is good: you, or someone else?"
  "Who builds it, and is there a date by which you decide whether to go on?" "Could people who have not seen the game try it: how many, friends and strangers apart?" And, where the idea does not show it: "Could a round be played out with no screen, on paper or by a program, as a card game's can? 'Don't know' is an answer."
- **Checkpoints:** the page, with the nearest games; the test plan, whose rule is the person's commitment; the delivery.
  A checkpoint is short and asks one thing, the question that blocks the next build, with the run's recommendation; the rest waits on the page, and answers come in plain words, never asked for by code.
- **Go-ahead:** "go ahead alone" asks nothing that has a default, shows the page and the plan and waits for neither. Every proposal stays proposed and the plan says its rule is not agreed.
- **Changes mid-run:** a change to the hook, the scene or the loop before the delivery re-enters at the page, edited in place, and the plan's rows are derived again.
  A change of the means re-enters at the plan; any other is made and said at the top of the next message.
  A word after a build was seen is phase 6, a changed core its last step.

## Requirements

| What | Used for |
|---|---|
| A web search tool | Finding the nearest games on the store the game will sell in, and a public benchmark a market row cites. Recognize it by its action: a query in, titles and links out. |
| A way to read a page in full: a browser the agent drives, or a tool that returns the page's own text and not a summary of it | Each nearest game's store page, and a benchmark at its source. [reading-pages.md](/docs/browser/reading-pages.md) says which tool reads what, and what to do at a wall. |
| A file tool | The files. Without one, the page and the plan go in the reply, the notes summarized under them. |

Without search, say so and ask for the nearest games by name or link; the page then says who named them and which pages were not opened.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The idea | The request, and whatever it names or the session is in: a folder of notes, a repository's documents, the team's pages, an earlier design page. Read whole before anything is asked. With no idea at all, asked (above). |
| Who decides, and who plays | The request or what was read; else asked. Unanswered: the user decides and plays every build. People are written by name where one is known, else by role ("the user", "the partner"). |
| The means | Who builds it, a date where the person has one, the people outside the team within reach, whether the rules can run with no screen. The plan is counted in looks, the builds the person who decides plays, since that is the pace it moves at whoever builds; a time the request gives for the prototype is its date, proposed; one given for something after it (a demo, a release) is written as that thing's, and by when they decide whether to go on is asked. Unanswered: no date but one the request gave, the builders the request names, nobody outside, no simulator and "not known" whether the rules could run with no screen, each written on the plan as an assumption. |
| The store | The request; else where most games of the idea's platform and kind are sold, or played where they are given away: for a browser game the site it will be played on, itch.io where none is said. The platform is a personal computer where none is said; both are named in the first message as assumptions. |
| The working title | The person's; else two or three words the run proposes, marked proposed. |
| Where the files go | The place the user names; else `<working title>-design/` in the working folder, or in a scratch folder when the working folder is a checkout of something else. Said in the first message. |
| Everything else | Derived, and marked as the run's own: the rest of the page, and the plan's stages, rows and rule. |

## Workflow

Each phase produces a named artifact in the files' folder.
The shapes of the files are in [pages.example.md](assets/pages.example.md), read before the first is written.

### Phase 1: Frame

Produces the **frame**, the first section of `notes.md`, by reading alone: every statement the person has made about the game, in their words, with where and when it was said (the request counts, as "the request, <day>"); which parts of the page nobody has spoken to yet;
the means; the store; and the **working sentence**, the game as the run reads it: what the player does (its verb), on what (its object), and what makes that this game (its twist: the limit, the tool or the consequence no near game has).
A line of an earlier design page counts as decided only where the person's own word stands behind it and nothing later replaced it.
Then one message: "I read the game as: <the working sentence>.
Say so if not.", the questions still open, the store and the working title taken, and where the files will go.
Where the person has several ideas for the core and has not told them, the message asks for each in a sentence.
The run waits for the answers, which go under "Questions asked and answered" in the notes; on a go-ahead each takes its default from Inputs.

### Phase 2: Nearest games

Read [page-parts.md](references/page-parts.md) "Finding the nearest games" before this phase.
Produces the **nearest games**, the second section of `notes.md`: three to five games whose store pages were opened, found by the words of the working sentence as well as by tags, each written as that section says, with its address and the day read.
A game whose own sentence has the working sentence's verb, object and twist is a **twin**: it is named first at the page's checkpoint, never left for the person to find.

### Phase 3: The page

Read [page-parts.md](references/page-parts.md) whole before this phase, and for its sentences [sentences.md](/docs/writing/sentences.md) of the pack's writing set; this skill's forms win.
Produces **`one-page.md`**, in the person's language, part by part as page-parts.md orders them, each part held to its test there and the page to its size, its lines carrying their codes and marks.
What the person did not say is proposed or left open by page-parts.md "Propose or leave open", the reason of each proposal in `notes.md`; the run invents no decision.
Where the idea leaves the scene or the loop open, the page proposes one and the checkpoint names one alternative.
The risks' rows, and the stage each rule marked "later" comes back at, stay blank until phase 4.

Checkpoint: "Here is <working title> on one page: <path>.
From your own words: <what, in a line>.
Nearest games: <names, and what ours shows that they do not>. <The twin and what it means, where there is one.> I proposed <n> lines, the weightiest: <one or two, a line each>; they stay proposals until you say.
One thing I need before the first build: <the open question that blocks it, with my recommendation>.
Answer in your own words; an OK goes on to what the prototype must show."

### Phase 4: The test plan

Read [test-plan.md](references/test-plan.md) and the first two sections of [before-the-core.md](references/before-the-core.md) before this phase; [measures.md](references/measures.md) only before a row that is counted is written: where the means name people outside the team or a simulator someone will build, the person gave a date, or they ask for pass marks or the market.
Produces **`prototype-tests.md`**, from the page's risks and the means, section by section as test-plan.md says: the rule; the stages, the most dangerous question first, two or three rough cores side by side at the first where the idea leaves them possible;
a row for each risk at the stage that tests it, a look or, by measures.md, a measure, each with what a miss leads to, and a risk with no row under "Not tested in this prototype" with what would make it testable;
what is held back until the core passes, with the stage each comes back at; what each stage needs, as tasks with owners; and the empty record.

Then the page is completed from the plan: each risk ends with its row or "not tested", each rule marked "later" with its stage.
The page is held to its size once more.

Checkpoint, the looks and the rule alone, since what is held back, the tasks and what was assumed are on the plan: "The prototype answers <n> questions in <k> looks; the plan is at <path>.
<Each look, a line: what you play and the question it closes.>
It goes on if <...>, is fixed and looked at once more if <...>, and the core changes or it stops if <the same thing misses twice>, or on your word that the core is wrong.
It cannot tell <the largest thing not tested>.
One thing I need: your OK on this rule, before the first build is seen."

### Phase 5: Deliver

Produces **`rules.md`** with its first values, by page-parts.md "The rules as they stand", and the **delivery**, in one message: the files with their paths; how many of the page's lines are decided, proposed and open, with the open question that blocks the first stage; the tasks for people;
where the rule is not agreed, that nothing is scored until the person's OK, which must come before the first build is seen; what was not verified (a game named and not opened, a benchmark not read, a page over its size);
and what comes next: for a game built in Godot in a repository, [godot-game-production](/engineering/skills/godot-game-production/SKILL.md) sets up its production from the page and plans toward the plan's stages; for any other game, who builds the first look, and, where that is this agent, that a word is enough to begin;
[html-game-design-pictures](/product/skills/html-game-design-pictures/SKILL.md) draws a choice between two or three options at any time, and the whole design with the same marks once the core has passed.
Files the run saved only to read them (a store page, a screenshot) are removed first: the notes carry what was read.

### Phase 6: A build exists

Entered on its own, when a stage's build is ready, was played, or its numbers came in.
Reads the files from the folder the delivery named, or asks where they are.
Read [test-plan.md](references/test-plan.md) "After a look" before this phase, and each of these only when its step comes: [build-check.md](references/build-check.md) before the run looks at a build ahead of the person, [tuning.md](references/tuning.md) before a value is tuned, [before-the-core.md](references/before-the-core.md) on the day the core changes.
Produces the **record** and the changed pages: the stage's line of the record; each of its rows set against its look's answers or its pass mark as written; each miss with its reason and which miss for that reason it is; the rule applied;
the page's marks moved, what the look overturned rewritten the same day, and `rules.md` brought to what the build runs.
A changed core has its page, plan and `rules.md` again, with the checkpoints of phases 3 and 4, in the order before-the-core.md gives.

## Verdicts

Read before each checkpoint.

| Result | Verdict |
|---|---|
| A hook line that names a genre and no action | Redo: what the player does and what happens because of it |
| A scene whose lines lean on words the screen would have to print | Redo the scene; where it cannot be told without players, "is it read without words" is the first stage's question |
| More rules than a first session can hold (page-parts.md "Rules of the first session") | The rest proposed as "later", and the cut named at the checkpoint |
| A choice whose best answer is always the same | Left open as the question "when is the other option right?" |
| A mistake that is seen and heard more than the success (a crash for the error, a tick for the right move) | Redo one of the two: the player will play for the mistake |
| Nearest games counted by tags and not opened, or fewer than three that could be opened | Open the pages; where fewer can be had, the page says how many were opened and adds none to fill the list |
| A twin | Said first; a hook proposed that leads with what that game lacks; the person decides whether to go on |
| Something that leans on the rules planned before the core passed (drawn motion, tutorial text, an outer loop, fine tuning) | Moved under "Held back until the core passes" |
| The same row missed twice for one reason, or whoever decides the core calls it wrong | No further change of values: the core changes (before-the-core.md), unless the person says they go on despite it |
| A must-pass question the means cannot test | Under "Not tested", and said at the checkpoint as what this prototype cannot tell |

## Hard rules

1. Nothing is written as the person's decision that the person did not say. Everything on the page is decided (who, when), proposed or open: a team builds from this page, and a proposal read as a decision is built before anyone agreed to it.
2. A look's answers, a pass mark and the rule are written before a build is seen and are not moved after. A line drawn once the result is known measures the wish to go on.
3. How the game feels is judged by people who played it. The run never enters its own opinion of the feel as a result, and never turns what a person said into a pass or a miss they did not say.
4. A row stays only if it can fail, can be carried by the means at hand, and changes what is done when it misses. A plan nobody can fill is dropped whole, and then nothing is judged.
5. A nearest game is one whose page was opened. A count of tags or search results does not show that nobody has made the game.
6. The page stays one page: reasons, research and history go to the notes it links.
7. The plan sets the tests out and the run carries out none: finding players, posting a clip and opening a store page are the user's acts, each on their word.

## Terminology

| Term | Meaning |
|---|---|
| Opening scene | What a stranger sees and hears in the first seconds of play with no caption: the input, the response, the consequence |
| Core | The hook line and the moment's loop: what the player does again and again. It has passed when the person who decides it wants another go and every must-pass row that is theirs to answer has passed once; a side-by-side look only chooses it |
| Stage | A build someone plays or a run of numbers, with what it shows and the question it closes, counted by its place in the order of looks |
| Look, measure, pass mark | A row answered by a person in set words after playing; a row counted against a pass mark, the number fixed beforehand at which it passes (measures.md) |
