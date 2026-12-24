# Characters and units

Read before the plan where the request holds a figure, and again before its first call.
The order below is the order of the work: the still, the eight directions, the checks on them, and only then a walk or any other animation.
Tool facts were seen in 2026-12 and are read again from `search_help` before they are priced.

## The still

- **Candidates** face the viewer, at the size they will be drawn, with the side's reference figure as the style image and the side's ramps with the shared ones as the palette.
  A class reads by its silhouette: what it holds, its head, its bulk, also from behind.
- **A look given in words** over many short messages is one list (`asked.md`), every item checked before showing.
  After a few rounds of edits the faults of the first picture are still in it: one new `create_image_pro` with the whole list and one colour family mended what the edits had not.
- **A list of marks** is written for each figure once its still is settled: the shape of what it wears on its head, what sits on which shoulder, which hand holds what, bare or gloved, which side a strap crosses.
  It goes first in every description of that figure, since a long description drops its small asks, and it is what each direction is checked against.
- A new unit or a variant of one starts from the settled picture of the unit it varies ([settled-pictures.md](settled-pictures.md) "A new unit or a variant"); an idle or a small gesture of a settled figure goes by [acting.md](acting.md).

## Eight directions

- **From a settled picture**: `rotate_image` with `image_url` and `direction`, the way the picture truly faces (`south` is toward the camera), so that this direction stays its pixels and the other seven are drawn from it, clockwise; no palette is passed and no colour snapped (settled-pictures.md "A sheet from a settled picture").
  It takes sprites up to 256 × 256 and cost the area times eight over 65,536, rounded up: 1 generation at 64 × 64, 2 at 128 × 128 (its description, checked 2026-12).
- **From a pick not yet called right**: `create_character_pro_flash` with `first_frame_url` (an `upload:` reference) keeps the pick as `south` and draws the other seven; only the rotations are charged, 1 generation at 64 pixels.
  The view and the palette are passed with it: without `palette` the seven came with some twenty colours off the palette each.
  `template_id="custom"` is for a body that is not a person or one of its animal templates.
  The pick is taken as `south` whichever way it faces, and one turned three-quarters comes back a step round, a step the wrong way round or half a step off: candidates asked "facing the viewer" avoid it.
- **The labels and the order of the returned frames were unreliable**: look at all eight, enlarged, and name each by the way its feet, face and hands point.
  The mapping is kept in `notes.md`, and every later call and the finishing script go through it.
- **One direction drawn wrong** is drawn again alone by `rotate_image`: the good rotations as `direction_images` (six at most, on the sprite's canvas) with the `view`, at the same price.
- `high top-down` held what a figure carries in every direction better than `low top-down`, which doubled a spear and smeared a shield in some.

## Before any walk

All eight directions pass these, in order, before one animation is paid for: a hand that had changed sides was found only after two walks were made.

1. Each direction against the list of marks, one mark at a time: which hand holds what, which shoulder, which side the strap.
2. Each direction's face against the settled one; where it differs, the settled head's pixels are put back in that direction along a drawn line (settled-pictures.md "A part changed, the rest kept").
3. The head's height against the body's, the same in all eight.
4. The settled picture and the eight, side by side at 4×, for colours and line weight.

## A walk

Words do not set a stride: "long strides" walked short, and four frames held one leg's step, so the figure marched in place.
Settled on one unit over a few rounds, this was then accepted at the first showing for others:

1. `estimate_skeleton` on the direction's idle gives its 18 joints, each a label with `x` and `y` as fractions of the picture (0.1 generation; pictures up to 256 × 256).
   `ARM` is the wrist and `LEG` the ankle, and left and right are the figure's own sides.
2. The stride is decided as a number of pixels, from the ground the game moves the figure over in one cycle (its speed and the cycle's length, from the game's data or asked of whoever builds it).
   Eight pose skeletons are written from the idle's by script: contact, down, passing and up for each leg, the ankles half that far apart at the two contact poses, since a cycle is two steps, the wrists following what the hands hold.
   From the side the estimate puts the far arm and leg on the near ones: they are set right by hand first.
   An idle that stands with one foot forward is brought to the middle before the poses are written.
3. `animate_with_skeleton_v3` draws one frame per skeleton: the idle, its own skeleton as `first_frame_keypoints`, the eight as `keypoints`, `action` a short label ("walk"), `description` what the figure looks like, its marks first.
   It took 3 to 15 frames, and 4 to 14 were 3 generations a direction (its description, checked 2026-12).
4. The distance between the feet at the contact frames is measured in every direction: all within a tenth of each other, the diagonals by their projection.
   One spread given to all came 60 px from the side and 40 to 44 from the front and the back (illustrative): the poses' spread is then set again direction by direction.

Probe one direction, look at it moving, then the rest.
Where the game's format holds fewer frames than the cycle, the frames kept still span both legs' steps, or the format is put to whoever builds the game.
A run on four limbs is settled from the side first, for its stride and its time in the air.

## Other animations

- `animate_character` with `mode="pixminimax"`, `frame_count=4` and `keep_first_frame=false` (else the rotation is stored as an extra frame) costs 1 generation a direction and keeps the figure and what it holds; the motion is small.
  Say in `action_description` what stays: "the legs step, the satchel stays on its strap, the body keeps its size".
- `animate_image` animates a picture that is no character object, a row turned from a settled picture among them: frame 0 comes back unchanged, so every row starts on its idle.
  With `first_frame_url` and `last_frame_url` it draws the motion between two pictures and keeps both ends: a fall was six frames, its end pose given in the directions that came badly without one.
- **An attack**: `direction_prompts` takes one prompt per direction, all eight keys, the motion as the screen shows it ("thrusts toward the lower left of the screen"), the motion only.
  What flies (a bolt, a thrown thing) is the game's shot, a piece of its own; effects asked inside a motion came as flat fills.
  Toward or away from the camera is the weakest; seen from behind, a figure may turn round, which "seen from behind, its back to the viewer the whole time" fixed once.
- **A flyer or a body with no skeleton** moves as one ("the whole body and what it carries rise one pixel and sink back together without stretching").
- A direction is added to an animation with its `animation_group_id` and the same `animation_name`; a direction rolled again goes in a group of its own, and the better row is picked.
- The template walk redraws the body from its skeleton and dropped a shield and a spear in most directions.
- Frames come on a larger canvas than the rotation, the figure in its middle (a 64-pixel character's walk on 88 × 88): the finishing script places frames on the anchor, never at the canvas's corner.
- `edit_animation` makes one change, by words and a `palette`, on every frame given and keeps each pose.
  Its price goes by the frames' size and not by their number, so fill the call: 16 frames up to 64 px a side, 9 up to 80, 4 above.
  `get_image` shows the first four pictures of a result; the others come from the download link with `?index=<n>`.
- `animate_image_pixminimax` (a gesture, a part of a scene) is on acting.md and [moving-part.md](moving-part.md).

## A mark on one unit

A sash, a badge or a colour that tells one figure from the rest of its kind is painted by script on the finished sheet: a mask per direction drawn on the idle frame, moved on every frame by where the head is, behind what lies over it, then outlined.
A new generation would give a different figure.
Check it at 1× in a crowd, where a mark that reads in a close-up can vanish.
Where the person takes no parts drawn by code, show the mark on one idle frame and ask before the sheet is painted.
