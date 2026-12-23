# The hand: a rig for the pose, the painting for everything else

Read before phase 3; the drawing itself is [drawing-over.md](drawing-over.md), for phase 5.
"One run" and "approved loop" are what [timing.md](timing.md) says they are.
Hands and arms cost more versions than everything else together, mostly for one reason: the arm was modelled and shaded anew beside a painted one.

## What stays painted

- Keep the painted upper arm, sleeve, elbow, forearm and cuff, pixel for pixel.
  Set in motion only what the action needs: for a hand that opens, the palm, the fingers and a small turn at the wrist under the cuff.
  Where the elbow rests on something, it stays on that spot.
- **The painted arm may dip with the hand, as one piece**, where it leaves the picture at the lower edge and the person chooses it.
  Render the block-out twice, the still arm first; where the request keeps everything else still, the still arm is the plan until they say otherwise.
  Cuff, sleeve and hand sink by the same whole pixels in the wind-up, are back in the release frame, and give a little after a catch: 1, 2, 3, 3, then 0, and 1, 2, 1 (one run).
  Only downward: any other way a piece of the arm goes missing at the edge.
  Cut the arm along its drawn outline; what the dip bares beside it, some 340 pixels there, joins the plate.
  With the arm still the flick seemed to start at the wrist; where a gap opens, or the arm reads as a cut-out that slides, keep it still.
- An arm drawn anew came out thinner than the other arm, notched under the sleeve, in other skin colours, and shaded like a render.
  Going back to the painted arm ended all four faults at once.
- Restore a covered piece of the arm once, as part of the plate ([scene.md](scene.md)).
- **The painted hand itself is the painted pose**, the action's peak or its rest, from the block-out on.
  Before any paid call, compare the tips of the fingers and the thumb on the picture: of the rig's own version of that pose laid over the painted hand, and of the poses on both sides of the hold.
  A tip that is off by more than a pixel or two, beyond what the pose's own turn moves it, jumps as the hold begins and ends.
  In one run the block-out held the rig's open hand instead, whose thumb ended 6 pixels under the painted one, and that showed only once the hands were drawn and paid for.
- What keeps that gap closed: the poses next to the hold are the painted hand leaned by whole-pixel steps, the steps beside the object and not through it; the poses after them are its own pixels turned on the rig ([drawing-over.md](drawing-over.md) step 1).
- Where the gap shows only once the hands are generated: next to the hold the leaned painted hand over the generated one; a step farther out the generated fingers over the painted thumb; farther still the generated thumb, drawn out by the pixels it lacks.
  Giving the rig's finger the painted length before the guides are made should save all of it (not tried).
- Drawing the painted open hand over with the others makes them all one drawing, and gives up approved pixels: only where the painted one still reads as another hand beside its neighbours.
- With a bare forearm no cuff hides the cut (not tried in the approved loop, which had one): put it at the crease of the wrist, let the hand's picture reach a few pixels up the arm in the arm's own tones, and look at that seam in the first poses drawn.
  In another picture a hand pinned at the wrist read as a cut while its pose changed much; there the arm turned from the elbow and took the hand along.
- A film or a photograph given as a reference gives the order of the motion and its intent, nothing else: ask which it is for.
  Hands copied from one brought their own errors, and other proportions, into the picture.

## The rig

A jointed 3D hand decides what is possible, and gives a flat guide to draw over.
It is never what is shown.

