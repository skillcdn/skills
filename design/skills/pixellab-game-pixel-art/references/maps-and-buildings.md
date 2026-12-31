# Buildings, props, ground and maps

Read before the plan where the request holds a building, a prop, tiles, a ground or a map backdrop, and again before the first call of each.
Tool facts were seen in 2026-12 and are read again from `search_help` before they are priced.

## Buildings and props

- **Candidates or one picture**, as the person chose (style-sheet.md), the side's reference building and figure as style images; the pick placed in its cell by its bounding box on the anchor.
  `create_object_pro_flash` or an options sheet draws one-direction buildings: say the view, which walls show, where the door is, "filling the canvas" (a building otherwise comes small), and the mood.
  One word can become the building: "narrow" gave one too narrow to use.
- **A building or a landmark is one piece**, generated whole and placed: a map generated in tiles and stitched cut buildings at the seams.
- **States** (damaged, ruined): one `edit_image_pro_flash` of the clean idle each, with `use_color_palette_correction`; the one place an edit is the route, once, from the clean idle each time.
  A ruin that came flat or odd was put right by a guide with a natural broken outline and a style image that stands in the same place on the canvas as the result.
- **Work and attack** animations keep the idle body and take only the moving part's box from the generated frames, since `animate_object` and `animate_image` redraw the whole object each frame and it shimmers; a **build** or a **collapse** is `animate_image` between two pictures (`first_frame_url`, `last_frame_url`).
- **Props for a map** come sixteen different ones to a sheet.
  A set may come on slabs of ground: "isolated game prop standing on nothing: no ground, no base plate, no shadow, transparent background" prevented it (the object tools took these words, unlike the picture tools).
  A dark subject on a dark ground needs a lighter rim said in the prompt.
- A prop that stands tall becomes a thing the game sorts by depth; a flat one stays in the ground.

## Tiles

- Which grounds the screen needs, and which meet, are counted from the game's map data or asked ("Which grounds meet on this screen: grass and soil, grass and water?").
- **A ground's options** are `create_tiles_pro` with independent tiles: one numbered description per candidate ("1). packed soil 2). ..."), up to 16 on one sheet for one price, `palette` given.
  A tile meant to show ground through it is painted solid: "transparent" comes back as a checkerboard.
- **Square top-down transitions**: `create_topdown_tileset` with `mode="pro"`, which takes the palette, the reference as `style_image_url` and the characters' `view`; a third ground chains on by the shared terrain's base tile id (`lower_base_tile_id` or `upper_base_tile_id`), which pro pastes exactly.
  Its standard mode costs far less but takes no palette, draws only high top-down, redraws a chained terrain close rather than exact, and sometimes swaps the two terrains.
- **Other shapes** (isometric, hex, oblique): `create_tiles_pro` with `tile_feature="tileset"` (`tile_type` for the shape, `tile_view_angle=30` with `tile_depth_ratio=0` for a flat 2:1 isometric floor), which takes the palette but no style image; `keep_terrain_from` keeps one terrain of an earlier set pixel for pixel, so sets join.
  `outline_mode="segmentation"` draws ground with no dark rim, which would show a grid; `boundary_amplitude` 0 keeps a one-tile road from reading as beads.
- Which tile is which corner case was listed wrong for some sets: lay every tile of a set on a test map by script, look at it at 1×, and only then roll anything again.
  An isometric diamond came a pixel wider on each side than the lattice: the finishing script trims each tile to the pixels it owns.
- **Variants of one ground**: `inpaint_image` on a canvas of the base tile repeated, masks inside each copy short of its rim, so every variant joins any other.
- **A floor is not mended tile by tile**: seams stayed, and it read too busy or too plain by turns.
  What was accepted: single stones cut from a few generated pictures of the ground and set cell by cell, the brightness laid over them as one soft plane, the buildings untouched.

## A whole map on a given plan, in one call

For a map that fits one `create_image_pro` ([tool-notes.md](tool-notes.md) "Scenes and single pictures") and must keep the roads and places of a plan.
Five calls for one city map at 640 × 360 showed this (2026-12), the words and the plan changing between them; the person took none of the results, so it is how a plan is followed, not how a map pleases.

