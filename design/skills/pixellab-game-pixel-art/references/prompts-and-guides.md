# Words, references, guides and masks: what steers a picture

How `create_image_pro`, `create_image_pixflux` and `inpaint_image_pro_flash` took descriptions, reference images, guides and masks when figures' looks, scenes and backdrops were made, by topic.
Read before phase 4, and again before a figure's look, a scene or a backdrop is described.
Everything here was seen in 2026-12 on the models PixelLab served then; a number shows the shape and is measured again where it matters.
The tools' other behavior is [tool-notes.md](tool-notes.md); what a settled picture asks is [settled-pictures.md](settled-pictures.md); measuring pixel size, level of detail and line weight is [pixel-size-and-detail.md](pixel-size-and-detail.md).

## What the words draw

- **Describe only what is there.**
  In these tools a word for what must not be there draws it: "no abs" drew abs; "no cars, no poles, no text" drew cars, telegraph poles and letters; lips asked uncoloured by a "no" came back coloured twice.
  (The object tools did take "no ground, no shadow": tool-notes.md "Buildings, props and their states".)
  Say the thing as it should look: a mouth described as "only a tiny soft line in the same pale skin colour as the face" came uncoloured.
  The model still tends to shade a lower lip; where lips must be lines only and the picture is otherwise right, those few pixels are recoloured to the skin colour.
- **A plain shape word, not a word for what a thing does.**
  A name with "flame" in it drew jets of fire where only the object was wanted; "heavy black tube" drew the object.
  "Stubble" or "shaved" drew a light grey beard at 64 px: write skin a little darker and bluer at the chin.
- **What carries writing is described by its look, never by the word for it.**
  A paper or a sign that a scene's words called by what it is (a "notice", a form by its name) came with that word lettered on it, legibly, in two tries of two with `create_image_pro`, "no letters" in the same description.
  Described only as it looks (sheets of paper, the short wavy lines that stand for writing on them), it came with no letters at the next try.
  Small inpaints over the lettering drew letters again or left a visible block, so a picture not yet settled is generated again.
  No way of taking letters off a settled picture has been seen.
  Untried, from what holds elsewhere: the letters' pixels recoloured to the paper's own colours (settled-pictures.md "A word about a picture"), and an inpaint only over what that leaves, since the old drawing under a mask steers, and over a flat fill forms were cut off flat at its edge ("Masked inpaint", "A band added to a finished picture", below).
- **The first words set the kind of picture.**
  A description that began "Game title screen" drew a fake title and menu text; "Wide pixel art scene" did not.
- **Proportion words move more than mood words.**
  "Small head, about seven heads tall, slender" changed a figure more than "cute" or "pretty" did.
- **What a face shows, not the attitude behind it.**
  A mood word on a face draws a character: "an amused, condescending smile" drew a sly eye and brow, and the face read wicked to the person who decides the look; "a mark under the eye" drew scars and moles.
  Said by its visible parts ("a warm, playful half smile, soft eyes, relaxed brows"), the face came gentle.
- **Few words; the rest in the guide.**
  PixelLab's help advises a subject of about 3 to 10 words for a sprite, more only for a large picture, and the description's 2,000 characters are a cap (checked 2026-12).
  A scene described in 1,993 characters, every wish in words, had words cut to fit, and two of its asks (one line weight over the whole picture, a clear highlight) did not come, while all the guide showed held.
  A place, a shape or a pose goes into the guide; a line weight goes as pixel-size-and-detail.md "Changing the level of detail" says.
- **One colour family, named once.**
  Naming each garment's colour one by one gave colours that clashed; one family for the whole figure, four colours named together and "all in one family" said after them, gave a figure in harmony.
- **Mild words change little.**
  A part of a face said to "lie in shadow" moved the mean brightness of the band over it from 72 to 69 of 255; a full description of a deep, even band of shadowed skin, over a slightly larger mask, took it to the 50s and below, about one seed in three clean.
  A shadow that the words of a new generation did not give came at once from an edit (tool-notes.md "Edits").
