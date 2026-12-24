# The tool: pages, facts, art, arrows, and the draw

Phases 2 to 6 read this file: what the tool folder holds, how a picture's page is written, how a fact of the build and the game's art get into a box, how boxes are joined, how a picture is drawn and checked, and what a builder does where the helper cannot run.
What the pictures are and what a box says is [pictures.md](pictures.md).

## The tool folder

The tool lives in the game's repository, where its tools live (`tools/design-pictures/` where it has no such place), or beside the design where there is no repository.
Everything in it is source and is committed; what it draws goes to an output folder that git ignores.

| File | |
|---|---|
| `pictures.json` | The settings (below) |
| `pages/<name>.html` | A picture as it is written by hand: header lines, boxes, arrows. Drawn in the order of their names, a number counted as a number (`2-between-days` before `10-tools`) |
| `style.css` | The look of every picture. Written by `init`, then the repository's own to change |
| `labels.tsv` | The ledger: every label ever given, its page, its mark, its key in the data, its heading. Written by a build when it changes, and committed |
| `reader.py`, `helpers.py` | Optional: the game's own reader, and its own names for expressions (below) |
| `README.md` | How to draw and how to change a box ([README.example.md](../assets/README.example.md)) |
| `pictures.py` | The helper, copied from this skill's `scripts/pictures.py` so that the repository draws without the skill. Through SkillCDN it is read in sections and saved here whole; run from elsewhere, `init` copies it here |

```sh
python pictures.py init   <tool folder>                         # settings, style and the helper, where absent
python pictures.py check  <tool folder>                         # build every page, shoot none: needs no browser
python pictures.py draw   <tool folder> [<page> ...] [--small]  # build all, shoot the pages named, or all
python pictures.py labels <tool folder>                         # print the ledger; builds nothing
```

`python3` where `python` is not Python 3.
Nothing is installed.
`BROWSER=/path/to/browser` names the browser to use; without it the first Chrome, Chromium or Edge found is taken.
`check` and `draw` build every page, since labels are checked over the whole set: a draw of one picture stops on a claim that broke in another.

```json
{
  "title": "Tidepool",
  "data": { "day": "data/day.json", "creatures": "data/creatures.json", "tools": "data/tools.csv" },
  "out": "out/design-pictures",
  "width": 1440,
  "scale": 2,
  "marks": { "built": "built", "decided": "decided", "open": "open", "proposed": "proposed" },
  "legend": { "built": "in the game today, read from its data for this picture", "decided": "agreed by whoever decides, not in the game yet", "open": "a question nobody has answered", "proposed": "a suggestion waiting for a yes or a no" }
}
```

Paths in `data` and `out` start at the repository's root: the git top level, or under no git the nearest folder above the tool folder from which every data path is found.
`"root"` names it, as a path from the tool folder, where the game sits elsewhere.
A name under `data` cannot be a helper's (`get`, `art`, `label`, `mark` and the others below): the build says so.
`marks` and `legend` are written in the pictures' language; a page's `mark="..."` always uses the four English words.
With no build, `data` is empty.

## A page

A page is header lines, a blank line, the boxes, and optionally the arrows.

```html
title: One day at the pool
set: Flow 1 of 2
question: What does the player do between the first low tide and the count at dusk?
sources: data/day.json {{ holds(get("day.tide.low_seconds") > 60, "low tide is long enough to turn three rocks") }}

<div class="row">
  <div class="cell" label="D1" mark="built"><h3>Low tide</h3><p>Open for <span class="big">{{ get("day.tide.low_seconds") }}</span> seconds.</p></div>
  <!-- decided: the user, 2026-03-02, the design page, line L2 -->
  <div class="cell" label="D2" mark="decided"><h3>The count at dusk</h3><p>After four tides the day ends.</p></div>
  <div class="cell" label="D3" mark="open"><h3>Storms</h3><p>Does a storm shorten the low tide?</p></div>
</div>

arrows:
D1 -> D2
D2 ..> D3 : if it rains
```

The builder adds the rest: the title and its question at the top, the legend with a count for each mark, and a foot with the sources, the commit and the day.
`title` is required; `set` says which picture of how many; `sources` names the files read.

