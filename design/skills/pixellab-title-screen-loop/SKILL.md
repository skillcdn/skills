---
name: pixellab-title-screen-loop
description: "Animates a finished pixel-art picture into a looping title or menu screen for a game: a hand opens and throws an object, the figure breathes, smoke and lamps move, and the painting stays as painted. Use when a user says \"make our title screen move\", \"animate this pixel art and loop it\", \"a looping title animation from this picture\", \"make the hand toss the coin at the viewer\", \"the hand in our loop looks broken\", \"the throw has no snap\". The picture itself, a sprite sheet, a sprite's idle or one moving part of a still picture is pixellab-game-pixel-art. Sets every frame's timing in a table and shows it as a free block-out on the painting first, checks the hand on a 3D joint rig, restores by generation only what the motion uncovers, draws over only the hand's poses, computes the object's flight and the smoke, and checks the loop's join and every export by script. Generated pictures are priced by the tool's free calls and spent on approval."
license: MIT
compatibility: Needs a shell with Python, Pillow and NumPy (or another way to compute and write images), a way to look at an image, and the original picture. Drawing hidden background and new hand poses needs a PixelLab account with an API token, through its MCP server or REST API, or a person who draws; a loop without new poses needs neither. A video export needs ffmpeg. Works in any agent that can run a shell.
metadata:
  author: skillcdn
  version: "1.1"
  tools: pixellab
skillcdn:
  translations:
    ko:
      title: 픽셀 아트 한 장으로 만드는 게임 타이틀 루프 애니메이션
      description: "완성된 픽셀 아트 원화 한 장을 게임 타이틀이나 메뉴에서 끝없이 반복되는 애니메이션으로 만듭니다. 손이 펴지며 물건을 던지고, 인물이 숨 쉬고, 연기와 등이 움직이며, 원화는 그린 그대로 남습니다. '타이틀 화면 움직이게 해줘', '이 픽셀 아트로 루프 영상 만들어줘', '이 그림으로 게임 타이틀 애니메이션', '손으로 동전을 화면 쪽으로 던지게 해줘', '루프에서 손이 이상해', '던지는 동작에 힘이 없어'라고 할 때 쓰세요. 원화 자체, 스프라이트 시트, 스프라이트의 대기 동작, 정지 그림에서 한 부분만 움직이는 일은 pixellab-game-pixel-art입니다. 먼저 모든 프레임의 타이밍을 표로 정해 원화 위에 비용 없이 블록아웃으로 보여 주고, 손은 3D 관절 리그로 확인하고, 움직임이 드러내는 곳만 생성으로 복원하고, 손 자세만 덧그리고, 물체의 궤적과 연기는 계산하며, 이음매와 내보낸 파일을 스크립트로 검사합니다. 생성 비용은 도구의 무료 호출로 매기고 승인을 받은 뒤 씁니다."
---
# A looping title screen from a finished pixel-art picture

A painted picture and one sentence about what happens in it go in. Out comes a loop of a few seconds for the game's title screen: numbered frames, a sheet, a preview and, where the game plays one, a video. The painting is approved, so its pixels stay: only what the motion uncovers is restored, only the hand's poses are drawn, and the rest is moved by code on whole pixels. The motion is settled first, as a free block-out, because a wrong motion found under finished drawing costs the most.

## How the user is involved

- **Questions**, in one message, only what the request leaves open:
  - "Which file is the approved picture, at its original size?"
  - "What happens, in one sentence: who does what with what, and where does the object go? What must stay still?"
  - "Where does it play: which engine, which size, how many pictures a second, as a sheet or a video, and where do the logo and the menu sit?"
  - "Who says it is right: you, or someone I should show it to?"
  - Where a reference clip came along: "Is this for the order of the motion only, or should the poses follow it?"
- **Checkpoints:** the block-out with the plan and its price; the first four hand poses beside the painting; the whole loop; the delivery.
- **Go-ahead:** "go ahead alone" ends the stops of taste. It never skips the price, a spend past the approved total, or the first four hand poses.
- **Changes mid-run:** a word is written down by place, frames and what must not change ([finish.md](references/finish.md) "A word about it"). About timing, it re-enters at phase 2; about a hand's shape, at phase 5; about the object's path, at its numbers in phase 3; about one part's movement, at phase 6.

