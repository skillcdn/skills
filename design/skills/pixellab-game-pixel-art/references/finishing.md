# Finishing a sheet, and looking before it is shown

Phases 5 and 6 read this page.
The finishing is one script per kind, kept beside the run's notes and handed in with the pieces, run again on every piece drawn again: a fix made by hand is lost at the next redraw.

## The finishing script, in order

1. **Alpha**: every pixel fully clear or fully opaque.
2. **Palette**: every colour to the nearest colour of the palette measured in Lab, each piece limited to its side's ramps and the shared ones (a stray shadow otherwise lands on another side's hue).
   A colour range the nearest match puts on the wrong ramp (a muted blue going to grey steel) is taken to its ramp by its hue first.
   A pick drawn too dark is lifted before the mapping.
   This step is left out for a settled picture and for a sheet made from one, whose colours are the person's ([settled-pictures.md](settled-pictures.md) "A sheet from a settled picture" says which other steps run on it), and a finished scene is bound to a palette only after they were asked ([prompts-and-guides.md](prompts-and-guides.md) "The palette parameter").
3. **Specks**: parts of one or two pixels of a middle value, left by the mapping, cleared; loose parts of a few pixels not joined to the body dropped or turned to outline-coloured pebbles, unless they are meant to fly.
4. **The rim**: the opaque pixels next to clear ones, read pass after pass until none breaks the rule.
   A dark rim pixel is the outline in another colour and takes the outline colour where it is, so the silhouette does not move; a mid-grey pixel just outside the outline is the model's anti-aliasing halo and is cleared;
   a spur of one to four pixels off the body is cleared; a thin light part (a string, a wisp, a spark) gets an outline drawn outside it; a light edge keeps its light pixels and takes the outline outside them.
   Parts the style leaves without outline (steam, light) are named per sheet in its spec, never as a colour exempt everywhere, which lets other edges pass.
5. **Cut frames**: a part cut straight by the canvas edge is cleared when small, rounded off when large.
6. **Frames from the piece's own frames**: a part the idle frame has and an animation frame lost is copied back; a still body's animation frames are the idle with only the moving part's box from the animation, so the body does not shimmer; only a motion that points the wrong way is rolled again.
7. **Placement**: every frame's canvas centred on the cell or placed on the anchor by the lowest pixel of the body (not of a weapon's tip), one shift for every frame of a building so it does not jump; the cell's edge pixels left clear.
8. **The sheet**: rows and columns in the game's order (directions, then idle, walk, attack and states, each direction by the way it faces where the run's notes keep a mapping of a three-quarter pick, not by PixelLab's label), wrapped so that no texture passes the engine's largest size (a long one-row sheet that passed every other check showed nothing at that limit), and its spec written:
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

## Before it is shown

Look at it, in this order; a piece that fails any line goes back to its step.

**Enlarged** (2× for a sheet, 4× to 6× for a face or a scene, on the ground colour it stands on):

- Every figure in the frame, whether it changed this round or not: a figure next to the one redrawn kept two right hands for several rounds because only the changed figure was checked.
- Hands: how many, which is left and which right, the thumb on its side, five digits.
  Twist: the palm turns the way the forearm points (a forearm pointing outward with its palm to the viewer passed a review).
- Each limb traced from its joint at 2×: head to neck to shoulders, an upper and a lower arm from the shoulder and not from the chest's middle, bending the right way, what is in front of what.
- A part that was moved, flipped or rescaled: every line of it traced at 4× for breaks and an even width (the middle of a railing gone, an outline turned thick and thin).
- A part drawn anew inside a picture (an inpaint, an edit put back, a band): its pixel size measured against the kept area's, and every seam and tile boundary traced ([pixel-size-and-detail.md](pixel-size-and-detail.md) "A part drawn anew at the kept pixel size").
- Proportions and size: head to body, the main figure as large on the screen as the scene needs, nothing cut at a joint or the head by the frame.
- Nothing from the wrong world or period, nothing a small shape turns into (a skull, a letter, a face), none of a style image's own objects leaked in, no readable text.
- Every frame of every animation, in every direction, including the states only reached late (a full gauge, the last frame of a collapse).
- What was asked, word by word, over every message about the piece, and what was asked to be left out.

