# A general image model's edit, fitted back to the art grid

Read before a general image model, one not made for pixel art (the Gemini app, OpenAI's image model), touches a picture of the game: a route for a small correction where PixelLab's edit drifts ([settled-pictures.md](settled-pictures.md) "A part changed, the rest kept"), and for evening the detail of one whole picked picture.
What is here was seen in 2026-12 on the models those products served then, and every number shows the shape.

It takes the person's account in such a product: its app, driven in a browser signed in as them (the selection tool and the corner mark below are the app's), or its API with a key they give as a secret.
Before the route is offered, ask: "A fix, a small new pose or an evening of detail like this may come cleaner from a general image model's edit than from PixelLab's.
Is there an account of yours I may use for it (the Gemini app, OpenAI's API), how: its app in a browser, or an API key, and does an edit there cost you anything (a plan's limit, a price per image)?"
That answer is what the plan prices its calls at, approved as PixelLab's are.

## What it is for

- **An edit of a picture the game already has, not a new picture.**
  Given a style image of the game's own art, its new pictures came in another style (the Gemini app) or with odd fingers and a look unlike the game's (OpenAI's model).
  An edit of a 640 × 360 picture given at twice its size stayed close to it: OpenAI's model returned 1672 × 941, with 5 % of pixels far from the source once fitted back to 640 wide and the 640 grid kept over about half the picture; the Gemini app returned 2720 × 1530 on the input's grid.
- **A small correction**, not one part's drawing style redrawn: the Gemini app kept what it was told to keep so well that the asked change came weak.
- **The detail of a whole picked picture evened.**
  A large picture the person had picked, its face, clothes and background drawn at different levels of detail and line weight, went in whole, once, with the ask "keep the people, the background and the composition exactly; bring every part to one level of detail", and was accepted where some eleven crops and masked redraws in the pixel tools had failed.
  The direction is written into the ask, and there it was the fine parts made coarser ([pixel-size-and-detail.md](pixel-size-and-detail.md)).
  A new picture asked of the same model from nothing came in another style: it evens what exists.
- **A new pose of one small part of a settled picture** (a hand closed, a frame between two ends), each input given one role ([moving-part.md](moving-part.md)), or the end pose of a settled figure's gesture (both arms crossed), the frames between then PixelLab's ([acting.md](acting.md)).
- **Its new picture comes on a grid of its own.**
  Three asked in words for "640 × 360 art pixels" came on grids 480 and 320 wide, and one given a style picture on the 640 grid came near it only weakly.
  Find the grid (pixel-size-and-detail.md "Measuring") before reducing, reduce to it, and say the art size it came at in the line of how the picture was made.
- **A style image that holds the composition is copied.**
  Given the game's earlier picture with its props erased, a result differed from it in only 5 % of pixels (a sum of channel differences over 60), the erased props back in their old places.
  Given another scene in the same pixel style, 64 % differed: a new composition, the written layout (a low angle, a figure leaning toward the viewer, a hand reaching to the camera) followed only weakly, the face softer, the mouth a pink line.
  Compare such a model only on a style image that holds no composition of the picture asked.

## Asking for an edit

- One change per edit: the target named by its position, sizes in art pixels, colours in hex, and a keep list naming each element that stays.
  An edit that asked three things at once did none of them well; the highlight asked alone, with its size and colour, came clear.
- A colour it keeps putting back (a pink on the lips went by no edit, of the whole or of a selection) is recoloured by script on the person's word.
- A refused sentence is reworded, not sent again: one describing a figure's skin was refused, and the same area was edited once the ask was written as drawing work (outline weight, shading steps, the garment).
- The Gemini app's selection takes whole objects only, so a part is cut back in by script (below); the mark it adds at the bottom right of each picture is kept outside the edit boxes.

## Fitting the result back

Give the picture at twice its size by nearest neighbour, then by script:

1. Find the result's grid; it may differ from the one given.
2. Per art cell, take the median colour of the cell's central half.
3. Inside the edit boxes, snap each colour to the source's palette where a colour of it lies within a Euclidean RGB distance of about 22 (illustrative: keep it under half the distance between the palette's two closest colours), else to at most 4 new colours; where two palette colours lie almost equally near, the cell's neighbours vote, so that smooth areas do not speckle.
4. Outside the edit boxes, the source's own pixels, checked: none changed.
5. Measure and look as at any result: an edit moved every pixel a little (a mean of 4.3 of 765, 1.1 % by more than 30) and set a new speck on a cheek, and another put red on the lip corners.

The script fits the grid and the palette and measures; the outlines stay the generator's ([pixel-size-and-detail.md](pixel-size-and-detail.md) "Changing the level of detail").