## Requirements

| What | Used for |
|---|---|
| A shell with Python, Pillow and NumPy | Rig, block-out, layers, smoke, renderer, checks |
| A way to look at an image, better at a clip too | Every verdict |
| The original picture, not enlarged by a fraction, not a JPEG | The grid, the colours, the kept pixels |
| PixelLab, by its MCP server at `https://api.pixellab.ai/mcp` with the user's token as a Bearer header, or its REST API | What the motion uncovers; drawing over the hand's poses. Its account and uploads: [pixellab-game-pixel-art](/design/skills/pixellab-game-pixel-art/SKILL.md) |
| `ffmpeg` with `ffprobe` | Only for a video |

Before the first message, check the picture (phase 1, step 1) and the tools. Without the original file, ask for it. Without PixelLab, say so with the plan: another image editor of the user's restores the plates, whoever draws gets the guides, or the loop takes an action that needs no new hand pose. Without a way to look at an image, stop.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule on matching what exists takes this form here: the painting is the standard for every colour, line, proportion and light, and a new part is judged beside it.

## Inputs

| Input | Source |
|---|---|
| The picture | From the user, or the picture the game's art approved. None yet: it is made and approved first, with pixellab-game-pixel-art |
| The action | The request, else asked. It is one main action; everything else is small |
| Length, rate, size, player | The game's code or the user; else 6 seconds at 8 to 12 frames, the picture's own grid, a sheet and a preview |
| Which parts move | Derived: what the action moves, then breath, hair, one blink, smoke, fire, what hangs. The request wins: "everything else stays" leaves out breath, lean and blink |
| Everything else | Derived, shown with the block-out |

## Workflow

Work in a run folder outside the repository. Phases 1 to 3 and 6 to 8 are free.

### Phase 1: Read the painting

Produces the **brief** (`brief.md`):

1. The frame, before any motion is planned: is the picture as wide as its screen, and the whole hand in it, wrist included, with room for the wind-up? If not, propose a wider picture, or this one widened (pixellab-game-pixel-art, priced): "The hand is cut by the edge and the picture is narrower than the screen: the throw will be hard to see. Widen it first?" If the person keeps it: timing.md "A hand cut by the picture's edge".
2. The working grid: the largest n for which every n × n block has one colour. Take one pixel of each block; all work happens at that size. If only 1 fits and the painted pixels look larger than that, the file was resampled: ask for the original.
3. Colour ramps, sampled part by part: skin (from both hands and the face), cloth, metal, wood, smoke, outline. New drawing uses only these.
4. What the painting shows of the action, and which poses are missing.
5. What stays put: contacts (a hand on an armrest, feet, what the figure leans on), the horizon and the floor, what the menu covers.
6. Which side a hand is, by its thumb; what lies in front of what, part by part.

### Phase 2: The frame table

Read [timing.md](references/timing.md). Produces the **frame table** (`frames.json`, shown as a table): hold, wind-up, release, overshoot, settle, long hold, return, rest, with every other part on the same rows.

### Phase 3: Guides, block-out, plan

Read [hand.md](references/hand.md), [thrown-object.md](references/thrown-object.md), timing.md "The block-out" and, for fire, sparks or smoke, their part of [scene.md](references/scene.md). Produces the **guides** (one flat picture for each hand pose, palm and fingers apart), the **object's path** as numbers, the **block-out** (a lossless animated WebP at the real rate, the painted hand itself in its own pose) and the **plan** (`plan.md`). `scripts/check_loop.example.py` checks the block-out already (finish.md "The check"): the join, and every frame against the painting.

The plan lists each generated picture (each uncovered area, runs of in-betweens if wanted, the calls for drawing over) with its price, by hand.md "The calls and their price": the tool's own free answers, a reserve of a quarter and at least the dearest call once, and one sum in the unit the person will pay in.

Checkpoint, with the clip: "This is the motion in flat shapes, on the real rate: <the action in a sentence>, <length>, the object leaves <where>. Stays as painted: <parts>. Drawn by code: <object, smoke, hair>. Generated: <n> pictures, about <price>, <reserve> of it for repeats, of <balance>. Is the motion right, may code draw those parts, and may I spend that?" Go round here, free, until it is right.

