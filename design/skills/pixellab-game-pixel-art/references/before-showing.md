# Before it is shown

Phase 6 reads this page, before each piece or set is shown.
Every check, in this order; a piece that fails one goes back to its step.

## 1. What was asked

`asked.md`, line by line, over every message about the piece: each line is in the picture, each thing asked out is out, and a diff or a side by side with the last version shows nothing changed that no line names.
The open fixes in the piece's spec are read with it ([finishing.md](finishing.md) "Statuses").

## 2. Beside the accepted pictures

The new pictures on one sheet with every accepted picture of their kind, all at one scale, a set whole.
A sheet made from a settled picture is laid beside that picture at 4×: every direction's idle and one row of each animation, for hands, face and colours.
Looked at for: the number of lights and the share of darkness, the figures' size and the head against the body, the outline's weight and colour, how much is drawn.
A set whose every picture had passed the other checks was turned down twice: its reference was some 70% dark round one light, the new pictures evenly lit and no two drawn alike.
What the request itself asks otherwise (another light, a scene by day) is no failure.

## 3. Three measures

A picture reduced softly from a larger one is easy to miss by eye at its own size, and no single number shows it, since thin strokes shorten a run as smaller pixels do.
Three taken together do, on the still picture as it was drawn (a PNG, never a screenshot or a JPEG), opaque pixels only:

- **Colours**: how many colours, the commonest first, it takes to fill 95% of the picture.
- **Run**: over all rows and columns, the number of neighbouring pairs of pixels divided by the number of pairs whose colours differ, in pixels.
- **Near**: of all neighbouring pairs, the share whose two colours differ, but by no more than 24 of 765, red, green and blue added.

[picture_measures.py](../scripts/picture_measures.py) takes them where Python and Pillow are at hand: `python3 picture_measures.py <new pictures> --accepted <every accepted picture of the kind>` prints a line a picture and marks `OUT` what lies outside the accepted pictures' own lowest and highest; `--box x,y,w,h` measures one part of each alone.
Without it, any script or tool that counts the same takes them.

- **The bar is the accepted pictures' own range**, from every one of them at the same scale, and the more of them the surer: a range first set from a few was narrower than a picture already accepted.
  With one or two accepted pictures there is no range yet: the numbers are read beside theirs for a difference of kind (ten times the colours, a third of the run).
  On one game's 640 × 360 stills (illustrative): two accepted scenes 43 and 59 colours, runs of 3.78 and 4.85 px, near 5.6% and 2.1%; a scene sent back for its resolution 45,943 colours, 1.31 px and 51.2%.
- **`OUT` means: look at it again beside the accepted ones**, never redo.
  Of fourteen accepted scenes, each measured against the other thirteen, four were marked out on some measure; the picture that had come back for its resolution was out on all three at once.
  Out on all three, it is generated again at the right size, and no filter mends it; out on one or two, the eye beside the accepted pictures decides.
- A picture enlarged by a whole number is marked as at another scale: measure everything at 1×.
- Drawn smoke, a moving light and glow raise near (11 to 24% on accepted moving scenes): measure the still.
- Where the piece has a share of darkness written (the style sheet's light), it is measured too: the share of pixels with R+G+B under 191.

## 4. Enlarged

At 2× for a sheet, 4× to 6× for a face or a scene, on the ground colour it stands on; this is one's own check, and goes to the person only where they asked for enlargements.

- Every figure in the frame, whether it changed this round or not: a figure next to the one redrawn kept two right hands for several rounds.
- Hands: how many in the whole picture, which is left and which right, the thumb on its side, five digits; the palm turns the way the forearm points.
- Each limb traced from its joint: an upper and a lower arm from the shoulder, bending the right way, what is in front of what.
- A face that must not show does not; a figure's marks are on their sides.
- A part that was moved, flipped or rescaled: every line traced for breaks and an even width.
- A part drawn anew inside a picture: its pixel size against the kept area's, every seam traced ([pixel-size-and-detail.md](pixel-size-and-detail.md)).
- Nothing from the wrong world or period, nothing a small shape turns into (a skull, a letter, a face), none of a style image's own things leaked in, no readable text.
- Every frame of every animation, in every direction, including the states only reached late.

## 5. Under what the screen lays over it

The caption box or the HUD laid on the result by script, again, whatever the draft showed: everything that matters is clear of it.

## 6. Moving

Motion is judged over its whole cycle in play order, at game speed where the host plays a clip, else on a strip of consecutive frames; a verdict given without a clip played says so.

- A walk holds both legs' steps, and the feet's spread matches across the directions within a tenth ([characters.md](characters.md) "A walk").
- The body's shift between neighbouring frames, by script: a joint of the loop up to 0.3 px read smooth, over 1 px read as a jerk.
- What was to stay still is still: the count of changed pixels outside the moving part is none.
- Frames taken from an encoded clip by a fast seek snap to keyframes: take them by exact frame number, or from the engine's PNG sequence.
  A recording runs at its own rate: timing is read in picture changes.

## 7. In the game, at 1×

A screenshot or a short clip of the screen the piece is for, from the game's own run with the piece in a scratch copy or the working tree, next to the art it stands beside; where that screen does not exist yet, the mock-up at its size, said so.
The focus, an emblem or an icon reads as what it is at this size: a small medal read as a ball of fire.
Then the game's own art check (format, palette, alpha, rim, cell edges) or, where it has none, a script that checks the same.

Where someone says a piece is too tall or too dark, measure it against the style sheet and the reference before redrawing.

## Showing it

- **One clean picture**: the piece as the game shows it, each piece asked for once, with no old pieces, no duplicate candidates and no two versions of one; a set whole.
  Enlarged copies go with it only where the person asked for them: one person wanted the pictures alone.
  A scene is shown with the caption box and without.
- **A line of how it was made**: the tool, the size, whether it is a new generation or an edit, what went in as style, reference or guide, and "2×" where it was doubled.
- **Then** what it is, what was left for the hand, and the question, in the place the team shares pictures, else the chat: a new message for a new subject.
- A decision the person made is recorded where the team keeps decisions, else in the run's notes, as who decided what and when, with a link, never their words copied.
  A picture they called right goes into the folder of settled pictures the same day.
