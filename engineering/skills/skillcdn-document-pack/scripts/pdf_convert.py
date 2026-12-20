#!/usr/bin/env python3
"""Convert one PDF to Markdown files by a profile the agent writes, the same way every run.

    python pdf_convert.py <pdf> --init > <set dir>/.convert/<stem>.profile.json   a starter profile
    python pdf_convert.py <pdf> --profile <set dir>/.convert/<stem>.profile.json --out <set dir>
    python pdf_convert.py <pdf> --profile <profile> --out <set dir> --unseen      for an agent whose
                                                    model takes no pictures (see "How it decides")
    python pdf_convert.py <pdf> --out <set dir> --clean     remove the scratch .convert/<stem>/
    python pdf_convert.py <pdf> --profile <profile> --headings      the lines each heading rule
                                                    catches, the files the cut makes; writes nothing

The profile (JSON; keys starting with _ are notes and ignored):

    source        the PDF as a path from the set dir: "sources/x.pdf"; a file in a folder gets
                  it with ../ before it, so it names the PDF from where the file is
    title         the document's title
    name          the name of the file that holds what comes before the first heading that
                  starts a file (with split_level 0, the whole document): "guide" or "guide.md";
                  without it, the title's slug, or the PDF's name when the slug is empty. A named
                  file takes no number.
    title_prefix  written before the heading in the title of each file a heading starts:
                  "RFC 791: " gives "RFC 791: 1. INTRODUCTION"
    language      the language of the lines the converter writes (a figure's last line, a
                  scanned page's transcription line): "en" or "ko"; without it, ko when the text
                  is mostly Hangul
    drop_pages    pages left out: "1, 40-42"
    toc_pages     contents pages, left out the same way
    drop_lines    a line matching one is left out (running headers, footers, page numbers): a
                  regex, or {"pattern": regex, "where": "margin"} to match only in the top 15%
                  or the bottom 20% of the page ("top", "bottom", "anywhere" also)
    headings      in order, the first that matches wins: {"level": 1, "pattern": "^제\\\\d+장",
                  "min_size": 15, "max_size": 17, "font": "(?i)bold", "min_x0": 0, "max_x0": 80};
                  only level and pattern are needed. Sizes and x0 (the line's left edge) are in
                  points, as pdf_survey.py --json gives them; "pages": "1" holds a rule to pages.
                  Try them with --headings before converting.
    scan_headings headings a scanned page starts with, which the converter cannot read:
                  [{"page": 6, "level": 1, "text": "제4장 점검"}]; each stands above the page's
                  transcription line, and starts a file as a heading of its level does
    split_level   headings of this level or above start a new file NNN-<slug>.md; 0: one file.
                  An empty slug (a heading in Hangul without a number) gives the PDF's name.
    splits        rules for the files a heading starts, the first whose pattern matches wins:
                  {"pattern": "^3\\\\.\\\\s", "name": "specification"} names that heading's file,
                  which then takes no number; {"pattern": "^3\\\\.\\\\s", "folder":
                  "specification", "split_level": 2} makes its chapter a folder, cut at the
                  headings of level 2 or above into files NNN-<slug>.md numbered from 001, until a
                  heading of the chapter's level. Each file of the folder is named and titled by
                  the first heading it holds, with the chapter's heading at its top as a parent;
                  text under the chapter's heading before its first section is a file of the
                  chapter's own. A "name" rule names a file in the folder too. The converter does
                  not write the folder's map: the folder needs a README.md map, written by the
                  agent. A folder takes one of the top level's numbers, which the names of the
                  top level's files then skip.
    fixed_width   {"mono_font": [regex...], "by_width": true, "drawn_only": false}; drawn_only
                  when the body itself is fixed-width: fence only the drawn paragraphs
    figures       {"on": true, "dpi": 150}
    tables        true: tables drawn with rules become Markdown tables
    accept_loss   [{"pages": "6", "reason": "scan, read by vision"}], read by pdf_check.py

Where things live in the set dir (<stem> is the PDF's name without .pdf):

    *.md, images/                 the pack: Markdown with front-matter title, description ""
                                  (for the agent to write) and source, a split file starting
                                  with its parent headings; images/ holds the figures only
    .convert/<stem>.json          the record (sha256 of each file's body, after its front-matter,
                                  and of each scanned page's render): keep it with the pack
                                  (hidden files are not served)
    .convert/<stem>.profile.json  the profile, best kept here, with the pack
    .convert/<stem>/              scratch: fresh/ (the new conversion of a touched file), pages/
                                  (scanned pages rendered to read by vision), render/ (images
                                  while they are made); delete it (--clean) once its work is
                                  done, and before a commit or a publish, which sends hidden
                                  folders. A run removes what of it is left empty.

How it decides:

- Lines are read per column (a two-column page is read left column, then right; rows of
  fixed-width text with a gap in them are no sign of columns, as a table drawn with characters
  has them) and joined into paragraphs; a paragraph ends at a wider gap, a change of size, a
  list marker or numbering at the line start, or a short line that ends a sentence. Over a page
  or a column it goes on only mid-sentence, from a line near its column's full width, and not
  over a page between (a blank one). A word hyphenated at a line end is joined when the joined
  word is found elsewhere in the document, or neither part is a word of it.
- Lines in a fixed-width font are fenced as fixed_width_text.py writes them; tables drawn with
  rules become Markdown tables; a figure becomes its image, caption and words. The text of
  tables and figures is left out of the paragraphs.
- Re-running keeps hand edits. A file whose body (all after its front-matter) is as the record
  has it is overwritten by the new conversion, keeping the description and any key added to its
  front-matter, and its title when that is not the one the converter wrote last (a title edited
  by hand; the record holds the converter's). A file whose body was edited by hand is touched:
  it is kept as it is, and its new conversion goes to .convert/<stem>/fresh/, to be merged by
  hand: the new edition's text, with the hand edits kept. A file the record lists that is no
  longer produced is removed when its body is untouched, and kept and named when not. The
  words written for a figure and under a transcription line are in the body too: the record
  has them from the next run on, which finds those files as it would write them and counts
  them unchanged. So run once more after writing them; a new edition converted before that
  run finds those files touched.
- Headings without numbers: pdf_survey.py <pdf> --lines lists the short lines by left edge,
  size and font, with examples; write rules from them, then try them with --headings. --init
  names both when short lines that stand apart from the body are caught by no rule it proposes.
- A figure is written as its image link, its caption, and the line "*Figure words, page N of
  the original:* ..." (or "*Figure, page N of the original.*"; in Korean "*그림 속 글자, 원본
  N쪽:* ..." and "*그림, 원본 N쪽.*"; both forms are read in either). What stands between
  the image link and that line is the figure's own text: the caption, and a paragraph on what
  the figure shows written there. It and the alt text are carried to the new conversion while
  the image renders the same (its sha256); text written after that line is not. A picture
  deleted by hand with every link to it is not written again while it renders the same; the
  file its lines were deleted from is touched.
- A scanned page (no text, an image over half the page) gets no image in the pack: the original
  in sources/ is its image. It is rendered to .convert/<stem>/pages/<stem>-pageNNN.png, and the
  Markdown gets the line "*Transcribed from the image of page N of the original.*" (in Korean
  "*원본 N쪽의 이미지에서 옮겨 적은 글.*") and a comment where its text goes. The text written
  under that line, headings written there included, up to an image link, such a line, a
  heading the converter writes itself or the block it writes next, is carried to the next run
  when the page renders the same
  (its sha256 in the record); its render is then removed. A heading the page starts with (a
  chapter) goes in scan_headings, so that it stands above the line, in the file it starts; a
  first line under the line that repeats it is left out.
- --unseen, for an agent whose model takes no pictures, so that it never has to open one. A
  figure with no alternative text gets one that names its page alone ("Figure on page N of the
  original", or its Korean form in a Korean document), which the next conversion carries as
  any alternative text until someone who sees the picture writes over it. A scanned page with
  no transcription gets the line "*Page N of the original is a scanned image, not transcribed
  here.*" in place of the transcription line; the page is still rendered, for the sha256 a
  later transcription is carried by, and the render removed. The summary and pdf_check.py
  name both, so that a later run with a model that sees finds them: converted again without
  --unseen, an untranscribed page is rendered and gets its transcription line (in a file
  mended by hand, in its fresh conversion), and a placeholder stays until it is written over.
  Every conversion of a set made so takes --unseen until that run.
- --init proposes: running lines as margin-bound drop_lines; heading rules from the survey,
  numbered so that a file's title is its only level 1 (with split_level 0 the document's title,
  from the largest text of page 1, held to page 1, and the chapters at level 2); a title from the
  PDF's metadata only when the first pages show it; the language.

Exit 0, or 2 on a usage error (a profile that does not parse, a bad regex). Needs pdfplumber
(MIT), and pypdfium2 (Apache/BSD) for the images. Reads only the PDF, the profile and the set
dir; runs nothing from them.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import statistics
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fixed_width_text as fwt  # noqa: E402
import pdf_figures  # noqa: E402
import pdfpack_common as common  # noqa: E402

DEFAULTS = {"source": "", "title": "", "name": "", "title_prefix": "", "language": "", "drop_pages": "", "toc_pages": "", "drop_lines": [], "headings": [],
            "scan_headings": [], "split_level": 0, "splits": [],
            "fixed_width": {"mono_font": [], "by_width": True, "drawn_only": False}, "figures": {"on": True, "dpi": 150},
            "tables": True, "accept_loss": []}
LIST_START = re.compile(r"^([•·▪○●■□◦‣\-*–]\s|\d{1,3}[.)]\s|\(\d{1,3}\)|[가-하][.)]\s|\([가-하]\)|[\u2460-\u2473])")
SENTENCE_END = re.compile(r"[.!?:;。다요)]$")
CJK = re.compile("[\u3040-\u30ff\u4e00-\u9fff]")
SCHEME_SLUG = [(re.compile(r"^제\s*(\d+)\s*장"), "chapter-{}"), (re.compile(r"^제\s*(\d+)\s*절"), "section-{}"),
               (re.compile(r"^제\s*(\d+)\s*조"), "article-{}"), (re.compile(r"^부록\s*([A-Z0-9]+)"), "appendix-{}")]


class UsageError(Exception):
    pass


def load_profile(path: Path) -> dict:
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise UsageError(f"profile {path}: {e}")
    prof = {k: (dict(v, **raw.get(k, {})) if isinstance(v, dict) else raw.get(k, v)) for k, v in DEFAULTS.items()}
    try:
        prof["_drop"] = [(re.compile(d), "anywhere") if isinstance(d, str) else (re.compile(d["pattern"]), d.get("where", "anywhere")) for d in prof["drop_lines"]]
        prof["headings"] = compile_rules(prof["headings"])
        for h in prof["headings"]:
            int(h["level"])
        for r in prof["splits"]:
            r["_rx"] = re.compile(r["pattern"])
            int(r.get("split_level") or 0)
            folder = str(r.get("folder") or "").strip("/")
            if folder and (".." in folder.split("/") or "\\" in folder or folder.startswith(".")):
                raise ValueError(f"folder {folder!r}: a plain path inside the set")
            r["folder"] = folder
        if prof["language"] and prof["language"] not in common.LANGUAGES:
            raise ValueError(f"language {prof['language']!r}: one of {', '.join(common.LANGUAGES)}, or left out")
        prof["_scan_heads"] = {}
        for h in prof["scan_headings"]:
            prof["_scan_heads"].setdefault(int(h["page"]), []).append((int(h["level"]), str(h["text"]).strip()))
        prof["_mono"] = [fwt.MONO_FONT, *(re.compile(p, re.I) for p in prof["fixed_width"].get("mono_font", []))]
    except (re.error, KeyError, TypeError, ValueError) as e:
        raise UsageError(f"profile {path}: {e}")
    return prof


# --- reading -------------------------------------------------------------------------------------


def meta_title_of(pdf) -> str:
    title = str((pdf.metadata or {}).get("Title") or "").strip()
    return "" if re.match(r"(?i)^(untitled|microsoft (word|powerpoint)|document\d*$)", title) else title


def read_pdf(pdf_path: Path, prof: dict, skip: set[int]) -> tuple[list[dict], dict]:
    """Every kept page: its lines (fixed-width marked), tables, figures, regions; and counts."""
    import pdfplumber

    measures: dict = {}
    pages: list[dict] = []
    dropped = rotated = 0
    mono_name = lambda name: any(p.search(name) for p in prof["_mono"])  # noqa: E731
    with pdfplumber.open(str(pdf_path)) as pdf:
        rep = pdf_figures.repeated_objects(pdf)
        total = len(pdf.pages)
        meta_title = meta_title_of(pdf)
        for i, whole in enumerate(pdf.pages):
            n = i + 1
            if n in skip:
                whole.close()
                continue
            page = common.upright(whole)
            rotated += len(whole.chars) - len(page.chars)
            rec = {"page": n, "scan": pdf_figures.is_scan(page), "lines": [], "tables": [], "figures": [], "regions": [tuple(float(v) for v in page.bbox)]}
            if not rec["scan"]:
                ruled = pdf_figures.ruled_tables(page)
                tb = [t["bbox"] for t in ruled]
                if prof["tables"]:
                    rec["tables"] = [t for t in ruled if t["rows"]]
                if prof["figures"].get("on", True):
                    rec["figures"] = pdf_figures.page_figures(whole, n, rep, tb, mono=mono_name)
                rec["regions"] = common.reading_regions(page, fwt.page_fixed_fonts(page, prof["_mono"], prof["fixed_width"].get("by_width", True)))
                cut = [t["bbox"] for t in rec["tables"]] + [f.bbox for f in rec["figures"]] + [f.caption_bbox for f in rec["figures"] if f.caption_bbox]
                for ri, region in enumerate(rec["regions"]):
                    view = common.region_view(page, rec["regions"], region)
                    for line in fwt.page_lines(view, n, measures, common.WORD_GAP):
                        if fwt.dropped(line.text, line.top - float(page.bbox[1]), float(page.height), prof["_drop"]):
                            dropped += 1
                            continue
                        lb = (line.x0, line.top, line.x1, line.bottom)
                        if any(pdf_figures.inside(lb, b, 1.0) for b in cut):
                            continue
                        line.region, line.col = ri, common.right_column(page, region)
                        rec["lines"].append(line)
            pages.append(rec)
            whole.close()
    measured = fwt.fixed_width_fonts(measures) if prof["fixed_width"].get("by_width", True) else []
    fwt.mark_fixed_width([p["lines"] for p in pages], measured, prof["_mono"])
    return pages, {"total": total, "dropped_lines": dropped, "meta_title": meta_title, "rotated": rotated}


# --- writing -------------------------------------------------------------------------------------


def heading_rule(line, prof: dict) -> int | None:
    """The index of the first heading rule that catches the line; None when none does."""
    font = max(line.fonts, key=line.fonts.get) if line.fonts else ""
    for i, h in enumerate(prof["headings"]):
        if not h["_rx"].search(line.text):
            continue
        if ("min_size" in h and line.size < float(h["min_size"])) or ("max_size" in h and line.size > float(h["max_size"])):
            continue
        if (h["_font"] and not h["_font"].search(font)) or ("max_x0" in h and line.x0 > float(h["max_x0"])) or ("min_x0" in h and line.x0 < float(h["min_x0"])):
            continue
        if h.get("_pages") is not None and line.page not in h["_pages"]:
            continue
        return i
    return None


def compile_rules(rules: list[dict]) -> list[dict]:
    """Heading rules as load_profile makes them, from copies."""
    out = []
    for h in rules:
        h = dict(h)
        h["_rx"] = re.compile(h["pattern"])
        h["_font"] = re.compile(h["font"]) if h.get("font") else None
        h["_pages"] = common.page_set(h["pages"], 10000) if h.get("pages") else None
        out.append(h)
    return out


def join_lines(lines: list[str], vocab: set[str]) -> str:
    out = lines[0].strip()
    for nxt in lines[1:]:
        nxt = nxt.strip()
        m = re.search(r"([^\W\d_]+)-$", out)
        if m and nxt[:1].isalpha() and nxt[:1].islower():
            first, second = m.group(1), re.match(r"[^\W\d_]+", nxt).group(0)
            joined = (first + second).lower()
            known = lambda w: w.lower() in vocab  # noqa: E731
            if joined in vocab or f"{first}-{second}".lower() in vocab or not (known(first) and known(second)):
                keep = f"{first}-{second}".lower() in vocab and joined not in vocab
                out = out[:-1] + ("-" if keep else "") + nxt
            else:
                out = out + nxt
            continue
        sep = "" if CJK.search(out[-1:]) and CJK.search(nxt[:1]) else " "
        out += sep + nxt
    return out


def line_gaps(lines) -> dict[float, float]:
    """The usual gap between two lines of a paragraph, by size: the median over the page's lines
    that follow one another in one region, fixed-width lines aside."""
    by: dict[float, list[float]] = {}
    for a, b in zip(lines, lines[1:]):
        if b.top > a.bottom and abs(a.size - b.size) < 0.6 and a.region == b.region and not (a.mono or b.mono):
            by.setdefault(round(a.size), []).append(b.top - a.bottom)
    return {k: statistics.median(v) for k, v in by.items()}


def vocabulary(pages: list[dict]) -> set[str]:
    """The words of the document, less the halves of words hyphenated at a line end."""
    out: set[str] = set()
    for p in pages:
        prev_cut = False
        for l in p["lines"]:
            words = re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", l.text)
            cut = l.text.rstrip().endswith("-")
            out.update(w.lower() for w in words[1 if prev_cut else 0:len(words) - (1 if cut else 0)])
            prev_cut = cut
    return out


def build_blocks(pages: list[dict], prof: dict, carry: dict, fig_dir: str) -> tuple[list[dict], dict]:
    """The document as blocks: heading, para, fixed, table, figure, scan; each with its page."""
    blocks, chains = fwt.make_blocks([p["lines"] for p in pages])
    if prof["fixed_width"].get("drawn_only"):
        blocks = fwt.drawn_only(blocks)
    first_of = {id(b.src[0]): b for b in blocks if b.src}
    in_block = {id(l) for b in blocks for l in b.src}
    vocab = vocabulary(pages)
    out: list[dict] = []
    counts = {"figures": 0, "fixed": 0, "tables": 0, "scans": 0}
    para: list = []
    edges: dict[tuple, tuple[float, float]] = {}  # (page, region) -> the left and right edges of its lines
    for p in pages:
        for line in p["lines"]:
            a, b = edges.get((p["page"], line.region), (line.x0, line.x1))
            edges[(p["page"], line.region)] = (min(a, line.x0), max(b, line.x1))

    def flush():
        if para:
            out.append({"kind": "para", "page": para[0].page, "text": join_lines([l.text for l in para], vocab)})
            para.clear()

    for p in pages:
        if p["scan"]:
            flush()
            for level, text in prof.get("_scan_heads", {}).get(p["page"], []):  # headings the page starts with, from the profile
                out.append({"kind": "heading", "page": p["page"], "level": level, "text": text, "_rule": "scan"})
            out.append({"kind": "scan", "page": p["page"]})
            counts["scans"] += 1
            continue
        items = []
        for line in p["lines"]:
            key = (line.region, line.top)
            if id(line) in first_of:
                items.append((key, "fixed", first_of[id(line)]))
            elif id(line) not in in_block:
                items.append((key, "line", line))
        for t in p["tables"]:
            items.append(((common.region_of(p["regions"], t["bbox"]), t["bbox"][1]), "table", t))
        for f in p["figures"]:
            items.append(((common.region_of(p["regions"], f.bbox), f.bbox[1]), "figure", f))
        items.sort(key=lambda it: it[0])
        gaps = line_gaps(p["lines"])
        right = {}
        for line in p["lines"]:
            right[line.region] = max(right.get(line.region, 0.0), line.x1)
        for _, kind, obj in items:
            if kind != "line":
                flush()
                if kind == "fixed":
                    lines = list(obj.lines)
                    while lines and not lines[-1].strip():
                        lines.pop()
                    out.append({"kind": "fixed", "page": obj.page, "lines": lines})
                    counts["fixed"] += 1
                elif kind == "table":
                    out.append({"kind": "table", "page": p["page"], "rows": obj["rows"]})
                    counts["tables"] += 1
                else:
                    out.append({"kind": "figure", "page": p["page"], "fig": obj})
                    counts["figures"] += 1
                continue
            rule = heading_rule(obj, prof)
            level = int(prof["headings"][rule]["level"]) if rule is not None else 0
            if level:
                flush()
                prev = out[-1] if out else None
                if prev and prev["kind"] == "heading" and prev["level"] == level and prev["page"] == obj.page and prev.get("_last") is not None \
                        and abs(prev["_last"].size - obj.size) < 0.3 and 0 <= obj.top - prev["_last"].bottom < 0.6 * obj.size and not SENTENCE_END.search(prev["text"]):
                    prev["text"] += " " + obj.text  # a heading set over two lines
                    prev["_last"] = obj
                    continue
                out.append({"kind": "heading", "page": obj.page, "level": level, "text": obj.text.strip(), "_last": obj, "_rule": rule, "x0": obj.x0, "size": obj.size})
                continue
            if para:
                last = para[-1]
                ends = SENTENCE_END.search(last.text.strip())
                if last.page != obj.page or last.region != obj.region:  # over a page or a column: goes on mid-sentence only
                    lo, hi = edges.get((last.page, last.region), (last.x0, last.x1))
                    short = last.x1 < hi - 0.3 * max(hi - lo, 1.0)  # well under its column's width: the paragraph ended
                    stop = ends or short or obj.page > last.page + 1 or abs(last.size - obj.size) >= 0.6
                else:
                    width = right.get(last.region, last.x1) - min(l.x0 for l in para if l.page == last.page)
                    # a short line ends a paragraph after a sentence; in fixed-width prose, a list item too
                    short = (last.x1 < right.get(last.region, last.x1) - 0.15 * max(width, 1.0) and ends) or (last.mono and last.x1 < right.get(last.region, last.x1) - 0.35 * max(width, 1.0))
                    gap = gaps.get(round(obj.size), 0.3 * obj.size)
                    stop = abs(last.size - obj.size) >= 0.6 or obj.top - last.bottom > max(1.6 * gap, gap + 2.5) or obj.top < last.top or short
                if not stop and common.caption(para[0].text) and obj.page == last.page:
                    stop = last.x1 < right.get(last.region, last.x1) - 0.15 * max(right.get(last.region, last.x1) - last.x0, 1.0)  # a caption ends at its short line
                if stop or LIST_START.match(obj.text) or common.caption(obj.text):
                    flush()
            para.append(obj)
    flush()
    return out, counts


def md_para(text: str) -> str:
    """A paragraph as it is written: one that would read as a heading, a quote or a table row is escaped."""
    return ("\\" + text) if text.startswith(("#", ">", "|")) else text


def md_table(rows: list[list]) -> str:
    cells = [[re.sub(r"\s+", " ", str(c or "")).replace("|", "\\|").strip() for c in r] for r in rows]
    width = max(len(r) for r in cells)
    cells = [r + [""] * (width - len(r)) for r in cells]
    return "\n".join(["| " + " | ".join(cells[0]) + " |", "|" + " --- |" * width] + ["| " + " | ".join(r) + " |" for r in cells[1:]])


def file_slug(text: str, fallback: str) -> str:
    for rx, form in SCHEME_SLUG:
        m = rx.match(text.strip())
        if m:
            return form.format(m.group(1).lower())
    return common.slug(text, fallback)


def cut_files(blocks: list[dict], prof: dict, stem: str) -> list[dict]:
    """The blocks cut into files: {"folder", "name", "title", "body", "parents"}, in order."""
    split = int(prof.get("split_level") or 0)
    base = common.slug(stem, "document")
    files: list[dict] = []
    path: dict[int, str] = {}
    cur, region, slot, used = None, None, 0, set()
    pending = None  # a folder's chapter heading, until what follows it names the folder's first file

    def new_file(folder: str, name: str, title: str, below: int = 99) -> dict:
        n, stem_name = 2, name[:-3]
        while f"{folder}/{name}" in used:
            name, n = f"{stem_name}-{n}.md", n + 1
        used.add(f"{folder}/{name}")
        f = {"folder": folder, "name": name, "title": title, "body": [], "parents": [(lv, path[lv]) for lv in sorted(path) if lv < below]}
        files.append(f)
        return f

    def given_name(rule: dict | None, given: str = "") -> str:
        given = given or (rule or {}).get("name") or ""
        return given if not given or given.endswith(".md") else given + ".md"

    def folder_file(head: dict, rule: dict | None, below: int = 99) -> dict:
        """A file of the folder, named and titled by the first heading it holds: a rule's name
        takes no number."""
        name = given_name(rule)
        if not name:
            region["n"] += 1
            name = f"{region['n']:03d}-{file_slug(head['text'], base)}.md"
        return new_file(region["folder"], name, prof["title_prefix"] + head["text"], below)

    def chapter_file() -> dict:
        """The folder's first file when text stands under the chapter's heading before its first
        section: the chapter's own, its heading at its top."""
        f = folder_file(pending, None, below=region["level"])
        f["body"].append(pending)
        return f

    for b in blocks:
        head = b["kind"] == "heading"
        if pending is not None and not (head and region["level"] < b["level"] <= region["split"]):
            cur, pending = chapter_file(), None
        if head:
            for lv in [k for k in path if k >= b["level"]]:
                del path[lv]
            empty = cur is not None and all(x["kind"] == "heading" for x in cur["body"])
            ended = region is not None and b["level"] <= region["level"]
            if ended:
                region = None
            rule = next((r for r in prof["splits"] if r["_rx"].search(b["text"])), None)
            title = prof["title_prefix"] + b["text"]
            if rule and rule["folder"] and region is None:  # a chapter as a folder of its sections
                if empty and all(x["text"] in path.values() for x in cur["body"]):
                    files.remove(cur)  # only its parent headings, which the folder's files repeat
                slot += 1
                region = {"folder": rule["folder"], "level": b["level"], "split": int(rule.get("split_level") or b["level"]), "n": 0}
                pending, cur = b, None
                path[b["level"]] = b["text"]
                continue
            if region is not None:
                if b["level"] <= region["split"] and (cur is None or not empty):
                    cur, pending = folder_file(b, rule if rule and not rule["folder"] else None), None
            elif (rule and rule.get("name")) or ended or (split and b["level"] <= split and (cur is None or not empty)):
                name = given_name(rule)
                if not name:
                    slot += 1
                cur = new_file("", name or f"{slot:03d}-{file_slug(b['text'], base)}.md", title)
        if cur is None:
            name = given_name(None, prof["name"])
            if not name and split:
                slot += 1
            cur = new_file("", name or (f"{slot:03d}-" if split else "") + common.slug(prof["title"], base) + ".md", prof["title"] or stem)
        if head:
            path[b["level"]] = b["text"]
        cur["body"].append(b)
    if pending is not None:  # the document ends under the chapter's heading
        chapter_file()
    return files


