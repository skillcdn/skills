# Each kind of piece: the route that worked

Phases 2 to 4 read this page: the style sheet, the steps of every generated piece, then each kind's route from the request to raw pieces, which the plan prices.
The tools' behavior is [tool-notes.md](tool-notes.md); how words, references and guides steer a picture is [prompts-and-guides.md](prompts-and-guides.md); what is made from a picture the person settled goes by [settled-pictures.md](settled-pictures.md); the finishing and the checks are [finishing.md](finishing.md).

## The style sheet

Fixed once, before more than one piece of a kind exists, with the person who decides the look.
Each line is a decision, written in `style-sheet.json`:

- **The view.**
  One view for everything that stands on the field (top-down, a low or high three-quarter view, an isometric 2:1 quarter view, side-on): units, buildings and ground drawn from different angles never sit together.
  The directions a player sees most (often their own figures' backs and the others' fronts) are checked first.
- **The screen and the grid.**
  The screen size, and the art grid scaled to it by a whole number only (a grid of half the screen drawn at ×2): a picture is never stretched, rotated or scaled by a fraction.
  Where the game has no art yet, the sizes come from what the screen must hold: the tile is the grid's height over the rows of ground a player must see at once, taken to a size the tools draw (each tool's reference lists its sizes); a figure stands about one to two tiles tall; a larger size buys detail and costs more generations and fewer candidates a sheet.
  They are proposed at the checkpoint, never guessed silently.
  The engine's settings that keep pixels whole (nearest filtering, whole-number scaling) are the game's: where they are not set, the checkpoint says so, for the game's developer to change.
  Where pieces must move from one grid to another, each picture's spec names its own grid, so they move one by one.
- **The palette.**
  A published palette, or one sampled from the reference pictures (the reference pictures moved onto it should show no difference the eye sees), split into ramps by material, and a ramp set for each faction or side: one side's pieces use its ramps and the shared ones, so a stray shade never lands on the other side's colour.
  No half-transparent pixels: a shade or a fog is a dither of whole pixels.
- **The outline and the light.**
  The outline's colour and width, and whether light parts (steam, sparks, glints) keep it; the side the light comes from, the same in every direction, so a direction is never a mirror of another; whether shadows are in the pictures or drawn by the game.
