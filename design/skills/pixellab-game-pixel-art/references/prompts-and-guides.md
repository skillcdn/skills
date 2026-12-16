# Words, references, guides and masks: what steers a picture

How `create_image_pro`, `create_image_pixflux` and `inpaint_image_pro_flash` took descriptions, reference images, guides and masks when figures' looks, scenes and backdrops were made, by topic. Read before phase 4, and again before a figure's look, a scene or a backdrop is described. Everything here was seen in 2026-12 on the models PixelLab served then; a number shows the shape and is measured again where it matters. The tools' other behavior is [tool-notes.md](tool-notes.md); what a settled picture asks is [settled-pictures.md](settled-pictures.md).

## What the words draw

- **Describe only what is there.** In these tools a word for what must not be there draws it: "no abs" drew abs; "no cars, no poles, no text" drew cars, telegraph poles and letters; lips asked uncoloured by a "no" came back coloured twice. (The object tools did take "no ground, no shadow": tool-notes.md "Buildings, props and their states".) Say the thing as it should look: a mouth described as "only a tiny soft line in the same pale skin colour as the face" came uncoloured. The model still tends to shade a lower lip; where lips must be lines only and the picture is otherwise right, those few pixels are recoloured to the skin colour.
- **A plain shape word, not a word for what a thing does.** A name with "flame" in it drew jets of fire where only the object was wanted; "heavy black tube" drew the object. "Stubble" or "shaved" drew a light grey beard at 64 px: write skin a little darker and bluer at the chin.
- **The first words set the kind of picture.** A description that began "Game title screen" drew a fake title and menu text; "Wide pixel art scene" did not.
- **Proportion words move more than mood words.** "Small head, about seven heads tall, slender" changed a figure more than "cute" or "pretty" did.
- **One colour family, named once.** Naming each garment's colour one by one gave colours that clashed; one family for the whole figure, four colours named together and "all in one family" said after them, gave a figure in harmony.
- **Mild words change little.** A part of a face said to "lie in shadow" moved the mean brightness of the band over it from 72 to 69 of 255; a full description of a deep, even band of shadowed skin, over a slightly larger mask, took it to the 50s and below, about one seed in three clean. A shadow across part of a face asked in the words of a new generation came in none of four tries, and at once from an edit of the picture with the same words (tool-notes.md "Edits").
- **Motion words draw motion.** A prop said to be "tumbling in the air" came out visibly in mid-roll.
- **What image-to-image misreads on a map.** Parallel lines, or boxes on them, became roads with lorries or trains; an open yard with dark heaps a car park; small posts or patches lamp posts, huts or figures; a pole a person.

## Seeds, and looking at every result

- About one seed in three or four was clean of such misreadings: run several seeds of one piece or chunk at once and pick. The plan prices a scene or a backdrop chunk as three or four seeds, which its quarter's reserve would not cover.
- Look at every result at 3×, and at 8× on doorways and small shapes, for letters and figures nobody asked for.
- A long back-and-forth on one scene costs more than each call suggests: one 640 × 360 call was 25 generations for one image, about $0.16 of credits, and a session of retries passed $10 (illustrative). Count each call against the plan and stop at its total.

## The reference wins over the words

- `create_image_pro` follows a reference image over the description. Pixel sizes written for body parts were ignored, and a detail asked onto the other arm ("on the right arm (viewer's left)") stayed where the reference had it in eleven tries of eleven.
- So a change is made in the reference and not asked in words: a guide with the change already in it, given as the reference and the style image, the figure generated anew (settled-pictures.md "A part changed, the rest kept").
- A small composition passed as a reference, with its usage (the line a reference image carries of what it is for) saying it is the layout, comes back redrawn almost exactly at the full size, flaws included: a wrong count of small marks on an object, a covered face and a missing limb came back as drawn, and words asking otherwise (the figures nearer the centre, a second arm) were ignored. A count asked in words alone was wrong in three of three. Correct the flaw in the layout by script first (the right count painted in, a face given its skin) and render from that: the count came right in three of three and the face in two of two. A thin limb painted into the layout only half came through. The corrected layout is a guide and is never shown.
- A pose detail the guide shows (a bare hand, what a palm holds) carries over: say in the words what must differ.
- A finished scene given as the only reference, with a palette, so as to have it redrawn in other colours did not come back faithful: figures and a banner moved and were cropped. A finished picture's palette is not changed this way ("The palette parameter", below).
- Keep the reference for the look at its native pixel size. One scaled up by nearest neighbour by a fraction (1.12×, 1.18×, chained over rounds) has unevenly doubled pixels, and the result copies them: blocky, outlines lost, hands as blobs. A new size is given by a flat silhouette with no texture, beside a crisp native picture as the quality reference. A crop scaled by a fraction did serve as a guide whose usage named only the camera and the closeness (below). A sprite that has gone mushy this way is made crisp again by image-to-image ("Image-to-image", below).