def render_markdown(blocks: list[dict], prof: dict, stem: str, carry: dict, lang: str = "en", unseen: bool = False) -> dict[str, str]:
    """Blocks to files: path in the set -> Markdown with front-matter. A file in a folder links its
    source and images with ../ before them; the lines the converter writes are in lang. unseen: a
    figure without alternative text gets its placeholder, an untranscribed scan the line that says so."""
    out: dict[str, str] = {}
    for f in cut_files(blocks, prof, stem):
        up = "../" * (f["folder"].count("/") + 1 if f["folder"] else 0)
        parts = [f"{'#' * lv} {text}" for lv, text in f["parents"]]
        for b in f["body"]:
            k = b["kind"]
            if k == "heading":
                parts.append(f"{'#' * min(6, b['level'])} {b['text']}")
            elif k == "para":
                parts.append(md_para(b["text"]))
            elif k == "fixed":
                parts.append("```\n" + "\n".join(b["lines"]) + "\n```")
            elif k == "table":
                parts.append(md_table(b["rows"]))
            elif k == "figure":
                alt, para = carry.get(b["fig"].sha, ("", None)) if getattr(b["fig"], "sha", None) else ("", None)
                if unseen and not alt.strip():
                    alt = common.placeholder_alt(b["fig"].page, lang)
                parts.append(pdf_figures.snippet(b["fig"], up + "images", alt, para, lang))
            elif k == "scan":
                n = b["page"]
                if unseen and not b.get("text"):
                    parts.append(common.scan_left_line(n, lang))
                    continue
                parts.append(common.transcribed_line(n, lang) + "\n\n" + (b.get("text") or f"<!-- page {n} of the original has no text layer: read .convert/{stem}/pages/"
                             f"{stem}-page{n:03d}.png, write its text here in place of this comment, and add {{\"pages\": \"{n}\", \"reason\": \"...\"}} to accept_loss -->"))
        front = f"---\ntitle: {json.dumps(f['title'], ensure_ascii=False)}\ndescription: \"\"\nsource: {json.dumps(up + (prof['source'] or stem + '.pdf'), ensure_ascii=False)}\n---\n\n"
        out[(f["folder"] + "/" if f["folder"] else "") + f["name"]] = front + "\n\n".join(parts) + "\n"
    return out


