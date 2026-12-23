# Each element: what its tasks need and what a review checks

Phases 4 and 5 read this page, the section of each kind of piece the week touches.
The engine's own behavior is [godot-notes.md](godot-notes.md).

## Art

Pixel art is made as [pixellab-game-pixel-art](/design/skills/pixellab-game-pixel-art/SKILL.md) says: a style sheet first; what a person judges as art is generated, and code draws only the regular in-game parts;
a picture the person settled is the standard for its sheet and its variants, and before that a picture is generated again rather than edited twice; every sheet is finished by script and looked at in the game.
Art drawn another way keeps the same contracts and reviews.
What the production adds:

- The view, the grid, the palette and the reference pictures are fixed before pieces are made in number: a change of the view or the resolution after that redraws everything made before it.
- A new piece follows the outline, the detail and the pixel size of the art it sits beside; one that is finer or rougher stands out more than one that is plain.
- Exactly the change asked: a small request answered with a large redraw is sent back, and so is a redraw that loses the quality of the original ("keep the original, fix only this").
- Review: the piece in the game at 1×, then 2× to 4× crops; anatomy (necks, arms, hands counted); nothing floating; the palette and no half-transparent pixels by a script; a diff that only the part asked for changed.

## Maps and levels

- The map's data (its size, its lanes, its sites, its blocked cells) is planning's; its picture is art's; the game lays the picture on the data's grid.
- A building or a landmark in a map's picture is one piece placed whole: a map generated in tiles and stitched cut buildings at the seams.
- Tall props become objects the game sorts by depth, so units pass behind and in front of them; flat ones stay in the picture.
- After a map changes, the headless runs are made again: a lane moved can change who wins.
- Review: the grid's perspective by an overlay, the playfield clear where the HUD lies over it, the map at both ends and the middle in a clip.

## Story scenes and cuts

- A scene is one picture on the story screen, with the text in a box the game draws: the picture carries no words, its focus stays clear of the box, and it is composed to read at a glance, since a demo may show it for under a second.
- Motion is the game's: a slow pan, an idle loop, particles, a fade from black, written per picture in its spec, not baked into frames.
- A new scene starts as a small composition, without colour, approved before it is drawn in full; a composition that is wrong is drawn again, not patched: rounds of fixes on an unsettled composition do not converge, and they are the dearest part of a week.
- The cast's look, once the person fixed it, is the reference for every scene of it; content the person flags as risky is shown to them first as a small pair of options, and a concern they overrule is recorded as a risk, not argued again.
- Review: the focus is where the brightest pixel is (measured), nothing is cut at a joint, the hands and arms are counted, whose object it is reads clearly, and nothing a small shape turns into (a skull, a letter, a face).

## UI layout

- Planning owns the layout file and the mock-ups; art makes the pieces; development makes the regions the screens read.
  A mock-up's pieces are exported from the mock-up's own drawing code, so the game matches it pixel for pixel.
- Once the game runs, mock-ups are replaced by screenshots of the game with the regions drawn over them, made again when the layout changes; a mock-up kept after that goes stale.
- Text: a pixel font at its own size or a whole multiple, never in between; a box sized for the longest string in every language the game ships, measured, and the words shortened by planning rather than the font shrunk; a box that holds a name cuts it with an ellipsis.
- The theme's pieces are found by a named look the code asks for, with a generic fallback, so art and code land apart; text sits inside the frame's content margins, which a move to a finer grid can break.
- Review: the screen against the approved mock-up at 3×, every state of every region, text in every language, and nothing that floats over the field without a reason.

## The battle screen and the game's code

- The rules run apart from the screen, with no node, clock or unseeded randomness, so the same match runs in the game, headless and in tests, and replays.
  The screen draws a tick behind the rules and plays each event when it reaches it, so a hit frame, a projectile's arrival and a health bar change on one frame.
- Effects of the look (a pause on a heavy hit, shakes, particles) never touch the rules; particles are seeded from the match's seed.
- A clip of a named moment (a start, a seed, a length) comes out the same every time, and is how a change is shown: a still of the mock-up, the main branch and the change side by side, and a strip of every state.
- A new renderer or a new way of drawing runs behind a setting until it is compared pixel for pixel with the old, and the setting is then removed rather than kept working.
- The check fails when the test runner reports no tests run; a check that a page claims and nothing runs is a check that does not exist.
  Where the git host skipped or cancelled its run, the review's green is the reviewer's own run of the command on the commit.
- What scripts cost and carry (a packed array written through a property, a script's `.gd.uid` file, a split as a pure move) is [godot-notes.md](godot-notes.md) "Scripts".

## Review

- An agent other than the worker reviews, by a written checklist for the kind of piece, before anything reaches the person who decides the look; the person's question "did nobody review this?" is the sign a checklist line is missing.
- Each round the reviewer looks at the whole picture again, not only the part that was fixed: faults that stood since earlier rounds are the ones people find.
- Measure before asking for a fix: a "too tall" or "too dark" is checked against the style sheet and the concept before anything is redrawn.
- The person's answer is recorded as a board decision with the picture; where they answered in chat, the asking member records it for them with a link.
  The closing comment names the commit, the checks and the decision it followed.
