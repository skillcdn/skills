# Portraits and first frames

Every person in a Higgsfield video has an approved portrait, and every generated shot an approved still first frame.
The portrait keeps a face the same from shot to shot and from run to run; the frame fixes a shot's composition for a fraction of a take's price, so a wrong outfit, setting or expression is caught and redone for that fraction.
A skill says who is cast, what it keeps in its own record and what it reuses; this page is the method every skill shares.

## Which image models

Find them at run time, never pin them, in the image shortlist: `models_explore` `action: list` with `type: image`, read by each entry's `purpose` as [`models.md`](models.md) "Finding models" says.
Two kinds are needed:

- The **identity model** for portraits: the entry whose purpose is a new photoreal person made from text.
- The **reference-capable model** that makes first frames (and sets, where a skill has them) from the portraits: an entry that takes reference images and whose purpose covers a photoreal scene, which is the first entry, the default, when no other names it.

For an animated or stylized look, the identity-portrait models are photoreal and are not used: the reference-capable model makes portraits and frames alike, with the style line in every prompt, and a portrait is the character in front and three-quarter view on a plain ground, in the style.
It is the entry whose purpose is a new cartoon or illustrated character, where it takes reference images, else the default.
(Illustrative, checked 2026-12: Soul 2.0 for a new photoreal person from text, Nano Banana 2.1 for a new cartoon or illustrated character, the default GPT Image 2.6 for every image no other entry names.)

Where more than one entry fits, read each with `action: get`, lock the cheapest setting it exposes (the lowest `resolution` or `quality`, a `budget` at its minimum; a 1k image is more than the video model needs), quote each once at that setting ([`models.md`](models.md) "Preflight"), take the cheaper and name it as a derived setting.

The identity model may output a single aspect ratio, ignore the framing in the prompt and return a character sheet instead of a portrait: the one used so far (Soul Cast, checked 2026-09) returns a 2048x1152 three-panel sheet (full body front, full body back, face) every time and takes no reference input.
A sheet is a better identity reference and is used as it is; the first frames then come from the reference-capable model (Nano Banana Pro, checked 2026-09; GPT Image 2.5 in 2026-10, whose low 1k setting was the cheapest at 0.25 per image; the names change between months, so read the shortlist each run).
Read the video model's `aspect_ratios` and `medias[].roles` before any image is made, so that every image is made in a ratio its role accepts.

## The style line

One sentence that fixes the medium and the look for every image and take prompt: for live action, photoreal, unretouched, natural skin texture, the light, the camera, the grading; for an animated or stylized piece, the style in words an image model follows (line, shading, palette, proportions, "flat cel shading, no painterly rendering" when the reference is flat).
Repeated verbatim in every portrait, frame and take prompt, so they match; a portrait prompt may leave out its scene clauses (background, camera).
Without it the images drift apart in finish, and a take drifts toward photoreal.

## The portrait prompt

One paragraph, in this order:

