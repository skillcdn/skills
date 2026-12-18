---
name: pixellab-game-pixel-art
description: "Makes a game's pixel art with PixelLab: a style sheet first, then characters in eight directions with their animations, buildings, tiles and map backdrops, effects, UI pieces and scenes, in one style. Use when a user says \"make the sprites for our game\", \"a pixel-art style sheet for our game\", \"draw this unit in eight directions with a walk and an attack\", \"a tileset and a map backdrop\", \"mock up this screen with the new unit\", \"a new unit from the one we approved\", \"an idle and gestures for the character we approved\", \"PixelLab art for the game\". How the whole game is made and its week cut into tasks is godot-game-production; looks for a page or a deck are html-design-variations. Fixes the view, grid, palette and a reference picture per kind with whoever decides the look, generates what is judged as art, holds each picture that person settled as the standard, and looks at every piece enlarged, moving and in the game before showing it. Generations are priced by PixelLab's free calls and spent on approval."
license: MIT
compatibility: Needs a PixelLab account with an API token, reached through PixelLab's MCP server (or its REST API from a shell); a shell with Python and Pillow, or another image library, for the finishing scripts; a way to look at an image; the game's repository or asset folder. Running the game for the in-game look needs its engine. Works in any agent that can call MCP tools or HTTP and run a shell.
metadata:
  author: skillcdn
  version: "1.6"
  tools: pixellab
skillcdn:
  translations:
    ko:
      title: PixelLab으로 만드는 게임 픽셀 아트 (스타일 시트부터 스프라이트, 맵, 이펙트까지)
      description: "PixelLab으로 게임의 픽셀 아트를 만듭니다. 스타일 시트를 먼저 정하고, 8방향 캐릭터와 그 애니메이션, 건물, 타일과 맵 배경, 이펙트, UI 조각, 장면 그림을 한 결로 만듭니다. '우리 게임 스프라이트 만들어줘', '게임 픽셀 아트 스타일 시트 잡아줘', '이 유닛 8방향으로 걷기랑 공격까지', '타일셋이랑 맵 배경이 필요해', '이 화면에 새 유닛 넣은 목업 보여줘', '확정한 유닛에서 새 유닛 만들어줘', '확정한 캐릭터에 대기 동작과 작은 몸짓 넣어줘', 'PixelLab으로 게임 그림'이라고 할 때 쓰세요. 게임 제작 전체와 한 주를 작업으로 나누는 일은 godot-game-production, 페이지나 덱의 룩은 html-design-variations입니다. 모양을 정하는 사람과 시점, 격자, 팔레트, 종류마다 기준 그림 하나를 정하고, 그림으로 평가받는 것은 모두 생성하며, 그 사람이 확정한 그림을 기준으로 지키고, 보이기 전에 확대해서, 움직이는 모습으로, 그리고 게임 안에서 봅니다. 생성 비용은 PixelLab의 무료 호출로 매기고 승인을 받은 뒤 씁니다."
---
# A game's pixel art with PixelLab

A game and the pieces it needs go in; finished sprite sheets come out, in the game's own format and folder, each looked at enlarged, moving and in the game before anyone judges it. The work starts from a style sheet (one view, one grid, one palette, one reference picture per kind of piece), because pieces generated from the same references keep one style. Whatever a person judges as art is generated, and a picture the person settled is the standard for everything made of it.

## How the user is involved

