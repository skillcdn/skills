# The thrown object: held, free, landing, rolling, out of the picture, or caught again

Read before phase 3: the path is part of the block-out.
"Drawing it" is for phase 6, "Checks" for both.
An object that rolls is computed as a solid in space and drawn in few flat tones: moved by hand on the screen, it slides, grows by jumps, or falls off an edge that is not there.
Numbers marked "approved loop" show the order of size only.
An object that comes back into the hand: read "Caught again" first; it says which of the rest holds.

## Axes and camera

Use one unit: the object's own side (or diameter) = 1.
X to the right, Y up, Z toward the camera.
Screen rows count downward, so a turn of c degrees clockwise on the screen is a turn of −c about Z: convert once, in one function.

With F the focal length in pixels and d the depth, measured along the camera's axis and not in a straight line to the object:

- size on the screen: s = F / d, in pixels a side;
- column: x = Cx + X · s, with Cx the picture's middle column;
- row of a point at height h above the floor: y = H + (E − h) · s, where H is the horizon's row and E the camera's height above that floor.

**Read H and E from the painting.**
Two things of the same real size that rest on the floor or the table give both: sizes s1, s2 and floor rows y1, y2 give E = (y1 − y2) / (s1 − s2) and H = y1 − E · s1.
E comes out in that thing's sides: multiply it by that side over the object's.
With one such thing, take H from where the table's receding edges meet, and E = (y1 − H) / s1.
With neither, set H by eye, at the height where things are seen neither from above nor from below, and try it in the block-out.
**Without a floor in sight**, as with a hand seen from the figure's own eyes, measure all heights from the camera: E = 0, a point's row is H − h · s, and H is the row level with the camera.
One run took the picture's middle row, and a toss straight up kept its column and its size; for a view that looks well down, H lies above the picture, a negative row (not tried).
A low camera has a small E: the table is then nearly a line, the object hardly comes down the picture as it nears, and it grows instead.
Choose F by eye: about 0.6 of the picture's width is a wide lens, and strong growth (approved loop).
What comes nearer also moves away from the middle column, the more so the wider the lens: the nearer the hand is to the picture's side, the longer the lens.
For a hand at the very edge, F at 1.04 of the width put the object's centre outside the picture as soon as it was free; at 1.56 it flew inside (one run).

## Fix five moments first

For an object that leaves.
Place these, then compute what lies between: the last frame in the hand; the release; the first contact; the frame in which the object reads best near the camera (its place, size and the side that shows, from the painting where it shows the object); the last frame any of it is seen.
With two objects, give the second its own values and let it follow by about a frame.
They must never merge into one shape.
Where the painting shows the object already in the air, that is its place shortly after the release: the hand and the path are led to it.

**Count time in frames, and take gravity from the arc.**
Under real gravity a small thing thrown over a table lands within two frames at 8 a second; the approved loop kept it in the air for five.
Choose T, the frames in the air, and the rise above the release; with the drop from the top to the contact height, all in the object's sides, g = ((√(2·rise) + √(2·drop)) / T) squared.
The first contact then falls exactly on a frame.
A bounce of height b takes √(8·b / g) frames: choose b so that a frame shows its top.
A contact or a bounce between two frames is one nobody sees.

## Held, then free

- **The seat comes first**, in phase 3: where the painting shows the object in the hand, find the place, size and turn of the computed solid that cover it.
  Its depth is where, on the ray through its middle, it first touches the rig's hand; its side in the hand's metres is then the painted side in pixels · d / F, not the real thing's.
- There is one seat, fixed in the hand's axes, and every pose carries it: when the wrist turns, the centre goes round it and the faces turn along.
  An object that keeps facing the viewer in a turning hand looks pasted on.
  Where the hand's picture is moved by whole pixels, leaned or dipped with the arm, the object moves with it.
- At the release, take over the place, the size and the direction of the held object.
  From here the wrist has no say.
- In the air the spin keeps one axis and one speed (an object that is caught carries a second, small turn: "Caught again"), and the path is p = p0 + v·t, less g·t·t / 2 in height, with v = (p1 − p0) / T, plus g·T / 2 in height, to land at p1.

## Which way it turns