- **Motion words draw motion.**
  A prop said to be "tumbling in the air" came out visibly in mid-roll.
- **What image-to-image misreads on a map.**
  Parallel lines, or boxes on them, became roads with lorries or trains; an open yard with dark heaps a car park; small posts or patches lamp posts, huts or figures; a pole a person.

## Seeds, and looking at every result

- About one seed in three or four was clean of such misreadings: run several seeds of one piece or chunk at once and pick.
  The plan prices a scene or a backdrop chunk as three or four seeds, which its quarter's reserve would not cover.
- Look at every result at 3×, and at 8× on doorways and small shapes, for letters and figures nobody asked for.
- **A fault that follows the guide and the seed** does not move with the words.
  On one picture, 16 seeds of 16 over two guides came with painted lips, with "NO lipstick, no pink or red" and without it, while four runs on other guides were clean.
  Count such a fault by script on every seed and choose, or change the guide.
  For painted lips, in a box aimed at each picture's mouth: the skin is the light pixels (R+G+B over 560) with R over G, their median R−G the baseline; lip pixels are mid-light (R+G+B 300 to 620) with R over 150 and R−G more than 28 above the baseline.
  On a 640 × 360 scene clean seeds counted 21 to 39 and painted ones 67 to 255: set the cut between a seed known clean and one known painted on the same picture.
- A long back-and-forth on one scene costs more than each call suggests: one 640 × 360 call was 25 generations for one image, about $0.16 of credits, and a session of retries passed $10 (illustrative).
  Count each call against the plan and stop at its total.

## The reference wins over the words

- `create_image_pro` follows a reference image over the description.
  Pixel sizes written for body parts were ignored, and a detail asked onto the other arm ("on the right arm (viewer's left)") stayed where the reference had it in eleven tries of eleven.
- So a change is made in the reference and not asked in words: a guide with the change already in it, given as the reference, and as the style image too only where the bullet on both roles below allows it, the figure generated anew (settled-pictures.md "A part changed, the rest kept").
- A small composition passed as a reference, with its usage (the line a reference image carries of what it is for) saying it is the layout, comes back redrawn almost exactly at the full size, flaws included: a wrong count of small marks on an object, a covered face and a missing limb came back as drawn, and words asking otherwise (the figures nearer the centre, a second arm) were ignored.
  A count asked in words alone was wrong in three of three.
  Correct the flaw in the layout by script first (the right count painted in, a face given its skin) and render from that: the count came right in three of three and the face in two of two.
  A thin limb painted into the layout only half came through.
  The corrected layout is a guide and is never shown.
- **A reference brings back the drawing it holds, with its layout**: what goes in for the composition holds only as much drawing as may come back.
  A draft made as a sketch (the small composition, a rough candidate the person picked to go on from) goes as it is, its usage the layout: a run of 640 × 360 scenes came to this for finishing a picked draft, the detail coming from the style image (below).
  A picture drawn to the finish does not: an old version given as the composition reference, at its own size and reduced to a third alike, came back as itself with only its light changed, in two scenes of two.
  So where a picture keeps its composition and every line and texture is to come new, it is first reduced to a rough colour sketch, by script: each aligned block of 8 × 8 px takes its mean colour, blocks of 5 × 5 inside a mask of the figures, the hands and the objects, and the whole is then cut to a few colours and kept at the picture's own size.
  Its usage says what it is: "a rough colour sketch: only the composition, where each thing stands, its size and the pose; its blocks are to become finely drawn things".
  From such a sketch heads, hands and objects came within 20 px of their places with every line and texture new, and a picture was picked within four tries a scene.
  A proportion to put right (a thing too large, a limb too long) is corrected in the sketch first, as a layout's flaw is (above).
  A draft whose own lines repeat in the first result, laid beside it, is reduced the same way before the next call.
