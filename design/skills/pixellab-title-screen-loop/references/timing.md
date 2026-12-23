# The frame table: timing decided before anything is drawn

Read before phase 2.
Every number marked "approved loop" comes from one loop a person approved (48 frames at 8 a second on a 640 × 360 grid, a closed hand that opens and throws).
Take from it the order and the proportions, not the values.
"One run", here and on the other pages, is one of two more loops of the same length and rate, each made on another painting by a fresh agent that had only this skill and what it links, from the brief to the exports:

| Painting | Action | Paid calls | Judged by |
|---|---|---|---|
| Narrow | A hand cut by the picture's edge throws a coin at the viewer | Four: one for the plate, three for sixteen hands | An agent on still frames; then a person watched it play once and found two faults: the wrist in front of the hand, and a picture too narrow for the action |
| Wide | A hand tosses a die up and catches it | Three: one for a plate that was not used, two for six hands; two more hands were turned from finished ones | An agent on the frames in order, enlarged; then a person who watched it play |

None of the three loops has been tried in a game's engine.

## Length, rate and where the loop opens

- **A low rate is part of the look.**
  At 30 frames a second the same acting read as smooth 3D and was sent back; at 8, with every part on whole pixels, it read as pixel animation.
  Take the game's own rate where it has one, else propose 8 to 12.
- **Open and close the loop on the pose that hides the object**: a closed hand.
  The object is then never seen to appear or to fly back.
  The loop is: rest, wind up, release, open hold, return, rest.
  An object that comes back is the exception: it opens and closes the loop in the hand, in plain view, at the same place and turn ([thrown-object.md](thrown-object.md) "Caught again").
- **The painting's own pose is one of the keys.**
  Where it shows the action's peak (an open hand), the loop runs from a new rest pose into the painted pose and holds there.
  The body needs no new pose; the hand's are drawn to match the painted one.
  Where it shows the hand closed round the object, it is the rest: the loop starts and ends in it.
- **An object that leaves is gone before the loop ends**, with its shadow and its blur, and at least a few frames of pure rest stand between the end of the return and the last frame.
- **The return is its own motion**, never the opening played backwards: the little finger's side folds first, the index finger and the thumb last.
  The fingertips never cross in it.

## A hand cut by the picture's edge

Phase 1 proposes a wider picture first.
Where the person keeps this one, the fingers inside it carry the action:

- Lean the rest pose into the picture, not out of it, and put most of the wind-up into bending back from the viewer, which takes no width (one run: 11° inward at rest, 27° back at the farthest).
- The return keeps its order.
  Of a hand whose little finger is outside, only its end is seen: the index finger, then the thumb.
- What comes toward the viewer near the edge slides out of the picture: the lens in [thrown-object.md](thrown-object.md).

## The table

One row per frame or per run of frames, one column per moving part, frames counted from 0.
Order, frames and holds are settled here.
The angles come with the rig, in phase 3, once it fits the painted hand: write them in then.
Write it as data the renderer reads (`frames.json`) and show it as a table.
The approved loop, shortened (outward: on the screen, the fingertips lean away from the body; inward: toward it):

| Frames | Hand | Wrist turn on the screen, added to the pose | Object | Body, whole pixels | Face |
|---|---|---|---|---|---|
| 0–6 | closed, held | 0 | hidden | rest | as at first |
| 7–8 | closed | 7° then 16° outward | hidden | leans with the wind-up | |
| 9 | thumb lifts | 20° outward, the farthest | one edge shows between thumb and index finger | | |
| 10 | thumb open, fingers half open | 14° outward | seen under the front fingers | farthest lean | eyes glance, 3 frames |
| 11 | release | 5° inward | first free frame, in front of the hand | turns round | |
| 12 | index finger straight, the rest follow | 6° inward, past the target | in the air | | |
| 13–16 | the other fingers one after another, a little too wide at 16 | back to 0 by smaller and smaller steps | in the air, first contact at 16 | farthest the other way at 13–14 | the mouth changes once from 14 |
| 17–31 | open, held | 0 | rolls to the camera, the last of it leaves at 33 | home by about 20 | blink at 28–30 |
| 32–38 | return, its own poses | 0 | gone after 33 | rest | |
| 39–47 | closed, held | 0 | none | rest | as at first again by 41 |

More columns, where the picture has them: whether the hand's heel lies over or under the cuff, and by how many pixels the arm dips ([hand.md](hand.md)); fire, lamps, sparks and smoke ([scene.md](scene.md)).

The hold on the painted pose is the longest part: it is what a person sees of the picture they know.
It took about a third of the loop where the painting showed the open hand (approved loop), and 30 of 48 frames, at both ends of the loop, where it showed the object in the hand (one run).
Some fifteen different hand pictures carried all 48 frames there, eleven here; the rest were holds.

## What makes a throw read as a throw

- **Wind up slowly, let go in one frame.**
  The wind-up goes against the throw, over three or four frames.
  The hand stays closed while it turns; the thumb leaves first.
- **The largest step is the step into the release frame**, for the hand's travel and for its turn alike.
  Where the painted arm stays, the wrist does not travel: go by the knuckles and the fingertips.
  In a version whose wrist moved fastest one frame after the release, and turned fastest two frames after, the throw read as weak.
  In the approved loop the wrist turned 19° in that one step and at most 9° in any other.
- **Overshoot by one frame, then settle** in steps that shrink.
  Fingers arrive after the wrist, one after another, at the largest one frame before they rest.
- **Never space a fast part evenly.**
  An even interpolation between two poses is what a spline or a video model gives, and it takes the force out.
- **Steady the frames on both sides.**
  A closed or open hand that is held is one picture, repeated: small changes in a hold read as trembling.

Check it by numbers before drawing: per frame, the place of the wrist or, where it stays, of the knuckles, the hand's angle and the path of the index fingertip.
Print the steps between neighbours and see that the largest lies where the table says.

## The other parts lean on the same table

The request comes first: where it says that everything else stays, there is no breath, no lean and no blink.

- **Body**: it leans with the wind-up, turns round at the release, is farthest the other way two or three frames later and is home some ten frames after the release.
  The head follows the neck about half a frame late, hair ends and whatever hangs one to three frames late.
- **Face**: count the changes of the eyes and of the mouth over the whole loop.
  The approved loop has one glance of three frames at the release, one blink far from it, and one change of the mouth that goes back.
  Faces with more changes were sent back twice.
- **Background**: each thing repeats a whole number of times in the loop.
  Shift its start so that its farthest swing never meets the main action: a fingertip that touches a lamp's outline reads as contact.
  Keep a gap of at least 3 pixels.

## The block-out

Before any drawing, render the table at the real rate and on the real grid: the painting, the hand as the rig's flat guide, over or under the cuff by the pose, the object as a flat solid, body and background parts as cut-outs.
It costs nothing, and all of the timing, the release, the contact, the way out of the picture and the loop's join can be judged on it.
Look at it at the game's size first, then at quarter speed, then frame by frame round the release, the first contact and the join.

- **The painted hand takes part in it.**
  Where a pose is the painting's own, the block-out shows the painted pixels, not the rig: only so does a jump between the two show while it is free ([hand.md](hand.md) "What stays painted").
- **A stand-in for the plate.**
  What the painted hand covers is restored in phase 4.
  What can be copied from beside it can be laid now, free (scene.md "Plates").
  Else as few flat areas as possible, in the colours beside them, and nothing that ends in mid-air: a patch catches the eye before the motion does.
  Say so with the clip.
- **As a file**: a lossless animated WebP or PNG with each frame's length in milliseconds.
  A GIF's clock is coarser ([finish.md](finish.md) "Exports").
