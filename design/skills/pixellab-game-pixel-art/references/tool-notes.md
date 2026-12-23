# PixelLab: how it behaves in this skill's phases

What PixelLab did when game art was made with it, by topic.
How descriptions, reference images, guides and masks steer `create_image_pro`, image-to-image and a masked inpaint is [prompts-and-guides.md](prompts-and-guides.md); an edit by a general image model outside PixelLab, fitted back to the art grid, is [general-models.md](general-models.md).
The tool names are its MCP server's; the REST API has the same operations under other names (its OpenAPI document at `https://api.pixellab.ai/v2/openapi.json` lists them).
Prices, sizes and limits change: each is read again from the tool itself before it is relied on, and the numbers below only show the shape.

## Connecting and what is free

- The MCP server is `https://api.pixellab.ai/mcp`, over HTTP, with the API token in an `Authorization: Bearer` header; the REST API is `https://api.pixellab.ai/v2` with the same header (PixelLab's `llms.txt`, checked 2026-12).
- Free: `get_balance` (the plan, the generations used and left, the day they refill), `search_help(tool="<name>")` (a tool's full reference with every option, price and limit), `search_help(recipe="which-tool")`,
  `get_pro_flash_capabilities(operation=, width=, height=)` (the exact sizes and the price of a Pro Flash call), `get_upload_url`, `wait_for_jobs`, `list_jobs`, the effect workbench `vfx_workbench` and the editor `pixelart_workbench` for subscribers (checked 2026-12).
- A failed job is not charged; a job cancelled while it runs is charged for what it did.
  The receipt of every call says what it charged: the notes keep it.
  The balance is the account's, and anyone else's work on it moves it during a run: a run counts its spend by its receipts (2026-12).

## Jobs, uploads and downloads

- Every generation is a job: the call returns an id at once, and `wait_for_jobs` waits for any number of them instead of polling.
  A character from a first frame finished its rotations in under a minute, then spent several more minutes "preparing" before it could be animated or downloaded (2026-12).
- How many jobs run at once depends on the plan; a call that would pass it is refused until one finishes.
  `list_jobs` shows what runs.
- A local picture (a pick, a hand-fixed frame, a crop for a style image) goes through `get_upload_url`: the file posted to the URL it gives as the form field `file` (`curl -F "file=@<png>" <url>`) returns a reference `upload:<id>` that any tool takes where it takes an image URL.
  The URL to upload to lasts 15 minutes; the uploaded picture lasted 3 days (2026-12).
  Prefer it to inline base64, which MCP clients truncate.
- A character's or an object's ZIP is at `https://api.pixellab.ai/mcp/characters/<id>/download` or `.../objects/<id>/download`, an image job's PNG at the link `get_image` prints.
  They need no sign-in: the id is the key, so links and ids stay out of anything public.
  A download answered 423 while another job of the account still ran (2026-12).
  The ZIP's `metadata.json` says where each rotation and frame is; read it rather than assume the folders.

## Options sheets of different designs

- `create_1_direction_object` with `item_descriptions` makes one candidate per description on one sheet, each a different design, for one call's price; fewer descriptions than slots fill the rest from `description`.
  At a 64-pixel candidate one call gave 16 truly different figures, every pixel on the palette passed and none half transparent (10 generations, 2026-12).
  The size sets how many candidates come; the tool's description gives the bands.
- `style_images` there take base64 only, and the largest style image sets the candidates' size, so one is cropped to the size wanted, never enlarged to get larger candidates: quantize a style image to a few kilobytes.
  Style images of 22 pixels gave 64 candidates of that size for 10 generations (2026-12).
- The candidates come in review: `get_object` shows them numbered on one picture, `select_object_frames` keeps the picks as objects of their own, `dismiss_review` drops the rest.
- A style image carries outline, shading and light without its subject when the description says so ("match this sprite's outline, shading and light; do not copy its subject"); in a scene it can leak objects of its own into the new picture, which a look catches.
  At an icon's size it gave its subject too: with another unit's 22-pixel icon as the style, a figure described with another weapon came back as the icon's figure, that icon's weapon in its hands, twice of two, and the unit's own sprite cropped to that size gave the unit (2026-12).

## Eight directions from a pick

- A picture the person settled is turned by `rotate_image` and animated by `animate_image`, with no palette and no snap ([settled-pictures.md](settled-pictures.md) "A sheet from a settled picture"); the bullets on `create_character_pro_flash` below are for a pick the person has not yet called right, and the last two (one direction drawn again, the view) hold for both.
  After any turn, diff the returned front row against the pick.
- `create_character_pro_flash` with `first_frame_url` (an `upload:` reference) keeps the pick as the `south` rotation pixel for pixel and draws the other seven from it; only the rotations are charged, 1 generation at 64 pixels (2026-12).
  Size and style settings are left out with a first frame; the view and the palette are passed with it and taken (2026-12).
  `template_id="custom"` is for a body that is not a person or one of its animal templates.
- Pass `palette` on that call too: without it the seven new rotations came back with some twenty colours off the palette each, with it every pixel was on it (2026-12).
- The pick is taken as `south` whichever way it faces, and a pick turned three-quarters (facing lower left or lower right) comes back in one of at least three ways that cannot be told in advance, a step being the turn from one of the eight directions to the next:
  a clean step round, every direction faced by exactly one rotation; a step the wrong way round, a rotation beside `south` facing the viewer and none facing the other lower diagonal (seen in two turns of three, 2026-12); or every row half a step off.
  Look at all eight, enlarged, and write down which way each faces by its feet, face and hands before choosing.
  Where every direction is faced once, read the rows by that mapping, each one step from its label: the pick keeps its true row and nothing more is generated.
  Keep that mapping in the run's notes: later calls (a walk's directions, `direction_prompts`) and the finishing script go by PixelLab's labels, so each is converted through it.
  Otherwise turn again, at the first turn's price and out of the reserve, from the straight-front rotation (the one facing the viewer), uploaded as the first frame of a new character, the pick then taking its true row in place of the new one; where none faces the viewer, ask new candidates facing the viewer.
  Candidates asked "facing the viewer" avoid all of it.
- One direction drawn wrong (one of eight faced the other way, 2026-12) is drawn again alone by `rotate_image`: the pick as `image_url` facing `south`, the good rotations as `direction_images` (six at most) with the `view`; only the missing one is drawn, matched to them, for 1 generation at 64 pixels.
  It takes no palette, so the finishing script snaps it, except on a sheet from a settled picture.
- `high top-down` held what a figure carries in every direction better than `low top-down`, which doubled a spear and smeared a shield in some (2026-12).

## Animations

- `animate_character` with `mode="pixminimax"`, `frame_count=4` and `keep_first_frame=false` (else the rotation is stored as an extra frame) costs 1 generation a direction and keeps the figure and what it holds; the motion is small.
  Say in `action_description` what stays: "the legs step, the satchel stays on its strap, the body keeps its size".
- Four frames of a walk held one leg's step: played in a loop the figure marched in place and reset its legs every quarter.
  A walk is a full cycle of both legs, eight frames (2026-12); price the longer `frame_count` before the plan, and judge the row moving ([finishing.md](finishing.md) "Before it is shown").
- `animate_image` animates a picture that is no character object, a row turned from a settled picture among them: frame 0 comes back unchanged (2026-12); its options and price come from `search_help(tool="animate_image")`, and a row rolled again is one more call from the same idle, the better row kept.
  A rigid turn (a cog, a wheel) came clean from it on the settled sprite with 8 frames and "spins clockwise steadily, a quarter turn, rigid rotation, crisp outline", looped on the last frame; 16 frames went muddy, and a rotation computed by script read as jagged to the person who decides the look (2026-12).
- `animate_image_pixminimax` animates a picture from words for its motion, 4 to 40 frames in fours and at most 256 × 256 (its tool guide, checked 2026-12; both read again, with the price, from `search_help(tool="animate_image_pixminimax")`), and takes an end pose as well as a start (`first_frame_url`, `last_frame_url`).
  A picture larger than it takes is first reduced to its pixel unit ([pixel-size-and-detail.md](pixel-size-and-detail.md) "Measuring the grid"), then cropped to the region that moves with room round it for the motion, the frames going back at the crop's place.
  The whole picture reduced by a fraction to fit, and enlarged again, came back in blocks (640 × 360 through 256 wide, 2026-12).
  Where the moving part still does not fit, a soft part of a scene with no drawn line of its own (a fire, smoke) goes in overlapping parts, by [moving-part.md](moving-part.md) "A moving part wider than the motion tool takes".
  For a figure's gesture, ask: "The moving part of <gesture> spans <w × h>, past the <limit> this tool takes.
  Crop it tighter (<what the crop would cut>), or draw this run as edits, one picture at a time?"
  It takes no palette.
  Its frames come on transparency unless `no_background` is false, an opaque picture cut out of its first frame: a part of a scene is sent with it false (its tool guide, checked 2026-12; read, not run).
  Given a settled figure and an end pose edited from it, it drew both arms crossing, the going and the return a call each ([acting.md](acting.md) "Arms and hands" says what is kept of its frames).
  It returns the start as frame 0 before the frames asked: 12 asked at 192 × 192 came as 13 (2026-12).
  Diff frame 0 against the start and put the start's settled pixels in its place (the settled picture for the going, the settled end pose for the return); find the true last frame, and drop one that repeats an end before the row joins the idle or the return.
- `edit_animation` makes one change, by words and a `palette`, on every frame given and keeps each pose: over flat guides it drew 16 hand poses that all held (2026-12).
  Its price goes by the frames' size and not by their number, so fill the call: 16 frames up to 64 px a side, 9 up to 80, 4 above (its tool guide, checked 2026-12).
  `get_image` shows the first four pictures of a result; the others come from the download link with `?index=<n>`.
- A direction is added to an animation with its `animation_group_id` and the same `animation_name`; a direction rolled again goes in a group of its own, and the better row is picked.
- `direction_prompts` takes one prompt per direction, all eight keys, said as the screen shows it ("thrusts toward the lower left of the screen").
  An attack toward or away from the camera is the weakest; seen from behind, a figure may turn round or flip what it carries, which "seen from behind, its back to the viewer the whole time" fixed once.
- The template walk redraws the body from its skeleton and dropped a shield and a spear in most directions; `skeleton-v3` moves most but leaves a small canvas.
  Effects asked for inside a motion (a burst of dust, a flare) came out as flat fills: ask for the motion only.
- Frames come on a larger canvas than the rotation, the figure in its middle (a 64-pixel character's walk on 88 × 88, 2026-12); a template walk can stand a few pixels higher than its rotation.
  The finishing script places frames on the anchor, never at the canvas's corner.
- A walk made from an off-palette rotation inherits its colours; a walk made from an on-palette one stayed on it (2026-12).

## Buildings, props and their states

- `create_object_pro_flash` or the options sheet above draws one-direction buildings; say the view, which walls show, where the door is, "filling the canvas" (a building otherwise comes small), and the mood.
  One word can become the building: "narrow" gave one too narrow to use.
- Damaged and ruined states are `edit_image_pro_flash` on the idle picture with `use_color_palette_correction` (the source's own colours only); this is the one place an edit is the route, once, from the clean idle each time.
- `animate_object` and `animate_image` redraw the whole object each frame, so it shimmers: keep only the moving part's box from the frames.
  `animate_image` with `first_frame_url` and `last_frame_url` draws the motion between two pictures (a collapse, a rebuild) and keeps both ends' look.
- A prop set may come on slabs of ground; "isolated game prop standing on nothing: no ground, no base plate, no shadow, transparent background" prevents it.
  A dark subject on a dark ground needs a lighter rim said in the prompt.

## Tiles and ground

- A ground's options sheet is `create_tiles_pro` with independent tiles: one numbered description per candidate ("1). packed soil 2).
  ..."), up to 16 on one sheet for one price, `palette` given, the sheet always full.
  A tile meant to show ground through it is painted solid: "transparent" comes back as a checkerboard (create_tiles_pro reference, checked 2026-12).
- Square top-down transitions: `create_topdown_tileset` with `mode="pro"`, which takes the palette and the reference as `style_image_url` and the characters' `view`; a third ground chains on by the shared terrain's base tile id (`lower_base_tile_id` or `upper_base_tile_id`), which pro pastes exactly.
  Its standard mode costs far less but takes no palette, draws only high top-down, redraws a chained terrain close rather than exact, and sometimes swaps the two terrains: check each sheet's all-lower tile (tool description, checked 2026-12).
- Other shapes (isometric, hex, oblique): `create_tiles_pro` with `tile_feature="tileset"` (`tile_type` for the shape, `tile_view_angle=30` with `tile_depth_ratio=0` for a flat 2:1 isometric floor), which takes the palette but no style image; `keep_terrain_from` keeps one terrain of an earlier set pixel for pixel, so sets join.
  `outline_mode="segmentation"` draws ground with no dark rim, which would show a grid; `boundary_amplitude` 0 keeps a one-tile road from reading as beads (create_tiles_pro reference, checked 2026-12).
- Which tile is which corner case was listed wrong for some sets (2026-12): lay every tile of a set on a test map by script before trusting the listing.
  An isometric diamond came a pixel wider on each side than the lattice, and with a dark lip inside its lower edges at zero depth: the finishing script trims each tile to the pixels it owns.
- Variants of one ground: `inpaint_image` on a canvas of the base tile repeated, masks inside each copy short of its rim, so every variant keeps the rim and joins any other.

## Scenes, textures and UI

- `create_image_pro` returns a set of candidates of one description; the canvas is capped by area by aspect ratio (688 × 384 at 16:9 in its description, checked 2026-12) and the price and the number of candidates go by bands.
  `no_background=false` for a scene.
  `style_image_url` with `style_copy` takes outline, detail and shading from a reference without its colours where a palette is given; the place and the size of what the reference shows, and how richly it is drawn, come with them (prompts-and-guides.md "The reference wins over the words").
- A picture larger than the cap (a map backdrop, a wide title) is never generated whole, and separate calls from one layout do not join at their seams: [kinds.md](kinds.md) "Ground and maps" has the route.
- `create_ui_asset` draws a kit of panel pieces, or one screen's pieces from a layout of them (kinds.md "UI pieces" has both routes); unlabelled pieces come back as empty frames, which is what 9-slicing needs; a word written on a piece is drawn into it; a "glass" inside came as a transparency checker in real pixels (2026-12).
- `vfx_workbench` builds a particle effect from parts, renders it, and exports a sprite sheet with its JSON; its ready effects read cartoonish beside a restrained style (2026-12); kinds.md "Effects" has the layers that set the density.

## Cutting a figure from its background

- `remove_background` with `remove_complex_background` cut a generated figure cleanly off a dark, busy scene for 1 generation (2026-12).
- A figure generated with `no_background=true` comes smaller than asked; prompts-and-guides.md "Sizes, and how tall a figure comes" has the route for a set height.

## Edits

- `edit_image_pro_flash` redraws every pixel: an edit that asked only to change the colour of one piece of clothing changed 1,414 of the figure's 1,463 visible pixels and took 44 of its 45 colours off the palette; a second edit on the result changed every visible pixel again (2026-12).
  Where an edit is the route, keep the source's pixels outside the part asked for by a mask in the finishing script; `use_color_palette_correction=true` brings back only the source's colours.
- Each side of the picture is 32 to 256 px (tool description, checked 2026-12): a larger picture is cropped to the part that changes, and the rest is kept from the source.
  One call at 224 × 256 was 9 generations (illustrative, 2026-12).
- An edit keeps the pose and the background, and what it was not asked to touch still drifts: in the box of a head that the prompt left alone, 800 to 1,150 of 11,000 pixels moved by more than 24 levels of 255 (2026-12). settled-pictures.md "A part changed, the rest kept" puts the source's pixels back.
- What belongs to a part being replaced stays unless the prompt removes it: the gloves and sleeves of an old outfit came back as their colour on bare skin until the words said they were gone and the skin bare (2026-12).
- A line drawn into the source steers an edit: thin dark lines drawn by script where outlines were wanted came back as crisp outlines (2026-12; settled-pictures.md "Outlines on a soft part").
- An edit drew at once what the words of a new generation did not: a shadow across a figure's eyes came in none of four `create_image_pro` tries and in the first edit of the picture with the same words (2026-12).
