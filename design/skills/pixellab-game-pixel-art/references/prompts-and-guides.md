# Every call: the pictures that go in, and the words

Read before the first call of phase 4.
What is here was seen in 2026-12 on the models PixelLab served then, most of it in one game's scenes at 640 × 360; a number shows the shape and is measured again where it matters.

## Every call

1. Read `asked.md` again, whole: each message about a piece adds to its list and rarely replaces it, and each shape, size, place and thing to leave out is in the picture.
   A correction against one fault of one picture stays on that picture's list and goes into no other picture's words: left standing, one emptied the pictures made after it.
2. Decide which of three it is: a new picture, a masked mend of a thing or a background, or a change made from a settled picture ([settled-pictures.md](settled-pictures.md)).
   "Draw it again" is always the first, with no earlier picture in any role.
3. Start small: a scene by its drafts ([scenes.md](scenes.md)); a new design at the size it will be drawn; a set with one piece end to end before the rest.
4. One accepted picture goes into every call as the style image where the tool takes one, whole, at its own pixel size and no smaller than the result ([tool-notes.md](tool-notes.md) "Scenes and single pictures"), so that every result is already of the set.
   Two are the exception: a small piece drawn from its own rough (small-pieces.md), and a map drawn on a given plan, which takes no picture of the same place ([maps-and-buildings.md](maps-and-buildings.md) "A whole map on a given plan, in one call").
   A picture the person named as the look they want is that picture, as its file: described in words instead, it gave a set turned down twice.
5. Look at each result before the next call, at 3× and at 8× on doorways and small shapes, and roll again only what a look says is wrong.
6. Record each call in `notes.md` with its words, pictures, seed, generations and result id, so that a candidate is generated again from its own call; the ids open downloads without a sign-in, so the notes stay private.

A brief that hands a piece to another agent says what is generated and what code may do, names the folder of settled pictures and which of them each element must match, gives each reference as its file, and carries the piece's lines of `asked.md`: an agent briefed without the split drew a hand in code.

## The pictures that go in

The picture beats the words: `create_image_pro` followed a reference over the description in eleven tries of eleven, and "do not follow the pose" was not heard.
So a thing to change is taken out of the picture, not asked away in words, and each picture goes in for one job, with what it drags along removed first.

| Goes in as | It sets | It also brings | So |
|---|---|---|---|
| Style image | Outline, colours, the share of darkness, how richly a picture is drawn | Its own things, place, hands and sizes, in their places | An accepted picture of another place or subject, whole, of the full picture's size, with whatever the new picture shows otherwise erased and filled from around it |
| Reference | How a garment, a thing or a settled figure looks | Its pose, and whatever changed since it was drawn | Cropped to the part that is wanted; an old picture checked for a face or a mark since changed |
| Composition guide | Where things stand and how large | Its seams, flaws and counts, redrawn almost exactly | Made from one generated draft, from one's own picture not yet shown ([scenes.md](scenes.md) "When it must change"), drawn by script, or joined from pieces generated apart ("How large a figure comes"); never from a picture that was sent back |

- **A style image cropped to a face pulls the camera close**, and one cropped to another shape moves the framing: it goes in whole.
  A soft area in it comes back soft; a second one of an object, and a hand of the viewer's, came into scenes from their style images.
  A small thing so brought was taken out of the picked result: one masked `inpaint_image` close round it, the words saying what stands there instead; the light it cast stays, and is looked at too.
  A large one, or one that came again in picture after picture, was kept out by another style image that does not show it.
- **One picture as both the style image and the reference comes back almost pixel for pixel** (three calls of three), flat shapes as flat as drawn; a small rough gained shading and kept its shape and size ([small-pieces.md](small-pieces.md) "Emblems, marks and icons").
  That is how each key still of a motion is drawn from one accepted picture ([moving-part.md](moving-part.md)), and what a guide whose every part is already as wanted is for; for a new composition the picture that gives the look is the style image alone.
- **A flaw in a guide is corrected in the guide**, by script, before the call: a count asked in words alone was wrong in three of three, and painted into the guide (the old marks erased from the style image too) right in nine of nine, but for marks of 2 to 3 px ([small-pieces.md](small-pieces.md)).
  A face that a draft drew covered, and that must show, is surer from a new draft that shows it: a cheek painted roughly into the guide came out as that stain in two calls of two; a thin limb painted into a guide came through only in half the results.
  A wrong figure in a draft that nobody sent back, where the game has its sprite, is covered with that sprite at its native pixel size, by script: right in three results of three, where paint on the figure, and words alone, had failed.
- **What is erased from a style image or a draft is filled with plain texture copied from beside it**, nothing recognisable in the patch: a gap filled with a flat strip or rectangle came back as one.
- **A guide holds wide areas and roads as flat colours, each shape painted as what it stands for.**
  Small houses drawn into it one by one came back as a row of the same house.
  Figures come 5 to 10% larger than the guide has them at each redraw: they go in at 85 to 90%.
  A composition moved down or shrunk in the guide came back some 12 px toward where it was: the result is measured, not the guide.
- **A draft goes in as it is, but for a flaw corrected as above, its usage "the layout".**
  Never reduced to a blurred sketch: a blurred guide came out blurred in three calls of four, and none made so was accepted.
  Never a picture that was sent back, in any form, nor its draft: two scenes redrawn from theirs were both turned down as not new.
- **A reference shows its subject whole, or is cropped on purpose.**
  A foot or a tail that its edge cut off came back cut off in three results of four.
