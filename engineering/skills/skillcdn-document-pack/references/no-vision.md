# A model that takes no pictures

Read before the survey when the model the agent runs on takes no pictures, or when nothing says whether it does.
Where SKILL.md, conversion.md or pdf.md say to open, look at, describe or transcribe a picture, a scan or a PDF, this page says what is done instead.
The pack is made all the same, checked and delivered: every figure is kept under an alternative text that names its page alone, every scanned page stays in its original, and the delivery names both for a later run with a model that sees.
A model that takes pictures skips the page, except "The later run" when it finishes a pack left so.

## Whether the model takes pictures

Settled before the first picture, rendered page, scan or PDF is opened, from what is read now and not from what the model holds of itself:

- the user's word, or what the session's own instructions say of the model;
- the model's entry in the listing of whoever serves it, by the id the session names: a router's list gives the inputs each model takes (at OpenRouter, `architecture.input_modalities` of each entry of `https://openrouter.ai/api/v1/models`, where a quarter of the models took text alone; read 2026-12);
- the model's documentation.

Where none of them says, the model is taken as one that takes none.
The first message says in one line which it is and by what, and the user's word changes it.

A picture is never opened to find out.
A model server may refuse the whole request that carries a picture to a model that takes none, and the agent's product then ends the session, with its work: in Claude Code on a router's text-only model, four sessions of four ended at the first picture opened, whatever it was opened for, and the model held that it saw (a fork's report, 2026-12).
So the model's own impression settles nothing, nor does a tool that reads images being at hand.

## What is read in place of a picture

The agent's file-reading tool opens no image (a figure, a rendered page, a scan, a photograph) and no PDF, which a product may hand to the model as pictures of its pages.
Programs read them: a converter and the skill's scripts read the PDF and write text, and a copy moves bytes.
None of that reaches the model.

A page is looked at as text:

- before anything is converted, its text layer printed by a program (`python -c "import pdfplumber, sys; print(pdfplumber.open(sys.argv[1]).pages[int(sys.argv[2]) - 1].extract_text())" <pdf> <page>`), and `pdf_survey.py <pdf> --lines` or `--json` for where the short lines and the heading candidates stand;
- while the profile is written, `pdf_convert.py <pdf> --profile <profile> --headings`, for what each heading rule catches;
- once converted, the page's Markdown, with under each figure its caption and the line "*Figure words, page N of the original:*", which holds the words inside the figure in reading order.

The pages the survey lists to look at are looked at so, and what looks secret or personal is noted from the same text.
A scanned source is not leafed through in phase 1: the survey says which pages are scans, a source that is scans alone becomes one file, and the profile's `scan_headings` stay empty.
A scanned page inside a source stands where it falls, under the heading before it, which may not be its own: its line names the page, and the delivery says that its place was not seen.
A heading the page check names as missing may stand inside a figure's region: its words are then in that figure's line of words, and it is typed above the figure by hand.

## Figures and scanned pages

`python pdf_convert.py <pdf> --profile <profile> --out <set> --unseen` writes what stands in for the words nobody could write.
Every conversion on this route takes the flag, the run that records and a new edition's too; without it a scanned page is rendered and its file asks for the render to be read.

- A figure with no alternative text gets one that names its page alone, `Figure on page N of the original`, or its Korean form in a Korean document.
  Its caption and its line of words stand under it as always.
  A later conversion carries the placeholder as any alternative text, and it is gone once someone who sees the picture writes over it.
- A scanned page with no transcription gets the line "*Page N of the original is a scanned image, not transcribed here.*" in place of the transcription line, and no render of it is left in `.convert/`.

Nothing is written of what a figure shows: not from its caption, not from the words inside it, since a description says what is visible (hard rule 1).
A region the converter took for a figure stays a figure, since whether it is one cannot be told unseen.

For another format, the same by hand.
Each image the converter extracts is kept, since which one is decoration cannot be told unseen; one whose same bytes recur on every page or slide is furniture, and is dropped.
A kept image's alternative text names where it stands, in the form `Figure under "<heading>" of the original`, by which a later run finds it, and the agent lists these for the delivery itself, since the page check reads PDFs alone.
A source that is pictures alone (a folder of scans) is kept in `sources/` and named in the delivery as not converted.

The checks, with the placeholders in place:

- `npx @skillcdn/cli@latest check` passes: it reports a picture without any words, and a placeholder is words (skillcdn 0.7.1, checked 2026-12).
- `pdf_check.py` names the figures not described and the scanned pages not transcribed, in its report and under `figures_not_described` and `scans_not_transcribed` of `--json`.
  The two lists fail nothing of their own.
  A scanned page left untranscribed is still a page under the threshold, and the check exits 1 until it is in the profile's `accept_loss`, with the reason the report gives (`scanned, not transcribed: no model that takes pictures`), on the user's word.

That word is asked once, at the layout checkpoint, as a line of its message: "<n> pages of <source> are scans, and <n> figures are pictures.
This model takes no pictures, so the scans' text will stay in the original alone and the figures will be kept without a description, until a run with a model that takes pictures finishes both.
OK?"
Where most of a source is scans, little of it will be found by a search, and the line says so, since the user may rather wait for such a model.

## The delivery

The delivery names how many figures are not described and how many scanned pages are not transcribed, by file and page as `pdf_check.py --json` lists them, and that a run with a model that takes pictures finishes them.

## The later run

A model that takes pictures finishes a pack whose page check names figures not described or scanned pages not transcribed.
The product's rules below are removed first, on the user's word, since they would refuse it the pictures it is there to look at.
Then the same conversion without `--unseen`: each untranscribed page is rendered and gets its transcription line (in a file mended by hand, in its fresh conversion under `.convert/<stem>/fresh/`, merged by hand), and each placeholder is looked at and written over, with the caption paragraph a figure that carries meaning gets.
Then as pdf.md "The profile and the conversion" says: the conversion that records them, the page check, where each transcribed page's `accept_loss` reason is rewritten, and phases 4 to 6 for what changed.

## The product's own rule, where it has one

A rule written in a skill alone did not keep a text-only model from opening a picture: two sessions of two ended so (a fork's report, 2026-12).
Where the agent's product can refuse a file to the model by its name, that holds.

In Claude Code (2.1, checked 2026-12), deny rules in `.claude/settings.local.json` of the folder the session starts in, or in its `.claude/settings.json`, each extension in both cases, with any other picture format the sources hold:

```json
{
  "permissions": {
    "deny": [
      "Read(**/*.png)", "Read(**/*.jpg)", "Read(**/*.jpeg)", "Read(**/*.gif)", "Read(**/*.webp)", "Read(**/*.bmp)", "Read(**/*.pdf)",
      "Read(**/*.PNG)", "Read(**/*.JPG)", "Read(**/*.JPEG)", "Read(**/*.GIF)", "Read(**/*.WEBP)", "Read(**/*.BMP)", "Read(**/*.PDF)"
    ]
  }
}
```

A read of such a file is then refused at the client (`File is in a directory that is denied by your permission settings.`), and the session goes on.
With the rules in place, six sessions of six finished the pack, on a text-only model and on one that sees, with no picture sent (a fork's report, 2026-12).

- **The settings are the person's.**
  They are in place before the session that makes the pack: whoever sets an agent up on a model that takes no pictures puts them there, since a model that takes itself for one that sees may never reach this page.
  Where they are missing, the first message asks, one question more than SKILL.md's three: "May I add rules to this folder's Claude Code settings that keep picture files and PDFs from being opened by mistake?
  A picture opened on this model can end the session."
  On a yes the agent writes them, merged into a file that is there.
  A session with nobody to allow the write is refused it; the person is then handed the rules to add, and the run rests on this page's words.
  Whether a session already running takes up rules written during it was not seen.
- **The file is no part of the pack.**
  It stays out of the commit, named as left in the tree.
  A publish sends hidden folders: where the pack is published from a folder, the session starts in the folder above it, or the file is taken out before the publish.
- **The same rules refuse a shell command that reads those files** (`cp`, `cat`), and let a program run that is given one.
  The scripts read the PDFs so, and the originals are copied into `sources/` by a program that moves bytes and prints nothing: `python -c "import os, shutil, sys; os.makedirs(os.path.dirname(sys.argv[2]), exist_ok=True); shutil.copy2(sys.argv[1], sys.argv[2])" <file> <set>/sources/<name>`, the name as conversion.md "The originals" gives it.
  The rules are there to keep pictures out of what the model is sent, and a copy sends it nothing.
  This holds for the rules this page gives and no others: a rule the person or their organization set for a reason of their own is left as it is, and what it stops is reported.

Another product's setting is found in its documentation.
Where it has none, the route rests on this page's words alone, and the first message says that a picture opened by mistake may end the session.