- **A box** is any element with `label` and `mark` (`built`, `decided`, `open`, `proposed`), both in double or single quotes.
  The builder draws the label in its corner, the mark's word, and the mark's border.
  An element of class `cell`, `member` or `cluster` without them stops the build.
- **Shapes**: `row` sets its children side by side at equal widths; `grid` wraps them, four to a line or `style="--per-row: 3"`; on either, `style="--gap: 90px"` widens the space between boxes; `stack` sets them under each other.
  `cell` is a box of text.
  `member` is a box with art on its left: its first child is the `art`, `cut` or `no_art`, and the heading, table and lines follow as its further children.
  `cluster` is a box around boxes, with an `h2`.
  `table class="facts"` is a member's facts, `big` a number that stands out, `quiet` a lesser line.
- **Inside a line**, `{{ mark("proposed") }}` prints a mark's word: for a sentence someone suggested in a box that otherwise stands.
  The draw counts such lines apart from the boxes.
- A page may carry a `<style>` of its own to place things (a column's width); how a mark, a label and a box look is `style.css`, once, so that the pictures read as one set.

### A choice picture

```html
<p class="same">The same in all three: three customers, a crossing of {{ get("day.tide.low_seconds") }} seconds.</p>
<div class="row">
  <div class="cluster" label="Q1" mark="proposed"><h2>A · paid on landing</h2>
    <div class="stack">
      <div class="part"><h3>Boarding</h3><p>0 coins</p></div>
      <div class="part"><h3>Landing</h3><p><span class="differs">9 coins</span></p></div>
    </div></div>
  <div class="cluster" label="Q2" mark="proposed"><h2>B · paid on boarding</h2> ... </div>
</div>
```

Each option is a `cluster` with a label and the mark `proposed`; inside it, `part` is a plain box with no label and no mark, the same parts in the same order in every option.
`differs`, on a `span` or a table's `tr`, marks what is not the same as in the other options, and nothing else is coloured; `same` is the line of what does not change.
A supplied picture that stands in for art is wrapped as `<span class="temp" data-note="temporary">{{ art("<its path>", 3) }}</span>`, the note in the page's language, and kept in the tool folder.
A tool folder whose `style.css` was written before these classes existed takes them from the helper's stylesheet (`part`, `differs`, `same`, `temp`, and a `cluster` inside a `row`).

## Numbers from the data

`{{ expression }}` is a Python expression over the game's data, filled everywhere in the page: the header, the boxes, an arrow's words.
Each name under `"data"` is a value: a `.json` file as it parses, a `.csv` file as a list of rows by column name with every value a string (`int(row["cost"])`), a `.toml`, `.ini` or `.cfg` file as its tables, a folder as its files by name.

| | |
|---|---|
| `get("day.tide.low_seconds")` | An entry by dots; the build stops, naming the page, the line and the entry, where the data has none |
| `creatures["crab"]["coins"]`, `len(creatures)`, `max(int(t["cost"]) for t in tools)` | Any Python expression, for a count, a largest, a sum |
| `holds(condition, "the sentence")` | Wraps a claim in words that the numbers could one day contradict ("the fastest is worth the most"): once it is false, the build stops and quotes it |
| `wanted("day.bucket.slots", 8)` | On a line of its own in a built box: draws "decided: 8" while the data says otherwise, and once the data agrees draws nothing and has the build print a note to take it out (a CSV's "3" and a page's 3 agree) |
| `drawn_from`, `drawn_on` | The commit the data was read at, followed by "data changed since" where a data file differs from it, and the day; the foot prints both |

Write a sentence so that it stays true when the number moves: "Holds {{ get("day.bucket.slots") }} creatures".
When a build stops, the box is rewritten to fit the data; deleting the expression only hides the change.

### Loops

```html
<div class="grid" style="--per-row: 3">
{% for key, c in creatures.items() %}
  <div class="member" label="{{ label("K", key) }}" mark="built">
    {{ art("assets/creatures/%s.png" % key, 6, missing="not drawn yet") }}
    <h3>{{ c["name"] }}</h3>
    <table class="facts"><tr><td>Worth</td><td class="big">{{ c["coins"] }} coins</td></tr></table>
  </div>
{% end %}
</div>
```

`{% for ... in ... %}` to `{% end %}` repeats its lines for each item.
`label("K", key)` gives the member its label from the ledger: the label it had at the last draw, or the next free number of the letter, written to the ledger with the key.
A system's members are always drawn this way, so that a member added to the game is in the picture at the next draw.
Loops nest: a member's own list (its drops, its upgrades) is a loop inside the member's.
A letter a loop uses is the loop's own, and a box typed by hand on the same picture (the box around the members, a note beside them) takes another: the loop numbers its members after every label of its letter that is typed in a page.

### The game's own reader

Where the data is in a format the helper does not read, or a fact sits in a script or a scene, `reader.py` beside `pictures.json` reads it: `def read(root)` takes the repository's root and returns a dictionary whose names join the data's.
It reads files and runs nothing of the game.
Where expressions repeat (a price with its sign, a duration in minutes, a member's whole box), `helpers.py` gives them a name: `def helpers(data)` returns a dictionary of functions and values that every page's expressions can use.

## The game's art

| | |
|---|---|
| `{{ art("assets/creatures/crab.png", 6) }}` | An image file, by its path from the repository's root, at a whole-number scale, its pixels kept sharp |
| `{{ cut("assets/creatures/sheet.png", 32, 0, 16, 16, 6) }}` | One frame of a sheet: x, y, width and height in the sheet's pixels, then the scale |
| `{{ art("assets/creatures/%s.png" % key, 6, missing="not drawn yet") }}` | The same in a loop: where the file is absent, an empty frame with those words and no stop |
| `{{ no_art("octopus", "no art and no data yet") }}` | An empty frame for a thing the game has no art for at all |

- Only the game's own art is shown, as its build shows it.
  Nothing is drawn or generated to fill in for art the game lacks: the empty frame tells the reader what is still to be made.
  A path with no file stops the build unless `missing=` says why the file may be absent.
- A frame's rectangle says where the art sits in its file, not what the game's rules are: it is written by hand unless the data holds it, and is no entry for the README's list.
- Pixel art is scaled by whole numbers.
  A scale that makes a sprite about a hundred pixels tall reads well beside the text.
- Art the engine keeps to itself (a packed atlas, a shape its code draws) has to become files first: a small script, run by the engine without a window, saves each image the pictures need into the output folder, the pages name them there, and the README's draw command runs it before the draw.
- Art the team has accepted and the game does not load yet lives in the tool folder until it does, in a box marked decided.

## Arrows

After a line `arrows:`, one arrow a line, by label.
No coordinates are written: the builder places each arrow once the browser has laid the boxes out.

| | |
|---|---|
| `D1 -> D2` | From one box to another: sideways between boxes of one row, over the row where a box stands between them, and from the bottom of one to the top of the other between rows |
| `D3 ..> D1 : next tide` | Dashed, for what happens sometimes, with a few words; words longer than their arrow are set above the space between two neighbours, or beside an arrow that runs between rows |
| `D4.bottom -> D7.left` | The sides named (`top`, `bottom`, `left`, `right`, one or both), where the way the builder picks crosses something |

A flow reads left to right, then top to bottom.
An arrow that has to cross the picture is a sign that two boxes should sit closer.

## The draw

`draw` builds every page, then shoots the ones named with the browser's own headless screenshot, at the width `pictures.json` gives and at the page's full height ([headless.md](/docs/browser/headless.md) has the flags and what a host does differently).
It shoots a window 200 CSS pixels taller than the page and cuts the PNG back to the page's rows, since the last rows of such a shot cannot be trusted (headless.md "PDF").
It prints the counts by mark for each picture and for the set.

- **The build stops**, naming the page and the place, on: an entry the data lacks; a `holds` that fails; an unknown mark; a box with a label and no mark, a mark and no label, or neither; a label on two boxes; a label of the ledger that is on no page and not retired; a retired label on a box; art named at a path with no file.
  To retire a label, write `retired` in the mark column of its line in `labels.tsv`.
- **Findings** are printed under a picture's path, read back from the page as the browser laid it out: `spill D4` (text beyond its box), `overlap D4 D5`, `arrow crosses D2`, `arrow words over D3`, `arrow names no box: D9`, `art not loaded: <path>`.
  Each is fixed in the page: fewer words, fewer boxes to a row, a wider gap, a box moved, an arrow given its sides.
  The picture is drawn again until it prints none.
- **Then look.**
  Open the PNG at full size, and the copy `--small` writes to `small/` in the output folder, a third as wide, which is about how a chat shows a picture.
  What cannot be read there is cut or split, never set smaller.
  An image reader may show a cached copy of a file rewritten at the same path: copy it under a new name before looking ([rendering-html.md](/docs/browser/rendering-html.md) "Looking at a render").
- **Width**: 1440 CSS pixels at scale 2 by default.
  Four boxes to a row read at that width; six do not.
- Everything in the output folder is output: the PNGs and, beside each, the filled page it was shot from, which stands alone as a file.
  Git ignores the folder, and any commit draws it again.
  Where no browser is found, `check` still writes the filled pages for the user to open; nothing is shot and no finding is read.
- **Where the Chromium-family browser will not start** (the check's launch still times out after what [headless.md](/docs/browser/headless.md) says of a launch that hangs; seen after a browser update, 2026-12), `check` still builds the pages, and on macOS WebKit shoots them, a second way after Chromium:
  a short Swift program run with `swift <file>.swift` (`swift --version` answers where Xcode's command line tools are installed), kept beside the helper in the tool folder and named in the README's line on drawing, so that the repository draws again without the skill.
  - For each filled page of the output folder it loads the file in a `WKWebView` no window shows (`loadFileURL(_:allowingReadAccessTo:)`), sized to the picture's width (`width` of `pictures.json`, 1440 where the key is absent) by 1000 as the helper's own draw does;
    waits for the navigation to finish and then for the page's report, the `<meta name="picture-report">` its script adds on load, whose `content` is a JSON of `height` and `findings` (`evaluateJavaScript`, asked again until it is there); sizes the view to the width by that height; and writes `takeSnapshot(with:completionHandler:)` as the PNG.
    A page of another builder reports its height its own way.
  - The folder it may read is the repository's root, not the output folder: a filled page reaches the art, and a stylesheet where a builder links one, by paths outside the output folder, and with the narrower root it renders without them and nothing fails.
    Where the output folder or the art lies outside the repository, it is the nearest folder that holds the page and everything it links.
  - A snapshot takes the pixel density of the display it is made on: the PNG's pixel width is checked against the settings (the width times the scale, 2880 by default), and the snapshot's width is set until it matches.
    The small copy is the PNG made a third as wide by an image tool (`sips --resampleWidth` on macOS).
  - It prints each page's findings as `draw` does.
    The engine is WebKit, not Blink, and the program was not run on this helper's pages for the skill (2026-12): the first pictures are also read by eye for spill, overlap and crossing arrows, a set is drawn with one engine throughout, and the delivery and the README say which.
    Where neither shoots, `check` alone runs, as above.
- A draw that gives a new member its label says that `labels.tsv` changed: it is committed with the pages.

## What a builder does

Where Python cannot run, the same tool is a short program in the repository's own language.
It:

1. reads the data files the settings name into one tree;
2. repeats each loop for its items and replaces each expression with its value, stopping with the page and the expression where the data lacks an entry or a stated sentence no longer holds;
3. gives every element with a label and a mark its label, its mark's word and its mark's look, and stops on a box that lacks one of the two, on an unknown mark, and on a label used twice over the set;
4. keeps the ledger: a label is given once, a member of the data keeps its label by its key, and the build stops where a label vanished without being retired or a retired one came back;
5. wraps the boxes with the title, the question, a legend that counts the marks, the sources, the commit and the day;
6. draws the arrows from the boxes' places once the page is laid out;
7. shoots the page with a headless Chromium-family browser at a fixed width and the page's full height, which a script in the page reports for the builder to read from the browser's dump of the page ([headless.md](/docs/browser/headless.md) "The bare browser with --dump-dom"), in a window taller than the page, the PNG then cut to the page's rows;
8. reads back, the same way, the boxes whose text spills, the boxes that overlap, the arrows that cross a box, and the images that did not load.