# --- keeping hand edits --------------------------------------------------------------------------

IMAGE_LINK = re.compile(r"^!\[(.*)\]\(((?:\.\./)*images/[^)\s]+)\)\s*$")
FIGURE_END = common.FIGURE_END  # the figure's last line, in either language


def hand_written(set_dir: Path) -> dict[str, tuple[str, str | None]]:
    """For each image the set's Markdown links: sha256 -> (alt text, the figure's own text: all
    between the link and its "*Figure words, page N ...*" line; without that line, the paragraph
    under the link)."""
    out: dict[str, tuple[str, str | None]] = {}
    for md in set_dir.rglob("*.md"):
        if ".convert" in md.parts:
            continue
        lines = md.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines):
            m = IMAGE_LINK.match(ln.strip())
            if not m or not (md.parent / m.group(2)).is_file():
                continue
            own, closed = [], False
            for line in lines[i + 1:]:
                s = line.strip()
                if FIGURE_END.match(s):
                    closed = True
                    break
                if line.startswith("#") or IMAGE_LINK.match(s) or common.TRANSCRIBED.match(s) or common.SCAN_LEFT.match(s):
                    break
                own.append(line)
            if not closed:  # the closing line is gone: the first paragraph only
                own = "\n".join(own).strip().split("\n\n")[:1]
            text = "\n".join(own).strip() or None
            if text and not closed and text.startswith(("```", "<!--")):
                text = None
            out[common.sha256_file(md.parent / m.group(2))] = (m.group(1), text)
    return out


