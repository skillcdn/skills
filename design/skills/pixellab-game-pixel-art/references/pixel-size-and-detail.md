# Pixel size, level of detail and line weight

Read before any part of a picture is drawn anew (an inpaint, an edit of a crop, a band), before a guide or a style image is made from pixels of more than one source, and when the person says parts of a picture differ in "resolution", "pixel size" or "feel".
Every measure here is a script over the picture's pixels, read against the standard part's own value; the numbers were measured on 640 × 360 scenes (2026-12) and show the shape.

## What a person means by "resolution"

- A person who says one part differs in resolution compares it with the part they hold as the standard (in the run seen, the face), and may mean the drawing rather than the grid: measure both before choosing.
  In one picture the face and the lower half measured the same 1 px pixels; the face was large flat areas with crisp dark outlines 2 px wide, the clothes many thin, low-contrast strokes and soft shading, which read as "higher resolution".
- **The direction is half the ask**, and it was the fine part made coarser, not the coarse made fine: a run that drew the lower half finer still was turned down at a glance.
  Before anything is spent, write down the standard part, the direction and the measure that will show it; where the direction is not plain, ask: "Should <part> look like <standard part>: larger flat areas, bolder lines, fewer small strokes?"
- Call it the level of detail: "pixel size" and "resolution" name a change of the grid, and both people and models read them so.

## Measuring

- **An area's pixel size**: the share of aligned 2 × 2 blocks that are one colour, near the whole in 2 px art and far lower in 1 px art, read against the kept area's own share.
- **A 2 px area inside a 1 px picture**: per tile of about 40 px, the share of horizontal neighbour pairs that are equal at even offsets and at odd offsets, and the same down the columns; an area doubled by whole pixels shows a large gap between the two.
- **A picture on an unknown grid** (a general image model's output, a capture scaled by a fraction): mark the horizontal colour steps (any channel changing by more than about 24 of 255), fold the columns by their phase within a candidate cell width, and scan the widths: at the true width one phase stands far above the rest.
- **Line weight**: the pixels under R+G+B 200, the median length of their runs along the rows and the columns, and the commonest colour under R+G+B 90.
  A region whose lines are thinner and lighter reads finer, whatever its grid.
- A whole picture against the accepted ones goes by [before-showing.md](before-showing.md), 3.

## Changing the level of detail

- **What reads finer**: single pixels and faint 1 px strokes read finer than dark 2 px lines beside them.
  A part is brought to a coarser standard by fewer and larger clusters, two main shade steps, and folds told by a few lines as dark and as wide as the standard part's.
- **Words that map onto the tools' options**: "the same low level of detail as <the standard part>", "large flat colour areas", "simple two-tone shading", "a few bold fold lines", "keep the same pixel scale".
  "Chunky", "8-bit" and "low resolution" can coarsen the grid itself in general image models.
- **A line weight is set by what holds pixels, not by words**: asked for bold near-black outlines "like <the standard part>", a generation drew pure black lines 2 to 3 px wide where the standard's were dark purple and 1 to 2 px.
  Measure the standard's line colour and width, and set them through the style image and what is copied from it, the scale the tool draws at, or lines drawn into the guide in that colour.
- **The outlines are the generator's**: a script fits the grid and the palette and measures, and draws, cuts or recolours no outline stroke by stroke; outlines drawn by code over a painting read as drawn over it and were refused.
  Not such drawing: a colour table over a whole finished picture, the finishing script's rim step, the outline round a part that code draws by phase 1's table, and the lids, pupils and mouth a figure's acting moves.
- **Under a mask the old drawing wins over the words** ([tool-notes.md](tool-notes.md) "Masked inpaint").
- **A whole picked picture uneven in detail** is evened in one pass by a general image model ([general-models.md](general-models.md)), which worked where a dozen crops and masks in the pixel tools had not.

## A part drawn anew at the kept pixel size

Before any part of a picture is generated again, measure the kept area's pixel size and generate at it: for 2 px pixels on the crop reduced to half, the result doubled by nearest neighbour; for 1 px pixels at full size.
Measure the result the same way before it is shown.
A regenerated part came back in 1 px pixels inside a picture of 2 px pixels, and the person saw it at a glance.

A guide or a style image that holds an area doubled by whole pixels makes the result draw that area at 2 px while the rest stays at 1 px: test every guide and style image before it is sent.
