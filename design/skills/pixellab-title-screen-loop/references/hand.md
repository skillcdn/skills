# The hand: a rig for the pose, the painting for everything else

Read through "The guide", and the table of layers under "Glove, cuff, sleeve", before phase 3; from "Drawing over the guide" before phase 5. Hands and arms cost more versions than everything else together, mostly for one reason: the arm was modelled and shaded anew beside a painted one.

## What stays painted

- Keep the painted upper arm, sleeve, elbow, forearm and cuff, pixel for pixel. Set in motion only what the action needs: for a hand that opens, the palm, the fingers and a small turn at the wrist under the cuff. Where the elbow rests on something, it stays on that spot.
- An arm drawn anew came out thinner than the other arm, notched under the sleeve, in other skin colours, and shaded like a render. Going back to the painted arm ended all four faults at once.
- Restore a covered piece of the arm once, as part of the plate ([scene.md](scene.md)).
- Where the painting shows the hand at the action's peak, that pose keeps its outline: which finger points where, how much the glove covers, how large the hand is on the screen. It is drawn over with the others all the same, so that the hand that holds and its neighbours are one drawing; keep the painted hand itself where the new ones, laid beside it, cannot be told from it.
- With a bare forearm no cuff hides the cut (not tried in the approved loop, which had one): put it at the crease of the wrist, let the hand's picture reach a few pixels up the arm in the arm's own tones, and look at that seam in the first four poses.
- A film or a photograph given as a reference gives the order of the motion and its intent, nothing else: ask which it is for. Hands copied from one brought their own errors, and other proportions, into the picture.

## The rig

A jointed 3D hand decides what is possible, and gives a flat guide to draw over. It is never what is shown.