- **A reference stays at its native pixel size.**
  One scaled by a fraction has unevenly doubled pixels, and the result copies them: blocky, outlines lost, hands as blobs.
  An area doubled by whole pixels is copied too, drawn at 2 px inside a 1 px result ([pixel-size-and-detail.md](pixel-size-and-detail.md)).
- **A finished picture is not moved to another palette by redrawing it**: figures moved and were cropped.
  The `palette` parameter forces every pixel into the colours given, so it takes every colour the picture may use, never a few target colours; a finished picture bound to a small palette loses what the palette lacks (a strong red turned olive), and the person is asked first, with a sample.

## The words

- **Say what is seen there, never what is not.**
  A word for what must not be there draws it: "no cars, no poles, no text" drew all three, and a sign asked with "ONLY a painted fish, no letters" came lettered ONLY.
  Before a description is sent, it holds no "no", "not" or "without": each is rewritten as what stands in that place.
- **The most important thing first, and no more words than it takes.**
  The description's 2,000 characters are a cap (checked 2026-12), and a long one drops its smallest asks first.
  With a composition guide 130 to 160 words were enough for a scene; with the composition in words alone, one that passed had 350.
- **A plain word for the shape, not for what a thing is called or does.**
  A name with "flame" in it drew jets of fire; a paper called a "notice" came with that word lettered on it.
  The first words set the kind of picture: "Game title screen" drew a fake title and menu text; "Wide pixel art scene" did not.
- **A steady deed, not an offering one.**
  "Holds out" and "offers" drew the thing pushed at the camera like an advertisement, or given to a bystander.
- **Proportions and visible parts, not moods.**
  "Small head, about seven heads tall" changed a figure more than "pretty" did; "an amused, condescending smile" drew a wicked face, "a warm half smile, soft eyes, relaxed brows" a gentle one.
- **One colour family, named once**: each garment's colour named apart gave colours that clashed.
- **For a motion, the one part that moves and everything that stays still, both named** ("only the right arm moves; the back, the shoulders, the belt and the street stay perfectly still").
  Motion words draw motion in a still: a prop "tumbling in the air" came in mid-roll.

Written one way, it came another:

| Written | Came | Write instead |
|---|---|---|
| "no lipstick", "lips not coloured" | Painted lips, six of six | "her lips the same light colour as her skin, the mouth two thin dark strokes"; then count (below) |
| "flat, quiet, plain, big clean pixels" | An empty picture | Left out; the richest accepted picture as the style image |
| "fine", "crisp and detailed", "small clusters" | A part finer than the part it was to match | "the same low level of detail as <the standard part>, large flat colour areas" |
| "bold near-black outlines two to three pixels thick" | Lines blacker and thicker than the standard's | The standard part's line colour and width, measured (pixel-size-and-detail.md) |
| "she holds out the cup" | The cup thrust at the camera | "she mends a net and, without looking up, sets a cup on the bench beside us" |
| "seen through the eyes of the visitor" | The viewer's own hand in the picture | Where the viewer stands: "seen from the doorway, two steps inside" |
| "half an apple" | A whole apple | Its look: "cut across, the pale cut face toward us" |
| "a small figure far away, whole body" | A child's large head | A guide with an adult's outline at that place |
| "one hand holds, the other reaches back" | Three hands, one result in four | Kept; the hands counted in every result |
| "a warm pool of light" under a lamp | A cone of light in the air | Only the light where it falls: "warm light on the snow under it" |

## Seeds, and a fault that follows the guide

- About one seed in three or four was clean of misreadings (a letter, a third hand, a thing nobody asked for): a scene or a backdrop chunk is priced in the plan as three or four calls on different seeds, and the plan's quarter of reserve comes on top of them.
- A fault that follows the guide and the seed does not move with the words: on one picture 16 seeds of 16 came with painted lips, with the words against it and without.
  Such a fault is counted by script on every result: in a box at the mouth, the share of pixels redder than the skin, the cut set between a result known clean and one known painted (clean 0.9 to 2.1%, painted 2.6 to 19% over 34 pictures, illustrative); a value near the cut is looked at enlarged.
  Then choose among the seeds, or change the guide.
  On a picture right in everything else, those few pixels alone are recoloured to the skin colour, by script.

## How large a figure comes

- A single figure comes out about the canvas height less 2 to 4 px: a figure of a set height is drawn on a canvas of that height plus 3.
- `no_background=true` shrank a figure by about a sixth.
  For a set height, generate on a flat background colour, lift the figure off it by a fill from the border, then clear the background enclosed between arms and legs.
- In a scene the style image sets the size of what it shows more than the guide or the words do; past about 130 px a figure's design drifts from its reference.
- On a small canvas figures came near 30 px tall whatever the words asked: a small draft does not show the game's scale.
- One thing's size against another's ("the ladder is taller than the man who carries it") failed in words three times.
  Generate each alone, join the two by script at the sizes wanted, and give that as the composition guide, never as the picture shown: the sizes then came right.

## Camera and closeness

- Words alone give no extreme angle: over thirty tries at 640 × 360 came near eye level, "ultra-wide lens" too.
  A guide that already has the angle gives it: an earlier candidate that happened to get it, or a crop of one, with the usage "the camera and closeness; pose, hands and props follow the words".
  A candidate warped by a perspective transform gives the angle and a squashed figure, which was turned down.
- How close a figure comes is set by the words more than by the guide: every clothing word below the cut (a belt, boots) pulls the frame back to show it.
  For a close-up: "the picture is cut at the chest: only the head and shoulders are in it", clothing words only above the cut, no "wide scene".
- A hand meant to show goes at a named edge of the frame ("in the bottom right corner a hand holds <the prop>").
- A figure in a scene with furniture comes smaller than in a portrait: say the shot ("medium close-up") where the face must read.
