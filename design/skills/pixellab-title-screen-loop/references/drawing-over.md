# The hands: turned first, then drawn over

Read before phase 5, after [hand.md](hand.md).
"One run" and "approved loop" are what [timing.md](timing.md) says they are.

Steps 1, 5 and 6 are code and free.
Steps 2 to 4 are the generated part, each call in the approved plan (hand.md "The calls and their price").
The tools here are PixelLab's, checked 2026-12; read each again with the free `search_help(tool="<name>")` for its sizes and frames.

1. **Turn a finished hand first.**
   A pose near a finished hand, the painted one or one already drawn, is turned from it, free up to about 7° at the wrist, tidied by a call up to about 17°.
   The angle is the hand's whole turn at the wrist.
   The finger joints may go along by some 6° each; a finger that opens by more comes from a drawing.
   - Take the held object out first and fill its place with the shade round it.
   - For each pixel of the new pose, ask the rig which spot of the hand's surface it shows, find that spot in the finished pose, and take the nearest pixel there, unblended.
   - Only the dark outline is left out: dark pixels within 3 of the edge take the nearest pixel farther in, and the thin light edge stays.
     Draw the new outline round the hand from the rig.
     The lines between the fingers come along with the pixels: do not add the rig's, or they double.
   - What the finished pose hid takes the shade tone.
     There the picture tears, above all at a finger that turns its end to the viewer: lay the plain guide in its place, a line where two fingers touch, and let a call of step 3 tidy it; or keep the turned palm and thumb and take the fingers from a drawing.
   - Turn only from a picture at its own pose, the painting or a hand drawn there, never from a turned one.

   In one run two poses, 4° and 7° from a drawn hand, were finished by this alone; three others, 8° to 17° from the painted one, filled one call, for their fingers, and kept 87 % of the turned pixels.
   It beats a drawing from the flat guide: it is the painted hand, and its creases stay where they were from frame to frame.
2. **In-betweens, as a source of poses**, where the rig does not give one that reads; neither run used them.
   `animate_image` and `animate_image_pixminimax` take a first and a last frame.
   Give both the closed and the open guide, words for the order ("the thumb lifts first, then the index finger opens, the other fingers follow one after another, the open hand holds"), and compare one run of each.
   One opened four fingers as a block; the other led with the index finger.
   Take from them the order, the spacing and single frames.
   Neither was used whole: nails turned to the front, a finger shortened, objects appeared.
   Frame 0 of the result is the input: leave it out when joining runs.
3. **Overdraw of the other poses.**
   `edit_animation` makes one change on every frame and keeps each pose.
   - **Tone the guide first, in the painted hand's shares.**
     Count how much of the painted hand each step of its ramp covers, and lay the steps on the guide in about those shares, as flat areas, deep where the painted hand is deep (the lower edge of the heel, the hollow of the palm).
     The generator keeps the light it is given: an evenly lit guide came back with 27 % light tones where the painted glove has 11 % (one run).
   - **Slots.**
     In the first call the painted hand takes slot 1, its object taken out and the place filled with the shade round it; the key poses follow (hand.md).
     A later call begins with one or two finished hands.
     Say that the first pictures are finished and the others are to be drawn like them.
     So all poses of two runs, 16 and 6, came back usable at the first try, as one drawing.
   - **Words** for the drawing, not for the pose, with a palette sampled from the painting: "fleshy fingers with outlines as wide as the painting's, flat skin in two steps with a thin light edge, soft creases; keep every pose, the wrist and the thumb's direction; add nothing".
     For a full glove: "thick soft leather in flat mottled patches, short dark creases at every finger joint, a dark hollow in the palm, a darker heel; no fingernails, no skin".
     That kept nails away and the poses exact, not the material: steps 4 and 6.
   - `get_image` shows only the first four pictures of a result; the others come from the download link it prints, with `?index=<n>`.
4. **Right pose, wrong material or tone: do not repeat the call.**
   Told of a leather glove, the generator returned a bare hand's look on the flat guides, too light and with a thinner outline than the painting's, every pose exact (one run).
   Step 6 mends that; a repeat is for a pose that is wrong.
5. **Keep only the hand.**
   The overdraw also changed the skin below the wrist and the glove.
   Take the finger area (of a full glove, the whole hand) by a mask that follows the guide, and keep the arm, the cuff and a fingerless glove from the painting or from their own layers.
6. **Match the colours, by rank and by share.**
   Sample the ramp from the painting (skin: light edge, base, two shadows, outline; the other hand is the best source, for a glove the painted glove).
   By rank: the tone that covers most of the generated hand becomes the one that covers most of the painted hand, the next lighter and darker ones follow; by brightness alone, a hand that came too light stays too light.
   By share: move the borders between the steps until each covers about as much as on the painted hand, the deep one first where the painted hand has it; rank alone left the heel and the palm's hollow light (one run).
   Take the outline from the guide, not from the generator.
   Smooth gradients and gloss that are left are flattened to the ramp's steps.

Without a generator, give the guides and the table to whoever draws, or choose an action that needs no new hand pose.

## The pixels, last

Look on black and on a flat light colour, enlarged:

- The skin is flat areas in two or three steps with a thin light edge, not a gradient.
  Continuous light on a hand is the first thing that reads as 3D.
- Where fingers meet, their light edges are parted by a shadow.
  Joined, they made closed fingers look a seventh wider at the root.
- A light pixel with no 2 × 2 block of skin under it is suspect; nails, creases and true gaps are meant, and a painted hand has some of its own (30 in one, 171 in a mottled glove): the new ones hold about as many for their size, and no more.
  Clean them in every frame of the run, the return included.
- One outline, as wide as the painting's (two pixels in one run), not a second one from the glove beside it.
- In its place in the picture: where two outlines come within a pixel or two of each other (a fist beside a coat, two fingers of an open hand), the thread of background between them reads as a stray line.
  Close it.
- Compare both arms: width, light and shadow colours.