- **Questions:** in one message, only what the game and the request leave open: who decides the look ("Who picks among candidates and says a picture is right: you, or someone I should show it to?"), what to make where the request names only a kind ("Which pieces, and for which screen: a list like 'four units, their walk and attack; two buildings' is enough"), a reference where the game has no art yet ("Is there a game or a picture whose look you want, a screenshot or a link?"), and, once, how that person judges: "For a new design, shall I show a numbered sheet of options, or draw one, put it in the game and change only what you name? And may a picture hold parts drawn by code (a frame, a panel, a plain shape), or is everything you see generated?" Where a route takes a general image model or a settled figure is to act, the questions of [general-models.md](references/general-models.md) and [acting.md](references/acting.md) go with them (the tick and playback through the user to the game's builder).
- **Checkpoints:** the style sheet, where the game has none, after the price of its options sheets; the plan with its generations, before the first paid call; each gesture's key poses at 4× and its first run; each finished piece or set, shown once, enlarged and in the game; the delivery.
- **Go-ahead:** "go ahead alone" ends the stops of taste for pieces of a kind whose reference picture is fixed, and the recommended pick is taken where the person is away, said so. It never skips the spend approval, the first reference picture of a kind, each gesture's key poses, or a change of the view, the grid, the palette or a settled picture.
- **Changes mid-run:** a word about a picture is taken by what it names ([settled-pictures.md](references/settled-pictures.md)): before the picture is settled it is generated again, never edited twice; once settled, the smallest change that leaves its other pixels alone, "redraw" a new generation, an unclear word asked in one line before anything is spent. A word about a key pose or a motion goes by acting.md. A word about the style (lighter, another outline, another view) re-enters at the style sheet, and the plan is priced again for what it redraws.

## Requirements

| What | Used for |
|---|---|
| PixelLab, through its MCP server at `https://api.pixellab.ai/mcp` with the user's API token as a Bearer header | Every generation, the balance, the prices, the downloads. With only a shell, the same operations are its REST API's (tool-notes.md); the tool names here are the MCP's |
| A shell with Python and Pillow (or another image library) | The finishing scripts, the sheets, the guides, the checks |
| A way to look at an image: the host's image reader or a browser pane | Every verdict is made by looking |
| The game: its repository or asset folder, and its engine where the game runs | The format a sheet must take, the art there is to match, the in-game look |

Before the first message: call `get_balance` (free) for the plan and the generations left. Without the MCP server or a token, say what to add (the token is made on PixelLab's account page and given to the agent as a secret, never in a file or a message) and stop. Without a way to look at an image, stop: nothing here is judged blind. Without the engine, or before the screen a piece is for exists, pieces are checked on a mock-up of that screen ([kinds.md](references/kinds.md) "Screen mock-ups"), and the delivery says the in-game look was not seen. Read settled-pictures.md before the first message where the game has art, and acting.md, moving-part.md and general-models.md before it where a settled figure is to act; [tool-notes.md](references/tool-notes.md) and kinds.md (the style sheet, each kind's route) before phase 2 or, without it, 3; [prompts-and-guides.md](references/prompts-and-guides.md) (what steers a picture) before phase 4, and [pixel-size-and-detail.md](references/pixel-size-and-detail.md) before a part is drawn anew or a word compares parts' resolution.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on matching what exists takes this form here: the game's style sheet, asset format, art and settled pictures are read first and win; a style sheet is written only where the game has none, and a reference picture only for a kind that lacks one. The pack's rule on starting from a reference takes this form: the options sheet drawn with the reference as its style image is the variation, and a picture from nothing is made only where no reference can be had, said so.

## Inputs

| Input | Source |
|---|---|
| The game | Its repository or folder, from the request or the working directory. Read: the style rules (a style page, a palette file, reference pictures), the asset format (how a sheet, a cell, an anchor and a picture's id are laid out, and the check that reads them), the art already in the game, and the screen size. A game with no asset format yet takes the default in [finishing.md](references/finishing.md) "The sheet", proposed at the style-sheet checkpoint; with no art check, the checks by the numbers stand in, said so. |
| The pieces | From the request, as a list: each piece's kind (character, building or prop, emblem or icon, ground and map, effect, UI piece, scene, screen mock-up), its name in the game, its size or cell, its directions, its animations and states. A kind with no number ("the buildings") is counted from the game's data or asked. |
| Who decides the look | The request or the game's documents; else asked (above). An agent may give the verdict on a piece of a kind whose reference is fixed; a new reference, a new kind, the style and a change to a settled picture are the person's. |
| The settled pictures | Each picture that person already called right (a character's look, a face, an emblem): from the game's documents or asked (settled-pictures.md has the question), never from the game's sheets, which may have drifted. |
| The reference | The game's own reference pictures and art first; else what the user gives; else candidates the run finds and the user picks (kinds.md "The style sheet"). |
| Everything else | Derived and shown with the plan: each piece's route, tool, calls and generations, the finishing steps, where the files go. |

## Workflow

Each phase produces a named artifact in a run folder outside the repository (`<scratch>/pixel-art/<game>/`, `<scratch>` the host's scratch folder or one the user names) until the finished sheets are written into the game.

### Phase 1: Frame

Produces the **frame**: the balance, the game's style rules and format as read, the settled pictures in their folder, the pieces, and the route each piece takes, by this table:

| The piece | Route | Why |
|---|---|---|
| Whatever the person judges as art: a figure, a creature, a building, a prop, a scene, a texture, and equally a symbol, a logo, an emblem, an icon, smoke, lit windows, paving, any anatomy | Generated | Code-drawn marks read flat beside generated art and made a painted scene read cheap |
| A regular in-game part nobody judges as art: a counter's body, a bar, a pip, a grid line, the cut of a 9-slice, and what the game computes (a shadow, a flash, a shake) | Code | Exact at any size, its states free once drawn |
| Anything else code could draw: a geometric mark, a panel, a puff of dust, rails on a projection | Code only where the person said they take code-drawn parts; unanswered, generated | Theirs to say, asked once |
| A faction's version, a state (lit, pressed, damaged colours), a night version | Mapped from a finished piece by colour tables | No new generation, and the shapes stay identical |
| A piece, a variant or a change that starts from a settled picture | From that picture, by settled-pictures.md | A later candidate or the game's sheet has drifted from what the person accepted |
| The settled pixels set moving: parts moved by whole pixels, a face's lids, pupils and mouth redrawn in its colours | By script, pixel by pixel, listed in the plan, so outside the question on code-drawn parts; a gesture's new parts go by the row above | A generated face frame made the brows jump (acting.md) |

Code also measures, places generated pieces at whole pixels, crops, scales by whole numbers, cuts sheets and draws the flat guides a call takes as its init or reference.

### Phase 2: Style sheet

Only where the game has no style sheet, or a kind has no reference picture; not for a settled figure's acting. Before the first options sheet, price the sheets as phase 3 prices calls and ask: "The style needs <k> options sheets (<kinds>), about <n> generations of <balance> left. OK?" Nothing is generated before the yes. Produces the **style sheet** (`style-sheet.json`, in the shape of [style-sheet.example.json](assets/style-sheet.example.json)), each line decided as kinds.md "The style sheet" says, and its picture, composed by script, and stops at the checkpoint written there.

### Phase 3: Plan and estimate

Produces the **plan** (`plan.md`): each piece with its route, its tool and calls, the generations of each call priced today by the free calls (tool-notes.md "Connecting and what is free") and a general image model's paid calls beside them, a probe first for a new kind (one direction, one frame, one candidate sheet, one gesture's first run) before the whole, a reserve of about a quarter for rolls thrown away, and the total against the balance.

Checkpoint: "To make <pieces>: about <n> generations, <reserve> of them for rerolls, of <balance> left this cycle<; <k> paid edits on <service>>; the first <probe> show the route before the rest. Drawn by code: <the regular parts, or nothing>.< Acting: <each gesture's parts; the idle's breath, blink and loop>.> OK?" Nothing is generated before the yes; a total that would pass the approved one stops the run for a new estimate.

### Phase 4: Make

Produces the **raw pieces**, each by its kind's route in kinds.md. For every generated piece:

1. Read the request again, word by word, with every earlier word about the same piece: each message adds to the list and rarely replaces it, and each shape, size, place and thing to leave out is in the picture.
2. Start small: a scene as a composition at half size, without colour, before the full picture; a new design at the size it will be drawn; a whole set with one piece end to end.
3. Every call carries the kind's reference picture as its style image and the palette where the tool takes them (tool-notes.md says which do not), so that every result is already in the style; a call from a settled picture or a guide goes by settled-pictures.md.
4. Look at each result before the next call, and roll again only what a look says is wrong, by itself.
5. Record each call with its inputs (words, guide, references, seed), its generations and its result id in the run's notes (`notes.md`), so that a candidate is generated again from its own call; the ids open downloads without a sign-in, so the notes stay private.

A brief that hands a piece to another agent says in its own words what is generated and what code may do, names the folder of settled pictures and lists the piece's open fixes: an agent briefed without the split drew a hand in code.

### Phase 5: Finish

Read finishing.md before this phase. Produces the **sheets**, in the game's format, by a finishing script, in that page's order, down to the sheet with its spec, its status, its open fixes and who touched it.

### Phase 6: Look, then show

Produces the **verdict** of each piece, by finishing.md "Before it is shown", every look in its order, the last in the game at 1×. A piece that fails goes back to its step under the verdicts below.

Checkpoint, each finished piece or set once: the picture in the game and the enlarged sheet, a line of what it is and how it was made, and what was left for the hand, where the team shares pictures, else the chat. "Good" settles it; a word about it re-enters at its step.

### Phase 7: Deliver

Produces the **delivery**: the sheets in the game's asset folder with their specs and statuses, through the repository's own check and its way of committing; the settled pictures in their folder; the style sheet where it changed; the notes (calls, generations spent against the estimate, what was thrown away and why; ids and links left out wherever others read them); the finishing scripts; and, in one message, what was made, the generations spent, what was drawn by code, and what is left for the hand.

## Verdicts

| Result | Verdict |
|---|---|
| An options sheet with no candidate the person wants | One more sheet with new directions in the descriptions; after a second, ask for a reference |
| A turned set with one direction wrong, or its rows off their labels | By tool-notes.md "Eight directions from a pick": the one drawn again alone, or each of the eight mapped to the way it faces |
| A sheet whose idle, face (but for what the figure's acting moves) or colours differ from the settled picture | Made again from that picture by settled-pictures.md |
| An animation that drops or swaps what the figure holds, grows a second head or points the wrong way | Roll that direction again in a group of its own, with what stays in the hands said; then the next mode; never the whole set |
| A walk that marches in place, resets its legs or jerks at the loop | Made again as a full cycle of both legs; never passed from two stills |
| A gesture whose face, cloth or hair breaks from the settled picture, rushed, overdone or wrong in anatomy | Back to acting.md for the part that broke; only it changes |
| Wrong anatomy on any figure in the frame, a line broken where a part was moved, a wrong composition, a focus that reads as something else at 1× | Redo before anything is shown; never shown with a note beside the flaw |
| Off-palette or half-transparent pixels, a grey halo, a rim not in the outline colour, on a piece that is no settled picture | The finishing script, not a redo |
| A new piece, or a part drawn anew in a picture, whose outline, detail or pixel size differs from the art beside it | Redo: a piece with the neighbouring art as the style image, or finished to the same rule; a part at the kept area's pixel size (pixel-size-and-detail.md) |
| Close but not perfect in a way the person would not see at 1× in the game | Accept, listed as left for the hand |

The reserve pays for the rerolls; a piece that needs more than its share stops for the person with what failed.

## Hard rules

1. What the person judges as art is generated; code draws a piece only where phase 1's table sends it: code-drawn art shown beside generated art was turned down.
2. A settled picture is the standard: its sheet's idle frame the way it faces, pixel for pixel, the start of every variant and change, laid beside each result before it is shown. No palette, snap, filter or new generation moves it without the person's word, and a settled face comes through every change unchanged, measured, but for what the figure's acting moves (acting.md).
3. Before a picture is settled, generate, do not edit again: an edit redraws every pixel, and edits on edits smear the picture; two edits that fail are followed by a new generation.
4. The view, the grid, the palette and the reference pictures are fixed before more than one piece of a kind is made: every piece made before a change is redrawn after it.
5. One decided picture is shown, not a menu, each piece asked for in it once. Candidates go only where the look is truly open and the person wants a sheet; a comparison is a picture of its own, only where they must choose.
6. Nothing finished is put to the person before it was looked at enlarged, moving and in the game, nor with a flaw a verdict sends back: their time is the dearest part of the loop.
7. Approved with fixes is not approved: the fixes stay listed in the piece's spec until each is in its pixels, and the list is read before anything is shown or filed as final.
8. A pass over many pictures (a filter, a new outline, a colour change) is shown on one or two first; a picture that is shown is never smoothed, filtered or scaled by a fraction.
9. Spend follows the plan: priced by the free calls before, counted after each call, stopped before the approved total is passed.

## Terminology

| Term | Meaning |
|---|---|
| Reference picture | The picked picture of a kind, given as the style image of every call that draws that kind |
| Options sheet | One call's candidates of different designs, numbered on one picture, enlarged, with a recommendation |
| Pick | The candidate chosen from an options sheet; a settled picture once the person calls it right |
| Settled picture | A picture the person who decides the look called right; kept unchanged, the standard for all that is made of it |
| Guide | A picture made by script or from an earlier result, given to a call as its init or reference and never shown |
