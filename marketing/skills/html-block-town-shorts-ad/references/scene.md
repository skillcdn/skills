# Drawing the scenes

Read before phase 3, when the first shot is drawn.
The film is a web page: three.js draws one frame for a given time, a headless browser opens the page and saves each frame, and no clock runs.
The scripts do this as they are; this page is what they do, so that the same film can be made without them, and what a shot needs to read on a phone.

## The frame

1080 by 1920 pixels at 30 frames a second.

| Rows | What |
|---|---|
| 0 to 269 | Black, no words. The app lays its own on the top 190 or so (seen on Reels, 2027-01). |
| 269 to 460 | The title, two lines. |
| 470 to 1920 | The picture, 1080 by 1450. |
| up to 1240 | The lowest edge of any caption or card. |
| 1440 to 1920 | Under the app's name, caption and buttons: picture only, nothing that matters (Reels, 2027-01). |

The platform's guide for ads asks for more room than its buttons take: 14 percent at the top, 35 at the bottom and 6 at each side kept free of words and logos (the Reels page of Meta's ads guide, read 2027-01); the rows above keep both.
Read the guide of the platform the film is for, and change the rows where it says otherwise.

The camera therefore aims high: what it looks at is set about 330 pixels above the picture's middle (`setViewOffset` of the camera), so a face stands between the title and the caption without placing each shot by eye.
Anything else is placed by d, its distance from the camera, at the angle of 40:

| From the point looked at | At the depth of d |
|---|---|
| Up to the title | 0.20 d |
| Down to the top of a caption of one line, of two | 0.14 d, 0.09 d |
| Down to the caption's lower edge | 0.19 d |
| Down to the app's buttons | 0.29 d |
| To either side | 0.27 d |

A clock or a card that must stay whole between title and caption therefore stands three times its height away, its middle 0.03 d above the point looked at, and a face (0.82) fills two thirds of the width at 2.3.
The numbers follow from the angle and the rows, and bars drawn at them came out within six pixels; at another angle they change with the tangent of its half.

The 4:5 version is rows 262 to 1612 of the same frames, 1080 by 1350: the title, the picture and every caption are inside it, and nothing is drawn twice.

## One frame, one time

- A shot is a function of `t`, the seconds into its shot, and `u`, 0 to 1 over it, that poses everything from nothing: who is there, where, which face, the light, the camera last.
  Before each frame everything is hidden and put back as it was built.
  A pose left over from the shot before is the commonest fault in a page without that reset.
- Random numbers come from a seeded function.
  Frames are then the same on every page and every run, several pages draw at once, and a shot is drawn again alone.
- Time in a shot comes from the plan: a beat (the feet leave the ground, the face drops) is named in `film.json` by an anchor and arrives in the function as seconds.
  A number typed in there is wrong as soon as a voice is replaced.

## Block people

A person is boxes with rounded edges: a body, a head on a joint at the neck, arms and legs on joints at the shoulder and the hip, hair as a few tilted boxes.
The face is a small drawing on a transparent plane before the head, and it does the acting:

- Two or three readable faces a film, each pushed further than seems right: brows, eye shape and mouth all change.
- A talking mouth swaps the closed mouth for an open one while the voice is loud, from the voice file itself.
- Nobody stands like a picture: `stage.js` gives everyone a breath and a blink on top of the pose, and a figure that waits turns its head or shifts its weight as well.
- A giant is a person at three to four and a half times the size, seen from below.
- A cup, a phone, a clock or a rock is two or three shapes, with a texture drawn by canvas calls; fur is a few hundred thin cones of one instanced mesh set on an ellipsoid and combed down.

Square block people are some games' own look, so the corners are round, and each film has its own town (ground, walls, hour) and its own lead.
Say of each person whom they bring to mind before the second shot is drawn: a cap, a moustache and a colour together can be somebody's character already.

## The product in the picture

Its logo and its screenshot are files in the film's folder, loaded once at the top of `scenes.js`, where `await` works: `const logo = await photo("/art/logo.png")`, which is three.js's `TextureLoader().loadAsync` with the colours set right.

- A phone is a dark rounded box with a plane before it: `new THREE.MeshBasicMaterial({ map: screen, color: 0xc8c8c8 })`.
  The grey holds a white screen under the glow, which otherwise washes it out.
- What must be read is filmed near enough to fill most of the width, or its one sentence is set as a caption; a whole screen seen from across a room says only "a phone".
- Words on a sign, a label or a drawn screen go through `picture()` with the font `"64px Film"`, the film's own, which the page loads before the scenes are built; any other font name falls back to the computer's.

## What makes a shot read

- The first frame is a picture on its own, since it stands still in a feed before it plays: a face about two thirds as wide as the frame, with enough round it to see whose it is and where.
  Nearer, it is a wall of skin; a far figure walking in, tried as an opening, looked weak; what either does to a real audience has not been measured.
- One thing happens in a shot, and it starts within its first three tenths.
- Anticipation, then a snap: a look up, then the move in two tenths of a second, then a shake that dies in a third of a second.
  Six frames in a row from a beat show whether anything moved; one frame does not.
- A change of camera is a shot of its own in `film.json`, never a turn of the camera on a time inside a function: the captions and the plan know only the first.
- Near, far, near: two neighbouring shots differ plainly in size or in angle.
- The key light stands on the side of the face the shot is about, a little above it; a light nearer than two units burns a pale thing white through the glow.
- A raised arm covers the face of whoever stands beside it: in a crowd it goes straight up.
- The cup or the phone the joke hangs on is held at the chest or higher, clear of the caption and, by the arm's own angles (`person` in `stage.js`), of the face.

## Drawing and its cost

Nothing is paid: three.js is under the MIT licence, and the frames are drawn by the computer's own graphics.
Without a graphics core the browser draws in software, many times slower: judge by `looks`, and draw every frame once at the end.
`render.mjs` finds and starts the browser; by hand, [headless.md](/docs/browser/headless.md) says how, and for three.js it also takes `--ignore-gpu-blocklist`, on a Mac `--use-angle=metal`, and where there is no graphics core `--enable-unsafe-swiftshader`.
The canvas needs `preserveDrawingBuffer`, or the saved frame is black.
