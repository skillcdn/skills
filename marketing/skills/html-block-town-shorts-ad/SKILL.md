---
name: html-block-town-shorts-ad
description: "Makes a vertical short ad of the \"in this town\" kind from a product and a message, block-style 3D people drawn by code acting out one absurd rule and a twist, as a finished mp4. Use when a user says \"make one of those 'the town where ...' videos for our product\", \"a funny block-character short\", \"a 3D skit ad without paying for AI video\", \"a Reels ad that tells a little story\", or wants such a 20 to 40 second story film for Reels, Shorts or TikTok. A filmed or drawn look from a video model, or an ad modelled on a reference video, is higgsfield-shorts-ad; an episode of a series is higgsfield-shorts-drama; which ads run now is meta-ad-library-creative-research. Writes the rule, the lines and some twenty short shots, draws every frame with three.js in a headless browser, times the cuts and subtitles to text-to-speech voices, makes the effects and the music in code, checks the words by speech-to-text, and cuts 9:16 and 4:5. Nothing is spent unless a paid voice is chosen."
license: MIT
compatibility: Needs a shell with Node.js and Python, a Chromium-family browser (an installed Chrome or Edge, or Playwright's), a way to look at an image, and for the voices a text-to-speech tool or the user's own recordings.
metadata:
  author: skillcdn
  version: "1.0"
  tools: browser
skillcdn:
  translations:
    ko:
      title: 「ㅇㅇ하는 마을」 꼴의 블록 3D 숏폼 광고
      description: 제품과 전할 말 하나로 요즘 도는 「ㅇㅇ하는 마을」 꼴의 세로 숏폼 광고를 만듭니다. 코드로 그린 블록 3D 인물들이 황당한 마을 규칙 하나와 반전을 연기하고, 완성된 mp4로 나옵니다. "ㅇㅇ하는 마을 영상으로 우리 제품 광고 만들어 줘", "블록 캐릭터로 웃긴 숏폼", "영상 생성 AI에 돈 안 쓰고 3D 콩트 광고", "이야기 있는 릴스 광고"라고 할 때, 또는 릴스, 쇼츠, 틱톡에 올릴 20~40초짜리 이야기 영상이 필요할 때 쓰세요. 영상 모델로 만드는 실사나 그림체, 레퍼런스 영상을 본뜨는 광고는 higgsfield-shorts-ad, 시리즈의 한 회는 higgsfield-shorts-drama, 지금 집행 중인 광고 조사는 meta-ad-library-creative-research가 맡습니다. 규칙과 대사와 스무 컷 남짓의 짧은 장면을 쓰고, three.js로 모든 프레임을 헤드리스 브라우저에서 그리고, 컷과 자막을 음성 합성 목소리에 맞추고, 효과음과 음악도 코드로 만들고, 들리는 말을 음성 인식으로 확인한 뒤 9:16과 4:5로 뽑습니다. 유료 목소리를 고르지 않으면 돈이 들지 않습니다.
---
# A block-town short ad, drawn by code

A product and one thing to say about it go in; a finished vertical film of 20 to 40 seconds comes out, in 9:16 and 4:5, with the folder it is made from.
The film tells of a town with one absurd rule: the title names it, the first two seconds say and show it, somebody breaks it for the reason the product exists, and the ending turns.
Its people, sets, effects and music are code, its words are set type, and its voices are the clock.
So another word, cut or voice costs seconds and no credits.

## How the user is involved

- **Questions:** one, when the request names no product: "What is the film for, and what should somebody remember after it? A link or a sentence is enough."
  No reference is asked for, since the look is this skill's own; a film the user names is watched for pace and telling.
- **Checkpoints:** the plan, before anything is drawn: three rules with one recommended, its title, every line with who says it, the shots in order, what is claimed of the product and from where, the voice with its licence and its cost.
  Then two lines in each voice, to hear before the rest is made; then the film: both files, the sheet of its frames, what speech-to-text heard, and the request to listen to it once with the sound on.
  Each is one short message, and "OK" continues.
- **Go-ahead:** the plan and the two lines are sent and not waited on, and the recommended rule is taken.
  Never skipped: a voice that costs money, a download of gigabytes, a person's ear before the film is published, and publishing itself, which this skill does not do.
- **Changes mid-run:** "slow" or "boring" re-enters at the shot list, for more and nearer shots; "the voice is odd" at phase 4;
  a caption or a card is a change of `film.json` and step 1 of phase 5 again; a new joke re-enters at the plan, because its lines move every cut after it.

## Requirements

| What | Used for |
|---|---|
| A shell with Node.js, `playwright-core` and `three` | The pictures: [`render.example.mjs`](scripts/render.example.mjs) opens [`stage.example.js`](scripts/stage.example.js) and [`scenes.example.js`](scripts/scenes.example.js) and saves frames. |
| A Chromium-family browser | Draws them, with no window ([headless.md](/docs/browser/headless.md)). |
| Python with `numpy`, `pillow` and `av` | [`cut.example.py`](scripts/cut.example.py): the timing, the sound, the files. `av` brings its own ffmpeg libraries. |
| A text-to-speech tool, or the user's recordings | The voices. Without either the run reaches a silent film with captions and says so. |
| Speech-to-text (`faster-whisper` for the cutter's own check) | Whether each line can be heard. Without it the delivery says that nothing has checked the sound. |
| A heavy display font under an open licence, covering the language | The words. |
| A way to look at an image | The sheets. |

Before the first message, set up the folder of phase 3 with the example film as it is and run `plan`, `words`, `looks` and `sheet`: a sheet of a yawning face and a yellow mug means everything but the voices works.
Without a shell, a browser or a way to see an image, stop and say what is missing.
The packages are free and install in a minute; a browser download is asked first.
Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The product | The request: a link, a name, a sentence. Asked when missing. |
| What may be said of it | Its own pages and the user, read in phase 1. |
| The message | The request; else the one thing the product's page leads with, stated in the plan. |
| The product's logo and a screenshot | Its pages or the user; without them its name is set in type. |
| The voice | Proposed in the plan, with its licence and cost; the user's own recordings where they offer them. |
| Everything else | Derived and shown in the plan: the audience's language (the product page's), the length (some 30 seconds), the channel (Reels where none is named) and its rules for covered areas, the town, the cast, the font, the folder (the one the user names, else `block-town/<product>/` outside any repository, `<product>` in ASCII letters for `npm init`). |

A story with no product in it is made the same way, its end card the title of the next one.

## Workflow

### Phase 1: The product

Produces `facts.md`: what the product does, for whom, what it costs, each with the page it comes from, and the one sentence of the message.
Read the product's pages in full and, for what an ad may take from them, [facts.md](/docs/writing/facts.md).

### Phase 2: The story

Produces `plan.md`.
Read [story.md](references/story.md) before this phase: the parts and their times, how a rule is found and tested, lines, pace, films to look at.

1. Look at three films of the trend for pace, as story.md says.
2. Write three rules by its steps, test them, recommend one.
3. Where it shows the product answering or doing something, run it on what the story asks, keep what it gave in `facts.md` and write the lines around that.
4. Write the title, every line with its speaker, two seconds long at the most, and its captions, one beat each.
5. Write the shot list: some two shots for every three seconds, each with its size (face, body, place, thing), the one thing that happens, and the words it starts on.
6. Name the voice, its licence and its cost ([sound.md](references/sound.md) "Which voice").

Checkpoint: the plan, as "How the user is involved" says.

### Phase 3: The silent film

Produces the film's folder and `build/sheet.jpg`.
Read [scene.md](references/scene.md) before this phase, and in [sound.md](references/sound.md) "The fields of `film.json`", "Captions" and "Effects and music".

1. Set the folder up:

   ```sh
   mkdir -p <film>/type <film>/voice && cd <film>
   # from this skill: scripts/stage.example.js -> stage.js, scenes.example.js -> scenes.js,
   # render.example.mjs -> render.mjs, cut.example.py -> cut.py, assets/film.example.json -> film.json
   npm init -y && npm install three playwright-core
   python3 -m venv venv && venv/bin/pip install av numpy pillow faster-whisper
   # the font file into type/, its path into film.json "font"
   ```

2. Write the plan into `film.json`, every line and every shot with a name of its own in letters, digits and `_`.
   Everything is placed by an anchor, never by a number of seconds.
3. Write `scenes.js`, a function a shot, from the people, the street, the faces and the lights of `stage.js`, and what else the story needs (a room, an animal, a phone with the product's screen).
4. `venv/bin/python cut.py plan`, `node render.mjs words`, `node render.mjs looks`, `venv/bin/python cut.py sheet`; judge `build/sheet.jpg`, and `build/beats.jpg`, six frames in a row a beat, by "Verdicts".
   With no voices yet the lengths are guesses; repeat until every frame passes.

### Phase 4: The voices

Produces `voice/`, a file a line.
Read the rest of [sound.md](references/sound.md) before this phase.

Checkpoint, before any other line is made: two lines in each voice as sound files, the rule in two or three takes and one of the twist; the person picks the voice and the take.

Make the rest, run `plan` again with the real lengths, and read it by "Verdicts" and by what it notes of a caption.
A length that grew is shortened in the words first, then in the pauses; then the sheet is drawn again.

### Phase 5: The cut

Produces `out/film-9x16.mp4` and `out/film-4x5.mp4`.

1. After any change, in this order: `cut.py plan`, `render.mjs words`, `render.mjs frames`, `cut.py film`; then `cut.py hear` and `cut.py look`.
2. Judge what was heard by sound.md "The check of the sound".
3. Look at both sheets `look` made of the finished files, two frames a second: what falls between the looks, and what the 4:5 cuts off.

Checkpoint: the film, as "How the user is involved" says.

### Phase 6: Deliver

One message: both files and the folder; the title and the rule; the lines, with any that speech-to-text read differently; what is claimed of the product, each with its source; the licences of the font, the voice and three.js; whether a person has listened yet; how to change a line and draw it again.
What the platform asks for made-up people and machine voices (a label, a disclosure) is the user's to set when they post, and is named here with the page it was read on.
No number of views or sales is promised or implied.

## Verdicts

| Seen or heard | Verdict |
|---|---|
| A caption over a face, or over the thing the joke hangs on | Redo: the camera or the pose first, then the caption's place |
| A caption that holds the set-up and the turn together | Redo: two captions |
| The browser broke a line by itself; words outside the free rows | Redo: shorter words |
| The first frame has no face or strange thing some two thirds as wide as it | Redo the first shot |
| Someone who sees only the sheet (a helper agent without the plan, where there is one) cannot say the rule, why it is broken and the twist | Redo the shot that should have told it |
| Six frames of a beat look alike | A larger or a faster pose |
| The rule ends after two seconds | Shorten the line; then the pause; not the voice's speed |
| Two neighbouring shots of the same size and angle | Change one |
| A shot over two and a half seconds | Split it, unless the product is being read |
| A line under 0.9 in `hear`, right in its voice alone | Move the effect off the word, and cut again |
| A line wrong in both | Another take, else another word; on a name, ask the person to listen |
| A person calls the voice awkward | Another voice or a plainer direction; no effect repairs it |
| A frame that could be taken for a game's own | Change the people or the town until it cannot (scene.md, "Block people") |

## Hard rules

1. The plan is approved, or a go-ahead stands, before the film is drawn; a paid voice or a download of gigabytes waits for its own yes.
2. What the film says of the product, a quoted answer and a price among it, comes from the product or the user; the absurd part is the town's.
3. No name, logo, character, item or sound of a game platform or of any film looked at, in the picture, the words or the post: the look is shared, those are not.
4. A paid ad carries only a voice, a font and sounds whose licence covers commercial use; the built-in and free voices are drafts until their licence has been read.
5. Words stand between the rows the app leaves free, and never on a face: they are the film for everybody who watches it silent.
6. Time hangs on the voices by anchors, and pace comes from cuts: a voice is never sped up to fit.
7. An agent does not hear: speech-to-text says that words are audible, and a person who speaks the language says whether the film sounds right, before it is published.
8. Every sheet, those of the finished files too, is looked at picture by picture before it is shown.

## Terminology

| Term | Meaning |
|---|---|
| Rule | The one absurd law of the town, said in a sentence and seen in a shot. |
| The stop | What fills the first frame and makes a thumb stop. |
| Line, caption | What one voice says in one file; the two to five words of it on the screen at once. |
| Scene, shot | A place with its people; one camera on it between two cuts, an entry of `shots` and a function of `scenes.js`. |
| Anchor | A moment named by a line or a shot: `rule`, `rule/2` (its second caption), `rule.end`, each plus or minus seconds. |
| Beat | A moment inside a shot that an anchor gives to the scene. |
| Plan, `build/plan.json` | The anchors turned into seconds by the voices' real lengths. |
| Looks, sheet | The frames that show every shot and every caption; the same on one picture, with the covered rows tinted. |