An object rolling along v on a floor whose normal is n turns about n × v. Straight to the camera that is +X: the top comes toward the viewer and the front goes down.
Check: at the floor point r, v + ω × r is zero along the floor.
If the top goes away from the viewer, or the lower edge drags, the sign is wrong.

Choose the turn in the air so that it runs the same way and arrives in the contact pose at about the speed of the roll.
Go backwards: the contact pose from the roll, the release pose from the hand.
The two fix the axis of the turn between them; take the sense that runs with the roll, and add whole turns if it is too slow.
Where that axis lies far from the roll's, change how the object lies in the hand.

**Where an axis is left free, search it.**
A coin with no floor to land on, or an object that is caught again, has no roll to meet.
Try axes and rates by script and score each by its worst frame in the air, seen from the camera; keep the best.
For a thin thing the score is how open its face is; for a cube, how much of a second side shows, since a single flat side reads as a square.
See too that a lit side shows near the top, where the object hangs longest: one with every visible side in the shade was dull there (one run).

## Contact, bounce, roll

- **Lowest point on the floor.**
  For a cube with axes R (columns), the centre's height is half the sum of the absolute values of R's Y row; for a ball it is the radius; for anything else, turn its outline's points and take the lowest.
  A fixed height sinks the corners or floats the faces.
- **Bounce once or twice, each much lower** (21 pixels and then a few in the approved loop).
- **Slow down smoothly**: speed v·e^(−k·t) along the floor.
  The picture still speeds up as it nears; leave that to the perspective.
- **Turn by the way covered**: at each small step, angle += distance / height of the centre.
  Integrate forward and backward from the frame whose side you chose, so that the chosen side stays.
- **The shadow stays on the floor**, under the object: small and dark at contact, wider and paler with height.
  It leaves with the object.

## Out of the picture: past the camera

Aim the straight floor path to miss the camera at its side by a few sides (3 in the approved loop): X = L + m · depth.
As the depth goes to nothing, the object grows and leaves by itself through the side or the lower corner.
Two ways were sent back: falling off the table's near edge, which has no floor to catch it and reads as a mistake, and rolling flat to the left and right, which throws away the painting's perspective.
Do not push it sideways in the last frames.

Near the camera, blur the object alone: nothing up to a size, then growing with the size to a limit (approved loop: from 55 pixels a side, to about 6 pixels).
Blur it on its own layer, with colour multiplied by alpha, at the working size, before it is laid in the picture.
It is the only soft thing in the picture, so ask whether the person wants it.

## Caught again

Not part of the approved loop; one run tossed a die straight up and caught it.
The path, the camera and the drawing are those of this page.
Floor, bounce, roll, shadow and the way out fall away.

- **Five moments of its own**: the last frame in the hand; the release; the top; the landing in the hand; home, the painted pose again.
  The loop opens and closes with the object in the hand, at the same place and turn, as painted.
- **Both ends are the hand's.**
  The seat as the release pose carries it gives place and turn at the start, as the catch pose carries it, at the landing (p0 and p1 of "Held, then free"; the drop is measured to p1).
  Start the flight a part of a frame before the release frame, so that the object is clear of the palm in it, and let it land exactly on a frame: 8.4 frames in the air in that run.
- **The rise comes from the picture**: the pixels from the object's place at the release up to the highest place where it is still whole and clear of the edge, the lamps and the logo, over its size there.
  That run took 128 pixels, ten sides of a 12-pixel die; ten sides of a 30-pixel one leave a picture 360 high.
- **The turn is two turns, one over the other.**
  The small one is what the hand's two poses leave between the two ends (4° there), spread evenly over the flight.
  Over it go whole turns about a second, free axis, searched ("Which way it turns") within some 40° of the one the fingers flick about: turn(t) = whole(t) · small(t) · turn at the release.
  One whole turn was 43° a frame.
  Whole turns alone miss the seat by the small one: with 12° between the ends, over a quarter of the object's pixels were wrong at the contact (one test).
- **Meet it high, give after the contact.**
  The open hand waits with the arm at its painted place.
  Two frames before the landing the wrist alone bends 4° toward the palm, which in that view lifts the fingertips by 4 to 5 pixels; in the contact frame they are back within 3 pixels of where they waited, the object in the palm and the fingers open.
  Only then the hand sinks with the weight, by the wrist and, where it may, the arm, for two frames, while the fingers close, and comes home by shrinking steps.
  In a first version it sank before the object landed and seemed to miss it.