**Source.** The `generic-hand` model of the WebXR Input Profiles repository: `left.glb` and `right.glb` in `packages/assets/profiles/generic-hand/` of `github.com/immersive-web/webxr-input-profiles`. The licence of that package is its own file, `packages/assets/LICENSE.md` (MIT, Copyright (c) 2019 Amazon; the repository's root names another licence for what has none of its own; checked 2026-12). Read it again, note the commit, and keep the licence file beside every copy of the model. Any rigged hand with a wrist and finger joints will do.

**Reading it.** One skinned mesh with 25 joints named as in the WebXR Hand Input specification (`wrist`, then `-metacarpal`, `-phalanx-proximal`, `-phalanx-intermediate`, `-phalanx-distal`, `-tip` for each finger, the thumb without an intermediate one), in metres. A joint's rest place is the translation of the inverse of its inverse bind matrix. Build the hand's axes from the joints:

- y = from the wrist to the middle finger's proximal joint;
- a = from the index finger's proximal joint to the little finger's;
- z, out of the palm = a × y for a left hand, y × a for a right hand, normalized; then x = y × z.

In these axes a positive turn about x curls a finger toward the palm. The thumb's tip must have a positive z: if not, the hand is the wrong one or mirrored.

**Posing.** For each finger, turn the proximal, intermediate and distal bones about x by angles that add up along the finger, after a small spread about z at the proximal joint. The angles count from y: lay each bone along y first, and do not add them to the model's rest pose, or the little finger stands off the closed palm. A spread toward the little finger is a positive turn about z on a right hand, a negative one on a left. Give each of the thumb's three bones a direction, blended between closed and open. Move the vertices by their joint weights. Bones keep their length because they only turn. Values to start from, which gave a sound closed and open hand:

| | Closed | Open |
|---|---|---|
| Finger joints, from the palm out | 50°, 95°, 45° | 5–25°, 20–25°, 10°, each finger its own |
| Spread, index to little finger, positive toward the little finger | 0 | −12°, 2°, 12°, 24° |
| Thumb's bones in the hand's axes, left hand (right hand: x negated) | (−0.3, 0.5, 0.8), (0.5, 0.7, 0.5), (0.95, 0.3, −0.1) | (−0.9, 0.2, 0.35), (−0.75, 0.55, 0.35), (−0.7, 0.6, 0.35) |

**Placing the arm.** Choose one perspective camera for the arm and the hand, the same that the object gets in [thrown-object.md](thrown-object.md): one focal length in pixels, one middle column and horizon, metres turned into the object's sides by its real size. Put the elbow at a depth on the ray through its painted spot. The wrist lies on the ray through its painted spot, one forearm's length from the elbow, on the near side; the shoulder one upper arm's length away, on the far side.

## Checking a pose before it is drawn

Render the arm from the painting's camera and from at least one other side. Then, for every frame:

| Check | How | What it catches |
|---|---|---|
| Left or right | On the picture, fingers up and the palm to the viewer: a left hand has its thumb on the screen's left, a right hand on the right; the back to the viewer, the other way round | A mirrored hand; a palm and a back mixed in one hand |
| Bone lengths | Joint to joint, equal in every frame | A finger that grows |
| Forearm turn | The hand's turn about the elbow–wrist line, measured from neutral: elbow bent, the thumb points to the shoulder | A palm that looks right on the screen and cannot be reached. One such pose, set by eye, measured 159° |
| Wrist bend | What is left without that turn: bend toward the palm or the back, and to either side | A wrist broken to fit the picture |
| Steps | The palm's direction from frame to frame | A hand that flips: 29° in one frame, outside the release, read as twisting |
| Contact | The held object's corners against the palm's and the fingers' surface | An object inside the thumb's root |

To split the two: with N the forearm's neutral axes and R the hand's, take Q = inverse(N) · R and S, the smallest turn that carries the forearm's axis onto the hand's. T = inverse(S) · Q is then the forearm's turn. Read the wrist's bend in the turned forearm's axes, from the second column of inverse(T) · Q: its x is the bend to the side, its z the bend toward the palm. Read in the axes of the unturned forearm, the two change places. Learn the signs from test poses (elbow at the side, palm up, then the wrist bent toward the palm), not by derivation. Near a straight elbow, neutral has no meaning.

Ranges commonly given for one joint at a time are about 80° for the forearm each way, 70–80° for the wrist's bend, 20° to the thumb's side and 30° to the little finger's; sources differ by some 10°. A rig stops at none of them by itself, and a pose at two limits at once is wrong even where each is allowed. Stay well inside.

**Make the hand large with the camera, never with the hand.** For the exaggerated hand of a painting, bring it nearer and use a shorter focal length, and spread the fingers more. Turning or stretching only the hand's own view to meet the painted outline moved the view 66° over the opening and made the knuckles seem to flip. Where the outline and the joints disagree, the joints win, and the pose is moved until it reads.

## Closed, opening, open, returning

- **Closed**: the thumb lies over the index and middle fingers, its root runs into the ball of the palm. Fingers built of even tubes read as bones: give each segment its flesh, the crease only on the shaded side. Nails face the way the fingertips do; none shows on a palm seen from the front.
- **Opening**: the thumb leaves first, the index finger leads, the others follow one by one. Show a corner of the object through the gap between thumb and index finger before the release, never the whole object in one frame.
- **Open**: every finger bent a little, each by its own amount.
- **Returning**: draw at least one pose for each frame between; the frame where two fingers overlap is the one that breaks.

## The guide

Render each different pose as a flat guide: skin, glove and outline in the painting's colours, no shading, on a clear canvas, with the wrist at the same pixel in every one and the object left out. An object drawn inside a hand's picture cannot move on its own. Draw a dark line wherever one finger's area meets another's, or a closed hand is one blob. Cut the glove by a plane across each finger's first bone, about a fifth along it: cut by joint weights, the hem comes ragged. Write palm and fingers as two pictures, since the held object goes between them. For the block-out these pictures are enough as they are.

## Drawing over the guide

This is the generated part, each step priced and approved first (SKILL.md, phase 3). The tools here are PixelLab's, checked 2026-12; read each again with the free `search_help(tool="<name>")` for its sizes, frames and price.

1. **In-betweens, as a source of poses.** `animate_image` and `animate_image_pixminimax` take a first and a last frame. Give both the closed and the open guide, words for the order ("the thumb lifts first, then the index finger opens, the other fingers follow one after another, the open hand holds"), and compare one run of each. One opened four fingers as a block; the other led with the index finger. Take from them the order, the spacing and single frames. Neither was used whole: nails turned to the front, a finger shortened, objects appeared. Frame 0 of the result is the input: leave it out when joining runs.
2. **Overdraw of chosen frames.** `edit_animation` makes one change on every frame and keeps each pose. Give it the guides or the picked frames in order, a palette sampled from the painting, and words for the drawing, not for the pose ("fleshy fingers with one-pixel outlines, flat skin in two steps with a thin light edge, soft creases; keep every pose, the wrist and the thumb's direction; add nothing"). How many frames one call takes depends on their size and a call's price may not depend on how many it holds: fill the calls. Run one call on the closed, the release, the open and the hardest return pose first, and show it.
3. **Keep only the fingers.** The overdraw also changed the skin below the wrist and the glove. Take the finger area by a mask that follows the guide, and keep the arm, the cuff and the glove from the painting or from their own layers.
4. **Match the colours.** Sample the ramp from the painting (skin: light edge, base, two shadows, outline; the other hand is the best source) and map every kept pixel to it by its brightness. Smooth gradients and gloss that are left are flattened to the ramp's steps.

Without a generator, give the guides and the table to whoever draws, or choose an action that needs no new hand pose.

## Glove, cuff, sleeve: what lies over what

From back to front while the object is held, and after the release:

| | Held | Free |
|---|---|---|
| 1 | background, the object's shadow | the same |
| 2 | body, sleeve, upper arm, forearm | the same |
| 3 | cuff or wrist frill, with its outline and its shade | the same |
| 4 | palm and glove | the same |
| 5 | the held object | the fingers and the thumb |
| 6 | the front fingers and the thumb | the object, in front of everything |

- The order changes in the release frame, and only there. Flip between that frame and the one before it: the object must not pass through the thumb or change its size by a jump.
- An open palm covers the wrist frill. A frill pasted on last lay over the palm, unseen, for two versions.
- A glove without fingertips is one piece of cloth, cut straight where each finger begins. A band drawn round each finger turns into a ring when the hand moves.
- The glove follows the thumb's root down into the wrist. Cut 5 to 9 pixels too far in, it left the thumb floating beside the hand.
- Fix the glove's pattern to the hand: one axis from the wrist to the index finger's root, one across the palm. It must neither slide nor be drawn anew in each frame.
- Look once at every frame with the front arm switched off. What was hidden by it, an upper arm that sticks out of its sleeve or a gap at the armpit, shows as soon as the arm moves.

## The pixels, last

Look on black and on a flat light colour, enlarged:

- The skin is flat areas in two or three steps with a thin light edge, not a gradient. Continuous light on a hand is the first thing that reads as 3D.
- Where fingers meet, their light edges are parted by a shadow. Joined, they made closed fingers look a seventh wider at the root.
- A light pixel with no 2 × 2 block of skin under it is suspect; nails, creases and true gaps are meant. Clean it in every frame of the run, the return included.
- One outline, one pixel wide, not a second one from the glove beside it.
- After any turn by code, each picture is sampled once, by nearest pixel, from its original. Never turn a turned picture.
- Compare both arms: width, light and shadow colours.