1. Framing: head-and-shoulders or three-quarter, eyes to camera, on a plain neutral ground in soft daylight (or a setting and light matching the piece's mood, when the skill wants the portrait to carry it).
2. The person: apparent age range, build, hair (color, length, style), skin tone, the facial features that matter, the baseline expression of the role, one line on how they carry themselves.
3. Clothing and accessories, exactly.
   They are repeated word for word in every later prompt for that character, unless a shot changes them, in which case that shot's first-frame description and prompt carry the change and the portrait stays.
4. The style line.
5. Never: a real person, a celebrity likeness, a logo on clothing, text anywhere in the image.

## Approval

1. One call per portrait, quoted first ([`models.md`](models.md) "Preflight"), `count` 1, `use_unlim` explicit; the calls may go out together and be collected in one round of `jobs_wait`.
2. Show each with its hosted link and the description it was made from; "OK" approves all, a change regenerates that one from the edited description, quoted first and recorded in the ledger.
   The reserve covers one retry per portrait; beyond it, ask.
3. Where the portrait differs from the words (a longer coat, a scar), the portrait wins: update the description and every prompt to match it, so the words and the picture agree.
4. The approved portrait's media id or job id goes into the skill's record (the shot list, the bible).

When the user has given the go-ahead, judge each image against its description yourself (age, hair, clothing, expression; no text; no artifacts) and regenerate at most once within the reserve, quoted first.

## First frames

One per generated shot, 9:16, from the reference-capable model with the portraits of the people in the shot (and the set, where there is one) as reference inputs, and a prompt of the style line followed by the shot's first-frame description:
framing, who stands where, the place, the light, the pose, the starting emotion, each person's clothing, covered or not, a hand beside a close face with its size (from wrist to fingertip about as long as the face from chin to hairline), and the product image where the product appears.
Clothing a frame's prompt does not name can go missing (a person in bed under a blanket came back with a bare shoulder), and the image models draw such a hand too small until its size is given (a fork's report, 2026-12).
A shot with no character gets a frame too (the setting, the product).
Quote each, send the frames together, collect them in one round, and judge them as a set: the right people in the right costume, the place, the framing, the expression, a hand beside a face at its size, the style held, no legible text, no artifacts; a take keeps a frame's fault.
One failed frame is regenerated from the reserve, quoted first.
Checkpoint: all frames in order with one line each on what the shot does from there.

A character with two looks (a period, a disguise, a transformation) has one portrait per look, and a shot's references carry only the look of its moment: a shot that carried both looks rendered the hair of the wrong one, and the continuity clause in capitals at the top of the prompt had to fix it.

## From frame to take

The frame goes to the video model as `start_image`, the portrait of each person in the shot in the model's reference role where it has one, the style line, the motion, the line and the audio in the prompt; for animation the prompt says that this is a drawn, animated scene whose style holds throughout.
Some models fold the start frame into the reference list ([`models.md`](models.md) "Finding models"): read the echoed parameters of the first take, and when the frame is reference image 1, number the portraits from 2 in every mapping after.
A frame belongs to its shot and is reused only as the next paragraph says.

A take that continues another starts from that take's last frame, cut in the sandbox and sent as its `start_image`, which keeps the picture continuous; being a frame of a take already accepted, it goes through no approval of its own.
Over a chain of fixed wide shots the camera still crept in a few percent a take with "no zoom" in the prompt, and the chain's first wide, used once more as a later take's end frame, pulled it back: on a model that has an end-frame role, and with the portraits left out of that take where the model refuses an end frame beside reference media ([`models.md`](models.md) "Finding models").
Each take's silent lead (1.3 to 2 seconds) is trimmed to about half a second before the first word, so chained takes do not meet frame to frame and still need a short dissolve, where the skill's edit allows one (a Seedance model, a fork's report, 2026-12).

A shot that must run on past its take's end (a hold before a cut or the end card) would otherwise end on a frozen last frame.
Where the model's catalog entry offers an extension mode (seen as `video_extension` on Seedance 2.5), a short extension of the take continues from its exact last frame instead:
`generate_video` with that mode, `extension_mode: forward`, the take's job id in `video_references` and audio off, the take trimmed at its head only and its frames kept to the last, or the join jumps (a fork's report, 2026-12).
The extension is a job of its own, quoted like a take just before it is sent, and in the estimate where the plan foresees it, else paid from the reserve.
It was quoted and charged as a new take of the same model, length and resolution: 5 seconds at 480p cost what a new 5-second take did, and at 480p the rate was the same with audio on or off (one run; other lengths and resolutions unchecked; a fork's report, 2026-12).

## Reuse

Keep the media ids of approved portraits (and sets) in the skill's record and in the ledger.
A later run for the same brand or series reuses them instead of generating new ones; the agent learns of an earlier run only from the user, from the skill's own files or from the account's media list.
A photoreal portrait is at most a reference image, not a portrait, for an animated piece.
The user's own images (a drawing, a photo they own) are imported with `media_import_url` and used as references like any approved image; nothing real goes in otherwise: no real person's photo, no brand, no one else's footage.
