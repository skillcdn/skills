# PDF: the scripts, and the page check

Read before the survey of a PDF source; phases 3 and 5 come back to it. The skill's [`scripts/`](../scripts/) folder holds the help for PDFs: `pdf_survey.py`, `pdf_convert.py`, `pdf_figures.py`, `fixed_width_text.py`, `pdf_check.py`, and `pdfpack_common.py`, which the others import. They need Python 3.9 or newer with pdfplumber (MIT), and pypdfium2 to render pictures, and read only the PDF and the files named. Copy the folder outside the repository byte for byte: from a connection, save the JSON of `npx @skillcdn/cli@latest file gh/skillcdn/skills engineering/skills/skillcdn-document-pack/scripts/<file> --json --limit 100000` for each of the six and write its `content` as UTF-8 with its line ends as they are; a file typed out from a read loses its escapes. Then read each script's `--help` before its first run. The survey reads the PDFs where they are; the conversion and the check run on the copies in `sources/`, made in phase 3, so that `source` names those. Where they cannot run, the same steps are done with what the machine has, and the checks by hand.

The agent judges what is a heading and where a file splits, and the user which loss of text stays. The scripts carry those decisions, so the same document gives the same pack on every run.

## Survey

`python pdf_survey.py <pdf>...` prints each document's shape as counts, never its text, so its output may go to someone who may not read the document. It gives the pages, the bookmarks, each numbering scheme at the start of lines with how many follow in order and where the order breaks, sizes and fonts, fixed-width lines, contents pages, two-column pages, figures drawn with lines, ruled tables, scans, captions and running lines. It ends with a verdict on the heading levels and a list of pages to look at. The inventory takes the verdict, and the agent looks only at the listed pages, the scans first. It counts the words under each chapter, for where a long one is made a folder. `--json` gives the same as data, the positions of the heading candidates with it, and `--lines` lists the short lines by left edge, size, font and weight, with examples, where headings without numbers, terms and field names are found.

## The profile and the conversion

`python pdf_convert.py <pdf> --init` prints a starting profile from the survey. Save it as `<set>/.convert/<stem>.profile.json`, making the folder, and correct it against the pages the survey listed:

- the heading rules by level: a number pattern, a size, a weight, a position, tried with `--profile <profile> --headings`, which prints the lines each rule catches and the files the cut makes and writes nothing;
- the running lines to drop, bound to the margins;
- the pages to drop and the contents pages;
- the level at which files split, and in `splits` a chapter too long for one file made a folder of its sections (`{"pattern": "^3\\.\\s", "folder": "specification", "split_level": 2}`), whose map, `README.md`, the agent writes, as the converter does not;
- the file names the layout plan gave (`name`, and `name` in a split rule), since a name changed by hand is undone by the next conversion, and a `title_prefix` where a chapter's heading alone would not say what it belongs to;
- whether only fixed-width blocks drawn with characters are fenced (`drawn_only`), for a document whose body is set in a fixed-width font;
- the headings a scanned page starts with (`scan_headings`), which the converter cannot read, and the `language` of the lines it writes where the text does not show it.

Then `python pdf_convert.py <pdf> --profile <profile> --out <set>` writes the files, with front-matter and an empty description that phase 4 fills. It also writes the figures into `images/` and the record `.convert/<stem>.json`. A scanned page is rendered under `.convert/<stem>/pages/` and marked where its transcription goes. The profile and the record stay with the pack: they are hidden and not served, and a new edition is converted by the same decisions. The rest of `.convert/<stem>/` is scratch: `--clean` deletes it once its work is done, before the commit or the publish, which sends hidden folders too.

Converting again keeps what was done by hand:

- a file whose body is as the record has it is overwritten, its description, a title edited by hand and any key added to its front-matter kept;
- a file whose body was mended by hand is kept, and its new conversion goes to `.convert/<stem>/fresh/`, to be merged by hand: the new edition's text with the mends kept;
- a figure whose picture did not change keeps its alternative text and what stands between its image link and its line of words;
- a scanned page whose image did not change keeps its transcription, headings typed in it included.

Two-column pages, ruled tables with merged cells, tables without rules, and mathematics are where conversion goes wrong. Read those pages against the original, and leave an equation as the note "Keeping the structure" in conversion.md says.

## Figures drawn with lines

A figure drawn with lines, curves and text, such as a block diagram, a flow or a bit layout, is no image inside the PDF. An image extractor gives nothing for it and does not say so. The converter finds such regions and renders each to a picture. `python pdf_figures.py <pdf> --out <dir>` does the same alone, and `--page N` renders a whole page for the vision model.

Under each figure stand its caption and the words inside it, in reading order, so that a search finds them and a model without vision reads what the figure says. Then the agent:

- looks at each picture;
- writes its alternative text and, where the figure carries meaning, what it shows ("Figures and images" in conversion.md), between the image link and the line "*Figure words, page N …*", where a new conversion keeps it;
- drops a region that is no figure.

## Fixed-width text

`fixed_width_text.py` writes each line set in a fixed-width font with every word at its column, from the positions of its characters; the converter uses it, and the page check sorts every such line as kept, with its indentation lost, outside a fence, with its spaces folded, or missing. On synthetic PDFs that place each word by position, the common extractors kept the columns of a quarter of the Latin lines and an eighth of the Hangul ones, and the script all of them (checked 2026-12).

## The page check

`python pdf_check.py <pdf> <set> --profile <profile>` measures, page by page, the share of the words found in the files whose `source` names the PDF, by runs of five words, so a lost paragraph shows even where its words recur elsewhere; and each caption against an image or a code fence, the bookmarks against the headings, and the fixed-width lines. A page under 90% is listed with the reasons the check can see: a scan, a figure, a contents page, running lines alone. What is explained goes into the profile's `accept_loss` with its reason and is not asked again: a contents page or running lines at once, a scanned page once its transcription is written, a loss of text left unmended only on the user's word, or on a go-ahead as a loss the delivery reports. The check exits 1 while a loss is unexplained.
