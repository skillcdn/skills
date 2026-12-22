# The scene: plates, body, face, smoke, fire, things that hang

Read "Plates" before phase 4, the rest before phase 6; "Smoke" and "Fire and sparks" already for the block-out, where the picture has them.

## Plates

A plate is what lies behind something that moves, whole.

1. List what the block-out uncovers, frame by frame: the background behind the hand, the object and the lamp; the arm or the clothes behind them; what an object painted at rest hides. Those areas are the only ones restored.
2. Restore each once, by an edit or a masked inpaint of the original, never by a new picture: a new one comes in another hand. Say what is removed and what goes on behind it ("the hand and the object are gone; the wall and its window frame go on as on the left"). PixelLab's masked `inpaint_image` and `inpaint_image_pro_flash` keep everything outside the mask; compare their sizes and prices by `search_help` and `get_pro_flash_capabilities`. A larger picture goes in crops with room round the hole. What lies under the mask steers the result: a flat fill in the scene's own colours, laid there in place of the hand, came back nearly as it was laid (one run; without the fill was not tried). Where the ground is only flat colour, that fill may do as the plate, tidied by code, with no call.
3. Bring the result to the working grid by whole pixels, lined up with the original.
4. **Put the original back over every pixel that was visible.** An edit of the whole picture redraws all of it: in areas nothing had covered, no pixel of one plate came back the same, and a tenth to a third were off by more than 8 levels of 255. Paste only the uncovered area, along edges that are drawn. The soft dark pixels beside a painted outline belong to that area, or they stay as slivers where the hand was. An outline that two parts share goes with one of them: say which, and draw the other its own. Then compare: outside those areas nothing differs.
5. Cut the moving things out along their drawn outline, each on a clear layer. Their own light stays with them.

A plate is made once. A background generated for every frame shimmers.

## The body is one piece

- **Skin, clothes, trim and seams move by the same whole pixels.** Moved apart, each piece slides on the next, and the person sees the cuts. This was sent back three times: the trunk apart from the collar, the trim pulled along by the shoulder, a torso in slices that only bobbed up and down.
- Mark first what does not move: a hand on an armrest, whatever the figure leans on, the cuff of the throwing arm. The movement fades to nothing toward them, over broad areas.
- Seated, the body turns a little about the hips: a couple of pixels sideways and one up or down is enough (approved loop: 2 and 1). Sideways and down together read as weight; straight up and down reads as a pump.
- Where two neighbouring areas differ by one pixel, let the step run through flat colour or along a fold, never across a bright line, a trim or an outline: cut there, it flickers.
- An arm that swings from the shoulder takes the sleeve and the shoulder's cloth with it, and not the neckline.
- A shift is whole pixels of the original, one step from the original each time. No blending, no frame made from the frame before.

## What follows

Hair ends, a scarf, whatever dangles: pin the root, let each part chase the one above it. Per part and per small step: acceleration = stiffness × (target − place) − damping × speed; twelve steps a frame, rounded once a frame (approved loop: stiffness about 1.3–1.6, damping 1.1–1.5, in frames; the ends moved 2 pixels). See that it is back at rest before the loop ends. Keep the order of layers where it hangs over clothes or a hand.

## The face

- Lashes, lids and the eyes' corners stay. A glance moves the iris with its highlight by one pixel, for the few frames of the release, and comes back. Eyes that followed the object all the way changed the face too often and looked unsure.
- A blink is half, closed, half, on the same centre, away from the throw. The mouth changes once and goes back once, by its corners.
- Everything in the face's own colours and pixels, on the grid. A face is never generated again.

## Smoke

Smoke whose outline sways stays in one place, like cloth, and was sent back. Let it flow:

- keep a density picture; in each frame every pixel takes the density from where the flow came from (one step back along it), a little less of it, and the source adds new density at the bottom;
- the flow rises, with a few slow eddies that widen as they climb; source and eddies repeat exactly once in the loop;
- run the loop until two rounds in a row are equal, and keep the last: four rounds are usually enough, very slow smoke takes more;
- cut the density into four or five steps of the painting's smoke colours, on the painting's grid, clear below the first step; drop loose groups under 6 pixels.

Follow one puff by eye: it must rise and vanish. Different sources get other speeds and starts.

## Fire and sparks

One run, meant to be quiet:

- **Fire** in pixel art is a few flat areas, one inside the other. Move the borders between them, not the areas: every strip of about three columns climbs or sinks by 0 to 2 pixels against the painting, in one or two waves over the loop, held for four frames at 8 a second, and is as painted at frame 0. It takes the painting's own pixels from the row it moved to, and stops at the fire's edge.
- **Sparks** are the painted ones: lift each off, fill its place from the pixels beside it, let it rise a pixel a frame with a small sway, lose half its pixels and its brightness on the way, and come again at its painted place. Each gets a period that goes into the loop a whole number of times (16, 24 or 48 frames of 48), so that they do not beat together. They pass behind the hand and the figure.
- Both are counted from the frame number ([finish.md](finish.md) "One renderer"). In the held frames they are all that moves.

## Things that hang

Pin the top. The whole thing turns about it as one, so the shift grows with the distance from the pin and each row moves by whole pixels. Restore what is behind it first, or its old place shows. Two swings of 3 or 4 pixels in six seconds are enough. A light inside moves with it.