- **The object's layer changes twice**: in front of everything at the release, back between the palm and the front fingers at the contact ([hand.md](hand.md) "Glove, cuff, sleeve").
  The heel lies over the cuff while the hand is raised, and under it again in the contact frame if that pose's own count says so (hand.md "The heel and the cuff").
- **Checks.**
  Those of the floor, of the way out and "the size only grows" fall away.
  In their place: in the contact frame the flight's place, size and turn are the seat's, to the pixel;
  in every free frame, where hand and object overlap on the screen, the rig finds the object nearer, since it is drawn over the hand (elsewhere the heel may be nearer, and from the figure's own eyes it is); the object is whole inside the picture in every frame, at the top with its gap to lamps and the like.

## A coin, a card, a ring: thin things, and no floor in sight

Not part of the approved loop; one run threw a coin at the viewer with no floor in sight.

- A thin round thing that rolls toward the camera does so on its rim, and shows its edge, a sliver, nearly all the way.
  Let it tumble instead, about an axis across its path that may be tipped toward the path, rate and tip searched from the pose the hand lets go in ("Which way it turns").
  Do not take the rate from here: 60° a frame kept the face at least 0.4 open in one test and fell to 0.06, a plank, from another hand; there 95° a frame with the axis tipped 40° kept it between 0.54 and 0.85.
- Its lowest point, for a radius r, a thickness t and a as the Y part of the axis through its faces, lies r · √(1 − a·a) + t·|a| / 2 under the centre.
- Where the painting shows no floor in front of the figure, there is no contact and no shadow.
  The arc runs from the release to a point beside and a little under the camera: T counts the frames to there, the drop is measured to there, and five moments become four.
  It rises, grows, and is out at the side in one or two large steps.
- With the depth falling evenly to the camera, the size t frames after the release is s0 · T / (T − t), whatever the lens: T alone sets the growth.
  With no contact to meet, T need not be whole.
  With a whole one the last size seen is up to twice the one before; at T = 9.3 it was 1.8 times (one run).
  One frame more in the air near the viewer read better than a faster exit (one run).
- Of the checks below, those of the floor then fall away; for a tumbling thing the one of the corner does too.

## Drawing it

- **While held, as painted.**
  With the solid in its seat ("Held, then free"), each pixel of a held side takes the painted pixel of the same spot of the solid, the nearest one, unblended, in the other held poses too.
  In flight the sides are clean, in the painted ramp, without the shade the hand laid on them; a mottle, where the painting has one, is fixed to the side.
  So nothing jumps where the painted pose begins and ends (one run).
- One flat tone for each side, taken from the painting's object, by how the side faces the light; one lighter edge where the light falls; an outline as wide as the painting's, thinner while the object is small; marks as small closed groups of pixels.
  Leave a mark out below the size at which each of its parts has pixels of its own: a coin's emblem was a muddle under about 23 pixels, and a plain spot stood in for it (one run).
  On a die, opposite sides add to seven.
- Compute each frame on the working grid: one ray per pixel, from the scene's one camera, to the solid in its place.
  A solid drawn as if the camera faced it, then pasted at its spot, leans wrongly away from the middle and misses the floor by several pixels as it nears.
  No smoothing between tones.
- Beside a painted object, lay a frame at the same size and turn next to it: tones, outline and marks must match.
  If the person finds the computed one flat, that object is drawn over like the hand ([drawing-over.md](drawing-over.md)).

## Checks

By script, for each object and frame: centre, size, the lowest corner's height above the floor and its place on the screen, the lowest row drawn before any blur.

- In every frame on the floor, the lowest corner's height is 0, and the lowest row drawn is within a pixel or two of that corner's row, H + E · F / d with d the corner's own distance.
  The centre's distance gives a wrong row once the object is large.
- While the object tips over one corner, that corner keeps its place on the screen for some frames, then hands over to the next.
  A corner that creeps is a slide.
- After the release the size only grows, for an object that comes toward the viewer, and the centre's steps change without a jump.
- On the way out some part is seen in each frame until none is.
- After the last of it no shadow and no blur is left.
- Slowed: no frame where the object cuts the thumb, none where a side turns back.