- **The plan alone**: the flat-colour plan as the one reference, no picture of the same place as the style image, the look in the words.
  Its usage line says that it gives the exact position and course of every road and place, and that its flat colours only mark the quarters and are not to be copied.
  Its roads came back in place and the drawing was even; a few small roads it did not have came too, so every road is held against the plan.
  A picture of another subject that the person named as the look goes in as the style image, as always; on a map that was not tried.
- **A style image of the same place at the result's size brought its own streets** instead of the plan's.
  A piece cut from that result (208 × 236, put in as cut) let the plan stand, in a call whose words also changed, to "finish the plan": which of the two did it is not known.
  The map came back 6 to 8 percent larger than the plan, with several of its fields left bare.
- **A result off the plan is rolled again from the plan**, made clearer where it was misread, and not repaired into a draft.
  One fitted back to the plan and patched with pieces of earlier pictures, then given as both the reference and the style image, kept the roads; every scrap in it was copied (a mirrored edge, half a house, a white bar), and its maker laid the untidy houses to the patches.
- **A printed frame is drawn by script over the finished map**: asked for in the words it did not come in two calls, once although the plan had it.

## A painted backdrop larger than a call

Separate `create_image_pro` pieces of one layout guide do not join: neighbours put a road and a waterway some 50 px apart at the seams.
For a first look, one `create_image_pro` of the whole at half size from a flat-colour layout guide, doubled by whole pixels and called "2×" when shown.
For the real picture at 1×, in this order:

1. The layout in flat colours, drawn by script on the map data's own geometry: a guide, never shown.
2. The whole at half size, by `create_image_pixflux` image-to-image in overlapping chunks from that layout (init strength about 140 to 175, the palette forced, the prompt only what is there), joined on the seam of least difference.
3. The 1× chunks, each one's init the half doubled at its place with the chunks already made laid into its overlaps (strength about 150 to 180).
4. What image-to-image refuses, by a masked `inpaint_image_pro_flash` ([tool-notes.md](tool-notes.md) "Masked inpaint"): it put roofs back on roofless ruins in 24 tries of 24, left large plain surfaces flat, and drops glows.

Image-to-image misreads a layout: parallel lines became roads with lorries or trains, an open yard with dark heaps a car park, small posts lamp posts or figures.
A sprite gone mushy was made crisp by it at the same design and size: the sprite on a flat background as the init, strength about 200, six to eight seeds, the best picked by eye at 4×.
The field's ground is a layer of its own, and tall props are generated apart and placed as things.
A whole map made this way cost a few dollars of credits (illustrative).

## A band added to a finished backdrop

A finished backdrop that must show more on one side keeps its pixels and gets a band generated onto that edge, by `inpaint_image_pro_flash` with no context image:

- In tiles of about 208 px along the edge, one after another, each tile's canvas holding, unmasked, the rows of the old picture next to the band and the columns of the tile before it: they are what the new part continues.
- With the 12 masked rows nearest the old picture filled with each column's old edge colour, repeated, the forms ran on across the seam; over a flat fill buildings were cut off flat.
- An edge row of the old picture that was itself a flat line 1 px high reads as a seam inside the larger picture: put it under the mask.
- Look at every tile boundary at 1× in the game.
  An edge of eleven tiles took six rerolls and a patch, 108 generations (illustrative).

## A backdrop composed from the game's own pieces

- The world around a tiled field is composed by script from generated pieces: the ground's tiles laid beyond the field a step darker, walls and cliffs as flat front-on textures sheared onto the projection's lines, props standing on world points in depth order, a dithered fog at the edges.
  Straight things (rails, pipes, fences) are drawn by code on the projection only where the person takes code-drawn parts.
- **What stands comes out as things**: each tall prop cut from the composed picture with its anchor at its foot; the things put back on the new picture and compared with the old prove nothing moved.
  The mask a thing is cut by can take in what lies beside it: look at its edges enlarged on a contrasting ground, then place one figure in front of and behind each wall, which shows a wrong cover that the empty map cannot.
- **A mood per level** (dusk, night, cold) is a table of colour pairs from the palette applied to the ground and the backdrop; light pools are a dithered grade round each lamp.
- **The field stays readable**: props only on cells that are not a road, a site or a lane, and nothing tall in front of where the action is.
