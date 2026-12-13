# The tool folder's README, with placeholders

The README written in phase 4, in the repository's language. Angle brackets are placeholders. Its reader is whoever draws the pictures next, a person or an agent, with no other page at hand.

```markdown
# <The game>: the design in pictures

<The game>'s design as <n> pictures, with what is already in the game told apart from what is not. To correct anything, say the label in the corner of its box (`<D4>`, `<K11>`) and what it should say.

| Mark | Means |
|---|---|
| <built> | In the game today. Its numbers come from `<the data folder>` at every draw; nobody writes them here |
| <decided> | <Who decides> said so; not in the game yet |
| <open> | Nobody has answered this |
| <proposed> | A suggestion; it waits for a yes or a no from <who decides> |

## Pictures

| Page | Answers | Letter | Reads |
|---|---|---|---|
| `<1-one-day>` | <What does the player do in one day, in order?> | <D> | <the data file> |
| `<4-creatures>` | <What lives in the pool, and what is each worth?> | <K> | <the data file>, <the art folder> |

## Drawing them

    <python tools/design-pictures/pictures.py draw tools/design-pictures --small>
    <python tools/design-pictures/pictures.py draw tools/design-pictures 1-one-day>
    <python tools/design-pictures/pictures.py check tools/design-pictures>

The first draws everything into `<out/design-pictures>/`, with a third-width copy of each under `small/`; the second draws one picture; the third only builds, needs no browser, and <runs in the repository's check | is run by hand>. It needs Python 3 and a Chrome, Chromium or Edge (`BROWSER=<path>` picks one)<; before a draw, <the engine's export command> writes the art the engine packs>. The output folder is not committed.

After a draw: fix whatever it stopped on or reported, then open each PNG and its small copy and read them.

## Changing a box

1. Find it: `<python tools/design-pictures/pictures.py labels tools/design-pictures>` lists every label with its page, and the page has it as `label="<D4>"`. A member drawn by a loop has no line of its own: the list shows its key in the data, and its box is the loop's.
2. Change its words or its `mark`, and for a <decided> box bring the comment beside it up to date (who, when, where).
3. Draw its picture and look at it.

- A <built> box shows the data. To say it should be different, add `{{ wanted("<the entry>", <the value>) }}` on a line of its own; changing the game is a separate task, and the draw says when the line can go.
- A new box takes the next free number of its letter (`labels` lists what is taken). To remove a box, delete it and write `retired` in the mark column of its line in `labels.tsv`. A label is never passed on to another box: older messages still point at it.
- New data: draw. A new member gets its box and its label by itself; commit `labels.tsv` when a draw says it changed.

## Written by hand

Facts of the game that no data file holds, so a draw does not bring them up to date:

| Label | Fact | Read in | On |
|---|---|---|---|
| <D6> | <the day's length, a constant in a script> | <the script's path> | <YYYY-MM-DD> |

<None: every number shown comes from the data.>

## In this folder

`pictures.json` settings · `pages/` one page a picture · `style.css` the look · `labels.tsv` the ledger of labels · <`reader.py` reads <what> · `helpers.py` names <what> ·> `pictures.py` the builder · this file.
```