def transcriptions(set_dir: Path, scans: dict[str, str], headings: set[str], scan_heads: dict | None = None) -> dict[str, str]:
    """For each scanned page the record names: its render's sha256 -> the text written under its
    transcription line, headings written there included, up to an image link, a transcription
    line or a heading the converter writes itself. A first line that is the page's heading in
    the profile's scan_headings is left out: the converter writes it above the line."""
    out: dict[str, str] = {}
    for md in set_dir.rglob("*.md"):
        if ".convert" in md.parts:
            continue
        lines = md.read_text(encoding="utf-8").splitlines()
        for i, ln in enumerate(lines):
            page = common.transcribed_page(ln)
            if page is None or page not in scans:
                continue
            own = {t for _, t in (scan_heads or {}).get(int(page), [])}
            body = []
            for l in lines[i + 1:]:
                s = l.strip()
                if s.startswith("#") and s.lstrip("#").strip() in own and not any(x.strip() for x in body):
                    continue
                if (l.startswith("#") and l.lstrip("#").strip() in headings) or IMAGE_LINK.match(s) or common.TRANSCRIBED.match(s) or common.SCAN_LEFT.match(s):
                    break
                body.append(l)
            text = "\n".join(body).strip()
            if text and not re.fullmatch(r"<!--.*?-->", text, re.S):
                out[scans[page]] = text
    return out


