# Each kind of piece: the route that worked

Phases 2 and 4 read this page: the style sheet, then each kind's route from the request to raw pieces. The tools' behavior is [tool-notes.md](tool-notes.md); the finishing and the checks are [finishing.md](finishing.md).

## The style sheet

Fixed once, before more than one piece of a kind exists, with the person who decides the look. Each line is a decision, written in `style-sheet.json`:

- **The view.** One view for everything that stands on the field (top-down, a low or high three-quarter view, an isometric 2:1 quarter view, side-on): units, buildings and ground drawn from different angles never sit together. The directions a player sees most (often their own figures' backs and the others' fronts) are checked first.
- **The screen and the grid.** The screen size, and the art grid scaled to it by a whole number only (a grid of half the screen drawn at ×2): a picture is never stretched, rotated or scaled by a fraction. Where the game has no art yet, the sizes come from what the screen must hold: the tile is the grid's height over the rows of ground a player must see at once, taken to a size the tools draw (each tool's reference lists its sizes); a figure stands about one to two tiles tall; a larger size buys detail and costs more generations and fewer candidates a sheet. They are proposed at the checkpoint, never guessed silently. The engine's settings that keep pixels whole (nearest filtering, whole-number scaling) are the game's: where they are not set, the checkpoint says so, for the game's developer to change. Where pieces must move from one grid to another, each picture's spec names its own grid, so they move one by one.
- **The palette.** A published palette, or one sampled from the reference pictures (the reference pictures moved onto it should show no difference the eye sees), split into ramps by material, and a ramp set for each faction or side: one side's pieces use its ramps and the shared ones, so a stray shade never lands on the other side's colour. No half-transparent pixels: a shade or a fog is a dither of whole pixels.
- **The outline and the light.** The outline's colour and width, and whether light parts (steam, sparks, glints) keep it; the side the light comes from, the same in every direction, so a direction is never a mirror of another; whether shadows are in the pictures or drawn by the game.
- **Cells and anchors.** A cell size per size class and where the anchor stands (the feet, the base's middle), with room for a weapon's reach and an animation's motion inside the cell.
- **The tone in words.** The few phrases every prompt of a kind carries ("warm and hand-made", "clean and friendly") and the words that pull the wrong way: "cartoon" and "grin" drew chibi figures where the mood's own words did not.
- **One reference picture per kind.** A figure, a building, a ground tile, a UI piece, a scene: each the pick of an options sheet of truly different designs, made with the palette, picked by the person (a ground's options are a sheet of numbered independent tiles, tool-notes.md "Tiles and ground"). Every later call of that kind takes it as its style image where the tool takes one.

A new kind of piece, or a new design, starts the same way: an options sheet of numbered candidates, each a different design (by `item_descriptions`), one recommended, and the person picks; while they look, only what costs nothing goes on with the recommendation (the plan, the parts drawn by code, the finishing script), and nothing is generated from it before the pick. Once a kind has its reference, pieces of it are drawn and decided, not offered as menus.

## Characters and units

1. **Candidates**, facing the viewer, at the size they will be drawn, with the side's reference figure as the style image and the side's ramps as the palette. A class reads by its silhouette: what it holds, its head, its bulk, also from behind.
2. **The pick turned** to eight directions from the pick as its first frame (1 call). Look at all eight rows before anything is animated: a pick that faced three-quarters skews the rows, in ways tool-notes.md "Eight directions from a pick" tells apart.
3. **A walk**: probe two or three directions, then the rest in the same group. Say what stays in the hands and that the body keeps its size.
4. **An attack**: one prompt per direction, the motion as the screen shows it, the motion only; what flies (a bolt, a thrown thing) is the game's shot, a piece of its own.
5. **A flyer or a body with no skeleton** moves as one ("the whole body and what it carries rise one pixel and sink back together without stretching"); a stretch or a drift is rolled again in that one direction.
6. **A mark on one unit** (a sash, a badge, a colour that tells one figure from the rest of its kind) is painted by script on the finished sheet: a mask per direction drawn on the idle frame, moved on every frame by where the head is, behind what lies over it, then outlined. Never a new generation, which would give a different figure. Check it at 1× in a crowd: a mark that reads in a close-up can vanish there, and wants thicker, brighter or a moving end.

## Buildings and props

- **Candidates** of a kind on one sheet, the side's reference building and figure as style images; the pick placed in its cell by its bounding box on the anchor.
- **States** (damaged, ruined) by one edit of the clean idle each, holding the source's colours; **work and attack** animations keep the idle body and take only the moving part's box from the generated frames; a **build** is the motion from the ruin to the idle, with both ends given.
- **A building or a landmark is one piece**, generated whole and placed: a map generated in tiles and stitched cut buildings at the seams.
- **Props for a map** come sixteen different ones to a sheet; a prop that stands tall becomes a thing of the game's that units walk behind and in front of (below), a flat one stays in the ground.

## Ground and maps

- **Tiles**: which grounds the screen needs, and which meet, are counted from the game's map data or asked ("Which grounds meet on this screen: grass and soil, grass and water?"). A transition set per pair of grounds against one base ground kept pixel for pixel, so every set joins, by the tool tool-notes.md "Tiles and ground" names for the view; variants of the base by inpainting inside copies short of the rim. Lay the whole set on a test map by script and look at it at 1× before anything is rolled again; a repeat that shows as a lattice wants a better-mixed choice of variant per cell.
- **A backdrop larger than a call** (the world around the field) is composed by a script from generated pieces: the ground's own tiles laid beyond the field a step darker, walls and cliffs as flat front-on textures sheared onto the projection's lines, props standing on world points in depth order, straight things (rails, pipes, fences) drawn by code on the projection, and a dithered fog at the edges. Composed this way every line sits on the projection, and the script is run again for each variant.
- **What stands comes out as things**: each tall prop cut from the composed picture with its anchor at its foot and placed as an object the game sorts by depth; put the things back on the new picture and compare with the old to prove nothing moved.
- **A mood per level or chapter** (dusk, night, cold) is a table of colour pairs from the palette applied to the ground and the backdrop, with night pieces generated with the night's ramps and the light said in words; light pools are a dithered grade round each lamp.
- **The field stays readable**: props only on cells that are not a road, a site or a lane, and nothing tall in front of where the action is.

## Effects

- **Code first** for dust, smoke, debris, shadows, flashes and shakes: shapes in three tones of a ramp lit from the style's side, debris of a few pixels, a puff thinned by bites out of its rim rather than dither where the rim must be outlined.
- **Particles** (snow, wind, sparks) from the free effect workbench: each layer in marker colours of its own, mapped to the palette after export, groups kept or dropped to set the density, with start and end frames made from the loop so it fades in without a jump. Effects that leave a figure's cell are played as particles from emitter points the sheet names, not baked into its frames.
- **A change of state** (a figure burning to ash) is the motion between two generated stills; a break into pieces is drawn by code.
- **A shot with a direction** is drawn once pointing one way and its other rows made by mirroring, turning and the projection's shear, so the light stays on the same side; its head leads, a thick back reads as flying backwards.

## UI pieces

- **A kit per look**: one call of panel pieces (a panel, a band, a button, slots, a ring, a tab) with the palette and the reference as style; unlabelled pieces come empty, which 9-slicing needs.
- **Choose on the real screen**: in a scratch copy of the game, its UI pictures replaced by flat key colours, one per piece, each option's slices laid under the keys, so the text and the icons stay as the game draws them; one sheet of the options to the person.
- **Cut by script**: corners as drawn, one period of each edge so it tiles, the middle one colour; states (pressed, disabled, another faction) by colour maps. HUD items that are rings, bars, pips and frames are drawn by code in the kit's ramps.
- **No words in a picture**: text is the game's, in its font, so that it can be translated; an icon's contrast is checked on the button face it will sit on, in the build.

## Scenes and story pictures

- **One focus, read in under a second**: a big silhouette, strong contrast, nothing cut at a joint by the frame, the brightest pixel where the eye should go, and the focus clear of whatever the screen lays over it (a caption box, a HUD); it must read at the size it is shown and at the size a video shows it.
- **Small first**: the composition at half size without colour, approved, before the full picture; a picture whose composition is wrong is drawn again from a new composition, not patched.
- **The cast stays itself**: a face or a character the person fixed is the reference for every picture of it, and only the details asked for change; a pass over many pictures is shown on one or two first.
- **Look at 4× for misreadings**: a small round thing that reads as a skull, a mark that reads as a letter, an object from the wrong period, a style image's own objects leaking in; such a detail is redrawn by script. A picture carries no readable text.
- **A scene larger than a call** is composed from pieces, or generated at the cap and doubled by whole pixels; a version of a scene for another level is the same picture regraded by colour tables, not a new generation.