- **Cells and anchors.**
  A cell size per size class and where the anchor stands (the feet, the base's middle), with room for a weapon's reach and an animation's motion inside the cell.
- **The tone in words.**
  The few phrases every prompt of a kind carries ("warm and hand-made", "clean and friendly") and the words that pull the wrong way: "cartoon" and "grin" drew chibi figures where the mood's own words did not.
  A correction against one picture's fault is not one of them (settled-pictures.md "A word about a picture").
- **One reference picture per kind.**
  A figure, a building, a ground tile, a UI piece, a scene: each the pick of an options sheet of truly different designs, made with the palette, picked by the person (a ground's options are a sheet of numbered independent tiles, tool-notes.md "Tiles and ground").

Where the game has no art and the user no reference, the run finds candidates (published games of the genre the user names, by a web search; without a search tool, the user is asked for a screenshot) and the user picks.

Before the first options sheet, price the sheets as phase 3 prices calls and ask: "The style needs <k> options sheets (<kinds>), about <n> generations of <balance> left.
OK?"
Nothing is generated before the yes.

A new kind of piece, or a new design, starts the same way: an options sheet of numbered candidates, each a different design (by `item_descriptions`), one recommended, and the person picks; while they look, only what costs nothing goes on with the recommendation (the plan, the finishing script), and nothing is generated from it before the pick.
A new unit, or a variant of a unit whose picture is settled, is no new design: it starts from that picture ("Characters and units", 8).
Where the person asked for one picture to correct, there is no sheet, and the price asked before phase 2 is that picture's: the new design is drawn once at its size, put in the game and shown, a word about it is taken as settled-pictures.md "A word about a picture" says and changes only what they name, and it becomes the reference when they call it right.
Their answer holds for the rest of the work: after it, options sheets were not wanted again (2026-12).

The sheet's picture is composed by script: swatches of the ramps, the references at 1× and enlarged, the cells side by side.
Checkpoint: "The style for every piece: <view>, <grid> scaled ×<n> to <screen>, <palette> of <k> colours, <outline>, light from <side>.
Sheets as <the game's format, or the default>.
Reference pictures: <kind: pick>, each recommended from its options sheet (attached).
Everything after this is generated from these, and a change to the view, the grid or the palette later redraws what was made.
Pick or change; OK keeps my picks."

## Every generated piece

In phase 4, beside its kind's route below:

1. Read the request again, word by word, with every earlier word about the same piece: each message adds to the list and rarely replaces it, and each shape, size, place and thing to leave out is in the picture.
   A correction against one fault stays on this list, which every result is checked against, and leaves the call's words once a result is clear of the fault (settled-pictures.md "A word about a picture").
2. Start small: a scene by its composition ("Scenes and story pictures"); a new design at the size it will be drawn; a whole set with one piece end to end, laid beside its reference as the paragraph "Beside the reference" of finishing.md says, before the rest is generated.
3. Every call carries the kind's reference picture as its style image and the palette where the tool takes them (tool-notes.md says which do not), so that every result is already in the style; a call from a settled picture goes by settled-pictures.md, and what goes with a new picture's guide by prompts-and-guides.md "The reference wins over the words".
   A picture the person names as the look they want is that reference for every piece asked in it, as its file, erased as that section says: described in words instead, it gave a set turned down twice (2026-12).
   It stands in for the pick of the look's options sheet, not for a scene's small composition or a new design's options.
4. Look at each result before the next call, and roll again only what a look says is wrong, by itself.
5. Record each call with its inputs (words, guide, references, seed), its generations and its result id in the run's notes (`notes.md`), so that a candidate is generated again from its own call; the ids open downloads without a sign-in, so the notes stay private.

A brief that hands a piece to another agent says in its own words what is generated and what code may do, names the folder of settled pictures and which of them each element must match, gives the reference as its file and never as a description (3), and lists the piece's open fixes: an agent briefed without the split drew a hand in code.

## Characters and units

1. **Candidates**, facing the viewer, at the size they will be drawn, with the side's reference figure as the style image and the side's ramps with the shared ones as the palette.
   A class reads by its silhouette: what it holds, its head, its bulk, also from behind.
2. **A look given in words** over many short messages is one list, every item of it checked before showing ("Every generated piece", 1).
   After a few rounds of edits the faults of the first picture are still in it and the garments' colours clash; the person then asked for a wholly new generation, and one `create_image_pro` with the whole list and one colour family mended both (prompts-and-guides.md "What the words draw").
3. **Turned to eight directions.**
   A picture the person settled is the sheet's first frame pixel for pixel, by settled-pictures.md "A sheet from a settled picture".
   A pick the person has not yet called right is turned from the pick as its first frame (1 call).
   Either way, look at all eight rows before anything is animated: a pick that faced three-quarters skews the rows, in ways tool-notes.md "Eight directions from a pick" tells apart.
4. **A walk** is a full cycle of both legs, with a stride that matches the ground the game moves the figure over in that time: probe two or three directions, then the rest.
   Say what stays in the hands and that the body keeps its size.
   Where the game's format holds fewer frames than the cycle, the frames kept still span both legs' steps, or the format is put to whoever builds the game.
   A run on four limbs is settled from the side first, for its stride and its time in the air, then the front is reviewed as one more direction.
   Where a diagonal is projected from the two, it keeps the line of travel, and the sideways spread of the fore and the hind limbs is set apart first: scaled together by one ratio where their spreads differed, a hind foot hid behind a fore foot.
   Its contact with the ground is checked per supporting foot, each in a narrow box of its own, so that a neighbouring limb's pixels do not count.
5. **An attack**: one prompt per direction, the motion as the screen shows it, the motion only; what flies (a bolt, a thrown thing) is the game's shot, a piece of its own.
6. **A flyer or a body with no skeleton** moves as one ("the whole body and what it carries rise one pixel and sink back together without stretching"); a stretch or a drift is rolled again in that one direction.
7. **A mark on one unit** (a sash, a badge, a colour that tells one figure from the rest of its kind) is painted by script on the finished sheet: a mask per direction drawn on the idle frame, moved on every frame by where the head is, behind what lies over it, then outlined.
   A new generation would give a different figure, and a mark painted on a finished sheet is no edit: every other pixel stays.
   Check it at 1× in a crowd: a mark that reads in a close-up can vanish there, and wants thicker, brighter or a moving end.
   Where the person takes no parts drawn by code, show the mark on one idle frame and ask before the sheet is painted.
8. **A new unit or a variant of one** goes by settled-pictures.md "A new unit or a variant": from the settled picture of the unit it varies, its still settled before it is turned.
9. **An idle or a small gesture of a settled figure** (breath, a blink, arms crossed, a sigh) goes by [acting.md](acting.md), part by part on its settled picture.

## Emblems, marks and icons

- **Generated**, as any art is (phase 1's table): candidates on an options sheet, or one picture to correct.
- **A symmetric piece** (an emblem, a front-on figure) is asked for as one ("perfectly symmetrical shape, centred, light from upper left"), several candidates, and the straightest picked by measuring its alpha mask against the mask mirrored.
  Mirroring half of a generated piece copies its shading too, so the light comes from both sides: the person saw it at once and asked for a new generation.
  A generated part placed at whole pixels on the axis of a generated base is fine.
- **A rigid turn** (a cog, a wheel) is animated from the settled sprite (tool-notes.md "Animations"), not rotated by script.
- **A unit's small icon** (about 22 px) shows its upper body: a whole figure at that size, a large unit's too, came out dark and smudged in three tries of three, and one drawn at twice the size and halved smudged as well.
  Generate it at the icon's size as an options sheet, the style image the unit's own sprite cropped to that size round its upper body and, as a second style image, one icon of the set that shows no figure.
  Another unit's icon given as the style comes back as that unit (tool-notes.md "Options sheets of different designs").

## Buildings and props

- **Candidates** of a kind on one sheet, the side's reference building and figure as style images; the pick placed in its cell by its bounding box on the anchor.
- **States** (damaged, ruined) by one edit of the clean idle each, holding the source's colours; **work and attack** animations keep the idle body and take only the moving part's box from the generated frames; a **build** is the motion from the ruin to the idle, with both ends given.
- **A building or a landmark is one piece**, generated whole and placed: a map generated in tiles and stitched cut buildings at the seams.
- **Props for a map** come sixteen different ones to a sheet; a prop that stands tall becomes a thing of the game's that units walk behind and in front of (below), a flat one stays in the ground.

## Ground and maps

- **Tiles**: which grounds the screen needs, and which meet, are counted from the game's map data or asked ("Which grounds meet on this screen: grass and soil, grass and water?").
  A transition set per pair of grounds against one base ground kept pixel for pixel, so every set joins, by the tool tool-notes.md "Tiles and ground" names for the view; variants of the base by inpainting inside copies short of the rim.
  Lay the whole set on a test map by script and look at it at 1× before anything is rolled again; a repeat that shows as a lattice wants a better-mixed choice of variant per cell.
- **A painted backdrop larger than a call** (a field about twice the cap each way) is not made from separate `create_image_pro` pieces of one layout guide: neighbours put a road and a waterway some 50 px apart at the seams (2026-12).
  For a first look, one `create_image_pro` of the whole at half size from a flat-colour layout guide, doubled by whole pixels and called "2×" when shown.
  For the real picture at 1×, in this order:
  1. The layout in flat colours, drawn by script on the map data's own geometry: a guide, never shown.
  2. The whole at half size, by `create_image_pixflux` image-to-image in overlapping chunks from that layout (init strength about 140 to 175, the palette forced, the prompt only what is there), joined on the seam of least difference.
  3. The 1× chunks, each one's init the half doubled at its place with the chunks already made laid into its overlaps (strength about 150 to 180).
  4. What image-to-image refuses (ruins, large plain surfaces), by a masked `inpaint_image_pro_flash` (prompts-and-guides.md "Masked inpaint").

  The field's ground is a layer of its own, and tall props are generated apart and placed as things (below).
  A whole map made this way cost a few dollars of credits (illustrative, 2026-12).
- **A finished backdrop that must show more** (a camera that now reaches past its edge) is not generated again: it keeps its pixels, and a band is generated onto that edge in tiles (prompts-and-guides.md "A band added to a finished picture"), priced a tile with its rerolls.
- **A backdrop built from the game's own tiles** (the world around a tiled field) is composed by a script from generated pieces: the ground's tiles laid beyond the field a step darker, walls and cliffs as flat front-on textures sheared onto the projection's lines, props standing on world points in depth order, and a dithered fog at the edges.
  Composed this way every line sits on the projection, and the script is run again for each variant.
  Straight things (rails, pipes, fences) are drawn by code on the projection only where the person takes code-drawn parts (phase 1's table).
- **What stands comes out as things**: each tall prop cut from the composed picture with its anchor at its foot and placed as an object the game sorts by depth; put the things back on the new picture and compare with the old to prove nothing moved.
  The mask a thing or its shadow is cut by can take in what lies beside it (the paving at a building's foot, a neighbour's roof): look at its edges enlarged on a contrasting ground beside the source, and give every pixel outside that building back to the backdrop, in its place and its light.
  Then place one figure at several points in front of and behind each wall and compare it with the same figure on the picture before the cut, behind a wall the part of it outside the wall, in front the whole figure: a wrong cover shows there, which the empty map put back together cannot show.
- **A mood per level or chapter** (dusk, night, cold) is a table of colour pairs from the palette applied to the ground and the backdrop, with night pieces generated with the night's ramps and the light said in words; light pools are a dithered grade round each lamp.
- **The field stays readable**: props only on cells that are not a road, a site or a lane, and nothing tall in front of where the action is.

## Effects

- **Generated where it is looked at as art**: smoke, fire, a glow, lit windows, a change of state (a figure burning to ash is the motion between two generated stills).
  Probe one first: a generated cloud has come out cartoonish or as flat blobs.
  A fire inside a scene is drawn with the scene ("Scenes and story pictures"); smoke or fire already in a settled painting, to be set moving there, goes by [moving-part.md](moving-part.md).
- **By code, what the game computes**: a shadow under a figure, a flash, a shake, debris of a few pixels, a break into pieces (the piece's own pixels cut and moved).
  A puff of dust or smoke drawn by code (shapes in three tones of a ramp lit from the style's side, thinned by bites out of its rim rather than dither where the rim must be outlined) only where the person takes code-drawn parts.
- **Particles** (snow, wind, sparks) from the free effect workbench: each layer in marker colours of its own, mapped to the palette after export, groups kept or dropped to set the density, with start and end frames made from the loop so it fades in without a jump.
  Effects that leave a figure's cell are played as particles from emitter points the sheet names, not baked into its frames.
- **A shot with a direction** is drawn once pointing one way and its other rows made by mirroring, turning and the projection's shear, so the light stays on the same side; its head leads, a thick back reads as flying backwards.
  A turn by script reads jagged on a piece with teeth or fine edges: look at every row at 4×, and generate the rows that do.

## UI pieces

- **A kit per look**: one call of panel pieces (a panel, a band, a button, slots, a ring, a tab) with the palette and the reference as style; unlabelled pieces come empty, which 9-slicing needs.
- **One screen's UI, where code-drawn parts are refused**: `create_ui_asset` from a layout of that screen's pieces (a title plate, list cards, icon sockets, price tags, buttons, all unlabelled), then filled by script with the game's own icons and fonts.
  That passed where a panel assembled from textures the game already had was turned down as looking like a printed slip (2026-12).
- **Choose on the real screen**: in a scratch copy of the game, its UI pictures replaced by flat key colours, one per piece, each option's slices laid under the keys, so the text and the icons stay as the game draws them; one sheet of the options to the person.
- **Cut by script**: corners as drawn, one period of each edge so it tiles, the middle one colour; states (pressed, disabled, another faction) by colour maps.
  Bars and pips are code's, in the kit's ramps; rings and frames are generated with the kit unless the person takes code-drawn parts.
- **No words in a picture**: text and digits are the game's, in its font, so that it can be translated; an icon's contrast is checked on the button face it will sit on, in the build.

## Scenes and story pictures

- **One focus, read in under a second**: a big silhouette, strong contrast, nothing cut at a joint by the frame, the brightest pixel where the eye should go, and the focus clear of whatever the screen lays over it (a caption box, a HUD); it must read at the size it is shown and at the size a video shows it.
- **Small first**: the composition at half size without colour (so without the style image and the palette of "Every generated piece", 3), approved, before the full picture; a picture whose composition is wrong is drawn again from the composition put right, not patched.
  The full picture follows the composition almost exactly, flaws included, so a flaw is corrected in the composition before the render (prompts-and-guides.md "The reference wins over the words"); the small composition does not show scale (prompts-and-guides.md "Sizes, and how tall a figure comes").
- **A picked draft is a sketch of the picture, not the picture**: the approved composition, or a draft the person picked to go on from, settles where things stand, and the finished scene is a new generation from it, at its size on the game's art grid and at full detail.
  A draft enlarged, or set moving as it is, is not that picture: shown so, it was sent back to be raised in quality from there (640 × 360 scenes, 2026-12).
  The draft goes to the new call as the reference for the composition, as it is or reduced first to a rough colour sketch (prompts-and-guides.md "The reference wins over the words" says which and why).
  The style image is a picture of another subject that the person accepted: the kind's reference picture or, where that shows this scene's things, the richest accepted picture that shows none of them.
  The result is measured beside the pictures the person accepted before it is shown ([pixel-size-and-detail.md](pixel-size-and-detail.md) "How much a picture shows").
- **A picture that is also cropped** to narrower windows (smaller banners cut from a wide one) has its figures inside the narrowest window already in the small composition: their spread is set there, and words asking them closer at the render were ignored.
- **The camera and the closeness** come from a guide and from the description, not from words for the angle (prompts-and-guides.md "Camera angle", "Closeness and framing").
- **The cast and the places stay themselves**: a face, a character, a place or a landmark the person settled is a reference for every picture that shows it, never the call's style image as well (prompts-and-guides.md "The reference wins over the words"), and only the details asked for change (settled-pictures.md "What is settled, and where it is kept").
- **A misreading found at 4×** (finishing.md "Before it is shown"): in a picture not yet settled the picture is generated again; in a settled one the spot is mended by a masked inpaint (letters: prompts-and-guides.md "What the words draw").
  A new shape is not painted over it by script.
- **A fire is one generation with what it burns on and what it lights**: its coal or wood and the walls round it are drawn in the same call.
  Flames generated apart and laid in front of the coal or behind it read as paper (a 640 × 360 scene, 2026-12).
- **A part that moves in a settled scene** (a hand that opens, an object it lets fall, a fire across the screen) goes by [moving-part.md](moving-part.md), from the finished scene and never from its draft.
- **A scene larger than a call**, past the canvas cap of tool-notes.md "Scenes, textures and UI", is generated at the cap and doubled by whole pixels, called "2×" when shown, or made as a painted backdrop is ("Ground and maps").
  A scene within the cap is generated at its size on the art grid, never smaller and enlarged to it.
- **A version of a scene for another level** is the same picture regraded by colour tables, not a new generation.

## Screen mock-ups

A picture of a game screen with something new in it, made so that the person can decide before it is built, or because the screen does not exist yet.

- **On a fresh frame of the current build.**
  Capture the screen from the build as it is today.
  The HUD is lifted from that frame, the game's existing sprites are placed unchanged at 1×, and only the part asked for is new.
  A mock-up whose HUD came from an old clip, and on which two existing pieces had been redrawn unasked, was turned down.
- **Scale from the frame.**
  Measure the sprites in that frame and size the new part against them: a size taken from a document put figures at about half the height the game's own sprites measure.
- **A figure behind furniture** (behind a counter or a desk) is generated in the room, not laid over it: a figure cut from its portrait and placed on a separately generated room read as a portrait-size figure against room-size shelves, and the proportion was called wrong at once.
  Generate the room with the figure in it, the figure given as a reference image and the furniture's height said against the figure ("the counter top at the figure's waist, shelves at natural size beside it"); the UI then goes over the empty side of that one scene.
  The figure comes smaller in such a scene: say the shot ("medium close-up") where the face must read.
- **Its UI** is the game's own where it exists; a new screen's is made as "UI pieces" says, with no placeholder shapes where code-drawn parts are refused.
- Where no build runs, the mock-up is composed by script at the screen's size and whole-number scale from the game's sprites, and is said to be one.
