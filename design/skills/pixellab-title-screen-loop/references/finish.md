# Putting it together, closing the loop, exports, and a word about it

Read before phase 7; "The check" serves the block-out already.
Everything here is free.

## One renderer

Write one function, `frame(i)`, that lays one frame together from the plates, the layers and the table, on the working grid, in the painting's order of what covers what.
Usually: background and what hangs in it; smoke; shadows on the floor; body with sleeve and arm; cuff and palm in the order of the pose ([hand.md](hand.md) "The heel and the cuff"); then the held object and the front fingers, or, once it is free, the fingers and then the object.
All positions are rounded once, here.
Nothing is scaled, smoothed or saved in between.

Draw random things (sparks, flicker) from the frame number modulo N, so that every render is the same and the loop closes.

## Closing the loop

- `frame(N)` must equal `frame(0)`, pixel for pixel.
  The table's row N is its row 0; everything computed (smoke, hair, swings) is really carried on to N. Taking N modulo the length for those makes the comparison true for anything.
- Store only 0 to N − 1.
  The first frame stored twice is a hitch.
- What carries a state from frame to frame (smoke, hair) is run until it repeats, or is back at rest before the end.
- Play it round and round and look at the join: the step from N − 1 to 0 should be about as large as its neighbours.
  A number does not show a pause.

## Exports

| File | How |
|---|---|
| Frames | `f00.png` on, working size, lossless. Every other file is made from these |
| Sheet | Row by row, no margins, the columns and the reading order written beside it; no side longer than the engine's largest texture |
| WebP or GIF, to look at | Lossless WebP, endless, each frame's length given in whole milliseconds: where the rate does not divide 1000, frame k lasts round(1000 · (k + 1) / fps) − round(1000 · k / fps), or the preview runs off its time. A GIF counts in hundredths of a second: at 8 a second give its frames 120 and 130 ms in turn; 120 for all played at 8.3. One palette for the whole loop, where it has 255 colours or fewer, keeps every colour exact |
| Video, where the game plays one | Enlarged by 2 or more, nearest neighbour, the table's own rate. The usual `yuv420p` keeps one colour for 2 × 2 pixels: at 1×, 4 % of one frame's pixels came back off by more than 16 levels of 255, at 2× none. Look at eyes, nails and thin outlines in it |

```sh
ffmpeg -framerate 8 -i 'frames/f%02d.png' -vf 'scale=iw*2:ih*2:flags=neighbor' \
  -c:v libx264 -crf 10 -pix_fmt yuv420p -movflags +faststart loop.mp4
```

Enlarge once, at the very end, by a whole number, by nearest neighbour.
A video joins only as well as its player loops: say whether it was tried in the game's engine.

## The check

By script or by hand: the number of frames; sheet and WebP read back equal to the frames; the video's size, rate, frame count; every frame against the painting; a version against the last one shown.
`scripts/check_loop.example.py` does it (Python with Pillow; `ffprobe` for the video).
It serves the block-out already, with the first line alone:

```sh
python3 check_loop.example.py --frames frames --fps 8 --closing closing.png --painting painting.png --moving moving \
  --sheet sheet.png --columns 6 --webp loop.webp --video loop.mp4 --video-scale 2 \
  --baseline last-shown --allow allow.png
```

- `--painting`, on the working grid, is hard rule 1 measured: outside `--moving` every frame is the painting.
  Let the renderer write `--moving` from its own masks, not from the difference it is to judge: white on black, one picture for each frame: the hand, the object, the shadow, whatever the painted hand uncovers, and the fire, smoke or body pixels the table moves.
  In a frame that holds the painted hand, leave the hand black: then it is measured too, and a block-out that held the rig's hand there failed in every frame of the hold (one run).
  One picture for the whole loop, all of them laid together, is allowed and says less.
- `--allow` is another area, for `--baseline`: only what this version was meant to change, its old place and its new one ("A word about it", below).
  The first baseline is the accepted block-out's frames, with the hand, the object and what they uncover allowed.

An encoder may join held frames that are identical into one longer frame: compare a WebP by time, not by its count.

## Look, before showing it

1. At the game's size and rate, played, the menu laid over it: does the action read, and only then the rest?
   A hand behind its own cuff passed every still frame and was seen at once in play (one run).
   Whoever cannot watch a clip says so with it, and asks the person to look there first.
2. Slowed to a quarter, twice as large: the release and the frames on both sides; the open pose; the middle of the return; the first contact.
3. Frame by frame: the last closed frame, the release, the widest pose, the return's worst overlap, the last and the first.
4. With the front arm switched off.
5. Painting and open pose side by side at the same scale: outline, skin colours, glove, the size of the hand.

## A word about it

Write each word down as one line before touching anything:

| Where | Frames | What changes | What must not | Seen by |
|---|---|---|---|---|
| wrist, throwing hand | 6–11 | farther out before, quicker in at the release | the fingers' poses, the object after the release, body, background | the wrist's angle per frame |

- Ask which part, when the word fits several: "weak" can be the wind-up, the release or the hold.
- Change it at its source (the table, the rig, a plate, one layer) and render again.
  Never repair the finished frames.
- Then compare every frame with the last version shown: outside the area allowed to change, no pixel differs, and no frame changed that the line does not name.
  The allowed area holds the part's old place and its new one.
  A leak is a mask or a layer order that is wrong, and is mended before anything else (`--baseline`, `--allow` of the script).
- Show old and new beside each other at the same rate, the part enlarged, and say what did not change.
- Say what was approved as well: later rounds start from that list.