- A pose detail the guide shows (a bare hand, what a palm holds) carries over: say in the words what must differ.
- **A style image brings its composition, its sizes and how richly it is drawn**, not only its look.
  What it shows comes back in the pose, the place and the size it has there, over the guide and the words: a style image that held props upright pulled re-posed props back upright, though both had them tumbling, and objects and figures that both asked 1.5 to 1.8 times as large came at the style image's size in four calls of four at 640 × 360.
  One cropped to another shape (640 × 248 for a 640 × 360 picture) moved the framing, the figure lower and smaller; with no style image the framing drifted.
  A soft area in it or in the guide comes back soft, and a chunky style image pulled a face back to chunky.
  In one run of 640 × 360 scenes how much the result drew followed it as well, more than the words did (pixel-size-and-detail.md "How much a picture shows").
  So the style image is chosen by what is to stay.
  A picture that changes in a few things takes its own source, erased as the next bullet says.
  A picture drawn anew (a picked draft finished, a scene sent back for how it is drawn) takes a picture of another subject that the person accepted, the composition coming from the reference: a finished picture of the same subject repeated its own layout, whatever the words said.
- **So, before the first call, each figure and object that the new picture shows otherwise (another place, pose, size or design) or no longer shows is erased from the style image**, filled with what lies around it.
  What held pose and framing: as the style image, the full frame at the output's size from the clean source, so erased; the guide carrying the new layout; the words naming the pose that must hold ("not sitting flat but tumbling").
  So erased, things to be enlarged came as the guide had them in three calls of three, their small marks in the right count.
  Who an erased figure is comes from its own settled picture, given as one more reference whose usage says so ([kinds.md](kinds.md) "Scenes and story pictures"); where the style image is its only picture, from the figure cut out of it, which is untried.
  A new picture of another place or subject takes it whole but for its figures, as the style image alone.
  Its things can come with it: a second one of an object that was to stand there once, and a hand of the viewer's, came into 640 × 360 scenes from their style images.
  Take a picture that shows no such thing, or erase the thing from it as above; whether its place comes through was not seen: look for both in the first result.
- **One picture as both the style image and a reference repeats its layout**: for a new composition the picture that gives the look is the style image alone.
  As the style image and the only reference, a guide came back from `create_image_pro` almost pixel for pixel in three calls of three (a run of 640 × 360 scenes), the flat shapes a script had drawn into it as flat as drawn.
  So both roles are for a guide whose every part is already as wanted (crisp parts pasted from the crisp source, pieces joined from generated pictures; never shown), at one pixel size (pixel-size-and-detail.md "Mixed pixel sizes from a guide or a style image").
  They are also how each key still of a motion is drawn from one accepted picture, the words saying what holds and what changes: in one run what did not move came back in its place ([moving-part.md](moving-part.md) "A moving part wider than the motion tool takes").
  One flat shape was seen redrawn in both roles, in a route that held: a grey oval over a figure's face that the words named as where the face goes (settled-pictures.md "A part changed, the rest kept"); what made the difference was not seen.
  Any other guide with flat shapes, and that one where its oval came back flat, goes as a reference alone, its usage the layout, each shape first painted as what it stands for (a face given its skin, above), and the style image is the kind's reference picture, or the settled picture the guide was made from, erased as above.
  A general image model copies a style image that holds the composition outright ([general-models.md](general-models.md)).
- A finished scene given as the only reference with a palette of other colours, to have it redrawn in them (whether it was the style image as well is not known), did not come back faithful: figures and a banner moved and were cropped.
  A finished picture's palette is not changed this way ("The palette parameter", below).
- Keep the reference for the look at its native pixel size.
  One scaled up by nearest neighbour by a fraction (1.12×, 1.18×, chained over rounds) has unevenly doubled pixels, and the result copies them: blocky, outlines lost, hands as blobs.
  A new size is given by flat shapes with no texture, each in its own colour (the face in its skin), beside a crisp native picture as the quality reference.
  A crop scaled by a fraction did serve as a guide whose usage named only the camera and the closeness (below).
  An area doubled by whole pixels is copied as well, drawn at 2 px inside a 1 px result (pixel-size-and-detail.md "Mixed pixel sizes from a guide or a style image").
  A sprite that has gone mushy this way is made crisp again by image-to-image ("Image-to-image", below).

## Sizes, and how tall a figure comes

