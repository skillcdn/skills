# Pixel size, level of detail, line weight and richness: one look over a picture

Read before any part of a picture is drawn anew, before a guide or a style image is made from pixels of more than one source, and whenever the person who decides the look says parts of a picture differ in "resolution", "pixel size" or "feel", or sends a picture back as poor or empty beside the others.
Every measure here is a script over the picture's pixels.
The numbers were measured on 640 × 360 scenes (2026-12) and show the shape: each region is read against the standard part's own value, not against them.
How words, references and masks steer a picture is [prompts-and-guides.md](prompts-and-guides.md).

## What a person means by "resolution"

- A person who says one part of a picture differs in resolution or pixel feel compares it with the part they hold as the standard (in the run seen, the face), and may mean the drawing rather than the grid: measure both before choosing.
  In one picture the face and the lower half measured the same 1 px pixels; the face was large flat areas with crisp dark outlines 2 px wide, the clothes below it many thin, low-contrast fold strokes and soft shading, which read as "more detailed, higher resolution".
- The direction is half the ask.
  Asked to make them match, a run made the lower half finer still ("small clusters", "texture", "crisp and detailed" took its mean colour run from 4.8 to 2.2 px), and it was turned down at a glance.
  Before anything is spent, write down the standard part, the direction (toward the standard: coarser or finer) and the measure that will show it; where the direction is not plain, ask: "Should <part> look like <standard part>: larger flat areas, bolder lines, fewer small strokes?"
- Call it the level of detail, seen as cluster size and line weight.
  "Pixel size", "resolution" and "mixels" name a change of the grid, and both people and models read them so: one round drew the part finer, and the person asked whether the pixel itself should grow.
  Those words are kept for a real change of grid.
- Fix only what the person named: a fault added from one's own reading ("fewer colour steps") was no fault to them.

## Measuring the grid

- **An area's pixel size**: the share of aligned 2 × 2 blocks that are one colour, near the whole in 2 px art and far lower in 1 px art, read against the kept area's own share.
  The median run of same-coloured pixels measures detail, not the grid (below): soft shading shortens it at any pixel size.
- **A 2 px area inside a 1 px picture**: per tile of about 40 px, the share of horizontal neighbour pairs that are equal at even offsets and at odd offsets, and the same down the columns.
  At one pixel size the two are close; an area doubled by whole pixels shows a large gap.
