# Godot: what a small 2D pixel game met

How the engine behaved for the contracts and the reviews of this skill, by topic. Settings and flags are read again in the engine's documentation for the version the project pins.

## Clips and screenshots

- Movie Maker records frames off the clock: `godot --path <project> --write-movie <out>.png --fixed-fps <n> --quit-after <frames>` writes a PNG sequence (and a WAV) with perfect frame pacing, whatever the machine's speed; `.avi` gives MJPEG, and `.ogv` needs an editor build (Godot docs, "Creating movies", 4.7, checked 2026-12). With the game's own arguments after `--` (a start screen, a seed, a demo mode where the AI plays both sides), the same command gives the same frames, which is what a named moment needs.
- It renders, so it needs a display: `--headless` draws nothing. On a shared machine the game is run with a window only through the repository's clip command, and silent, so it neither takes another member's screen nor plays sound.
- A clip for the board stays under what the board takes for a file (ten megabytes on a SkillCDN Console, `console help comment`, checked 2026-12): a short battle at twice the grid is a few megabytes, a whole match many times that; shoot at the grid's own size or in parts when it is long.
- A frame sequence is encoded to a video by a small tool of the repository (ffmpeg where it is installed), and a clip that the game ended with an error fails and keeps its frames for a look.

## Pixel-exact display

- The stretch mode `viewport` with the scale mode `integer` draws the game at its own resolution and scales it by whole numbers only, the rest of the window left as a border; a picture is never scaled by a fraction or rotated, and an anchor of odd size on a grid of two lands a pixel off.
- A texture past the renderer's largest size draws nothing while every other check passes: a long sheet of frames in one row is wrapped into rows, and the picture check holds the limit.
- Pixel fonts are imported without antialiasing, hinting or a fallback font, at their own size or a whole multiple; their line height is trimmed to the layout's box. Line breaking between words differs by script: test every language the game ships, and join what must not break.
- A theme's 9-slice is a `StyleBoxTexture` with its margins in the picture's own pixels and its axis stretch set to tile, so rivets and patterns repeat rather than stretch. A label centres its text on its whole box, ignoring the style's margins.

## Data and checks

- Typed scripts make the engine's compiler the type check; the rules' folder uses no node, scene, engine clock or unseeded randomness, which a check of the repository can refuse.
- The data files are read at start and validated by the same code the check runs, so a fault reported by the check is the one the game would meet.
- An export needs the data files and the licences of the fonts and the engine beside the build; theme items and sprites a removed feature left behind are dropped with it.
- Tests that write to the user's data folder collide when two checkouts run them at once; each run gets its own profile path.
