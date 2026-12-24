# The style sheet

Phase 2 reads this page, only where the game has no style sheet or a kind has no reference picture.
It is fixed once, with the person who decides the look, before more than one piece of a kind exists.
Each line is a decision, written in `style-sheet.json`:

- **The view.**
  One view for everything that stands on the field (top-down, a low or high three-quarter view, an isometric 2:1 quarter view, side-on): units, buildings and ground drawn from different angles never sit together.
- **The screen and the grid.**
  The screen size, and the art grid scaled to it by a whole number only (a grid of half the screen drawn at ×2): a picture is never stretched, rotated or scaled by a fraction.
  Where the game has no art yet, the sizes come from what the screen must hold: the tile is the grid's height over the rows of ground a player must see at once, taken to a size the tools draw; a figure stands about one to two tiles tall; a larger size buys detail and costs more generations and fewer candidates a sheet.
  The engine's settings that keep pixels whole (nearest filtering, whole-number scaling) are the game's: where they are not set, the checkpoint says so, for the game's developer to change.
- **The palette.**
  A published palette, or one sampled from the reference pictures, split into ramps by material, and a ramp set for each faction or side: one side's pieces use its ramps and the shared ones, so a stray shade never lands on the other side's colour.
  No half-transparent pixels: a shade or a fog is a dither of whole pixels.
- **The outline and the light.**
  The outline's colour and width, and whether light parts (steam, sparks, glints) keep it; the side the light comes from, the same in every direction, so a direction is never a mirror of another; whether shadows are in the pictures or drawn by the game.
  For scenes, the light is written as a share: how much of a picture lies in deep shadow and how many lights it has ("two thirds deep shadow, one warm light").
- **Cells and anchors.**
  A cell size per size class and where the anchor stands (the feet, the base's middle), with room for a weapon's reach and an animation's motion inside the cell.
- **What the screen lays over a scene.**
  The rectangle of the caption box or the HUD, in the scene's pixels, read from the game or asked.
- **The tone in words.**
  The few phrases every prompt of a kind carries ("warm and hand-made", "clean and friendly") and the words that pull the wrong way: "cartoon" and "grin" drew chibi figures where the mood's own words did not.
  A correction against one picture's fault is not one of them.
- **One reference picture per kind.**
  A figure, a building, a ground tile, a UI piece, a scene: each picked by the person, made with the palette.

Where the game has accepted art and no written sheet, each line is read from that art, measured, the accepted pictures are its references, and nothing is generated for it.
Where the game has no art and the user no reference, the run finds candidates (published games of the genre the user names, by a web search; without a search tool, the user is asked for a screenshot) and the user picks.

## How a reference picture is picked

By the person's answer to the first message's question, which holds for the rest of the work:

- **A numbered sheet of options**: one call's candidates, each a different design (by `item_descriptions`, [tool-notes.md](tool-notes.md) "Options sheets of different designs"; a ground's options are a sheet of numbered independent tiles), one recommended.
  While they look, only what costs nothing goes on with the recommendation, and nothing is generated from it before the pick.
- **One picture to correct**: the design drawn once at its size, put in the game or on its mock-up and shown; a word about it changes only what it names, and it becomes the reference when they call it right.
  A person who chose this did not want options sheets again for units and icons, and still chose a scene's composition from small drafts ([scenes.md](scenes.md)).

A new unit, or a variant of a unit whose picture is settled, is no new design: it starts from that picture ([settled-pictures.md](settled-pictures.md)).

Before the first call, price the calls as phase 3 does and ask: "The style needs <k> <options sheets | first pictures> (<kinds>), about <n> generations of <balance> left.
OK?"
Nothing is generated before the yes.

The sheet's picture is composed by script: swatches of the ramps, the references at 1×, the cells side by side.
Checkpoint: "The style for every piece: <view>, <grid> scaled ×<n> to <screen>, <palette> of <k> colours, <outline>, light from <side>.
Sheets as <the game's format, or the default>.
Reference pictures: <kind: pick> (attached).
Everything after this is generated from these, and a change to the view, the grid or the palette later redraws what was made.
Pick or change; OK keeps my picks."