- A single figure comes out about the canvas height less 2 to 4 px, whatever a guide says: a figure of a set height is drawn on a canvas of that height plus 3.
- The style image sets the figure's height more than the words do, and in a scene the size of each thing it shows more than the guide does ("The reference wins over the words", above); past about 130 px the design drifts from the reference.
- `no_background=true` shrank a figure by about a sixth (165 px came as 136 to 142 on a 170 canvas).
  For a set height, generate on a flat background colour, lift the figure off it by a fill from the border, by script, then clear the background enclosed between arms and legs, which a fill from the border leaves: list the enclosed clear regions to check.
- In a scene drawn on a small canvas, figures came out near 30 px tall whatever the words asked, so a half-size composition cannot show the game's scale.
  Scale is judged only at the size the picture will be used.

## Camera angle

- Words alone do not give an extreme angle (a worm's-eye or a bird's-eye view, strong three-point perspective): over thirty tries at 640 × 360 all came near eye level, with or without style and face references, "ultra-wide lens" too.
- What gave the angle was a guide that already has it, with natural proportions: an earlier candidate that happened to get it, or a crop of one scaled up to bring the figure closer, with the usage "the camera and closeness; pose, hands and props follow the words".
- A candidate warped by a perspective transform gives the angle as well (for a worm's-eye view the top samples a wide span and the bottom a narrow one, so near things grow; the reverse for a bird's-eye), but its figure came back squashed and was turned down.
  Where a warp is all there is, with usage "guide for the camera angle, perspective and where things sit only; redraw every part fresh", fill its out-of-range corners from an empty part of the scene (a crop of ceiling): a black fill comes back as a flat black band.
  A side kept dark for a logo or a menu is darkened in the guide itself.
- A 3D blocking used as a guide needs real limb lengths, measured and printed, not judged by eye: for an adult of 1.65 m about torso 0.40, upper arm 0.28 to 0.30, forearm 0.245, hand 0.15 to 0.17, head 0.21 tall, shoulders 0.35 wide.
  A pose whose joints do not reach (an elbow on a surface and the hand at a point 0.45 m above it) makes the model bend the arms like a spider's legs, and it reads as wrong anatomy.
  Set the furniture at the height the pose needs (a table at 0.8 m for a lean of 45 degrees).
  With the lengths right the arms came natural, and the camera drifted back toward eye level: check the angle again after fixing the body.

## Closeness and framing

- How close a figure comes is set by the description more than by the guide.
  Every clothing word below the cut (a belt, a skirt, boots) pulls the frame back to show it: a guide with the head huge (a 3D mannequin, a 1.45× crop of a good result) still came back at mid distance while the words listed them.
- For a close-up, the words: "Extreme close-up pixel art illustration ... the picture is cut at the chest: only the head and shoulders are in it ... close enough to touch"; no "wide scene"; clothing words only above the cut; and the guide's usage "only the camera angle and the figure's place; the figure must be even closer and larger than here".
  Then a crop guide holds.
- A composite guide gets a framing closer than the one the model drifts back to (waist-up, with the furniture):
  crop a good earlier result about 1.45 to 1.6× round the face and chest, paste a small piece (the near hand with what it holds, about 1.05 to 1.35×) at the bottom edge, clear of the face and of where a menu will sit, and say in the usage "keep this close framing ... join the hand to the arm naturally".
  The paste comes back redrawn and joined.
  A large pasted strip with another background (a whole table top) comes back with its hard seam and stubby arms; a plain zoom crop for a high angle only cuts the head at the top and keeps the torso long, without foreshortening.
- A hand meant to show goes at a named edge of the frame ("in the bottom right corner a hand holds <the prop>").
  A second hand asked on a table in the same close-up came mushed or as an extra hand, twice of two.
- A figure in a scene with furniture comes smaller than in a portrait: say the shot ("medium close-up") where the face must read.

## The palette parameter