## Sizes, and how tall a figure comes

- A single figure comes out about the canvas height less 2 to 4 px, whatever a guide says: a figure of a set height is drawn on a canvas of that height plus 3.
- The style image sets the figure's height more than the words do; past about 130 px the design drifts from the reference.
- `no_background=true` shrank a figure by about a sixth (165 px came as 136 to 142 on a 170 canvas). For a set height, generate on a flat background colour, lift the figure off it by a fill from the border, by script, then clear the background enclosed between arms and legs, which a fill from the border leaves: list the enclosed clear regions to check.
- In a scene drawn on a small canvas, figures came out near 30 px tall whatever the words asked, so a half-size composition cannot show the game's scale. Scale is judged only at the size the picture will be used.

## Camera angle

- Words alone do not give an extreme angle (a worm's-eye or a bird's-eye view, strong three-point perspective): over thirty tries at 640 × 360 all came near eye level, with or without style and face references, "ultra-wide lens" too.
- What gave the angle was a guide that already has it, with natural proportions: an earlier candidate that happened to get it, or a crop of one scaled up to bring the figure closer, with the usage "the camera and closeness; pose, hands and props follow the words".
- A candidate warped by a perspective transform gives the angle as well (for a worm's-eye view the top samples a wide span and the bottom a narrow one, so near things grow; the reverse for a bird's-eye), but its figure came back squashed and was turned down. Where a warp is all there is, with usage "guide for the camera angle, perspective and where things sit only; redraw every part fresh", fill its out-of-range corners from an empty part of the scene (a crop of ceiling): a black fill comes back as a flat black band. A side kept dark for a logo or a menu is darkened in the guide itself.
- A 3D blocking used as a guide needs real limb lengths, measured and printed, not judged by eye: for an adult of 1.65 m about torso 0.40, upper arm 0.28 to 0.30, forearm 0.245, hand 0.15 to 0.17, head 0.21 tall, shoulders 0.35 wide. A pose whose joints do not reach (an elbow on a surface and the hand at a point 0.45 m above it) makes the model bend the arms like a spider's legs, and it reads as wrong anatomy. Set the furniture at the height the pose needs (a table at 0.8 m for a lean of 45 degrees). With the lengths right the arms came natural, and the camera drifted back toward eye level: check the angle again after fixing the body.

## Closeness and framing

- How close a figure comes is set by the description more than by the guide. Every clothing word below the cut (a belt, a skirt, boots) pulls the frame back to show it: a guide with the head huge (a 3D mannequin, a 1.45× crop of a good result) still came back at mid distance while the words listed them.
- For a close-up, the words: "Extreme close-up pixel art illustration ... the picture is cut at the chest: only the head and shoulders are in it ... close enough to touch"; no "wide scene"; clothing words only above the cut; and the guide's usage "only the camera angle and the figure's place; the figure must be even closer and larger than here". Then a crop guide holds.
- A composite guide gets a framing closer than the one the model drifts back to (waist-up, with the furniture): crop a good earlier result about 1.45 to 1.6× round the face and chest, paste a small piece (the near hand with what it holds, about 1.05 to 1.35×) at the bottom edge, clear of the face and of where a menu will sit, and say in the usage "keep this close framing ... join the hand to the arm naturally". The paste comes back redrawn and joined. A large pasted strip with another background (a whole table top) comes back with its hard seam and stubby arms; a plain zoom crop for a high angle only cuts the head at the top and keeps the torso long, without foreshortening.
- A hand meant to show goes at a named edge of the frame ("in the bottom right corner a hand holds <the prop>"). A second hand asked on a table in the same close-up came mushed or as an extra hand, twice of two.
- A figure in a scene with furniture comes smaller than in a portrait: say the shot ("medium close-up") where the face must read.