### Phase 4: Plates

Read scene.md "Plates". Produces the **plates and layers**: the background and the covered parts whole, every visible pixel the painting's own.

### Phase 5: The hand

Read [drawing-over.md](references/drawing-over.md). Produces the **hand pictures**: palm, glove and fingers on layers of their own, on the wrist's fixed point.

Checkpoint after the first call: the closed, the release, the open and the hardest return pose, at the game's size and four times as large, beside the painting: "These four carry the hand. Right, or what changes?" The next call waits for the yes.

### Phase 6: Object, body, face, background

Read thrown-object.md "Drawing it" again and the rest of scene.md. Produces the **moving layers**, each from the table's columns.

### Phase 7: Put together and check

Read finish.md. Produces the **loop**: frames 0 to N − 1, frame N equal to frame 0, the exports read back, every look done. A fault goes back to its phase by the verdicts below.

### Phase 8: Show and deliver

Checkpoint: the loop at the game's size and rate, the hand slowed and enlarged: "<What happens>. As painted: <parts>. Generated: <parts>. Not tried: <the engine, if so>. Right, or what changes, and where?" After the yes, deliver the frames, the sheet with its columns and rate, the preview, the video where asked, the source (table, layers, renderer, licence of the rig), what was spent against the estimate, and the list of what was approved.

## Verdicts

| What you see | Cause | Do |
|---|---|---|
| The arm is thin, notched or shaded like a render | It was drawn anew | Take the painted arm back; move only from the wrist |
| The hand flips or twists in one frame | Its view was turned to fit the outline, or the forearm turned too far | One camera for arm and hand; check the turn on the rig (phase 3) |
| The throw is weak or even | The largest step is not the release, or the spacing is a spline's | Table (phase 2) |
| Four fingers open as one | A generator's in-betweens taken whole | Pick frames, pose the rest on the rig |
| The object appears from nothing or cuts the thumb | No edge shown before the release; layers changed late | Table; layer order in hand.md |
| The object slides, sinks, turns back or drops off an edge | Moved on the screen, not on the floor | thrown-object.md, its checks |
| The hand seems behind its own cuff, a frill lies on the palm, skin leaks from a sleeve, hems float like rings | Layer order, by the pose; cut lines | hand.md "Glove, cuff, sleeve" |
| The hand jumps into or out of the painted pose | The rig's fingertips miss the painted ones | hand.md "What stays painted" |
| The hand looks 3D | Gradients, too many frames, movement between pixels | Two or three flat steps, holds, whole pixels |
| Body in slices, flickering trim, a restless face, smoke like cloth | Parts moved apart; too many changes; an outline that sways | scene.md |
| A flaw nobody sees at the game's size and rate | | Accept; list it in the delivery |

A generated picture is repeated at most twice for one fault, out of the reserve; then change the guide or the pose, or show the person what failed. A wrong tone or material is mended, not repeated.

## Hard rules

1. The painting stays. Whatever the table does not move is its pixels, and a generated picture enters only inside the mask of the part it was made for.
2. Table and block-out come before drawing and before any spend.
3. Arm and hand share one camera, and bones keep their length.
4. The hand is judged on the rig from two sides before it is drawn.
5. The release is one frame in which the hand's largest step, the object's first free frame and the change of its layer fall together.
6. Generated frames are material to pick from, never the animation.
7. Movement is in whole pixels of the working grid, and the picture is enlarged once, at the end, by a whole number and nearest neighbour.
8. A correction changes what it names. Outside its area no pixel differs from the version last shown, measured before it is shown again.
9. Every paid call is in the approved plan. Stop for a new estimate before the total is passed.

## Terminology

| Term | Meaning |
|---|---|
| Working grid | The picture at one pixel per painted pixel |
| Frame table | One row per frame or hold, one column per moving part: the source of all timing |
| Block-out | The whole motion in flat shapes over the painting, at the real rate |
| Rig, guide | The jointed 3D hand; a flat picture of one of its poses, to draw over, never shown as the result |
| Plate | What lies behind a moving part, restored whole |
| Release | The first frame in which the object is free of the hand |
