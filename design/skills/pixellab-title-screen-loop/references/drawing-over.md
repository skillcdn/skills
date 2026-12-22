# Drawing over the guide

Read before phase 5, after [hand.md](hand.md). "One run" and "approved loop" are what [timing.md](timing.md) says they are.

This is the generated part, each step in the approved plan (hand.md "The calls and their price"). The tools here are PixelLab's, checked 2026-12; read each again with the free `search_help(tool="<name>")` for its sizes and frames.

1. **In-betweens, as a source of poses**, where the rig does not give one that reads; one run went without. `animate_image` and `animate_image_pixminimax` take a first and a last frame. Give both the closed and the open guide, words for the order ("the thumb lifts first, then the index finger opens, the other fingers follow one after another, the open hand holds"), and compare one run of each. One opened four fingers as a block; the other led with the index finger. Take from them the order, the spacing and single frames. Neither was used whole: nails turned to the front, a finger shortened, objects appeared. Frame 0 of the result is the input: leave it out when joining runs.
2. **Overdraw of chosen frames.** `edit_animation` makes one change on every frame and keeps each pose. Give it the guides or the picked frames in order, a palette sampled from the painting, and words for the drawing, not for the pose ("fleshy fingers with outlines as wide as the painting's, flat skin in two steps with a thin light edge, soft creases; keep every pose, the wrist and the thumb's direction; add nothing"). Give the style as pictures: in the first call the painted hand on the open pose's guide, in each later call two finished hands in the first slots, with the words that they are finished and the others are to be drawn like them. So three calls came back as one drawing, all 16 poses usable at the first try (one run). `get_image` shows only the first four pictures of a result; the others come from the download link it prints, with `?index=<n>`.
3. **Right pose, wrong material: do not repeat the call.** Told of a leather glove, the generator returned a bare hand's look, too light and with a thinner outline than the painting's, every pose exact (one run). Step 5 mends that; a repeat is for a pose that is wrong.
4. **Keep only the fingers.** The overdraw also changed the skin below the wrist and the glove. Take the finger area (of a full glove, the whole hand) by a mask that follows the guide, and keep the arm, the cuff and the glove from the painting or from their own layers.
5. **Match the colours.** Sample the ramp from the painting (skin: light edge, base, two shadows, outline; the other hand is the best source, for a glove the painted glove) and map every kept pixel to it by rank: the tone that covers most of the generated hand becomes the one that covers most of the painted hand, the next lighter and darker ones follow. By brightness alone, a hand that came too light stays too light. Take the outline from the guide, not from the generator. Smooth gradients and gloss that are left are flattened to the ramp's steps.

Without a generator, give the guides and the table to whoever draws, or choose an action that needs no new hand pose.

## The pixels, last

Look on black and on a flat light colour, enlarged:

- The skin is flat areas in two or three steps with a thin light edge, not a gradient. Continuous light on a hand is the first thing that reads as 3D.
- Where fingers meet, their light edges are parted by a shadow. Joined, they made closed fingers look a seventh wider at the root.
- A light pixel with no 2 × 2 block of skin under it is suspect; nails, creases and true gaps are meant, and a painted hand has some of its own (30 in one): the new ones hold no more than it does. Clean them in every frame of the run, the return included.
- One outline, as wide as the painting's (two pixels in one run), not a second one from the glove beside it.
- In its place in the picture: where the hand's outline comes within a pixel of another (a fist beside a coat), the thread of background between the two reads as a stray line. Close it.
- After any turn by code, each picture is sampled once, by nearest pixel, from its original. Never turn a turned picture.
- Compare both arms: width, light and shadow colours.