- **A picture on an unknown grid** (a general image model's output, a capture scaled by a fraction): mark the horizontal colour steps (any channel changing by more than about 24 of 255), fold the columns by their phase within a candidate cell width into 4 to 8 bins, and scan the widths: at the true width one bin stands far above the rest.
  The rows the same way.
  A 640-wide picture given to one general model at twice its size came back 2720 wide, on a period of 4.25 px.

## Measuring detail and line weight

Colour-run length alone points the wrong way: soft shading and thin strokes shorten the runs as finer pixels do.
Beside the grid, per region:

- **Dark lines**: the pixels under R+G+B 200; the median length of their runs along the rows and along the columns, and the share of those runs 2 px or longer.
- **Line colour**: the commonest pixels under R+G+B 90.

The standard part's values are the target.
A region whose lines are thinner and lighter reads finer, whatever its grid.

## Changing the level of detail

- **What reads finer**: single pixels and faint 1 px strokes show the grid and read finer than dark 2 px lines beside them.
  A part is brought to a coarser standard by fewer and larger clusters, stray 1 px bits merged into their neighbours, two main shade steps, and folds told by a few lines as dark and as wide as the standard part's.
- **Words that map onto the tools' options**: "the same low level of detail as <the standard part>", "large flat colour areas", "simple two-tone shading, flat colours", "a few bold fold lines", "keep the same pixel scale".
  `create_image_pixflux` has detail and shading options; `create_image_pro` takes a style image and what to copy from it (outline, detail, shading, colour: `style_copy` in the MCP tool, `style_options` in the REST API, checked 2026-12).
  "Chunky", "8-bit" and "low resolution" can coarsen the grid itself in general image models.
- **A line weight is set by what holds pixels, not by words.**
  Asked for "bold near-black outlines two to three pixels thick, like <the standard part>", a generation drew pure black lines (#010103) 2 to 3 px wide where the standard's were dark purple (#1B1022) and 1 to 2 px, and the person asked at once whether they were right; milder words barely changed anything.
  Measure the standard part's line colour and width, and set them through the outline and shading options, the style image, the scale the tool draws at, or lines drawn into the guide in that colour.
- **The outlines are the generator's**, in any picture: a script fits the grid and the palette and measures, and draws, cuts or recolours no outline stroke by stroke.
  Lines cut and recoloured by script read badly, and outlines drawn by code over a painting read as drawn over it and were refused (settled-pictures.md "A word about a picture").
  Four things are not such drawing: a colour table over a whole finished picture, which turns every pixel of one colour into another (a lighter outline after the generation, settled-pictures.md "Outlines on a soft part");
  the finishing script's rim step, which holds a sprite's silhouette to the outline colour and outlines a thin light part ([finishing.md](finishing.md) "The finishing script, in order");
  the outline round a part that code draws by phase 1's table (a mark on one unit, [kinds.md](kinds.md) "Characters and units"); and the lids, pupils and mouth the figure's acting moves ([acting.md](acting.md)), redrawn pixel by pixel in the face's own colours.
- **Under a mask the old drawing wins over the words**: a drawing style is changed by what lies under the mask (prompts-and-guides.md "Masked inpaint").

## How much a picture shows

How much is drawn in a picture is a measure of its own, beside its grid, its cluster size and its line weight: a picture that shows less than the art beside it reads poor there.
The word for it names no part of the picture ("more quality", "richer", "it looks empty").
What stands here of its causes was seen in one run of 640 × 360 scenes (2026-12).

- **The measure is the share of edge pixels**: a pixel counts where a colour step lies between it and its right or its lower neighbour, a step being any channel changing by more than about 24 of 255, as in "Measuring the grid".
  It is read against the pictures the person accepted, every picture by one script and at one size: a picture doubled by whole pixels measures about half, and another threshold gives other numbers.
  There the accepted pictures measured about 33% and those sent back about 23%, by that run's own script.
  Grain and dither raise it too, an empty picture with grain far above a rich one, so the number says where to look and the eye confirms.
- **The style image set it more than the words did**: it is a picture as rich as the result should be, of another subject where the picture is drawn anew (prompts-and-guides.md "The reference wins over the words").
- **What raised it in the words was things one can name and traces of use**, not texture: the few largest things, and what use has left on them (wear, soot, a chip, a stain), since a long description loses its asks (prompts-and-guides.md "What the words draw").
  A thing the picture does not show yet is put to the person first, then painted into the sketch, since a place goes into the guide.
  Words for texture drew a part finer than its standard in another run, and it was turned down (the first section, above).
- **A correction left standing lowered it**, picture after picture (settled-pictures.md "A word about a picture").
- **A picture sent back as poor is not enlarged, sharpened or shown again**: it is measured, and the new one is drawn from it reduced to a rough colour sketch, never from it as it is, which comes back as itself (prompts-and-guides.md "The reference wins over the words"), then measured before it is shown (finishing.md "Before it is shown").

## A part drawn anew at the kept pixel size

Before any part of a picture is generated again (an inpaint, an edit of a crop, a band), measure the kept area's pixel size and generate at it: for 2 px pixels on the crop reduced to half, the result doubled by nearest neighbour; for 1 px pixels at full size.
Measure the result the same way before it is shown.
A regenerated part came back in 1 px pixels inside a picture of 2 px pixels, and the person saw it at a glance; a part of a 1 px picture reduced to half so that its drawing would come coarser came back in 2 px pixels, more ragged than the face it was to match.

## Mixed pixel sizes from a guide or a style image

- A guide or a style image that holds an area doubled by whole pixels makes the result draw that area at 2 px while the rest stays at 1 px.
  Test every guide and style image as "Measuring the grid" says before it is sent.
  A rough colour sketch (prompts-and-guides.md "The reference wins over the words") is outside this test, which its blocks fail by design: it goes as a reference whose usage calls them blocks to be redrawn, never as the style image, its lines and textures all came new in the run seen, and what is measured is the result's own pixel size.
- Scale2x on the coarse area mends only its edges: its flat textures stay 2 px.
- What held: the style image of prompts-and-guides.md "The reference wins over the words" (the clean source's full frame, erased as that section says), at its own pixel size, and its detail copied (`style_copy` in the MCP tool, `style_options.detail` in the REST API); the guide carries the composition.