FRONT = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*\n", re.S | re.M)


def front_and_body(text: str) -> tuple[list[list[str]], str]:
    """A Markdown file's front-matter as [key, its lines] in order, and its body (line ends as
    LF, so an editor that writes CRLF does not make a file touched)."""
    text = text.replace("\r\n", "\n")
    m = FRONT.match(text)
    if not m:
        return [], text
    entries: list[list[str]] = []
    for line in m.group(1).splitlines(keepends=True):
        k = re.match(r"([A-Za-z_][\w-]*)\s*:", line)
        if k:
            entries.append([k.group(1), line])
        elif entries:
            entries[-1][1] += line
    return entries, text[m.end():]


def body_sha(name: str, data: bytes) -> str:
    """What the record holds: of a Markdown file its body, so the front-matter the agent fills
    in does not make a file touched; of an image the whole file."""
    if name.endswith(".md"):
        data = front_and_body(data.decode("utf-8"))[1].encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def keep_front(new: bytes, old: bytes, written_title: str | None) -> bytes:
    """The new conversion with the old file's description, the keys the agent added, and its
    title when it is not the one the converter wrote last (a title edited by hand)."""
    new_front, body = front_and_body(new.decode("utf-8"))
    old_front = front_and_body(old.decode("utf-8", errors="replace"))[0]
    if not new_front:
        return new
    new_by_key, old_by_key = dict(new_front), dict(old_front)
    kept = {"description"}
    if "title" in old_by_key and old_by_key["title"].strip() != (written_title if written_title is not None else new_by_key.get("title", "").strip()):
        kept.add("title")
    lines = [new_by_key[k] if k in new_by_key and k not in kept else v for k, v in old_front] + [v for k, v in new_front if k not in old_by_key]
    return ("---\n" + "".join(l if l.endswith("\n") else l + "\n" for l in lines) + "---\n" + body).encode("utf-8")


