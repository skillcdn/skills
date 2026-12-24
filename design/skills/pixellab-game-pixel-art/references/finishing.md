# Finishing a sheet

Phase 5 reads this page; a scene has no sheet and skips it.
The finishing is one script per kind, kept beside the run's notes and handed in with the pieces, run again on every piece drawn again: a fix made by hand is lost at the next redraw.

## The finishing script, in order

1. **Alpha**: every pixel fully clear or fully opaque.
2. **Palette**: every colour to the nearest colour of the palette measured in Lab, each piece limited to its side's ramps and the shared ones (a stray shadow otherwise lands on another side's hue).
   A colour range the nearest match puts on the wrong ramp (a muted blue going to grey steel) is taken to its ramp by its hue first.
   A pick drawn too dark is lifted before the mapping.
   This step is left out for a settled picture and for a sheet made from one, whose colours are the person's ([settled-pictures.md](settled-pictures.md) "A sheet from a settled picture" says which other steps run on it).
3. **Specks**: parts of one or two pixels of a middle value, left by the mapping, cleared; loose parts of a few pixels not joined to the body dropped or turned to outline-coloured pebbles, unless they are meant to fly.
4. **The rim**: the opaque pixels next to clear ones, read pass after pass until none breaks the rule.
   A dark rim pixel is the outline in another colour and takes the outline colour where it is, so the silhouette does not move; a mid-grey pixel just outside the outline is the model's anti-aliasing halo and is cleared;
   a spur of one to four pixels off the body is cleared; a thin light part (a string, a wisp, a spark) gets an outline drawn outside it; a light edge keeps its light pixels and takes the outline outside them.
   Parts the style leaves without outline (steam, light) are named per sheet in its spec, never as a colour exempt everywhere, which lets other edges pass.
5. **Cut frames**: a part cut straight by the canvas edge is cleared when small, rounded off when large.
6. **Frames from the piece's own frames**: a part the idle frame has and an animation frame lost is copied back; a still body's animation frames are the idle with only the moving part's box from the animation, so the body does not shimmer; only a motion that points the wrong way is rolled again.
7. **Placement**: every frame's canvas centred on the cell or placed on the anchor by the lowest pixel of the body (not of a weapon's tip), one shift for every frame of a building so it does not jump; the cell's edge pixels left clear.
8. **The sheet**: rows and columns in the game's order (directions, then idle, walk, attack and states, each direction by the way it faces as the run's notes name it, not by PixelLab's label), wrapped so that no texture passes the engine's largest size (a long one-row sheet that passed every other check showed nothing at that limit), and its spec written:
   cell, anchor, frames, timing (with each frame's hold where holds differ: a duration per frame, or frames repeated), status, open fixes, source and who touched it (a role, not a name).
   Where the game has no format, the default: one PNG per piece and animation, a row per direction in an order the spec lists, a column per frame, and beside it a JSON spec with those fields, the timing the game's or, where it has none, frames a second said in the spec for the game to tune; making the engine's own resources from them is the game's code.

A variant by colour (another faction, a state, a night version) is an exact colour table applied to the finished sheet, kept as data; draw with key colours a table can find, and keep those keys out of anything that must not change.

## Statuses

A piece moves through statuses the game's check knows (these three where it has none): a **draft** as generated and finished by script (the rim rule a warning), **cleaned** after the frame fixes and the rim (the rim rule an error), and **approved** once the person who decides the look said so of the piece in the game, or on its mock-up where the screen does not exist yet.
The status and who touched the piece are in its spec, so anyone can see what a piece still lacks.

Approved with fixes is not approved.
What the person asks for at or after an approval ("good, with these at the next redraw") is kept as a list of open fixes in the piece's spec, and the status stays short of approved until every one is in its pixels.
Before anything is shown or filed as final or confirmed, read that list and what was said about the piece since the approval.
A picture that still lacks a fix is shown, if at all, labelled as the old version from before the fixes: shown again as final, it read as the fixes ignored.
