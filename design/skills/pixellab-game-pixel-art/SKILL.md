---
name: pixellab-game-pixel-art
description: "Makes a game's pixel art with PixelLab: a style sheet first, then characters in eight directions with their animations, buildings, tiles and map backdrops, effects, UI pieces and scenes, in one style. Use when a user says \"make the sprites for our game\", \"a pixel-art style sheet for our game\", \"draw this unit in eight directions with a walk and an attack\", \"we need a tileset and a map backdrop\", \"PixelLab art for the game\". How the whole game is produced and its week cut into tasks is godot-game-production; looks for a page or a deck are html-design-variations. Fixes the view, grid, palette and a reference picture per kind with whoever decides the look, generates from them, draws regular shapes in code, finishes each sheet by script and looks at it enlarged and in the game before showing it. Generations are priced by PixelLab's free calls and spent on approval."
license: MIT
compatibility: Needs a PixelLab account with an API token, reached through PixelLab's MCP server (or its REST API from a shell); a shell with Python and Pillow, or another image library, for the finishing scripts; a way to look at an image; the game's repository or asset folder. Running the game for the in-game look needs its engine. Works in any agent that can call MCP tools or HTTP and run a shell.
metadata:
  author: skillcdn
  version: "1.2"
  tools: pixellab
skillcdn:
  translations:
    ko:
      title: PixelLab으로 만드는 게임 픽셀 아트 (스타일 시트부터 스프라이트, 맵, 이펙트까지)
      description: "PixelLab으로 게임의 픽셀 아트를 만듭니다. 스타일 시트를 먼저 정하고, 8방향 캐릭터와 그 애니메이션, 건물, 타일과 맵 배경, 이펙트, UI 조각, 장면 그림을 한 결로 만듭니다. '우리 게임 스프라이트 만들어줘', '게임 픽셀 아트 스타일 시트 잡아줘', '이 유닛 8방향으로 걷기랑 공격까지', '타일셋이랑 맵 배경이 필요해', 'PixelLab으로 게임 그림'이라고 할 때 쓰세요. 게임 제작 전체와 한 주를 작업으로 나누는 일은 godot-game-production, 페이지나 덱의 룩은 html-design-variations입니다. 모양을 정하는 사람과 시점, 격자, 팔레트, 종류마다 기준 그림 하나를 정하고 그것에서 생성하며, 규칙적인 모양은 코드로 그리고, 시트마다 스크립트로 손질하고, 보이기 전에 확대해서, 그리고 게임 안에서 봅니다. 생성 비용은 PixelLab의 무료 호출로 매기고 승인을 받은 뒤 씁니다."
---
# A game's pixel art with PixelLab

A game and the pieces it needs go in; finished sprite sheets come out, in the game's own format and folder, every pixel on the palette, each one looked at enlarged and in the game before anyone is asked to judge it. The work starts from a style sheet (one view, one grid, one palette, one reference picture per kind of piece), because every piece generated from the same references keeps one style, and a change of view or grid after the pieces exist redraws them all. Generation makes new pictures; an edit redraws the whole picture and each one drifts it further, so a picture that is wrong is generated again, not edited again. What is regular is drawn by code, which is exact.

## How the user is involved

- **Questions:** in one message, only what the game and the request leave open: who decides the look ("Who picks among candidates and says a picture is right: you, or someone I should show it to?"), what to make where the request names only a kind ("Which pieces, and for which screen: a list like 'four units, their walk and attack; two buildings' is enough"), and a reference where the game has no art yet ("Is there a game or a picture whose look you want, a screenshot or a link?").
- **Checkpoints:** the style sheet, where the game has none: the price of its options sheets first, then the sheet with the options sheet of each kind and a recommended pick; the plan with its generations, before the first paid call; each finished piece or set, shown once, enlarged and in the game; the delivery.
- **Go-ahead:** "go ahead alone" ends the stops of taste for pieces of a kind whose reference picture is fixed, and the recommended pick is taken where the person is away, said so. It never skips the spend approval, the first reference picture of a kind, or a change of the view, the grid or the palette.
- **Changes mid-run:** a word about one picture re-enters at that picture's own step, regenerated, never edited twice; a word about the style (lighter, another outline, another view) re-enters at the style sheet, and the plan is priced again for what it redraws.