**At 1×**: the focus object, an emblem or an icon read as what it is at the size the game shows it: a small medal read as a ball of fire.

**Moving**: motion is judged over its whole cycle in play order, never passed from two stills.

- The clip at game speed where the host plays one; else, or as well, a strip of 8 to 12 consecutive frames of one unit and the sheet's rows in play order, to see the cycle close, with the measure below.
  A verdict given without a clip played says so.
- A walk holds both legs' steps, and its stride matches the ground the game moves the figure over ([tool-notes.md](tool-notes.md) "Animations": four frames marched in place).
- A script that measures the body's shift between neighbouring frames finds a shuffle: a joint of the loop up to 0.3 px read smooth, over 1 px read as a jerk (2026-12).
- Frames taken from an encoded clip by a fast seek snap to keyframes, so "consecutive" frames jump: take them by exact frame number, or from the engine's PNG sequence.
- A recording runs at its own rate, not the game's: at 60 fps, a game that changes its picture 20 times a second shows each picture on three recorded frames.
  Timing is read in picture changes.
- A crowded clip cannot show one unit: measure its sheet in play order, and ask whoever builds the game for the counts in play (how often an animation restarts, how often a direction snaps).

**Beside the settled picture**, where the piece comes from one: at the same scale, at 4×, the settled picture next to every idle and one row of each animation, for hands, face and colours; a changed part measured before and after.

**Beside the reference**, where the person named a picture as the look they want or already called pictures of the piece's kind right: the new pictures on one sheet with them, all at one scale, a set whole.
Then every picture of the sheet measured alike, by script: the share of its visible pixels with R+G+B under 191 and the share over 574 (a quarter and three quarters of 765), its colours (how many, and which the bright pixels take), its pixel grid, its line weight and its share of edge pixels (pixel-size-and-detail.md).
The named picture sets the numbers; where none was named, those called right do.
How far off fails is fixed before the first new picture is measured: the spread among the pictures called right, or with one picture a margin written in the notes.
What the request itself asks otherwise (another light, a scene by day) is no failure.
A set whose every picture had passed the looks above was turned down twice: its reference measured about 70% dark round a single light, the new pictures evenly lit and no two drawn alike (2026-12).

**By the numbers**: the game's own art check (format, palette, alpha, rim, cell edges) or, where it has none, a script that checks the same, said so; and a script for what no check holds yet (pixels off the palette in a screenshot of the running game, the brightest pixel where the focus should be, a diff that only the part asked for changed).

**In the game, at 1×**: a screenshot or a short clip of the screen the piece is for, from the game's own run (a seed and a time that show it) with the sheet in a scratch copy of the game or in its working tree, not yet committed, next to the art it stands beside; where that screen does not exist yet, the mock-up at its size ([kinds.md](kinds.md) "Screen mock-ups"), said so.
Compare its outline, its pixel size and its detail with its neighbours: a new piece that is finer, rougher or outlined differently stands out more than one that is plain.
A mock-up that looked right is looked at again once it is in.

**Then measure, do not guess**: where someone says a piece is too tall or too dark, measure it against the style sheet and the reference before redrawing.

## Showing it

- **One clean picture**: the piece in the game and the enlarged sheet.
  A request to see several new pieces is answered with one picture that holds each piece asked for once, with no old pieces, no duplicate candidates and no two versions of one.
  A set is shown whole, in one picture.
  Ahead of it go only a scene's small composition (kinds.md "Scenes and story pictures") and the one piece that proved the route, a stop as any finished piece is: the rest waits for its yes unless the go-ahead covers its kind.
- **A line of how it was made**, so the person knows what they are judging: the tool, the size, whether it is a new generation or an edit, what served as reference or guide, and "2×" where it was doubled.
- **Then** what it is, what was left for the hand (what a person with a pixel editor would still mend, listed), and the question, in the place the team shares pictures, else the chat: a new message for a new subject, not a reply deep in an old thread.
  Where someone else is already showing the same thing, the picture goes under theirs.
- A decision the person made is recorded where the team keeps decisions, else in the run's notes, as who decided what (of a motion, which version and what the yes covered) and when, with a link, never their words copied.
  A picture they called right goes into the folder of settled pictures the same day.
