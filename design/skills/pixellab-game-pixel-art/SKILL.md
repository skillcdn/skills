---
name: pixellab-game-pixel-art
description: "Makes a game's pixel art with PixelLab: a style sheet first, then characters in eight directions with their animations, buildings, tiles and map backdrops, effects, UI pieces and scenes, in one style. Use when a user says \"make the sprites for our game\", \"a pixel-art style sheet for our game\", \"draw this unit in eight directions with a walk and an attack\", \"a tileset and a map backdrop\", \"mock up this screen with the new unit\", \"a new unit from the one we approved\", \"an idle and gestures for the character we approved\", \"PixelLab art for the game\". How the whole game is made and its week cut into tasks is godot-game-production; looks for a page or a deck are html-design-variations. Fixes the view, grid, palette and a reference picture per kind with whoever decides the look, generates what is judged as art, holds each picture that person settled as the standard, and looks at every piece enlarged, moving and in the game before showing it. Generations are priced by PixelLab's free calls and spent on approval."
license: MIT
compatibility: Needs a PixelLab account with an API token, reached through PixelLab's MCP server (or its REST API from a shell); a shell with Python and Pillow, or another image library, for the finishing scripts; a way to look at an image; the game's repository or asset folder. Running the game for the in-game look needs its engine. Works in any agent that can call MCP tools or HTTP and run a shell.
metadata:
  author: skillcdn
  version: "2.0.1"
  tools: pixellab
skillcdn:
  translations:
    ko:
      title: PixelLab으로 만드는 게임 픽셀 아트 (스타일 시트부터 스프라이트, 맵, 이펙트까지)
      description: "PixelLab으로 게임의 픽셀 아트를 만듭니다. 스타일 시트를 먼저 정하고, 8방향 캐릭터와 그 애니메이션, 건물, 타일과 맵 배경, 이펙트, UI 조각, 장면 그림을 한 결로 만듭니다. '우리 게임 스프라이트 만들어줘', '게임 픽셀 아트 스타일 시트 잡아줘', '이 유닛 8방향으로 걷기랑 공격까지', '타일셋이랑 맵 배경이 필요해', '이 화면에 새 유닛 넣은 목업 보여줘', '확정한 유닛에서 새 유닛 만들어줘', '확정한 캐릭터에 대기 동작과 작은 몸짓 넣어줘', 'PixelLab으로 게임 그림'이라고 할 때 쓰세요. 게임 제작 전체와 한 주를 작업으로 나누는 일은 godot-game-production, 페이지나 덱의 룩은 html-design-variations입니다. 모양을 정하는 사람과 시점, 격자, 팔레트, 종류마다 기준 그림 하나를 정하고, 그림으로 평가받는 것은 모두 생성하며, 그 사람이 확정한 그림을 기준으로 지키고, 보이기 전에 확대해서, 움직이는 모습으로, 그리고 게임 안에서 봅니다. 생성 비용은 PixelLab의 무료 호출로 매기고 승인을 받은 뒤 씁니다."
---
# A game's pixel art with PixelLab

A game and the pieces it needs go in; finished sheets and pictures come out, in the game's own format and folder, each checked against what was asked, laid beside the pictures already accepted and measured before anyone judges it.
The work starts from a style sheet (one view, one grid, one palette, one reference picture per kind), because pieces generated from the same references keep one style.

## Six rules first

Read again before every call and before anything is shown: in a month of one game's art these were broken most, by an agent that had read them.

1. **Change nothing that was not asked.**
   A word about one thing changes that thing; everything else stays.
2. **"Draw it again" is a new picture.**
   Nothing of the old one goes into the call: not the picture, not a reduction of it, not a crop, not the draft it was made from; the style image and the settled figures still go in.
   The composition is written in words, and the things in it are called by other words than before, since the same word brings the same thing back.
3. **A scene is generated whole, in one call.**
   Nothing is cut out and pasted into it, no face in it is redrawn alone, and what moves in it (a fire, steam) is generated with the picture it stands in.