def title_line(data: bytes) -> str | None:
    return next((v.strip() for k, v in front_and_body(data.decode("utf-8", errors="replace"))[0] if k == "title"), None)


def write_set(set_dir: Path, stem: str, outputs: dict[str, bytes], scans: dict[str, str]) -> dict:
    """Write files unless touched since the record; keep the record. Returns what happened."""
    rec_path = set_dir / ".convert" / f"{stem}.json"
    old_rec = json.loads(rec_path.read_text(encoding="utf-8")) if rec_path.is_file() else {}
    record, titles = old_rec.get("files", {}), old_rec.get("titles", {})
    fresh = set_dir / ".convert" / stem / "fresh"
    if fresh.exists():
        shutil.rmtree(fresh)
    new_record, new_titles, written, touched, same, removed, left_out = {}, {}, [], [], [], [], []
    linked = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in set_dir.rglob("*.md") if ".convert" not in p.parts) if record else ""
    for name, data in outputs.items():
        target = set_dir / name
        sha = body_sha(name, data)
        if not name.endswith(".md") and not target.is_file() and record.get(name) == sha and name not in linked:
            left_out.append(name)  # a figure dropped by hand, its picture and its lines: it stays dropped
            new_record[name] = sha
            continue
        if name.endswith(".md"):
            new_titles[name] = title_line(data)
        if target.is_file():
            old = target.read_bytes()
            now = body_sha(name, old)
            if name.endswith(".md"):
                data = keep_front(data, old, titles.get(name))
            if old == data or name.endswith(".md") and old.replace(b"\r\n", b"\n") == data:
                same.append(name)
                new_record[name] = sha
                continue
            if now != sha and record.get(name) != now:  # its body changed by hand, or never written by this script
                (fresh / name).parent.mkdir(parents=True, exist_ok=True)
                (fresh / name).write_bytes(data)
                touched.append(name)
                new_record[name] = record.get(name, "")
                if name in titles:
                    new_titles[name] = titles[name]
                continue
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        written.append(name)
        new_record[name] = sha
    for name, sha in record.items():
        if name in outputs:
            continue
        target = set_dir / name
        if target.is_file() and body_sha(name, target.read_bytes()) == sha:
            target.unlink()
            removed.append(name)
            for d in target.parents:  # a folder left empty goes too
                if d == set_dir or not d.is_relative_to(set_dir) or any(d.iterdir()):
                    break
                d.rmdir()
        elif target.is_file():
            touched.append(name + " (no longer produced)")
            new_record[name] = sha
            if name in titles:
                new_titles[name] = titles[name]
    rec_path.parent.mkdir(parents=True, exist_ok=True)
    rec = {"files": new_record, "scans": scans, "titles": {k: v for k, v in new_titles.items() if v is not None}}
    rec_path.write_bytes(json.dumps(rec, ensure_ascii=False, indent=1, sort_keys=True).encode("utf-8"))
    return {"written": written, "unchanged": same, "touched": touched, "removed": removed, "left_out": left_out}


def placeholders(set_dir: Path, names) -> list[int]:
    """The pages of the figures whose alternative text, in the set's files as they now stand, names
    their page alone: what a file kept as touched holds counts, not what the conversion would write."""
    found = []
    for name in names:
        f = set_dir / name
        if name.endswith(".md") and f.is_file():
            for line in f.read_text(encoding="utf-8").splitlines():
                m = IMAGE_LINK.match(line.strip())
                if m and common.placeholder_page(m.group(1)):
                    found.append(int(common.placeholder_page(m.group(1))))
    return sorted(found)