- It forces every pixel into the colours given.
  Passing only a few target colours (two shades for one garment) wrecked the whole picture: pass every colour the picture may use (the whole palette, or a side's ramps with the shared ones), sampled from the style sheet, and set one part's colour through the reference ("the garment's colour exactly as in the reference").
- A finished picture bound to a small palette by nearest colour loses every colour the palette lacks: a strong red turned olive.
  Where a finished or a settled picture must change palette, ask the person first, with a sample: "Moving this onto <palette> changes <these colours> (sample attached).
  Bind it, or add its colours to the palette?"

## Image-to-image

- `create_image_pixflux` with an init image redraws the init in the style, and its init strength sets how much of the init holds: about 140 to 175 kept a flat-colour layout's geometry while it was painted, about 150 to 180 a doubled half-size picture, about 200 a sprite's design while its pixels were redrawn.
  Force the palette, and say in the prompt only what is there.
- A sprite gone mushy was made crisp at the same design and size: the sprite on a flat background as the init, strength about 200, the style sheet as the colour image, "single-colour black outline, medium shading, highly detailed", one generation a seed over six to eight seeds, the best picked by eye on a 4× side by side.
  A metric of outline and flat shares did not agree with the eye.
- It refuses some content at any strength: it put roofs back on roofless ruins in 24 tries of 24 and left large plain surfaces flat, a lower strength only adding figures, drains and poles; and it drops glows.
  What it refuses, a masked inpaint draws.

## Masked inpaint

- `inpaint_image_pro_flash` with a black-and-white mask and no context image draws inside the mask and keeps every byte outside it, which an edit does not: on tiles up to 256 px it drew at once what image-to-image refused (ruins, riveted plates, shading on a plain surface), for about $0.04 a tile (illustrative), and it puts a dropped glow back.
  Build the mask from the layout's geometry, by script.
- Given a context image, it redrew a masked band as a miniature of the whole picture: leave the context out when a part of a large picture is drawn.
- Tiles drawn apart share no perspective.
  The background of a room drawn again tile by tile came with its beams, pipes and shelves each in its own tile's perspective, and the room did not read: a region drawn from nothing whose lines must meet (an interior, a street in depth) is one call.
  A band holds in tiles because each tile continues the old picture's lines across its unmasked border ("A band added to a finished picture", below).
- **Under a mask the old drawing steers more than the words.**
  A large part of a 640 × 360 picture, redrawn at full size with the old part under the mask and words asking it coarser, came back as nearly the same drawing, a little cleaner or softer by seed.
  To change a part's drawing style, put the new drawing under the mask as a guide, not in the description: the tool takes no style image or style options (its REST schema, checked 2026-12).
- A part drawn anew can come in another pixel size than the picture round it: generate it at the kept area's pixel size and measure it before it is shown (pixel-size-and-detail.md "A part drawn anew at the kept pixel size").
- `inpaint_image` with a large mask returned its pre-fill almost unchanged and still charged.
  It is for small masks inside a tile (tool-notes.md "Tiles and ground"), not for a region of a picture.
- Where a part must vanish into shadow, pick the seed by how even the band is as well as how dark: a band of mean brightness 57 and spread 31 of 255 still showed faintly what lay under it and was turned down; mean 37 with spread 19 hid it.

## A band added to a finished picture

A finished backdrop that must show more on one side keeps its pixels and gets a band generated onto that edge, by `inpaint_image_pro_flash` with no context image:

- In tiles of about 208 px along the edge, one after another.
  Each tile's canvas holds, unmasked, the rows of the old picture next to the band and the columns of the tile before it: they are what the new part continues.
- What lies under the mask steers the result.
  Over a flat fill the generator cut buildings off flat at the seam; with the 12 masked rows nearest the old picture filled with each column's old edge colour, repeated, the forms ran on across it.
- An edge row of the old picture that was itself a flat line 1 px high reads as a seam inside the larger picture: put it under the mask, drawn again with the band.
- Look at every tile boundary at 1× in the game: one boundary cut a roof straight down, and one patch of 128 px across it mended it.
- Price a tile with its rerolls: an edge of eleven tiles took six rerolls and the patch, 108 generations, about $0.55 of credits (illustrative).