4. **Before anything is shown**, every word received about the piece is checked off line by line, the piece is laid beside the accepted pictures, and it is measured ([before-showing.md](references/before-showing.md)).
5. **What the screen lays over a picture (a caption box, a HUD) lies on it from the first draft.**
6. **Sent back twice for the same reason, stop mending and change the method.**

## How the user is involved

- **Questions:** in one message, only what the game and the request leave open: who decides the look ("Who picks among candidates and says a picture is right: you, or someone I should show it to?"), what to make where the request names only a kind or a number ("Which pieces, and for which screen: a list like 'four units, their walk and attack;
  two scenes: who is where, doing what' is enough"), a reference where the game has no art yet ("Is there a game or a picture whose look you want, a screenshot or a link?"), and, once, how that person judges: "For a new design, shall I show a numbered sheet of options, or draw one, put it in the game and change only what you name?
  May a picture hold parts drawn by code (a frame, a panel), or is everything you see generated?
  And shall I show each piece at its own size only, or with an enlarged copy beside it?"
  For a scene, where the game does not say it: "What lies over the scene on the screen (a caption box, a HUD), and where, in pixels?"
  The questions of [general-models.md](references/general-models.md) and [acting.md](references/acting.md) go with them where those routes are taken.
- **Checkpoints:** the style sheet, where the game has none; the plan with its generations, before the first paid call; a scene's small drafts; a gesture's key poses and first run; each finished piece or set, shown once; the delivery.
- **Go-ahead:** "go ahead alone" ends the stops of taste for pieces of a kind whose reference picture is fixed, and the recommended pick is taken where the person is away, said so.
  It never skips the spend approval, the first reference picture of a kind, a scene's choice of draft, a gesture's key poses, or a change of the style sheet or a settled picture.
- **Changes mid-run:** a word about a picture is read with [a-word-back.md](references/a-word-back.md) before anything is spent: "draw it again" is rule 2; before a picture is settled a named change is a new generation, not an edit; once settled, the smallest change that leaves its other pixels alone.
  A word about the style (lighter, another outline, another view) re-enters at the style sheet, and the plan is priced again for what it redraws.

## Requirements

| What | Used for |
|---|---|
| PixelLab, through its MCP server at `https://api.pixellab.ai/mcp` with the user's API token as a Bearer header | Every generation, the balance, the prices. With only a shell, its REST API (tool-notes.md); the tool names here are the MCP's |
| A shell with Python and Pillow (or another image library) | The finishing scripts, the guides, the measures and the checks |
| A way to look at an image | Every verdict |
| The game: its repository or asset folder, and its engine where it runs | The format, the art there is to match, the in-game look |

Before the first message: call `get_balance` (free) for the plan and the generations left.
Without the MCP server or a token, say what to add (the token is made on PixelLab's account page and given as a secret, never in a file or a message) and stop; without a way to look at an image, stop.
Without the engine, pieces are checked on a mock-up of their screen ([small-pieces.md](references/small-pieces.md) "Screen mock-ups"), and the delivery says so.

Each reference page is read at its moment, and not before:

| When | Read |
|---|---|
| The game has no style sheet, or a kind has no reference picture (phase 2) | [style-sheet.md](references/style-sheet.md) |
| Before the plan (phase 3) | [tool-notes.md](references/tool-notes.md), and only the pages of the kinds the request holds: [characters.md](references/characters.md), [scenes.md](references/scenes.md), [maps-and-buildings.md](references/maps-and-buildings.md), small-pieces.md (emblems and icons, effects, UI pieces, mock-ups) |
| Before the first call (phase 4) | [prompts-and-guides.md](references/prompts-and-guides.md) |
| The person says something about a picture | a-word-back.md |
| Something is made from, or changed in, a picture the person called right | [settled-pictures.md](references/settled-pictures.md) |
| A part is drawn anew inside a picture, or parts are said to differ in "resolution" | [pixel-size-and-detail.md](references/pixel-size-and-detail.md) |
| A sheet is finished (phase 5) | [finishing.md](references/finishing.md) |
| Before anything is shown (phase 6) | before-showing.md |
| A part of a settled scene is to move | [moving-part.md](references/moving-part.md) |
| A settled figure is to act where it stands (an idle, a gesture) | acting.md, before the first message |
| A general image model is to touch a picture | general-models.md |

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on matching what exists takes this form here: the game's style sheet, asset format, art and settled pictures are read first and win, and phase 2 writes only what the game lacks.
The pack's rule on starting from a look that exists: a picture drawn with the reference as its style image is the reference varied.

## Inputs

| Input | Source |
|---|---|
| The game | Its repository or folder. Read: the style rules (a style page, a palette file, reference pictures), the asset format (a sheet, a cell, an anchor, a picture's id, and the check that reads them), the art already in it, the screen size, and what the screen lays over a scene (the caption box's rectangle). A game with no asset format takes the default of finishing.md, step 8, proposed at the style-sheet checkpoint. |
| The pieces | From the request, as a list: each piece's kind, its name in the game, its size or cell, its directions, its animations and states. A kind with no number ("the buildings") is counted from the game's data or asked. |
| Who decides the look | The request or the game's documents; else asked (above). An agent may give the verdict on a piece of a kind whose reference is fixed; the rest is the person's. |
| The settled pictures | Each picture that person called right, from the game's documents or asked ("Which picture is the one you approved for <character>: this one (attached), or another?"), never taken unasked from the game's sheets, which drift. Kept unchanged at 1× in `settled/` of the run folder: the start of what is made from them, and the bar new pictures are measured against. |
| The reference | The game's own reference pictures and art first; else what the user gives; else candidates the run finds and the user picks (style-sheet.md). |
| Everything else | Derived and shown with the plan (phase 3). |

## Workflow

Each phase produces a named artifact in a run folder outside the repository (`<scratch>/pixel-art/<game>/`) until the finished pieces are written into the game.

### Phase 1: Frame

Produces the **frame**: the balance, the game's style rules and format as read, the settled pictures in their folder, every word the person said about each piece (`asked.md`, a line a thing, which rule 4 checks off), the pieces, and the route each takes:

| The piece | Route | Why |
|---|---|---|
| Whatever the person judges as art: a figure, a building, a scene, a texture, and equally an emblem, an icon, smoke, lit windows, paving | Generated | Code-drawn marks read flat beside generated art |
| A regular in-game part nobody judges as art: a bar, a pip, a grid line, the cut of a 9-slice, and what the game computes (a shadow, a flash, a shake) | Code | Exact at any size |
| Anything else code could draw: a geometric mark, a panel, a puff of dust | Code only where the person said they take code-drawn parts; unanswered, generated | Theirs to say, asked once |
| A piece, a variant or a change that starts from a settled picture | From that picture, by settled-pictures.md | A later candidate or the game's sheet has drifted |

Code also measures, places, crops, scales by whole numbers, cuts sheets, draws the flat guides a call takes, maps a finished piece to another faction, state or night version by colour tables, and moves settled pixels where a figure acts (acting.md).

### Phase 2: Style sheet

Only where the game has no style sheet, or a kind has no reference picture; not for a settled figure's acting.
Produces the **style sheet** (`style-sheet.json`, in the shape of [style-sheet.example.json](assets/style-sheet.example.json)) and its picture, as style-sheet.md says, its calls priced and approved before the first.

### Phase 3: Plan and estimate

Produces the **plan** (`plan.md`): each piece with its route, its tool and calls in the order its kind's page gives, the generations of each call priced today by the free calls (tool-notes.md "Connecting and what is free") and a general image model's paid calls beside them,
a probe first for a new kind (one direction, one scene's drafts, one gesture's first run), a reserve of about a quarter for rolls thrown away, and the total against the balance.

Checkpoint: "To make <pieces>: about <n> generations, <reserve> of them for rerolls, of <balance> left this cycle<; <k> paid edits on <service>>; the first <probe> show the route before the rest.
Drawn by code: <the regular parts, or nothing>.< Acting: <each gesture's parts; the idle's breath, blink and loop>.> OK?"
Nothing is generated before the yes.

### Phase 4: Make

Produces the **raw pieces**, each by its kind's page, and every call by prompts-and-guides.md "Every call", recorded in the run's notes (`notes.md`).

### Phase 5: Finish

Produces the **sheets**, in the game's format, by a finishing script, in finishing.md's order, each with its spec, status and open fixes.
A scene has no sheet: it goes straight to phase 6.

### Phase 6: Check, then show

Produces the **verdict** of each piece, by before-showing.md, every check in its order.

Checkpoint, each finished piece or set once, shown as that page's "Showing it" says, with how it was made and what was left for the hand.
"Good" settles it; any other word is read with a-word-back.md.

### Phase 7: Deliver

Produces the **delivery**: the sheets and pictures in the game's asset folder with their specs, through the repository's own check and its way of committing; the settled pictures in their folder; the style sheet where it changed;
the notes (calls, generations against the estimate, what was thrown away and why; ids and links left out wherever others read them); the scripts; and, in one message, what was made, the generations spent, what was drawn by code, and what is left for the hand.

## Verdicts

| Result | Verdict |
|---|---|
| A picture that changes anything the list of what was asked does not name | Redo from the call before the change; never shown with the extra change explained |
| A scene out of the accepted pictures' range on all three measures | Generated again at the right size; no filter mends it. Out on one or two: looked at again beside them, the eye deciding |
| A scene with what matters under the caption box, a wrong count of hands, or a thing that could not be in that place | Generated again whole |
| The same reason given twice for sending a piece back | The method changes (a-word-back.md "Twice for the same reason") |
| An options sheet with no candidate the person wants | One more sheet with new directions; after a second, ask for a reference |
| A turned set with one direction wrong, or a hand or a mark on the wrong side | characters.md "Eight directions": that one drawn again alone; no walk before all eight pass |
| A sheet whose idle, face or colours differ from the settled picture | Made again from that picture by settled-pictures.md |
| A walk that marches in place, jerks at the loop, or whose stride differs between directions by more than a tenth | Made again from skeleton poses (characters.md "A walk") |
| An animation that bends, swaps or drops what the figure holds in one direction | That direction alone drawn again, with what stays in the hands said |
| Wrong anatomy on any figure in the frame, a line broken where a part was moved, a focus that reads as something else at 1× | Redo before anything is shown; never shown with a note beside the flaw |
| Close but not perfect in a way the person would not see at 1× in the game | Accept, listed as left for the hand |

The reserve pays for the rerolls; a piece that needs more than its share stops for the person with what failed.

## Hard rules

The six rules at the head are the first six; these stand with them.

7. What the person judges as art is generated; code draws a piece only where phase 1's table sends it: code-drawn art shown beside generated art was turned down.
8. A settled picture is the standard: pixel for pixel the idle frame of its sheet in the direction it faces, and the start of every variant and change.
   No palette, snap, filter or new generation moves it without the person's word, and a settled face comes through every change unchanged, measured.
9. The view, the grid, the palette and the reference pictures are fixed before more than one piece of a kind is made: every piece made before a change is redrawn after it.
10. One decided picture is shown, not a menu; candidates go only where the look is open and the person wants a choice.
11. Approved with fixes is not approved: the fixes stay listed in the piece's spec until each is in its pixels, and the list is read before anything is shown or filed as final.
12. Nothing shown is smoothed, filtered or scaled by a fraction, but a scene's soft moving part (moving-part.md); a pass over many pictures is shown on one or two first.
13. Spend follows the plan: priced by the free calls before, counted after each call, stopped for a new estimate before the approved total is passed.

## Terminology

| Term | Meaning |
|---|---|
| Reference picture | The picked picture of a kind, given as the style image of every call that draws that kind |
| Settled picture | A picture the person who decides the look called right; kept unchanged, the standard for all that is made of it |
| Accepted pictures | Every settled picture of one kind and scale; their own range is the bar a new one is measured against |
| Draft | A small picture made to choose a composition; the finished picture is a new generation from it |
| Guide | A picture made by script or from a draft, given to a call and never shown |
