# Emblems and icons, effects, UI pieces, screen mock-ups

Read before the plan where the request holds one of these, and again before its first call.
Tool facts were seen in 2026-12.

## Emblems, marks and icons

- **Generated**, as any art is: one picture to correct, or candidates, as the person chose.
- **A set of small pieces** (icons, chips, badges): one settled piece of each kind as the style image, and for every piece a whole description of its own, the shared words written out again each time.
  Fourteen pieces came from eight calls so.
  A next size is made from the words of the piece that was picked, not from the first words.
  Each sits centred, its margins equal left and right, and above and below.
- **A small piece takes the silhouette and the size of the piece in its style image**, over the words: in `create_image_pro` a paper ticket styled on a round coin came near square, 64 results of 64, against "wider than tall".
  A piece whose silhouette no settled piece has gets a rough of its own, drawn by script at its shape and size in a few flat colours (the set's outline colour round it, the piece's own colour filling it, one darker line along the bottom, its few marks), and that one picture goes in as both `style_image_url` and a reference: 64 of 64 came at the rough's exact size (14 × 9 on a canvas of 20 × 20), the shading added by the tool.
  The settled piece is not in that call, so the result is laid beside the set before it is taken.
  The rough keeps at least 3 px clear on every side, more where the shape is not the canvas's: a rough as wide as its canvas lost its side outlines in 64 results of 64.
- **Small regular marks** (ticks, pips, a count of dots) come wrong in number or smeared at each new generation: the right count is painted into the guide and the old marks erased from the style image ([prompts-and-guides.md](prompts-and-guides.md) "The pictures that go in").
  Marks of 7 to 16 px came as many as painted (three dice of three); at 2 to 3 px, two dice of five came with other counts, one of them impossible (two faces in view that add up to seven).
  So they are counted enlarged in every result, the one in the middle of a face too, and a wrong one is generated again.
- **A symmetric piece** is asked for as one ("perfectly symmetrical shape, centred, light from upper left"), several candidates, the straightest picked by its alpha mask against the mask mirrored.
  Mirroring half of a generated piece copies its shading, so the light comes from both sides: the person saw it at once.
- **A rigid turn** (a cog, a wheel) came clean from `animate_image` on the settled sprite with 8 frames and "spins clockwise steadily, a quarter turn, rigid rotation, crisp outline"; 16 frames went muddy, and a rotation computed by script read as jagged.
- **A unit's small icon** (about 22 px) shows its upper body: a whole figure at that size came out dark and smudged in three tries of three, and one drawn at twice the size and halved smudged as well.
  Generate it at the icon's size, the style image the unit's own sprite cropped to that size round its upper body and, as a second, one icon of the set that shows no figure.
  Another unit's icon given as the style comes back as that unit.

## Effects

- **Generated where it is looked at as art**: smoke, fire, a glow, lit windows, a change of state (a figure burning to ash is the motion between two generated stills).
  Probe one first: a generated cloud has come out cartoonish or as flat blobs.
  Steam and smoke carry no outline.
- **What belongs to a picture is generated with that picture**: a fire, steam or dust made apart and laid onto a scene came back nearly every time, as paper, as another hand's work, or too coarse once enlarged ([scenes.md](scenes.md)).
  Set moving afterwards, it is split from that one still ([moving-part.md](moving-part.md)).
- **By code, what the game computes**: a shadow under a figure, a flash, a shake, debris of a few pixels, a break into pieces.
  A puff of dust drawn by code only where the person takes code-drawn parts.
- **Particles over the field** (snow, wind, sparks) from the free effect workbench `vfx_workbench`: each layer in marker colours of its own, mapped to the palette after export; its ready effects read cartoonish beside a restrained style, and particles scattered over a painted scene read as another picture.
- **A shot with a direction** is drawn once pointing one way and its other rows made by mirroring, turning and the projection's shear, so the light stays on the same side; a turn by script reads jagged on a piece with fine edges: look at every row at 4×, and generate the rows that do.

## UI pieces

- **A kit per look**: one `create_ui_asset` call of panel pieces (a panel, a band, a button, slots, a ring, a tab) with the palette and the reference as style; unlabelled pieces come empty, which 9-slicing needs; a word written on a piece is drawn into it; a "glass" inside came as a transparency checker in real pixels.
- **One screen's UI, where code-drawn parts are refused**: `create_ui_asset` from a layout of that screen's pieces, all unlabelled, then filled by script with the game's own icons and fonts.
  That passed where a panel assembled from textures the game already had was turned down as looking like a printed slip.
- **Choose on the real screen**: in a scratch copy of the game, each option's slices laid under the game's own text and icons; one picture of the options to the person.
- **Cut by script**: corners as drawn, one period of each edge so it tiles, the middle one colour; states (pressed, disabled, another faction) by colour maps.
  Bars and pips are code's, in the kit's ramps.
- **No words in a picture**: text and digits are the game's, in its font, so that it can be translated; an icon's contrast is checked on the button face it will sit on.

## Screen mock-ups

A picture of a game screen with something new in it, made so that the person can decide before it is built, or because the screen does not exist yet.

- **On a fresh frame of the current build.**
  The HUD is lifted from that frame, the game's existing sprites are placed unchanged at 1×, and only the part asked for is new.
  A mock-up whose HUD came from an old clip, and on which two existing pieces had been redrawn unasked, was turned down.
- **Scale from the frame**: measure the sprites in that frame and size the new part against them; a size taken from a document put figures at about half the height the game's own sprites measure.
- **A figure behind furniture** is generated in the room, not laid over it: a figure cut from its portrait and placed on a separately generated room read as a portrait-size figure against room-size shelves.
  Generate the room with the figure in it, the figure given as a reference and the furniture's height said against the figure ("the counter top at the figure's waist"); where words do not give it, a joined guide does ([prompts-and-guides.md](prompts-and-guides.md) "How large a figure comes").
- **Its UI** is the game's own where it exists; a new screen's is made as "UI pieces" says.
- Where no build runs, the mock-up is composed by script at the screen's size and whole-number scale from the game's sprites, and is said to be one.
