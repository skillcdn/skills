# A settled figure's small acting: an idle and its gestures, part by part

Read before the first message where a settled figure is to act where it stands: an idle that breathes and blinks, and the small gestures played from it (arms crossed, a finger to the lips, a hand sweeping a braid, a sigh).
The figure stays its settled picture: [settled-pictures.md](settled-pictures.md) holds for every frame, each moving part is drawn as [moving-part.md](moving-part.md) says, on a layer of its own with every other pixel held, and the face acts in its own pixels, never generated again (settled-pictures.md "A settled face").
What is here was seen in 2026-12 on a painted figure animated for a game's idle.

## Before the frames

- **Which picture acts.**
  Where the game shows the settled picture itself (a portrait on a menu or a dialogue screen), it acts at its own size.
  Where it shows the figure at another size, ask with the first questions: "The game shows <figure> at <size>: animate the settled picture itself, or a <size> sprite drawn from it first?"; where it does not show the figure yet: "The game does not show <figure> yet: where will it, and at what size?
  At the picture's own size it acts itself; at another, a sprite of that size is drawn from it first."
  (Its generations are read by `search_help` at the size of the game's other figures and priced again in the plan once the size is answered.)
  A sprite is drawn by `create_image_pro` with the settled picture as its reference and style image, at the sprite's size ([prompts-and-guides.md](prompts-and-guides.md) "Sizes, and how tall a figure comes"), in the one direction the game shows and not turned; its generations are in the price, and it is settled on its own (settled-pictures.md "A sheet from a settled picture") before it acts.
- **The game's tick and when a gesture plays** are read from its code or its sheet format.
  Else they go in the first message, for the user to answer or pass on to whoever builds the game: "How many times a second does the game change a sprite's picture, may a picture be held for several of those, and when does <gesture> play: after how many idle loops, or on what event?"
  Where the game sets no tick of its own and its engine plays each animation at a speed of its own (Godot's frames a second per animation, for one), the tick is that animation's frames a second;
  where the figure has no animation yet, the question is asked all the same, and the plan meanwhile proposes the speed of the game's other animations (where they differ, the speed most of them use; where there are none, the 20 a second seen, illustrative), said in the spec for the game to tune.
- **The plan proposes the acting**, from the request:
  what each part does in each gesture (for a sigh, whether the mouth opens, where the eyes go, how the shoulders and the folds move) and, for the idle, how long a breath lasts, how often it blinks and how long its loop is, and,
  where a hand lets go or comes back, whether that overlaps the next breath in or comes before it, proposed from the figure and the game's pace (no breath or loop length was measured; a blink of 0.2 s was seen, illustrative).
  The person corrects these at the plan's checkpoint.
- **Key poses first**, the settled picture being the rest at both ends of every gesture: for arms that cross, the end pose only, and a pose halfway only where a forearm points at the viewer;
  for a hand sweeping a braid, the touch, the palm's turn and the release, and the fold's halfway pose where the forearm folds toward the viewer; for any other gesture, the poses where its motion turns or its contact changes.
  Each is an edit of the settled picture, fitted back ("Arms and hands"), of which only the arm and the hand are kept: what the hand touches of the figure (a braid) stays the settled piece, moved by script ("Hair a hand touches").
  Each is shown beside the settled picture at 4× before any frame between is drawn: "The key poses of <gesture> beside the settled picture, at 4× (attached): right, or what changes?"
  A word about a key pose not yet settled is taken by a new edit from the settled picture with the whole list of words said so far, never by an edit of that edit, which keeps no seed to call again.
  Two such edits that fail end the edits: what failed is shown to the person, and the next route (route 2 below, untried) is theirs to choose: "Two edits of <key pose> came out wrong (attached: <what failed>).
  Shall I try it from a posed guide in PixelLab (untried for a gesture; about <n> generations, <within the reserve | past the approved total>), which redraws the figure and keeps only the arms, or will you change the pose?"
  A changed pose is a new key pose, its two edits counted afresh.
- **A gesture is priced** from its key poses: each one edit; each run of frames between two key poses one call of `animate_image_pixminimax` from its two ends, as "Two arms that cross" says, where its moving part fits the tool after the reduction and crop of tool-notes.md "Animations" (checked before the plan), else as the person answers that page's question:
  a tighter crop (one call), or one general image model's edit per picture of the run, fitted back; for frames picked one by one where the arms cross, a roll of that run for each such frame, priced in the plan as a third of the run's frames, a guess, until the first run where the arms cross counts them, and the rest priced again from that count as a new estimate before more is spent;
  a masked inpaint for what a part uncovers; and the figure's cut where it is paid (`remove_background`).
  The plan's reserve comes on top, as for any piece.
  The first gesture's first run is the probe, shown to the person as the first moving result of a new kind, and the rest waits for their word on it.
- **Frames come from timing.**
  A run's frame count is the number of different pictures it needs: holds lengthen it on the game's ticks and add no picture.
  The plan starts from 12 pictures a call, the run seen (illustrative, 2026-12: a gesture of about 3.3 s was 66 ticks at the game's 20 a second, its runs drawn at 12 frames a call at 192 × 192 and the rest of its ticks held), rounded to the tool's step (fours when checked; [tool-notes.md](tool-notes.md) "Animations"), spare frames dropped.
- **Each version of a gesture is kept**: its clip at game speed (an MP4 or a GIF) with its PNG frames, as `<gesture>-v<n>` in the run folder, and its numbers (key poses, frames, holds, each moving part's travel) in `notes.md`, so that a word naming a version has something to open.

## Parts, timing and what carries them

- **Each part moves as a block, by whole pixels, with its own timing.**
  The face, the head and what is worn on it (a hood, a hat) move together, as one block, and come straight back; only the lids, the pupils and the mouth are drawn apart.
  A tilt that changes the face's own pixels (rows or columns shifted, never a resampled rotation, [kinds.md](kinds.md) "The style sheet") changes the settled face, so it is asked first: "<Gesture> reads better with the head tilted, which shifts the face's pixels by <n>.
  May the face change that much, or shall the head only move?"; without that yes the head moves whole.
  The lag of the head behind the shoulders is set at the neck, under the jaw line.
  Cloth moves with the body as one block, from collar to hem, changing picture only on the frames the body does; its folds move as "Cloth" says.
  A face whose parts moved apart came squashed; clothes reshaped on every frame jumped more softly than the body, crushed as an arm came down, and dragged the hand and the hair beside them.
- **Every frame keeps the settled picture's canvas and place**: the finishing's placement step (finishing.md "The finishing script, in order", 7) moves none of them.
- **A figure's motions share one rest pose**, the idle's one sheet, which each starts from and returns to: side by side, the one motion that held the waist still read with an upper body of another length at the same point of the breath.
  Each clip's return to rest is compared with the idle clip, what moves on its own (a blink) left out.
- **What a moved part uncovers** (the body under a lifted arm, the clothes under a strand, the ground behind the figure) is restored once by a masked inpaint at the kept pixel size ([prompts-and-guides.md](prompts-and-guides.md) "Masked inpaint", [pixel-size-and-detail.md](pixel-size-and-detail.md) "A part drawn anew at the kept pixel size"), then held.
- **The face's pixels placed for each frame** (lids, pupils, mouth) are kept as layers against the settled picture (settled-pictures.md "A part changed, the rest kept"), so that a rerun of the finishing keeps them.
- **A part is measured with what carries it taken out.**
  Subtract the body's travel, the shoulders' rise, the head's turn or the breath first, then compare the part with the settled picture and with the frame before, everything but what was meant to change.
  So were found a fold that lagged on one side, a braid that trembled before the hand reached it, hair ends that only rode with the head, and a hand that slid back against its own stroke.
  Where a part's place on the screen is the sum of two motions (the torso and the cloth on it), the sum is what is measured against the hand's timing.
- **What stays is listed with what moves**, for each gesture, before its frames are made: which parts move, by how much, which way, how fast and with how many rebounds; which hold (the other hand, what is worn, a pattern mended earlier).
  Every frame between is checked for what holds.

## Arms and hands

- **Two arms that cross**, cut and turned one at a time, read wrong in the body's depth and in which hand lay over which.
  What held: the figure cut onto a clear background (by script where the settled picture has its own layers or a clean ground, else by `remove_background`, a paid call), what lies behind it restored as above; its end pose made as a general image model's edit fitted back ([general-models.md](general-models.md)) and settled by the person;
  the two poses matched at the eyes, the shoulders and the waist and in pixel size and colours; and the frames between drawn by `animate_image_pixminimax` from both ends, the going and the return a call each (tool-notes.md "Animations").
  Of its frames only the moving arms and hands are kept, by a mask per frame (the connected region at the moving part where the frame differs from the start by more than a small threshold, checked by eye), their colours fitted to the settled picture's as general-models.md "Fitting the result back" does (step 3), never to a palette; the rest of each frame is the settled pixels, moved as blocks.
  Each call's frame 0 gives way to its start's settled pixels (tool-notes.md "Animations").
  The frames where the arms overlap are picked one at a time; a frame between can hole the back of a hand or lose a pattern on what the hand wears.
- **Without a general image model** (no account, or the person declines it), a key pose comes from PixelLab by settled-pictures.md "A part changed, the rest kept", route 2: the arms posed in a guide, the figure generated anew from it, and only the arms kept, the rest the settled pixels.
  Untried for a gesture.
- **A forearm keeps its length**: with the elbow pinned under a stroking hand it stretched over several frames, the arm still reading as joined.
  For an arm moving in the picture's plane, measure the upper arm and the forearm in the settled picture, put the elbow where circles of those lengths round the shoulder and the wrist meet, on the side the arm bends to, and over every pose compare the longest and the shortest distance drawn from the wrist to the elbow's outer line.
  A foreshortened pose is judged apart (the next bullet).
- **A forearm that folds** (to the hair, to take something) nearly vanishes in a frame between that the hand's size and the end pose do not show.
  Mark the shoulder, elbow and wrist centres on every frame and look at the frame where the forearm is shortest beside its neighbours.
  Where it points at the viewer, the pose halfway through the fold, with the sleeve's end, the elbow and the wrist each seen, is a key pose ("Key poses first").
  A forearm toward the viewer shortens what it wears at the wrist too.
  An arm that lies along the line of sight takes the other hand, or a path swung out to the side.
- **A hand's proportions do not follow its width**: matched in width, its palm and fingers still came in other lengths.
  Mark the wrist, the knuckles and the fingertips, and check which way the hand points and how it bends, each apart.
- **An arm drawn anew drops what it wore**: a glove went from the back of the hand while the pattern of its cuff stayed.
  Compare with the settled picture how far what the hand wears covers between the fingers and the wrist, its main pattern and where skin shows, in the frames going up and coming down alike.
  A light colour of the clothes can stay inside the back of a hand that passes before the body.
- **One arm moving still moves** the shoulder, the clothes and the hair's ends, with its force and its timing.
- **A small habit stays small** (fingertips to a prop): a long reach, or a wrist's turn on top of the shoulder's, read as overdone though the fingertips stayed on the prop.
  Draw first the pose where they touch it where it lies, and drop the frames between where the elbow leaves the body.
  A separate expression or gesture after the hand lets go may read better: try it, and compare the two versions side by side at one speed and framing, the hand's and the prop's travel first, the touch and the release enlarged.
  The comparison goes to the person only where they must choose.
- **A hand at the face** (a finger to the lips): pick, rising and lowering apart, the frames where the wrist and the index finger read natural; the mouth stays the settled one, and only what the fingertip truly covers lies over it.
  Frames picked for the hand alone lifted the mouth's corners for two frames and dropped them again.
- **A hand on something long and soft** (a braid it takes, turns or sweeps): with both ends right, the fingers still opened early in between and lost their hold.
  The palm's turn is a key pose ("Key poses first"), and the frames on either side of it are drawn apart, tracking the point of contact and the long outline together; a frame from another part of the motion that keeps the contact joins them with no new generation.
  For a sweep or a stroke, mark where the fingertips first touch and where they let go: with the breath taken out, the hand moves one way along it.
  The back of the hand can lift with cloth that breathes: before the release and after it, each apart, check the fingertips' direction and that the hand's back and what it wears stay as drawn.

## Cloth

- **Folds that move as one** (left, right and the shade under them) are moved from one source by the same distance, and what passes before them (an arm, a sleeve) has its cover set per frame: folds generated with an arm stayed on one side only, and that side's timing read different.
- **Layers**: an inner layer moving in step can end over the outer one.
  Decide what stays in front (a hem, a clasp, the shade under it); the inner folds move on both sides, less at the ends where they meet the outer layer.
  Check the areas no arm covers (left, middle, right) against the settled picture, row by row, in every frame up to the pose halfway through the motion.
- **One rebound, at the landing**: the largest as the arm comes to rest against the body, once; an arm letting go does not carry the cloth past where it rests.

## Hair

- **The roots follow the head, the ends follow by their length**, a long lock at the cheek stopping a little after the fringe.
  At its farthest swing, look at the shade between the cheek and what frames it (a hood, a collar) and where thin strands join.
- **Hair a hand touches**: pinned to the body, it lost the touch; carried with the arm on every frame, it trembled before the hand arrived.
  Keep the settled braid as a piece of its own that follows only near the fingertips while they touch it: its rows shifted by whole pixels, by an amount that falls off with the distance from the contact, neighbouring rows at most one pixel apart, and its outline traced at 4× for breaks; a break is redone with a gentler falloff, never drawn in.
  With the shoulders' travel taken out, the same spot before the touch and after the release shows any tremor.
  Tell apart the strand touched, the tied part and the hanging end: the pull passes in that order, and the end stops a set number of frames after the hand lets go.
  What a moved strand uncovers (the clothes, the arm) is restored as above and checked apart.

## The face: mouth and eyes

- **The eyes lead**: the look goes to its target first, then the mouth changes, then the body moves; so ordered, the gesture's meaning read at the game's size.
  A settled smile kept on a figure acting another feeling contradicts its gesture: check it.
- **A neutral mouth is a short single line**: both corners of a smile lowered read as a frown.
  Shortened, it keeps the settled mouth's shading (where the lips meet, the ends, the lower lip, the shade under it), or it reads as a black line.
  A small mouth shifted with a tilting face kinks a pixel at one end: where it must stay level, only its centre follows the nose.
  After a turn or a tilt, both ends and the shade round them are checked at 1×, and the settled mouth and the new one laid side by side, at 1× and enlarged, for colour and thickness.
- **Lids and pupils move apart.**
  A look at something stays open through a sigh: eyes closed to stress the sigh cut the look.
  The eye keeps its settled opening while the pupil and its highlight move together; looking down, the upper lid comes down a little with the look and covers neither.
  A light smile in the eyes is the lower lid raised a step at a time, the brows and highlights kept: one generated eye-smile frame laid in made the brows and the shading jump.
  After the head turns, check at 1× that the look still reads.
- **Drawn in the face's own colours, last, on the screen's grid**: a blink is half closed, closed, half closed (closed alone where its timing holds one picture), the closed lid drawn from the face's own lid and lash colours; an open mouth is filled with the face's darkest mouth or shadow colour.

## Breath and a sigh

- **A sigh is more than the torso's rise**: made larger that way alone, the clothes and the chest read stiff.
  Each part's choice from the plan is made apart (the mouth, the eyes, the shoulders, the folds that breathe); measure from the shoulders how far each side of the collar and the hem follow, on both sides, where no hand or arm covers them.
- **Where a gesture's breath must match one already settled**, it is taken from that gesture as the standard and matches its points: both sides of the collar and the hem moving together, the folds' direction and travel with the shoulders' taken out, and how many frames after the hand lets go it settles.
  A sideways shift or a rebound that an arm's pressing caused there is left out.
- **One breath is counted on all that rises**: on the chest's folds alone a gesture held one breath, yet it read as two, an idle breath and a dip of the head coming before it.
  Over the whole span played, lead-in and lead-out too, count the rises and falls of the head, the folds and a fixed point on the shoulders that no hand ever covers (an ornament), each apart.
- **A hand beside a breath is timed as played**, holds counted: write down the tick where the hand lets go or comes back and the tick where the next breath in begins, and check that the two overlap, or follow in order, as the plan has the gesture.

## The idle and its blink

- **The idle is checked by itself**: short breaths made to lead into and out of each gesture, repeated in place of the idle, dropped its slower parts, its blink among them.
  Play the idle alone through at least one cycle of each motion first decided for it.
- **Breath and blink keep separate cycles**, the eyes following the head's height; into a gesture that holds a look, the idle's lids are not laid over it.
  The idle's loop is a common multiple of the two cycles, or they run as separate layers where the game plays them apart.

## Timing by held frames

- **Time is set by holding pictures on the game's own ticks**: a pose the arm passes through quickly holds one tick, a pose that takes weight holds more; so held, the crossing of the arms read natural.
  The holds go into the sheet's spec ([finishing.md](finishing.md) "The finishing script, in order", 8).
  Read from a recording, timing is counted in picture changes (finishing.md "Moving").
- **A gesture that reads rushed** is lengthened by holds in its rise and in its fall, each apart, the order and the pixels of its poses unchanged, repeated frames aside.
  A stroke alone is slowed the same way, by longer holds on the frames where the hand touches.
- **A clip made to show a gesture** has padding before and after: the gesture's own length is read without it.
  When the game plays it is the answer to the first message's question (above); until it comes, each gesture is seen in the game, in a scratch copy, played once after one idle cycle, as finishing.md "In the game, at 1×" asks.

## Showing, a word about a motion, and the delivery

- **Look first at the game's size and speed.**
  Before and after a fix are laid side by side for one's own look, and the rest of the sheet diffed unchanged; the person is shown the fixed run alone, unless they asked to compare.
  Each gesture is shown alone, played through its return to rest and the breath after.
- **A word about a motion names a part and a measure.**
  "Range" taken as travel distance led to the same fix made again and again; asked to tilt only the head, a run turned the look and the upper body too, and the standard was lost.
  Record for each word which part changes, its area, travel, direction, speed and rebounds, and what stays.
  A word that names neither ("softer") is asked about in one line before anything is spent: "Softer in which part: less travel, a slower move, or fewer rebounds?"
  A word that names an earlier version opens that version's clip and its numbers first.
  Rebounds swapped between two gestures move each one's start, peak and stop frames, and the other fixes are checked still in.
- **A yes is recorded with its version and what it covered** (finishing.md "Showing it"), so that a yes on one part is not passed on as the version's approval.
  A gesture settled says which version it is.
- **What is delivered**: the idle placed where the game already loads that figure's idle, the engine's own resources made from its sheet by the game's code (finishing.md "The finishing script, in order", 8), and where there is no such place, as sheet and spec; each gesture as sheet and spec, its playback open until it is decided.
  The delivery says which.