def convert(pdf_path: Path, prof: dict, set_dir: Path, unseen: bool = False) -> dict:
    import pdfplumber

    with pdfplumber.open(str(pdf_path)) as pdf:
        total = len(pdf.pages)
    skip = common.page_set(prof["drop_pages"], total) | common.page_set(prof["toc_pages"], total)
    pages, counts = read_pdf(pdf_path, prof, skip)
    stem = pdf_path.stem
    rec_path = set_dir / ".convert" / f"{stem}.json"
    old_scans = json.loads(rec_path.read_text(encoding="utf-8")).get("scans", {}) if rec_path.is_file() else {}
    carry = hand_written(set_dir) if set_dir.is_dir() else {}
    work = set_dir / ".convert" / stem
    stage, page_dir = work / "render", work / "pages"  # scratch
    for d in (stage, page_dir):
        if d.exists():
            shutil.rmtree(d)
    figures = [f for p in pages for f in p["figures"]]
    dpi = int(prof["figures"].get("dpi", 150))
    outputs: dict[str, bytes] = {}
    if figures:
        pdf_figures.render_all(pdf_path, figures, stage, dpi)
        for png in sorted(stage.glob("*.png")):
            outputs[f"images/{png.name}"] = png.read_bytes()
        for f in figures:
            f.sha = hashlib.sha256(outputs[f"images/{f.file}"]).hexdigest()
    scan_sha: dict[int, str] = {}
    if any(p["scan"] for p in pages):  # rendered for reading by vision, never into the pack; with --unseen for its sha256 alone, and removed again
        import pypdfium2 as pdfium

        doc = pdfium.PdfDocument(str(pdf_path))
        page_dir.mkdir(parents=True, exist_ok=True)
        for p in pages:
            if p["scan"]:
                png = page_dir / f"{stem}-page{p['page']:03d}.png"
                pdf_figures.render(doc, p["page"], png, dpi)
                scan_sha[p["page"]] = common.sha256_file(png)
        doc.close()
    if not prof["title"]:
        prof["title"] = counts["meta_title"] or stem
    lang = prof["language"] or common.language_of(" ".join(l.text for p in pages for l in p["lines"]))
    blocks, made = build_blocks(pages, prof, carry, "images")
    heads = {b["text"] for b in blocks if b["kind"] == "heading"}
    written = transcriptions(set_dir, old_scans, heads, prof["_scan_heads"]) if set_dir.is_dir() else {}
    for i, b in enumerate(blocks):
        if b["kind"] == "scan" and written.get(scan_sha.get(b["page"])):
            text = written[scan_sha[b["page"]]]
            nxt = blocks[i + 1] if i + 1 < len(blocks) else {"kind": ""}
            start = (md_para(nxt["text"])[:60] if nxt["kind"] == "para" else "```\n" + nxt["lines"][0] if nxt["kind"] == "fixed"
                     else md_table(nxt["rows"]).split("\n")[0] if nxt["kind"] == "table" else "")
            if start and start in text:  # the converter's next block, taken in with it
                text = text[:text.index(start)].rstrip()
            b["text"] = text
    for name, text in render_markdown(blocks, prof, stem, carry, lang, unseen).items():
        outputs[name] = text.encode("utf-8")
    result = write_set(set_dir, stem, outputs, {str(k): v for k, v in sorted(scan_sha.items())})
    shutil.rmtree(stage, ignore_errors=True)
    for b in blocks:  # a page whose transcription is written needs its render no more, nor one nobody is to open
        if b["kind"] == "scan" and (b.get("text") or unseen):
            (page_dir / f"{stem}-page{b['page']:03d}.png").unlink(missing_ok=True)
    for d in (page_dir, work / "fresh", work):  # scratch left empty
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    result.update(made, language=lang, dropped_lines=counts["dropped_lines"], pages=total, skipped_pages=len(skip), rotated_chars=counts["rotated"],
                  carried=sum(1 for f in figures if f.sha in carry and ((carry[f.sha][0] and not common.placeholder_page(carry[f.sha][0]))
                                                                        or (carry[f.sha][1] or f.caption) != f.caption)),
                  placeholders=placeholders(set_dir, outputs), unseen=unseen,
                  transcribed=sum(1 for b in blocks if b["kind"] == "scan" and b.get("text")),
                  to_transcribe=[b["page"] for b in blocks if b["kind"] == "scan" and not b.get("text")])
    return result


def try_headings(pdf_path: Path, prof: dict) -> dict:
    """What the heading rules catch, rule by rule, and the files the cut makes; writes nothing."""
    import pdfplumber

    with pdfplumber.open(str(pdf_path)) as pdf:
        total = len(pdf.pages)
    skip = common.page_set(prof["drop_pages"], total) | common.page_set(prof["toc_pages"], total)
    pages, counts = read_pdf(pdf_path, prof, skip)  # figures found as the conversion finds them, none rendered
    if not prof["title"]:
        prof["title"] = counts["meta_title"] or pdf_path.stem
    blocks, _ = build_blocks(pages, prof, {}, "images")
    heads = [b for b in blocks if b["kind"] == "heading"]
    rules = [{"rule": i + 1, **{k: v for k, v in h.items() if not k.startswith("_")},
              "lines": [{"page": b["page"], "x0": round(b["x0"], 1), "size": round(b["size"], 1), "text": b["text"]} for b in heads if b.get("_rule") == i]}
             for i, h in enumerate(prof["headings"])]
    files = [(f["folder"] + "/" if f["folder"] else "") + f["name"] for f in cut_files(blocks, prof, pdf_path.stem)]
    return {"rules": rules, "scan_headings": [{"page": b["page"], "level": b["level"], "text": b["text"]} for b in heads if b.get("_rule") == "scan"], "files": files}


def headings_report(r: dict, limit: int = 60) -> str:
    out = []
    for h in r["rules"]:
        rule = json.dumps({k: v for k, v in h.items() if k not in ("rule", "lines")}, ensure_ascii=False)
        out.append(f"rule {h['rule']} {rule}: {len(h['lines'])} line" + ("" if len(h["lines"]) == 1 else "s"))
        for l in h["lines"][:limit]:
            out.append(f"  p. {l['page']:>4}  x0 {l['x0']:>6}  size {l['size']:>5}  {l['text']}")
        if len(h["lines"]) > limit:
            out.append(f"  ... {len(h['lines']) - limit} more (--json prints all)")
    for l in r["scan_headings"]:
        out.append(f"scan_headings: p. {l['page']} level {l['level']} {l['text']}")
    out.append(f"files the cut makes ({len(r['files'])}): " + ", ".join(r["files"]))
    return "\n".join(out)