**Source.**
The `generic-hand` model of the WebXR Input Profiles repository: `left.glb` and `right.glb` in `packages/assets/profiles/generic-hand/` of `github.com/immersive-web/webxr-input-profiles`.
The licence of that package is its own file, `packages/assets/LICENSE.md` (MIT, Copyright (c) 2019 Amazon; the repository's root names another licence for what has none of its own; checked 2026-12).
Read it again, note the commit, and keep the licence file beside every copy of the model.
Any rigged hand with a wrist and finger joints will do.

**Reading it.**
One skinned mesh with 25 joints named as in the WebXR Hand Input specification (`wrist`, then `-metacarpal`, `-phalanx-proximal`, `-phalanx-intermediate`, `-phalanx-distal`, `-tip` for each finger, the thumb without an intermediate one), in metres.
A joint's rest place is the translation of the inverse of its inverse bind matrix.
Build the hand's axes from the joints:

- y = from the wrist to the middle finger's proximal joint;
- a = from the index finger's proximal joint to the little finger's;
- z, out of the palm = a × y for a left hand, y × a for a right hand, normalized; then x = y × z.

In these axes a positive turn about x curls a finger toward the palm.
The thumb's tip must have a positive z: if not, the hand is the wrong one or mirrored.

**Posing.**
For each finger, turn the proximal, intermediate and distal bones about x by angles that add up along the finger, after a small spread about z at the proximal joint.
The angles count from y: lay each bone along y first, and do not add them to the model's rest pose, or the little finger stands off the closed palm.
A spread toward the little finger is a positive turn about z on a right hand, a negative one on a left.
Give each of the thumb's three bones a direction, blended between closed and open.
Move the vertices by their joint weights.
Bones keep their length because they only turn.
Values to start from, which gave a sound closed and open hand:

| | Closed | Open |
|---|---|---|
| Finger joints, from the palm out | 50°, 95°, 45° | 5–25°, 20–25°, 10°, each finger its own |
| Spread, index to little finger, positive toward the little finger | 0 | −12°, 2°, 12°, 24° |
| Thumb's bones in the hand's axes, left hand (right hand: x negated) | (−0.3, 0.5, 0.8), (0.5, 0.7, 0.5), (0.95, 0.3, −0.1) | (−0.9, 0.2, 0.35), (−0.75, 0.55, 0.35), (−0.7, 0.6, 0.35) |

**The camera comes before the fit**: one for hand, arm and object, with its focal length in pixels, its middle column and its horizon ([thrown-object.md](thrown-object.md) "Axes and camera").
A hand tilted toward the viewer has no single scale: its fingertips are nearer than its heel.

**Fitting it to a painted hand.**
The hand's turn in space comes first and is the largest unknown; then the wrist's place and its depth, the index finger, the thumb, each bettered by laying the rig's outline over the painting.
By script: read some twelve joints off the painting (tips, knuckles, wrist; what a finger hides by guess, with less weight) and solve for all of these together by least squares, from many starting turns, each joint held near the table's angles and inside its range; then go on by a random search that lessens the pixels in which the two outlines differ.
Keep the thumb's first bone within about 25° of its direction in the model's rest pose: left free it went behind the palm twice, under an outline that fitted.
One run used SciPy's `least_squares` for the first half and plain NumPy for the search, some ten minutes in all; without SciPy, start the search from the same turns (not tried alone).
The table is a start only: its open thumb lay too flat for the painted hand of one run.
A full glove is thicker than the model: move the surface out along its normals until the fingers are as thick as the painted ones (about 5 mm in one run, 3 in the other).
Where the painted heel of the hand is fuller than the rig's, add a patch fixed to the hand's axes; filled in row by row on the picture, it grew spikes in the leaned poses.

**Placing the arm.**
The fit gives the wrist.
The elbow lies on the ray through its painted spot, one forearm's length from the wrist: the ray has two such points, and the view says which.

- The figure faces the viewer: the elbow is farther away than the wrist, the shoulder farther still.
- The hand is seen from the figure's own eyes: the elbow is nearer than the wrist, the shoulder nearer still, beside and below the camera.

The wrong point spoils the turn, the bend and the cone below: the two forearms lay 112° apart in one test.
Where the elbow lies outside the picture, carry the cuff's axis on, put the elbow on that line, nearer or farther as above, where it bends the painted wrist least (one run), and assume the shoulder: the forearm's turn and the wrist's bend then say nothing by themselves, only by their change from the painted pose.

## Checking a pose before it is drawn

Render the arm from the painting's camera and from at least one other side.
Then, for every frame:

| Check | How | What it catches |
|---|---|---|
| Left or right | On the picture, fingers up and the palm to the viewer: a left hand has its thumb on the screen's left, a right hand on the right; the back to the viewer, the other way round | A mirrored hand; a palm and a back mixed in one hand |
| Bone lengths | Joint to joint, equal in every frame | A finger that grows |
| Forearm turn | The hand's turn about the elbow–wrist line, measured from neutral: elbow bent, the thumb points to the shoulder | A palm that looks right on the screen and cannot be reached. One such pose, set by eye, measured 159° |
| Wrist bend | What is left without that turn: bend toward the palm or the back, and to either side | A wrist broken to fit the picture |
| Steps | The palm's direction from frame to frame | A hand that flips: 29° in one frame, outside the release, read as twisting |
| Contact | The held object's corners against the palm's and the fingers' surface, the seat found by a search over place and tilt, not set by eye | An object inside the thumb's root: by 24 and 38 mm in two seats set by eye (one run) |
| Heel and cuff | Asked of each key pose: "which is nearer to the viewer here, the heel or the cuff?" The block-out lays them so (below) | A hand that snaps forward from behind its own wrist |

To split the two: with N the forearm's neutral axes and R the hand's, take Q = inverse(N) · R and S, the smallest turn that carries the forearm's axis onto the hand's.
T = inverse(S) · Q is then the forearm's turn.
Read the wrist's bend in the turned forearm's axes, from the second column of inverse(T) · Q: its x is the bend to the side, its z the bend toward the palm.
Read in the axes of the unturned forearm, the two change places.
Learn the signs from test poses (elbow at the side, palm up, then the wrist bent toward the palm), not by derivation.
Near a straight elbow, neutral has no meaning.

Ranges commonly given for one joint at a time are about 80° for the forearm each way, 70–80° for the wrist's bend, 20° to the thumb's side and 30° to the little finger's; sources differ by some 10°.
A rig stops at none of them by itself, and a pose at two limits at once is wrong even where each is allowed.
Stay well inside.
The painted pose itself can lie at a limit (76° of the forearm's 80° in one run): it stays, and the other poses turn away from that limit.

**Make the hand large with the camera, never with the hand.**
For the exaggerated hand of a painting, bring it nearer and use a shorter focal length, and spread the fingers more.
Turning or stretching only the hand's own view to meet the painted outline moved the view 66° over the opening and made the knuckles seem to flip.
Where the outline and the joints disagree, the joints win, and the pose is moved until it reads.

## Closed, opening, open, returning

- **Closed**: the thumb lies over the index and middle fingers, its root runs into the ball of the palm.
  Fingers built of even tubes read as bones: give each segment its flesh, the crease only on the shaded side.
  Nails face the way the fingertips do; none shows on a palm seen from the front.
- **Opening**: the thumb leaves first, the index finger leads, the others follow one by one.
  Show a corner of the object through the gap between thumb and index finger before the release, never the whole object in one frame.
- **Open**: every finger bent a little, each by its own amount.
- **Returning**: draw at least one pose for each frame between; the frame where two fingers overlap is the one that breaks.

## The guide

Render each different pose as a flat guide: skin, glove and outline in the painting's colours, no shading, in a step of the ramp that stands off what lies behind the hand (a glove in the street's own tone was gone in one block-out), on a clear canvas, with the wrist at the same pixel in every one and the object left out.
An object drawn inside a hand's picture cannot move on its own.
Draw a dark line wherever one finger's area meets another's, or a closed hand is one blob.
Cut a fingerless glove by a plane across each finger's first bone, about a fifth along it: cut by joint weights, the hem comes ragged.
A full glove has no cut: fingers and palm are one leather.
In every pose the heel reaches some pixels below the cuff's near rim and is closed by its own outline, so that it can lie over the rim.
Write palm and fingers as two pictures, since the held object goes between them.
For the block-out these pictures are enough as they are; for drawing over they are toned first (drawing-over.md step 3).

## Glove, cuff, sleeve: what lies over what

From back to front while the object is held, and after the release:

| | Held | Free |
|---|---|---|
| 1 | background, the object's shadow | the same |
| 2 | body, sleeve, upper arm, forearm | the same |
| 3 and 4 | palm with its glove, and the cuff or the trim round the wrist with its outline and its shade: which of the two lies on top: "The heel and the cuff" | the same |
| 5 | the held object | the fingers and the thumb |
| 6 | the front fingers and the thumb | the object, in front of everything |

- The object's order changes in the release frame and, if it is caught, in the contact frame, and nowhere else.
  Flip between each of them and the frame before it: the object must not pass through the thumb or change its size by a jump.
- **The contact line goes along.**
  Where the painted hand meets the cuff in a dark line, draw it into every new pose, on the hand's side of the rim.
  Without it the hand looked pasted on the cuff (one run).
- A trim that lies round the wrist is under an open palm.
  Pasted on last, it lay over the palm, unseen, for two versions.
- A glove without fingertips is one piece of cloth, cut straight where each finger begins.
  A band drawn round each finger turns into a ring when the hand moves.
- The glove follows the thumb's root down into the wrist.
  Cut 5 to 9 pixels too far in, it left the thumb floating beside the hand.
- Fix the glove's pattern to the hand: one axis from the wrist to the index finger's root, one across the palm.
  It must neither slide nor be drawn anew in each frame.
- Look once at every frame with the front arm switched off.
  What was hidden by it, an upper arm that sticks out of its sleeve or a gap at the armpit, shows as soon as the arm moves.

### The heel and the cuff

Where the hand goes into a cuff or a gauntlet, which of them lies on top belongs to the pose, not to the loop:

| The hand | On top |
|---|---|
| Upright, or bent away from the viewer | The cuff's near rim: the heel goes down into it |
| Bent toward the viewer (toward the palm, where the palm is seen): the snap of a throw and the frames after it | The heel, with its own outline, over the near rim |
| The painted pose, held | As painted |

Near a bend of zero, ask the rig which of the two is nearer.
It has no cuff: add a cone round the forearm's axis, its rim where the painted rim is and as wide, a little wider toward the elbow, and count the pixels in which the two overlap and the hand is nearer.
The painted pose is the zero, since the painting says who is on top there: more such pixels bring the heel forward, fewer sink it.
One run put the heel on top from half as many again: 183 painted; 308 at the release and 338 at the overshoot, heel; 248 open and 261 in the contact frame, cuff; 37 to 72 in the wind-up.
Change the order between two poses, never inside a hold: in a throw at the release, and again as the hand settles into the open hold or the painted pose; before a catch once more, while the hand is raised to meet the object.
The contact frame goes by its own count: in that run the hand had bent back 4° by then.
Give it a column in the table.

With the cuff on top in every frame of a throw toward the viewer, as in the painting, every still passed, and the first person who saw it play said that the wrist was in front of the hand.
The order by pose has been drawn once since, for a toss straight up: at the release, at the overshoot and in the two frames before the contact frame the heel lay 3 pixels over the rim, with its own outline, and held together frame beside frame.
The throw toward the viewer has not been drawn again: show that one in play early.

## The calls and their price

For the plan, before anything is paid:

- **Count the poses that need a call.**
  The key poses first.
  A neighbour is turned from a finished hand, free up to about 7° at the wrist, tidied by a call up to about 17° (drawing-over.md step 1): there it takes a slot like any other.
- **The first call** holds the painted hand, without its object, in slot 1, then the key poses: release, open, the hardest of the return or the closing on a caught object, and the closed hand where the painting does not show it.
  Above 80 pixels a side a call has room for three of them, up to 80 for all four and others of the table.
  It is judged on the key poses, and the next call waits for that.
  By one run's receipts a call with four pictures cost what calls with eight and nine did ($0.081).
  How many pictures one takes goes by their size (`edit_animation`: 16 up to 64 pixels a side, 9 up to 80, 4 above; 2026-12), and the price has its own steps: 10 generations up to 128 pixels a side, 15 up to 170, 25 up to 256 (2026-12).
  Choose the hand's canvas by both, with every pose inside it: a motion that needed 130 pixels was trimmed to 128 (one run).
- **Every later call gives up one or two slots** to finished hands (drawing-over.md): count the calls so.
- **Ask the prices of the tool**, free: PixelLab's `search_help(tool="<name>")` for `inpaint_image`, `inpaint_image_pro_flash`, `animate_image`, `animate_image_pixminimax` and `edit_animation`, and `get_pro_flash_capabilities` for the size.
  They answer in generations, or only say that the call's own answer will.
  An account with no generations left pays in money, which does not follow from them: 10 generations were charged as $0.081, 5 as $0.025 (one run).
  `https://www.pixellab.ai/pixellab-api` lists the operations with a switch between money and generations (2026-12), by the names of the REST API: `edit_animation` is Edit animation (Pro) there.
  `get_balance` shows which of the two the person will pay in: give them one sum, in that unit.
- **In reserve** a quarter, and at least the dearest call once: a quarter of a short plan does not buy one hand call.
- While others use the account, a run counts its spend by the receipts, not by the balance.