## Requirements

| What | Used for |
|---|---|
| PixelLab, through its MCP server at `https://api.pixellab.ai/mcp` with the user's API token as a Bearer header | Every generation, the balance, the prices, the downloads. With only a shell, the same operations are the REST API's at `https://api.pixellab.ai/v2`, named in its OpenAPI document; the tool names here are the MCP's |
| A shell with Python and Pillow (or another image library) | The finishing scripts, the sheets, the enlarged views, the checks |
| A way to look at an image: the host's image reader or a browser pane | Every verdict is made by looking |
| The game: its repository or asset folder, and its engine where the game runs | The format a sheet must take, the art there is to match, the in-game look |

Before the first message: call `get_balance` (free); it says the plan and the generations left. Without the MCP server or a token, say what to add (the token is made on PixelLab's account page and given to the agent as a secret, never in a file or a message) and stop. Without a way to look at an image, stop: nothing here is judged blind. Without the engine, or where the screen a piece is for does not exist yet, pieces are checked on a mock-up of that screen composed by script at its size and whole-number scale, and the delivery says the in-game look was not seen. How PixelLab behaved in these phases, by topic, is [tool-notes.md](references/tool-notes.md): read it before phase 3.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on matching what exists takes this form here: the game's style sheet, asset format and existing art are read first and win; a style sheet is written only where the game has none, and a reference picture only for a kind that lacks one. The pack's rule on starting from a reference takes this form: the options sheet drawn with the reference as its style image is the variation, and a picture from nothing is made only where no reference can be had, said so.

## Inputs

| Input | Source |
|---|---|
| The game | Its repository or folder, from the request or the working directory. Read: the style rules (a style page, a palette file, reference pictures), the asset format (how a sheet, a cell, an anchor and a picture's id are laid out, and the check that reads them), the art already in the game, and the screen size. A game with no asset format yet takes the default in [finishing.md](references/finishing.md) "The sheet", proposed at the style-sheet checkpoint; with no art check, the checks by the numbers stand in, said so. |
| The pieces | From the request, as a list: each piece's kind (character, building or prop, ground and map, effect, UI piece, scene), its name in the game, its size or cell, its directions, its animations and states. A kind with no number ("the buildings") is counted from the game's data or asked. |
| Who decides the look | The request or the game's documents; else asked (above). An agent may give the verdict on a piece of a kind whose reference is fixed; a new reference, a new kind and the style are the person's. |
| The reference | The game's own reference pictures and art first; else what the user gives; else candidates the run finds (published games of the genre the user names, by a web search; without one, the user is asked for a screenshot), picked by the user. |
| Everything else | Derived and shown with the plan: the route of each piece (generated, drawn by code, or mapped from a piece that exists), its tool, its calls and generations, the finishing steps, where the files go. |

## Workflow

Each phase produces a named artifact in a run folder outside the repository (`<scratch>/pixel-art/<game>/`, `<scratch>` the host's scratch folder or one the user names) until the finished sheets are written into the game.

### Phase 1: Frame

Produces the **frame**: the balance, the game's style rules and format as read, the pieces, and the route each piece takes, by this table:

| The piece | Route | Why |
|---|---|---|
| A figure, a creature, a building, a prop, a scene, a texture: anything organic or detailed | Generated | What models do well and code does badly: a hand drawn by code three times cost more than twenty generations would have |
| A die's body, a panel or a frame cut for 9-slice, a ring, a bar, a geometric mark or icon, a digit, a grid line, rails and pipes on a projection | Code | Exact edges, exact symmetry, any size; a generated one is never quite regular, and its states are free once drawn |
| Dust, smoke, debris, sparks, a shadow under a figure, a screen shake or flash | Code, or PixelLab's free effect workbench | A few shaded shapes read better than a generated cloud, which comes out cartoonish or as flat blobs |
| A faction's version, a state (lit, pressed, damaged colours), a night version | Mapped from a finished piece by colour tables | No new generation, and the shapes stay identical |

### Phase 2: Style sheet

Only where the game has no style sheet, or a kind has no reference picture. Read [kinds.md](references/kinds.md) "The style sheet" and [tool-notes.md](references/tool-notes.md) before this phase. Before the first options sheet, price the sheets as phase 3 prices calls and ask: "The style needs <k> options sheets (<kinds>), about <n> generations of <balance> left. OK?" Nothing is generated before the yes. Produces the **style sheet** (`style-sheet.json`, in the shape of [style-sheet.example.json](assets/style-sheet.example.json)) and its picture, composed by script (swatches of the ramps, the references at 1× and enlarged, the cells side by side): the one view every piece shares; the screen size and the art grid, scaled to the screen by whole numbers only, sized as kinds.md says; the palette, a published one or one sampled from the reference, split into ramps by material and by faction; the outline and the light; the cells and anchors by size class; and one reference picture per kind, each the pick of an options sheet (an options sheet of different designs, numbered, with a recommendation).

Checkpoint: "The style for every piece: <view>, <grid> scaled ×<n> to <screen>, <palette> of <k> colours, <outline>, light from <side>. Sheets as <the game's format, or the default>. Reference pictures: <kind: pick>, each recommended from its options sheet (attached). Everything after this is generated from these, and a change to the view, the grid or the palette later redraws what was made. Pick or change; OK keeps my picks."

### Phase 3: Plan and estimate

Read [tool-notes.md](references/tool-notes.md) before this phase. Produces the **plan** (`plan.md`): each piece with its route, its tool and calls, the generations of each call priced today (the tool's description lists its prices, `search_help(tool="<name>")` returns its full reference, `get_pro_flash_capabilities` prices a size; all free), a probe first for a new kind (one direction, one frame, one candidate sheet) before the whole, a reserve of about a quarter for rolls thrown away, and the total against the balance.

Checkpoint: "To make <pieces>: about <n> generations, <reserve> of them for rerolls, of <balance> left this cycle; the first <probe> show the route before the rest. Regular parts drawn in code: <list>. OK?" Nothing is generated before the yes; a total that would pass the approved one stops the run for a new estimate.

### Phase 4: Make

Produces the **raw pieces**, each by its kind's route in [kinds.md](references/kinds.md), read before this phase. For every generated piece:

1. Read the request again, word by word: each shape, size, place and thing to leave out is in the picture, read as how the picture must look, not only as where things stand.
2. Start small: a scene as a composition at half size, without colour, before the full picture; a new design as an options sheet at the size it will be drawn; a whole set with one piece end to end.
3. Every call carries the kind's reference picture as its style image and the palette where the tool takes them (tool-notes.md says which do not), so that every result is already in the style.
4. Look at each result before the next call, and roll again only what a look says is wrong, by itself.
5. Record each call, its generations and its result id in the run's notes (`notes.md`); the ids open downloads without a sign-in, so they stay in private notes.

### Phase 5: Finish

Read [finishing.md](references/finishing.md) before this phase. Produces the **sheets**, in the game's format, by a finishing script kept beside the notes and run again on any piece drawn again, in that page's order: alpha, palette, specks, rim, cut frames, frames from the piece's own frames, placement, then the sheet with its spec, its status and who touched it.

### Phase 6: Look, then show

Produces the **verdict** of each piece, by finishing.md "Before it is shown": the sheet enlarged (2× for a sheet, 4× to 6× for a face or a scene) and every frame of every animation, by the checklist there; then the game's own check of its art; then the piece in the game at 1×, next to the art it will stand beside, on the screen it is for (a screenshot or a short clip from the game). A piece that fails goes back to its step under the verdicts below; only a piece that passed is shown.

Checkpoint, each finished piece or set once: the picture in the game and the enlarged sheet, a line of what it is and what was left for the hand, where the team shares pictures, else the chat (a new message for a new topic, short). "Good" moves it on; a word about it re-enters at its step.

### Phase 7: Deliver

Produces the **delivery**: the sheets in the game's asset folder with their specs and statuses, through the repository's own check and its way of committing; the style sheet where it changed; the notes (calls, generations spent against the estimate, what was thrown away and why; ids and links left out wherever others read them); the finishing scripts; and, in one message, what was made, the generations spent, what was drawn by code, and what is left for the hand.

## Verdicts

| Result | Verdict |
|---|---|
| An options sheet with no candidate the person wants | One more sheet with new directions in the descriptions; after a second, ask for a reference |
| A turned set with one direction wrong (the pick faced the viewer) | Draw the one again alone, matched to the good ones (tool-notes.md) |
| A turned set with its rows off their labels (the pick faced three-quarters) | Map each of the eight to the way it faces; where every direction is faced once, read the rows by that mapping and keep it, else turn the set again from the straight-front rotation or, with none, ask new candidates facing the viewer (tool-notes.md) |
| An animation that drops or swaps what the figure holds, grows a second head or points the wrong way | Roll that direction again in a group of its own, with what stays in the hands said; then the next mode; never the whole set |
| A picture an edit did not fix, twice | Generate it anew from the request and the reference; no third edit |
| Anatomy wrong (a missing neck or upper arm, a hand too many, a joint bent the wrong way), a wrong composition, or a look the person fixed drawn differently | Redo, from a new small composition or from the fixed picture; never patch it |
| Off-palette or half-transparent pixels, a grey halo, a rim not in the outline colour | The finishing script, not a redo |
| A new piece whose outline, detail or pixel size differs from the art beside it | Redo with the neighbouring art as the style image, or finish it to the same rule |
| Close but not perfect in a way the person would not see at 1× in the game | Accept, and list it as left for the hand |

The reserve pays for the rerolls; a piece that needs more than its share stops for the person with what failed.

## Hard rules

1. Generate, do not edit again. An edit redraws every pixel (one asked to recolour a single piece of clothing changed nearly every pixel of a 64-pixel figure and left the palette), and edits on edits smear the picture; two edits that fail are followed by a new generation. A mark painted by script on a finished sheet is not an edit: every other pixel stays.
2. Regular shapes are drawn by code (phase 1's table): a generated die or panel is never regular, and its states cost generations that code makes free.
3. The view, the grid, the palette and the reference pictures are fixed before more than one piece of a kind is made: every piece made before a change is redrawn after it.
4. One decided picture is shown, not a menu. Candidates go to the person only where the look is truly open (a new design, a new reference, a choice of mood), as one numbered sheet with a recommendation.
5. Nothing finished is put to the person before it was looked at enlarged and in the game; candidates go as their numbered options sheet, enlarged. The person's time is the dearest part of the loop, and what an agent can see, the person should not have to point out.
6. A pass over many pictures (a filter, a new outline, a colour change) is shown on one or two first; pixel art is never smoothed, filtered or scaled by a fraction.
7. Spend follows the plan: priced by the free calls before, counted after each call, stopped before the approved total is passed.

## Terminology

| Term | Meaning |
|---|---|
| Style sheet | The view, grid, palette, outline, light, cells and reference pictures every piece of the game shares |
| Reference picture | The picked picture of a kind, given as the style image of every call that draws that kind |
| Options sheet | One call's candidates of different designs, numbered on one picture, with a recommendation |
| Pick | The candidate the person chose; it becomes a reference picture or the first frame of a piece |
| Route | Generated, drawn by code, or mapped from a finished piece |
| Probe | The smallest call that shows whether a route works before the whole is paid for |
| Ramp | The colours of one material or faction from dark to light, within the palette |
| Rim | The opaque pixels next to clear ones, which the outline rule governs |
| Cell, anchor | A frame's box in the sheet, and the pixel in it that stands on the game's point |
| Finishing script | The script that turns raw results into the game's sheets, kept and run again |
