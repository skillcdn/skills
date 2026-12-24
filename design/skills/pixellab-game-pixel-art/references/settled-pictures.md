# A settled picture: the standard, and what is made from it

Read before anything is made from, or changed in, a picture the person who decides the look called right (a character's look, a face, a unit, an emblem, a place, a scene).
What the person says about a picture is read with [a-word-back.md](a-word-back.md) first; one part of a settled picture set moving goes by [moving-part.md](moving-part.md), and a settled figure's idle or small gesture by [acting.md](acting.md).

## What is settled, and where it is kept

- A picture is settled when the person who decides the look says it is right.
  From then on it is the standard for that character or piece: its sheet, its variants and every later picture of it start from it and are laid beside it.
- Not settled: a later candidate nobody accepted, a recolour made on the way, the game's own sheet, and a picture approved "with these fixes" until every fix is in its pixels ([finishing.md](finishing.md) "Statuses").
  A game's sheets drift from what was settled without anyone deciding it: a front row redrawn by the turn to eight directions, colours moved by a palette snap.
  A new unit built on an unaccepted recolour came out with other details and colours, and the person saw it at once (2026-12).
  A draft the person picked to go on from is not settled either: the pick settles its composition, and the picture is still to be drawn from it.
- Keep each settled picture unchanged, at 1×, in one folder, named for what it shows: `settled/` in the run folder while the run lasts, delivered to where the game keeps its references (a folder proposed with the delivery where it has none), with a line in the notes of what was settled and when, and a link.
  Every call, script and brief that makes something of that character starts from this folder and names it.
- A new picture of what is already designed (a view of a place, a street, a landmark, a story's character) starts there too: the settled pictures of each thing it shows, concept art among them, are found first and given as references, and the brief says which of them each element must match.
  A scene whose landmark came as a plain building of its kind, its settled concept showing a tower of its own shape, was turned down (2026-12).

## A sheet from a settled picture

The settled picture is the sheet's idle frame in the direction it faces, pixel for pixel.
A settled picture of another size than the sheet's cell (a portrait, a large look) cannot be that frame: the sprite at the cell's size is drawn by `create_image_pro` with it as the reference and the style image, laid beside it, and settled by the person before its sheet is made.

1. **Turn** it with `rotate_image`, the way it truly faces said: the settled picture stays that direction unchanged and the other seven are drawn from it, then named and checked as [characters.md](characters.md) "Eight directions" and "Before any walk" say.
2. **Animate** each row from that row's idle (characters.md "A walk", "Other animations"), so every row starts on its idle.
3. **Pass no palette and snap no colour.**
   A palette parameter redraws into the colours it is given, and the finishing script's palette step moves the rest: both are left out for this sheet.
   Colours of the settled picture that are off the game's palette are put to the person ("Add these <n> colours to the palette, or move the picture onto it?
   Sample attached."), never snapped silently.
4. **Finish without moving it.**
   The settled frame is copied into its cell and passes through no step of the finishing script.
   Each of the script's other steps (alpha, specks, the rim) is first tried on the settled picture: a step that would change a pixel of it is left out for the whole sheet, so that the drawn rows keep the rule of the frame they start from.
   What the game's own art check then refuses (a colour off the palette, a rim) is put to the person with the question above, never fixed silently.
5. **Compare before the game sees it** ([before-showing.md](before-showing.md), 2), and the sheet's frame of it against the settled picture by a pixel diff, which is empty.

The turn that makes a character from a first frame with the palette passed is for a pick the person has not yet called right: used on a settled look and followed by a colour snap, it left the game's sprites with the front view redrawn, colours moved and details lost (2026-12).

## A part changed, the rest kept

Two routes held, and a third for a small correction or a new pose.
In each the changed part is generated, and what the person settled outside it is kept or measured.
They are for a figure or a thing on its own; a figure's face inside a scene is never redrawn alone ([scenes.md](scenes.md) "When it must change").

1. **Edit, then put the settled pixels back**, for a change that a drawn line bounds: another outfit under the same head, a new unit's body under a settled head.
   `edit_image_pro_flash` on the settled picture, padded to the room the change needs and cropped to the tool's size limit, with `use_color_palette_correction=true` so that only the source's colours come back; one call per variant, all on one seed.
   The edit keeps the pose and the background and still drifts every part a little, the face too: in the box of a head that the prompt left alone, 800 to 1,150 of 11,000 pixels moved by more than 24 levels of 255.
   So the settled pixels are put back outside the changed part by a mask: a polygon whose edge runs along a drawn line (the inner outline of the hair or the headwear, down to the chin or the collar), where a seam does not show.
   Look at the seam at 6×.
   Say in the prompt what leaves with the old part ("the gloves are removed, the hands are bare skin"; [tool-notes.md](tool-notes.md) "Edits").
   Where the edit does not give a pose or a colour the change needs (it keeps the pose, and the correction brings back only the source's colours), the change is route 2's.
2. **Change a guide, then generate the whole figure anew**, for a change no line bounds: which side a detail is on, a smaller head, a longer body, a face not yet settled that must be redrawn.
   Words lose to the picture that goes in ([prompts-and-guides.md](prompts-and-guides.md)), so the change is made in a guide first: the part moved by a masked inpaint, the head shrunk or the body stretched by script, a face to be redrawn covered by a flat grey oval ("the grey oval is where the face goes").
   The guide goes to `create_image_pro` as the reference and the style image and nothing else, and the whole figure is generated anew: a detail came out on the asked side in eight of eight, and the untouched face came within 2 levels of 255 of the settled one (2026-12).
   Flat shapes in a guide given in both roles have also come back flat: the oval's place is looked at in the first result, and a flat one sends the guide on as a reference alone, the oval painted as skin.
   The guide is never what is shown.
3. **A general image model's edit, fitted back**, for a small correction (a highlight, a line, a speck) where route 1 drifts, or a part's or a gesture's new pose (moving-part.md, acting.md), on an account of the person's that they let it use, as [general-models.md](general-models.md) says.

After any of them: measure the changed part before and after, and show the two side by side at the same scale.
Every fix is laid on the settled picture itself, each kept as a layer of its own against it: an edit of an edit already fitted back drifts again, and after three such steps the person asked for the fixes to be made on the original.
A change of size once claimed because the prompt asked for it was not there when measured.
A face that route 2 moved is rolled again.
The line that says how the picture was made names the edit or the guide.

## Outlines on a soft part

A part of a settled painting that reads soft gets its outlines from a generation; code draws only the guide for them, which is never shown.

1. Reduce the picture to its pixel unit (to half, where its pixels are 2 px; [pixel-size-and-detail.md](pixel-size-and-detail.md) "Measuring") and crop the part with room round it, about 160 × 100, inside the edit's size limits.
2. Draw thin lines on that crop by script, where the form's outlines run, in the darkest outline colour the picture already has: the same arcs in a light skin-shadow colour came back with no outline at all, only flatter shading, in two seeds of two.
   An outline lighter than that is a colour table on the result, not a lighter guide.
3. `edit_image_pro_flash` with that crop as the source, `method` `text`, `use_color_palette_correction=true`, and a description that asks for crisp dark outlines that swell and taper with the line of the form, everything else kept.
4. Scale the result back by nearest neighbour and paste it only inside the part's mask: every pixel outside it stays the settled one.

The generated lines taper and the shading stays; a soft round form with no guide line on it only had its highlight flattened.

## A new unit or a variant

It starts from the settled picture of the unit it varies, never from a later candidate or the game's sheet.
Route 1 above made it with the look held, the settled pixels put back outside the part asked for (the head, where the body changed).
Lay the result beside the settled source at the same scale before showing it.
Its still is shown and settled before its sheet is made, and the sheet then goes as "A sheet from a settled picture" says.

## A settled face

- This is the face of a settled figure or portrait; a face in a scene not yet settled goes by scenes.md.
- The identity is in the pixels.
  Regenerating a settled face, or inpainting it, even only to add detail, drew a different person, three times of three (2026-12).
- A word about a settled face is a small change of colour or detail on the settled pixels themselves (a few pixels recoloured, a line moved), shown as a sample on that one face before any set that carries the face is touched.
- No smoothing or sharpening filter on a face: both were turned down.
- Before a face is settled, a face that is wrong is generated anew; after, never.
  In a new picture that shows it in another size or place it is a reference; in everything made from the settled picture itself it comes along unchanged, but for what the figure's acting moves ([acting.md](acting.md): its lids, pupils and mouth, and a tilt the person allowed): put back by route 1's mask, or measured after route 2.
