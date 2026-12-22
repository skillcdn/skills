# The thrown object: held, free, landing, rolling, out of the picture

Read before phase 3: the path is part of the block-out. "Drawing it" is for phase 6, "Checks" for both. An object that rolls is computed as a solid in space and drawn in few flat tones: moved by hand on the screen, it slides, grows by jumps, or falls off an edge that is not there. Numbers marked "approved loop" show the order of size only.

## Axes and camera

Use one unit: the object's own side (or diameter) = 1. X to the right, Y up, Z toward the camera. Screen rows count downward, so a turn of c degrees clockwise on the screen is a turn of −c about Z: convert once, in one function.

With F the focal length in pixels and d the depth, measured along the camera's axis and not in a straight line to the object:

- size on the screen: s = F / d, in pixels a side;
- column: x = Cx + X · s, with Cx the picture's middle column;
- row of a point at height h above the floor: y = H + (E − h) · s, where H is the horizon's row and E the camera's height above that floor.

**Read H and E from the painting.** Two things of the same real size that rest on the floor or the table give both: sizes s1, s2 and floor rows y1, y2 give E = (y1 − y2) / (s1 − s2) and H = y1 − E · s1. E comes out in that thing's sides: multiply it by that side over the object's. With one such thing, take H from where the table's receding edges meet, and E = (y1 − H) / s1. With neither, set H by eye, at the height where things are seen neither from above nor from below, and try it in the block-out. A low camera has a small E: the table is then nearly a line, the object hardly comes down the picture as it nears, and it grows instead. Choose F by eye: about 0.6 of the picture's width is a wide lens, and strong growth (approved loop).

## Fix five moments first

Place these, then compute what lies between: the last frame in the hand; the release; the first contact; the frame in which the object reads best near the camera (its place, size and the side that shows, from the painting where it shows the object); the last frame any of it is seen. With two objects, give the second its own values and let it follow by about a frame. They must never merge into one shape. Where the painting shows the object already in the air, that is its place shortly after the release: the hand and the path are led to it.

**Count time in frames, and take gravity from the arc.** Under real gravity a small thing thrown over a table lands within two frames at 8 a second; the approved loop kept it in the air for five. Choose T, the frames in the air, and the rise above the release; with the drop from the top to the contact height, all in the object's sides, g = ((√(2·rise) + √(2·drop)) / T) squared. The first contact then falls exactly on a frame. A bounce of height b takes √(8·b / g) frames: choose b so that a frame shows its top. A contact or a bounce between two frames is one nobody sees.

## Held, then free

- While held, the object's centre and its three axes are fixed in the hand's axes. When the wrist turns, both turn: the centre round the wrist, the faces by the same turn. An object that keeps facing the viewer in a turning hand looks pasted on.
- At the release, take over the place, the size and the direction of the held object. From here the wrist has no say.
- In the air the spin keeps one axis and one speed, and the path is p = p0 + v·t, less g·t·t / 2 in height, with v = (p1 − p0) / T, plus g·T / 2 in height, to land at p1.

## Which way it turns

An object rolling along v on a floor whose normal is n turns about n × v. Straight to the camera that is +X: the top comes toward the viewer and the front goes down. Check: at the floor point r, v + ω × r is zero along the floor. If the top goes away from the viewer, or the lower edge drags, the sign is wrong.

Choose the turn in the air so that it runs the same way and arrives in the contact pose at about the speed of the roll. Go backwards: the contact pose from the roll, the release pose from the hand. The two fix the axis of the turn between them; take the sense that runs with the roll, and add whole turns if it is too slow. Where that axis lies far from the roll's, change how the object lies in the hand.

## Contact, bounce, roll

- **Lowest point on the floor.** For a cube with axes R (columns), the centre's height is half the sum of the absolute values of R's Y row; for a ball it is the radius; for anything else, turn its outline's points and take the lowest. A fixed height sinks the corners or floats the faces.
- **Bounce once or twice, each much lower** (21 pixels and then a few in the approved loop).
- **Slow down smoothly**: speed v·e^(−k·t) along the floor. The picture still speeds up as it nears; leave that to the perspective.
- **Turn by the way covered**: at each small step, angle += distance / height of the centre. Integrate forward and backward from the frame whose side you chose, so that the chosen side stays.
- **The shadow stays on the floor**, under the object: small and dark at contact, wider and paler with height. It leaves with the object.

## Out of the picture: past the camera

Aim the straight floor path to miss the camera at its side by a few sides (3 in the approved loop): X = L + m · depth. As the depth goes to nothing, the object grows and leaves by itself through the side or the lower corner. Two ways were sent back: falling off the table's near edge, which has no floor to catch it and reads as a mistake, and rolling flat to the left and right, which throws away the painting's perspective. Do not push it sideways in the last frames.

Near the camera, blur the object alone: nothing up to a size, then growing with the size to a limit (approved loop: from 55 pixels a side, to about 6 pixels). Blur it on its own layer, with colour multiplied by alpha, at the working size, before it is laid in the picture. It is the only soft thing in the picture, so ask whether the person wants it.

## A coin, a card, a ring: thin things, and no floor in sight

Worked out and computed for this page, not part of the approved loop:

- A thin round thing that rolls toward the camera does so on its rim, and shows its edge, a sliver, nearly all the way. Let it tumble instead, about an axis across its path: at 60° a frame its face stayed at least 0.4 open in a test. Try the number in the block-out.
- Its lowest point, for a radius r, a thickness t and a as the Y part of the axis through its faces, lies r · √(1 − a·a) + t·|a| / 2 under the centre.
- Where the painting shows no floor in front of the figure, there is no contact and no shadow. The arc runs from the release to a point beside and a little under the camera: T counts the frames to there, the drop is measured to there, and five moments become four. It rises, grows, and is out at the side in one or two large steps.
- Of the checks below, those of the floor then fall away; for a tumbling thing the one of the corner does too.

## Drawing it

- One flat tone for each side, taken from the painting's object, by how the side faces the light; one lighter edge where the light falls; an outline one pixel wide; marks as small closed groups of pixels. On a die, opposite sides add to seven.
- Compute each frame on the working grid: one ray per pixel, from the scene's one camera, to the solid in its place. A solid drawn as if the camera faced it, then pasted at its spot, leans wrongly away from the middle and misses the floor by several pixels as it nears. No smoothing between tones.
- Beside a painted object, lay a frame at the same size and turn next to it: tones, outline and marks must match. If the person finds the computed one flat, that object is drawn over like the hand ([hand.md](hand.md) "Drawing over the guide").

## Checks

By script, for each object and frame: centre, size, the lowest corner's height above the floor and its place on the screen, the lowest row drawn before any blur.

- In every frame on the floor, the lowest corner's height is 0, and the lowest row drawn is within a pixel or two of that corner's row, H + E · F / d with d the corner's own distance. The centre's distance gives a wrong row once the object is large.
- While the object tips over one corner, that corner keeps its place on the screen for some frames, then hands over to the next. A corner that creeps is a slide.
- The size only grows after the release, and the centre's steps change without a jump.
- On the way out some part is seen in each frame until none is.
- After the last of it no shadow and no blur is left.
- Slowed: no frame where the object cuts the thumb, none where a side turns back.
