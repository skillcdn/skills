# Scenes and story pictures

Read before the plan where the request holds a scene, a story picture or a wide title picture, and again before each scene's first call.
The order below is the order of the work; what is here was seen in one game's scenes at 640 × 360 (2026-12), one person deciding.

## Before any call

1. **Where the viewer stands.**
   Written first, in a line: who looks, from where, how far.
   In a picture seen through someone's eyes, a thing handed over comes to where that person's hand could reach it.
2. **Could this happen here?**
   Each thing and each deed in the scene is asked against its place and time before a draft is spent: a thing, a garment or a deed that did not fit the place or the story was the reason for about one return in six.
3. **What the screen lays over it.**
   The caption box's or the HUD's rectangle was read from the game or asked in phase 1.
   Everything that matters stays clear of it with a margin of a few pixels: faces and hands, and equally a thing being handed over and the feet of someone standing behind.
   On a 640 × 360 scene with a box over rows 268 to 348, everything that mattered was kept above row 262 (illustrative).
4. **One light, and the darkness as a share.**
   The scene's light is taken from the style sheet or the accepted scenes and written as a ratio, never as "dark".
5. **One focus.**
   The brightest thing in the scene is where the eye should go, and the description says so of it ("the brightest thing in the picture").
6. **Who must not be seen.**
   A face that the story hides is hidden in the description by what the figure wears (a hood, a brim, a high collar), at most a narrow flat band of skin left between, never darkened or smeared afterwards; no picture that shows that face from the front goes into the call, since it brings the face back.

## Small drafts first

- A scene starts as small drafts in the tool's cheapest band of its shape (344 × 192 for a 640 × 360 scene), two or three compositions a scene, each one `create_image_pro` call.
  Six drafts cost 60 generations, where two scenes drawn large at once had cost 365 and came back for their composition; from drafts it was chosen in the third round (illustrative).
- The drafts carry the same style image as the full picture, and colour: a person chose compositions from coloured drafts; drafts without colour were not tried there, and are an option where only the layout is asked.
- **The game's box is laid on every draft**, by script, and each is shown with it; the one picture with the box on it was enough to choose by.
- A draft does not show the game's scale ([prompts-and-guides.md](prompts-and-guides.md) "How large a figure comes"), and a draft is not the picture: enlarged or set moving as it is, it was sent back.
- A picture also cropped to narrower windows has its figures inside the narrowest window already in the draft: words asking them closer later were ignored.

Checkpoint: "<n> small drafts of <scene>, each with the caption box on it (attached).
I recommend <k>: <why>.
Which composition, or what changes?"

## The full picture

One `create_image_pro` call draws the whole scene, at its size on the art grid, never smaller and enlarged to it.
The plan prices each scene as its drafts and three or four such calls on different seeds, since about one seed in three or four comes clean, and the checks choose among whole pictures; one scene's drafts are the probe.

- **In the call**: as `style_image_url`, one accepted scene of another place, whole and at this size; in `reference_images`, the picked draft as it is, its usage "the layout: where each thing stands and its size", and each settled figure or thing cropped to itself, its usage what to take from it.
  Ten first calls of ten, of five different scenes, read as one set with the style image, the words and the settled references, no draft or guide in the call, where scenes each composed apart had read as five hands' work: where the words carry the composition, the draft stays out.
  A settled face, character, place or landmark is a reference for every picture that shows it, and only the details asked for change.
- **The description, in this order**: the kind of picture, the hour's light and the finish; what fills the band under the caption box; who is where, seen from which side; each figure's proportions; the clothes that cover what must not show; what each is doing, a steady deed; each thing's place and look; the background from near to far; the one light and the colour of everything else.
- **Everything in the scene comes in this one call.**
  A fire is generated with what it burns on and what it lights, in few words ("a calm warm fire inside, the only light"): flames made apart and laid before the coal or behind it read as paper, and flames listed by count and place came as if pasted.
  Steam and breath are drawn into the still, with no outline; a figure, a background and a thing made apart and joined disagree in eye level and size.
- **Scale and anatomy are measured on the result**: the head against the body's height beside the accepted figures, far figures too; the hands counted; the box laid on again.

## When it must change

- A wrong composition is not patched, in the picture or in the draft: a new draft is generated, since a place moved or wiped by script in a draft came out as a stain, or the thing came twice.
  A scene generated whole again, with a new draft in the call and nothing of the returned picture, was accepted.
- **A face in a scene that came wrong** (dark, crushed, showing where it must not) is not redrawn alone: the whole scene is generated again and a result chosen whose face is right from the start.
  A masked redraw of the face alone came back crushed.
- A thing or a patch of background misread at 4× (a small shape that turned into a letter or a skull) is generated again with the scene while it is unsettled, and mended by a masked inpaint once settled ([tool-notes.md](tool-notes.md) "Masked inpaint").
  No new shape is painted over it by script.
- "Prettier", "more quality" and "more detail" are read with [a-word-back.md](a-word-back.md) before anything is added to the picture.
- **A dark picture is not brightened whole**, which blurs its outlines: only the points whose eight neighbours are all dark are raised, so that outlines and inner lines stay; shown on one picture first.
- **A picture that came softly reduced from a larger one** has thousands of colours and no pixels left: where the large original is at hand it is reduced again from there, by nearest sampling, and its colours cut; else the scene is generated at its size; no filter brings the pixels back; measured before showing ([before-showing.md](before-showing.md), 3).
- **A picked picture whose parts differ in detail** (a face in large flat areas, clothes in thin strokes) was evened whole by a general image model where a dozen crops and masked redraws had failed ([general-models.md](general-models.md)).

## When it moves

- A part that moves in a settled scene goes by [moving-part.md](moving-part.md), from the finished scene and never from its draft.
- Ask with the plan: "In <scene>, should the figures themselves move (breathe, shift), or only what is around them (steam, breath, light)?"
  One person wanted still bodies still, the breath shown only as vapour.
- A hand that is doing something in the picture is in the motion's plan from the start: a plan that moved only the lamp missed the hand the person expected to move.
- A loop takes the still as its first and its last frame; a change of pose has both ends fixed.
  Steam asked of the motion tool on a clean picture came as balls, rings and balloons in five of five: it is in the still first.

## Larger than a call, and other versions

- A scene past the canvas cap (tool-notes.md "Scenes and single pictures") is generated at the cap and doubled by whole pixels, called "2×" when shown, or made as a painted backdrop is ([maps-and-buildings.md](maps-and-buildings.md)).
- A version for another level is the same picture regraded by colour tables, not a new generation.