## The palette parameter

- It forces every pixel into the colours given. Passing only a few target colours (two shades for one garment) wrecked the whole picture: pass every colour the picture may use (the whole palette, or a side's ramps with the shared ones), sampled from the style sheet, and set one part's colour through the reference ("the garment's colour exactly as in the reference").
- A finished picture bound to a small palette by nearest colour loses every colour the palette lacks: a strong red turned olive. Where a finished or a settled picture must change palette, ask the person first, with a sample: "Moving this onto <palette> changes <these colours> (sample attached). Bind it, or add its colours to the palette?"

## Image-to-image

- `create_image_pixflux` with an init image redraws the init in the style, and its init strength sets how much of the init holds: about 140 to 175 kept a flat-colour layout's geometry while it was painted, about 150 to 180 a doubled half-size picture, about 200 a sprite's design while its pixels were redrawn. Force the palette, and say in the prompt only what is there.
- A sprite gone mushy was made crisp at the same design and size: the sprite on a flat background as the init, strength about 200, the style sheet as the colour image, "single-colour black outline, medium shading, highly detailed", one generation a seed over six to eight seeds, the best picked by eye on a 4× side by side. A metric of outline and flat shares did not agree with the eye.
- It refuses some content at any strength: it put roofs back on roofless ruins in 24 tries of 24 and left large plain surfaces flat, a lower strength only adding figures, drains and poles; and it drops glows. What it refuses, a masked inpaint draws.

## Masked inpaint

- `inpaint_image_pro_flash` with a black-and-white mask and no context image draws inside the mask and keeps every byte outside it, which an edit does not: on tiles up to 256 px it drew at once what image-to-image refused (ruins, riveted plates, shading on a plain surface), for about $0.04 a tile (illustrative), and it puts a dropped glow back. Build the mask from the layout's geometry, by script.
- Given a context image, it redrew a masked band as a miniature of the whole picture: leave the context out when a part of a large picture is drawn.
- Tiles drawn apart share no perspective. The background of a room drawn again tile by tile came with its beams, pipes and shelves each in its own tile's perspective, and the room did not read: a region drawn from nothing whose lines must meet (an interior, a street in depth) is one call. A band holds in tiles because each tile continues the old picture's lines across its unmasked border ("A band added to a finished picture", below).
- A part drawn anew can come in finer pixels than the picture round it: a regenerated part came back in 1 px pixels inside a picture of 2 px pixels, and the person who decides the look saw it at a glance. Before any part of a picture is generated again (an inpaint, an edit of a crop, a band), measure the kept area's pixel size: the median run of same-coloured pixels along its rows, or the share of aligned 2 × 2 blocks that are one colour, which is near the whole in 2 px art and far lower in 1 px art, read against the kept area's own share and no fixed number. Generate at that scale (for 2 px pixels, on the crop reduced to half, the result doubled by nearest neighbour), and measure the result the same way before it is shown.
- `inpaint_image` with a large mask returned its pre-fill almost unchanged and still charged. It is for small masks inside a tile (tool-notes.md "Tiles and ground"), not for a region of a picture.
- Where a part must vanish into shadow, pick the seed by how even the band is as well as how dark: a band of mean brightness 57 and spread 31 of 255 still showed faintly what lay under it and was turned down; mean 37 with spread 19 hid it.

## A band added to a finished picture

A finished backdrop that must show more on one side keeps its pixels and gets a band generated onto that edge, by `inpaint_image_pro_flash` with no context image:

- In tiles of about 208 px along the edge, one after another. Each tile's canvas holds, unmasked, the rows of the old picture next to the band and the columns of the tile before it: they are what the new part continues.
- What lies under the mask steers the result. Over a flat fill the generator cut buildings off flat at the seam; with the 12 masked rows nearest the old picture filled with each column's old edge colour, repeated, the forms ran on across it.
- An edge row of the old picture that was itself a flat line 1 px high reads as a seam inside the larger picture: put it under the mask, drawn again with the band.
- Look at every tile boundary at 1× in the game: one boundary cut a roof straight down, and one patch of 128 px across it mended it.
- Price a tile with its rerolls: an edge of eleven tiles took six rerolls and the patch, 108 generations, about $0.55 of credits (illustrative).
