# PixelLab: the account, the jobs, and the tools every kind shares

Read before the plan.
What a tool did for one kind of piece stands on that kind's page; how words, references and guides steer a call is [prompts-and-guides.md](prompts-and-guides.md).
The tool names are its MCP server's; the REST API has the same operations under other names (its OpenAPI document at `https://api.pixellab.ai/v2/openapi.json` lists them).
Prices, sizes and limits change: each is read again from the tool itself before it is relied on, and the numbers on these pages only show the shape.

## Connecting and what is free

- The MCP server is `https://api.pixellab.ai/mcp`, over HTTP, with the API token in an `Authorization: Bearer` header; the REST API is `https://api.pixellab.ai/v2` with the same header (PixelLab's `llms.txt`, checked 2026-12).
- Free: `get_balance` (the plan, the generations used and left, the day they refill), `search_help(tool="<name>")` (a tool's full reference with every option, price and limit), `search_help(recipe="which-tool")`,
  `get_pro_flash_capabilities(operation=, width=, height=)` (the exact sizes and the price of a Pro Flash call), `get_upload_url`, `wait_for_jobs`, `list_jobs`, the effect workbench `vfx_workbench` and the editor `pixelart_workbench` for subscribers (checked 2026-12).
- A failed job is not charged; a job cancelled while it runs is charged for what it did.
  The receipt of every call says what it charged: the notes keep it.
  The balance is the account's, and anyone else's work on it moves it during a run: a run counts its spend by its receipts.
- A long back-and-forth on one scene costs more than each call suggests: one 640 × 360 `create_image_pro` call was 25 generations, about $0.16 of credits, and a session of retries passed $10 (illustrative, 2026-12).

## Jobs, uploads and downloads

- Every generation is a job: the call returns an id at once, and `wait_for_jobs` waits for any number of them instead of polling.
- How many jobs run at once depends on the plan; a call that would pass it is refused until one finishes.
- A local picture (a pick, a guide, a crop for a style image) goes through `get_upload_url`: the file posted to the URL it gives as the form field `file` (`curl -F "file=@<png>" <url>`) returns a reference `upload:<id>` that any tool takes where it takes an image URL.
  The URL to upload to lasts 15 minutes; the uploaded picture lasted 3 days (2026-12).
  Prefer it to inline base64, which MCP clients truncate.
- A character's or an object's ZIP is at `https://api.pixellab.ai/mcp/characters/<id>/download` or `.../objects/<id>/download`, an image job's PNG at the link `get_image` prints.
  They need no sign-in: the id is the key, so links and ids stay out of anything public.
  A download answered 423 while another job of the account still ran (2026-12).
  The ZIP's `metadata.json` says where each rotation and frame is; read it rather than assume the folders.

## Options sheets of different designs

- `create_1_direction_object` with `item_descriptions` makes one candidate per description on one sheet, each a different design, for one call's price; fewer descriptions than slots fill the rest from `description`.
  At a 64-pixel candidate one call gave 16 truly different figures, every pixel on the palette passed (10 generations, 2026-12).
  The size sets how many candidates come; the tool's description gives the bands.
- `style_images` there take base64 only, and the largest style image sets the candidates' size, so one is cropped to the size wanted, never enlarged: quantize a style image to a few kilobytes.
- The candidates come in review: `get_object` shows them numbered on one picture, `select_object_frames` keeps the picks as objects of their own, `dismiss_review` drops the rest.
- A style image carries outline, shading and light without its subject when the description says so ("match this sprite's outline, shading and light; do not copy its subject"); at an icon's size it gave its subject too ([small-pieces.md](small-pieces.md) "Emblems, marks and icons").

## Scenes and single pictures

- `create_image_pro` returns a set of candidates of one description; the canvas is capped by area by aspect ratio (688 × 384 at 16:9) and the price and the number of candidates go by bands of size: at 16:9, up to 344 × 192 was 10 generations, up to 458 × 256 15, and every 640-wide canvas 25, one picture a call from 171 px up (its description, checked 2026-12).
  `no_background=false` for a scene.
- Its pictures go in three ways: `style_image_url` with `style_copy` (any of `color_palette`, `outline`, `detail`, `shading`; `style_options` in the REST API), which wants a picture of the output's size or larger, a smaller one being centred on a transparent square;
  and `reference_images`, up to four, each `{"url", "usage"}`, the usage a line saying what to take from it: a settled figure ("this figure's clothes and colours") and a composition guide ("the layout: where each thing stands and its size") both go in here.
- A picture meant to have its background removed is drawn with cream where it would be white: white parts went with the background.
- `remove_background` with `remove_complex_background` cut a generated figure cleanly off a dark, busy scene for 1 generation (2026-12).

## Edits

- `edit_image_pro_flash` redraws every pixel: an edit that asked only to change the colour of one piece of clothing changed 1,414 of the figure's 1,463 visible pixels and took 44 of its 45 colours off the palette; a second edit on the result changed every visible pixel again (2026-12).
  Where an edit is the route, the source's pixels outside the part asked for are put back by a mask ([settled-pictures.md](settled-pictures.md) "A part changed, the rest kept"); `use_color_palette_correction=true` brings back only the source's colours.
- Each side of the picture is 32 to 256 px (tool description, checked 2026-12): a larger picture is cropped to the part that changes, and the rest is kept from the source.
  One call at 224 × 256 was 9 generations (illustrative, 2026-12).
- What belongs to a part being replaced stays unless the prompt removes it: the gloves and sleeves of an old outfit came back as their colour on bare skin until the words said they were gone and the skin bare.
- A line drawn into the source steers an edit: thin dark lines drawn by script where outlines were wanted came back as crisp outlines.
- An edit drew at once what the words of a new generation did not: a shadow across a figure's eyes came in none of four `create_image_pro` tries and in the first edit of the picture with the same words (2026-12).

## Masked inpaint

For a thing or a background, in a tile, a backdrop or a settled scene; a figure's face in a scene is never mended this way ([a-word-back.md](a-word-back.md)).

- `inpaint_image_pro_flash` with a black-and-white mask and no context image draws inside the mask and keeps every byte outside it, which an edit does not: on tiles up to 256 px it drew at once what image-to-image refused (ruins, riveted plates, shading on a plain surface), for about $0.04 a tile (illustrative), and it puts a dropped glow back.
  Build the mask from the layout's geometry, by script.
- Given a context image alone, it redrew a masked band as a miniature of the whole picture; with `bounding_box` beside the context image and "same brightness" in the words, two calls of two matched, and without them the part came a step darker.
- The words say only what is inside the mask.
  A mask larger than the thing draws the thing that much larger: a small thing is masked to within a pixel of its rim.
- Tiles drawn apart share no perspective: a region drawn from nothing whose lines must meet (an interior, a street in depth) is one call.
- **Under a mask the old drawing steers more than the words.**
  A large part of a 640 × 360 picture, redrawn with the old part under the mask and words asking it coarser, came back as nearly the same drawing.
  To change a part's drawing, put the new drawing under the mask as a guide: the tool takes no style image or style options (its REST schema, checked 2026-12).
  What must keep its shape is left to show under the mask: over a flat fill, forms were cut off flat at the mask's edge or came 6 to 8 px off, and a road or a pipe painted there as a band of its colour came in that place.
- `inpaint_image` takes no style image either: a piece of the settled picture of the same size, set beside the masked place on the canvas and named in the words ("drawn by the same hand as the <thing> at the left"), made the new part follow its grain in nine calls of nine.
  With a large mask it returned its pre-fill almost unchanged and still charged: it is for small masks.
- A part drawn anew can come in another pixel size than the picture round it ([pixel-size-and-detail.md](pixel-size-and-detail.md)).