def init_profile(pdf_path: Path, set_dir: Path | None = None) -> dict:
    import pdf_survey
    import pdfplumber

    s = pdf_survey.survey(pdf_path, show_repeats=True, with_lines=True)
    with pdfplumber.open(str(pdf_path)) as pdf:
        meta = meta_title_of(pdf)
        first = [common.upright(pdf.pages[i]).extract_text_lines(**common.WORD_GAP) for i in range(min(3, len(pdf.pages)))]  # not a stamp set sideways
    shown = {t for page in first for l in page for t in common.tokens(l["text"])}
    words = common.tokens(meta)
    if words and sum(t in shown for t in words) < 0.8 * len(words):
        meta = ""  # a title the first pages do not show
    size = lambda l: max((float(c.get("size") or 0) for c in l.get("chars", [])), default=0.0)  # noqa: E731
    top = max((size(l) for l in first[0]), default=0.0) if first else 0.0
    cover = [l for l in first[0] if size(l) >= top - 0.3] if first and top >= s["body_size"] + 2 else []
    cover = cover if len(cover) <= 3 else []  # the cover's title: the largest text of page 1, a line or three
    title = meta or " ".join(l["text"].strip() for l in cover) or pdf_path.stem
    level1 = sum(h["count"] for h in s["headings"] if h["level"] == 1)
    split = 1 if s["pages"] >= 20 and level1 >= 3 else 0
    shift = 0 if split else 1  # one file: the title is its only level 1, the chapters level 2
    heads = [{"level": 1, "pattern": r"^\S", "pages": "1", "min_size": round(top - 0.3, 1)}] if cover else []
    for h in s["headings"]:
        rule = {"level": h["level"] + shift, "pattern": h["pattern"]}
        if h["by"] == "size":
            rule.update(min_size=h["size"] - 0.3, max_size=h["size"] + 0.3)
            if h["bold"]:
                rule["font"] = "(?i)bold|black|heavy|demi|medi"
        elif h["x0_max"] < h["body_x0"]:
            rule["max_x0"] = round(h["x0_max"] + 1, 1)
        else:
            rule["min_x0"] = round(h["x0_min"] - 1, 1)
        heads.append(rule)
    # then any line in a heading style larger than the body, numbered or not (Abstract, Acknowledgments)
    seen = set()
    for h in s["headings"]:
        key = (h["size"], h["bold"])
        if h["by"] == "size" and h["size"] >= s["body_size"] + 0.5 and key not in seen:
            seen.add(key)
            rule = {"level": h["level"] + shift, "pattern": r"^\S", "min_size": h["size"] - 0.3, "max_size": h["size"] + 0.3}
            if h["bold"]:
                rule["font"] = "(?i)bold|black|heavy|demi|medi"
            heads.append(rule)
    look = {k: common.ranges(v) for k, v in s["look_here"].items() if v}
    if not cover:
        look["title"] = "no line of page 1 stands out by size: write the title, and a heading rule with \"pages\": \"1\" if it should be one"
    # short lines that stand apart (larger, bold or left of the body) and that no proposed rule catches
    rules = compile_rules(heads)
    loose = []
    for g in s.get("short_lines", []):
        apart = g["size"] >= s["body_size"] + 0.5 or g["bold"] or g["x0"] <= s["body_x0"] - 3
        missed = [pg for pg, text in g.get("_lines", []) if heading_rule(SimpleNamespace(text=text, size=g["size"], x0=g["x0"], fonts={g["font"]: 1}, page=pg), {"headings": rules}) is None]
        if apart and len(missed) >= 3:
            loose.append(f"x0 {g['x0']} size {g['size']:g} {g['font']}: {len(missed)} of its {g['count']} lines, p. {common.ranges(sorted(set(missed)))}")
    if loose:
        look["headings"] = (f"short lines no heading rule catches, apart from the body: {'; '.join(loose[:6])}. If they are headings without numbers, "
                            f"see them with pdf_survey.py {pdf_path.name} --lines, write a rule for them, and try the rules with "
                            f"pdf_convert.py {pdf_path.name} --profile <profile> --headings")
    return {
        "_save_as": f"{set_dir.as_posix() if set_dir else '<set dir>'}/.convert/{pdf_path.stem}.profile.json (kept with the pack, beside the record)",
        "source": f"sources/{pdf_path.name}", "title": title.strip(), "name": "", "title_prefix": "", "language": s["language"],
        "drop_pages": "", "toc_pages": common.ranges(s["toc_pages"]),
        "drop_lines": [{"pattern": common.as_pattern(t), "where": "margin"} for t in s["running_lines"].get("text", [])],
        "headings": heads, "scan_headings": [], "split_level": split, "splits": [],
        "fixed_width": {"mono_font": [], "by_width": True, "drawn_only": s["body_fixed_width"]},
        "figures": {"on": True, "dpi": 150}, "tables": True, "accept_loss": [],
        "_look_here": look,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--profile", type=Path)
    ap.add_argument("--out", type=Path, help="the set dir")
    ap.add_argument("--init", action="store_true", help="print a starter profile and stop")
    ap.add_argument("--json", action="store_true", help="print the summary as JSON")
    ap.add_argument("--clean", action="store_true", help="remove the scratch .convert/<stem>/ of --out, keep the record and the profile")
    ap.add_argument("--headings", action="store_true", help="with --profile: print the lines each heading rule catches and the files the cut makes; write nothing")
    ap.add_argument("--unseen", action="store_true", help="for an agent whose model takes no pictures: a figure without alternative text gets one that names its page, "
                    "a scanned page without a transcription the line that says so, and no page is left rendered")
    args = ap.parse_args(argv)
    if not args.pdf.is_file():
        ap.error(f"no such file: {args.pdf}")
    if args.headings:
        if not args.profile:
            ap.error("--headings needs --profile")
        try:
            prof = load_profile(args.profile)
        except UsageError as e:
            ap.error(str(e))
        r = try_headings(args.pdf, prof)
        print(json.dumps(r, ensure_ascii=False, indent=1) if args.json else headings_report(r))
        return 0
    if args.clean:
        if not args.out:
            ap.error("--clean needs --out")
        work = args.out / ".convert" / args.pdf.stem
        if not work.is_dir():
            print(f"nothing at {work}")
            return 0
        files = [p for p in work.rglob("*") if p.is_file()]
        shutil.rmtree(work)
        print(f"removed {work}: {len(files)} files, {sum('fresh' in p.relative_to(work).parts for p in files)} of them in fresh/")
        return 0
    if args.init:
        print(json.dumps(init_profile(args.pdf, args.out), ensure_ascii=False, indent=1))
        return 0
    if not args.profile or not args.out:
        ap.error("--profile and --out are needed (or --init)")
    try:
        prof = load_profile(args.profile)
    except UsageError as e:
        ap.error(str(e))
    r = convert(args.pdf, prof, args.out, args.unseen)
    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return 0
    print(f"{args.pdf.name}: {len(r['written'])} files written, {len(r['unchanged'])} unchanged, {len(r['touched'])} touched kept, {len(r['removed'])} removed; "
          f"{r['figures']} figures ({r['carried']} with hand-written text carried), {r['fixed']} fixed-width blocks, {r['tables']} tables, "
          f"{r['scans']} scanned pages ({r['transcribed']} with their transcription carried), {r['dropped_lines']} lines dropped, {r['skipped_pages']} pages left out"
          + (f", {r['rotated_chars']} rotated characters left out" if r["rotated_chars"] else ""))
    for t in r["touched"]:
        gone = " (no longer produced)"
        print(f"touched, kept: {t.removesuffix(gone)}; " + ("the conversion no longer produces it" if t.endswith(gone) else f"fresh conversion in {args.out / '.convert' / args.pdf.stem / 'fresh'}"))
    for name in r["left_out"]:
        print(f"left out: {name}, dropped by hand with its lines")
    if r["placeholders"]:
        print(f"p. {common.ranges(r['placeholders'])}: {len(r['placeholders'])} figures whose alternative text names their page alone; someone who sees each picture writes what it shows, "
              "and until then the delivery says they are not described")
    if r["to_transcribe"] and r["unseen"]:
        print(f"p. {common.ranges(r['to_transcribe'])}: scanned and left untranscribed (--unseen): each is marked in its file; on the user's word add it to accept_loss "
              f"with the reason \"{common.UNSEEN_REASON}\", and say in the delivery that its text is in the original alone")
    elif r["to_transcribe"]:
        print(f"p. {common.ranges(r['to_transcribe'])}: scanned, rendered for reading in {args.out / '.convert' / args.pdf.stem / 'pages'}; write each page's text under its transcription line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
