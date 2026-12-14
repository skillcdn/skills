#!/usr/bin/env python3
"""Write the lines a PDF sets in a fixed-width font with every word at the column it stands in,
and check that a conversion kept them so.

A table, a tree or a bit layout drawn with characters is its alignment: a cell left blank is a
run of spaces, and a level is an indentation. A PDF does not hold that alignment as text. Where
its writer placed every word by position, the file holds no space at all between two cells, and
a text extractor then joins the words with one space each: every word is there, every later
cell has moved to the left, and nothing looks wrong. This script reads the position of each
character instead and writes each line with as many spaces between its words as stand there.

    python fixed_width_text.py <pdf>                    the blocks, each in a code fence, by page
    python fixed_width_text.py <pdf> --json             the same as data
    python fixed_width_text.py <pdf> --check <file>...  are these lines in the converted files?
    options: --pages A-B  --mono-font REGEX  --no-by-width  --in-tables  --drop-line REGEX
             --drawn-only

How it decides:

- A font is fixed-width by its name (Courier, Consolas, BatangChe ...; --mono-font adds a
  pattern) or by measure: at least eight different Latin letters, all of one advance. No
  proportional font sets an i as wide as an m. --no-by-width turns the measure off.
- A line is fixed-width when six in ten of its characters are set in such a font, and it is
  written on its grid when nearly all of them are; a line of mixed fonts keeps its words.
- The width of a column is the advance of the line's half-width characters, less what the line
  is set narrower than its font. The gap between two characters, less that, measured in columns,
  says how many spaces part them: half a column or more is a space, whether or not the file holds
  a space character there (a word placed by position holds none, and a narrow gap reads as no
  space to a text extractor). A full-width character (Hangul, kana, a CJK ideograph) is as wide
  as it stands: the gap is counted, not the column, so a line that mixes both widths keeps its
  cells. The characters are still matched to the extracted text: a ligature or characters in
  another order leave the line with its words as the extractor gave them.
- A line's indentation is counted from the leftmost fixed-width line of the document. This
  script reads a page across; pdf_convert.py and pdf_check.py read a two-column page column by
  column, and count a right column's lines from the leftmost of those.
- An empty line between two lines stays, at most two: it parts the rows of a table. How far
  apart two lines stand is measured against how far the page's fixed-width lines usually stand.
  On a page of short paragraphs that usual step crosses an empty line: where it is 1.8 line
  heights or more, the measure is a smaller step an eighth of the lines share and the usual one
  is a whole number of, or else the document's usual step, where the page's is 1.8 times that.
- Lines inside a table the PDF draws with rules are left to the table (--in-tables keeps them).
  --drop-line REGEX leaves out a running header or footer, so that a block goes on over a page.
- --drawn-only is for a document whose body itself is set in a fixed-width font: of each block it
  keeps the paragraphs (parted by an empty line) that are drawn, a line of which has box
  characters (+-| or U+2500..), a gap of three spaces or more between words, or a ruler of
  single characters; the rest is prose.

--check reads the converted Markdown and looks for every fixed-width line of the PDF in it:

    kept       the line stands in a code fence with its spacing, its block moved as a whole or
               not at all
    indent     the line's own spacing is whole and its indentation is not that of its block:
               a hierarchy drawn by indentation has lost levels
    unfenced   the line stands there with its spacing, outside a code fence: Markdown folds its
               spaces when it is rendered
    collapsed  the words are there and the columns are not: the spaces were folded
    missing    the words are not there in that order: the line was cut, joined or reordered

It exits with 1 when a line is not kept, and names the first of each kind with its page.

Needs pdfplumber (MIT). Reads nothing but the PDF and the files named; runs nothing from them.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from bisect import bisect_left
from dataclasses import dataclass, field
from pathlib import Path

# Fixed-width fonts by name. A font is also taken as fixed-width by measure (fixed_width_fonts):
# the font a document sets its character-drawn tables in cannot be foreseen by a list of names.
MONO_FONT = re.compile(
    r"courier|mono|consolas|lucida ?console|letter ?gothic|(batang|gulim|dotum|gungsuh)che|d2 ?coding|nanum ?gothic ?coding"
    r"|바탕체|굴림체|돋움체|궁서체",
    re.I,
)


@dataclass
class Line:
    text: str
    top: float
    bottom: float
    x0: float = 0.0
    x1: float = 0.0
    size: float = 0.0
    page: int = 0
    mono: bool = False
    grid: str = ""  # the line with as many spaces between its words as stand there
    unit: float = 0.0  # how far apart the line's half-width characters stand: the width of one column
    col: int = 0  # 1 for a line read in the right column of a two-column page
    fonts: dict[str, int] = field(default_factory=dict)  # the line's characters by font name


@dataclass
class Block:
    page: int
    last_page: int
    lines: list[str]
    src: list[Line] = field(default_factory=list, repr=False)  # the PDF's line behind each line that is not empty


DRAWN = re.compile(r"[|+]|[-=_*~]{3,}|[\u2500-\u257f]|\S {3,}\S")


def grid_parts(text: str, chars: list[dict]) -> tuple[list[tuple[dict, bool]], float, list[float]] | None:
    """What is needed to write a line with its words where they stand: each character with whether
    the text has a space before it, the width of a half-width character, and the gaps that stand
    between two characters of one word (nothing; less than nothing where the line is set narrower
    than its font). The text's spaces are not trusted to say where a word ends: a word placed by
    position holds no space, and the extractor joins two words closer than its tolerance. None for
    a line that cannot be paired with its text."""
    if not chars:
        return None
    advance = lambda c: float(c["x1"]) - float(c["x0"])  # noqa: E731
    half = sorted(advance(c) for c in chars if str(c.get("text") or "").isascii())
    base = half[len(half) // 2] if half else sorted(advance(c) for c in chars)[len(chars) // 2] / 2
    if base <= 0:
        return None
    seq: list[tuple[dict, bool]] = []
    rest, spaced = iter(chars), False
    for ch in text:
        if ch.isspace():
            spaced = True
            continue
        c = next(rest, None)
        if c is None or str(c.get("text") or "") != ch:
            return None  # a ligature, or characters in another order: the line keeps its words as they are
        seq.append((c, spaced))
        spaced = False
    if next(rest, None) is not None or not seq:
        return None
    gaps = [float(d["x0"]) - float(c["x1"]) for (c, _), (d, _) in zip(seq, seq[1:])]
    return seq, base, [x for x in gaps if -0.4 * base <= x <= 0.25 * base]


def grid_text(seq: list[tuple[dict, bool]], base: float, slack: float) -> str:
    """The line with as many spaces between its words as stand there. The gap between two
    characters, less the line's slack, measured in columns: half a column or more is a space.
    Two words the text parts are never joined."""
    out = [str(seq[0][0]["text"])]
    unit = base + slack
    for (c, _), (d, spaced) in zip(seq, seq[1:]):
        columns = (float(d["x0"]) - float(c["x1"]) - slack) / unit
        n = int(columns + 0.5) if columns >= 0.5 else 0
        out.append(" " * max(n, 1 if spaced else 0))
        out.append(str(d["text"]))
    return "".join(out)


def page_lines(page, number: int, measures: dict[str, dict[float, set[str]]], text_opts: dict | None = None) -> list[Line]:
    """The lines of a page. Whether a line is fixed-width is decided once the whole document is
    read (mark_fixed_width): measures gathers, for each font, the advances of its Latin letters."""
    lines: list[Line] = []
    parts: list[tuple[list[tuple[dict, bool]], float, list[float]] | None] = []
    try:
        raw = page.extract_text_lines(layout=False, strip=True, return_chars=True, **(text_opts or {}))
    except TypeError:  # an older pdfplumber
        raw = page.extract_text_lines()
    for item in raw:
        text = (item.get("text") or "").strip()
        if not text:
            continue
        chars = [c for c in item.get("chars") or [] if (c.get("text") or "").strip()]
        fonts: dict[str, int] = {}
        for c in chars:
            name = str(c.get("fontname", ""))
            fonts[name] = fonts.get(name, 0) + 1
            ch, char_size = str(c.get("text") or ""), float(c.get("size") or 0)
            if char_size and len(ch) == 1 and ch.isascii() and ch.isalpha():
                measures.setdefault(name, {}).setdefault(round((float(c["x1"]) - float(c["x0"])) / char_size, 2), set()).add(ch)
        size = float(chars[0].get("size") or 0) if chars else 0.0
        lines.append(Line(text=text, top=float(item["top"]), bottom=float(item["bottom"]), x0=float(item.get("x0", 0.0)), x1=float(item.get("x1", 0.0)), size=size, page=number, fonts=fonts))
        parts.append(grid_parts(text, chars))
    # A line says itself how much narrower than its font it is set, from the characters of its
    # words; a line whose characters all stand apart (a ruler of bit numbers) takes what the
    # page's lines of the same size say.
    by_size: dict[float, list[float]] = {}
    for part in parts:
        if part:
            by_size.setdefault(round(part[1], 1), []).extend(part[2])
    for line, part in zip(lines, parts):
        if not part:
            continue
        seq, base, slack = part
        own = sorted(slack)
        shared = sorted(by_size.get(round(base, 1), []))
        gap = own[len(own) // 2] if len(own) >= 3 else (shared[len(shared) // 2] if len(shared) >= 3 else 0.0)
        line.grid, line.unit = grid_text(seq, base, gap), base + gap
    return lines


def table_boxes(page) -> list[tuple[float, float]]:
    """Top and bottom of each table the page draws with rules, of two rows or more."""
    boxes: list[tuple[float, float]] = []
    try:
        found = page.find_tables()
    except Exception:
        return boxes
    for t in found:
        try:
            rows = t.extract()
        except Exception:
            continue
        if rows and len(rows) >= 2:
            boxes.append((float(t.bbox[1]), float(t.bbox[3])))
    return boxes


def fixed_width_fonts(measures: dict[str, dict[float, set[str]]]) -> list[str]:
    """The fonts that are fixed-width by measure: at least eight different Latin letters, all of
    one advance."""
    out = []
    for name, widths in measures.items():
        letters = set().union(*widths.values())
        if len(letters) >= 8 and max(widths) - min(widths) <= 0.02:
            out.append(name)
    return sorted(out)


def page_fixed_fonts(page, named: list[re.Pattern], by_width: bool = True) -> set[str]:
    """The fixed-width fonts among those of one page, by name or by the measure of the page's own
    letters: what a reader of columns needs to know before the whole document is read."""
    measures: dict[str, dict[float, set[str]]] = {}
    names: set[str] = set()
    for c in page.chars:
        name = str(c.get("fontname", ""))
        names.add(name)
        ch, size = str(c.get("text") or ""), float(c.get("size") or 0)
        if by_width and size and len(ch) == 1 and ch.isascii() and ch.isalpha():
            measures.setdefault(name, {}).setdefault(round((float(c["x1"]) - float(c["x0"])) / size, 2), set()).add(ch)
    measured = set(fixed_width_fonts(measures))
    return {n for n in names if n in measured or any(p.search(n) for p in named)}


def mark_fixed_width(pages: list[list[Line]], measured: list[str], named: list[re.Pattern]) -> None:
    """A line is fixed-width when six in ten of its characters are set in a fixed-width font, by
    the font's name or by its measure. A line wholly in such fonts is written on its grid."""
    known: dict[str, bool] = {}

    def fixed(name: str) -> bool:
        if name not in known:
            known[name] = name in measured or any(p.search(name) for p in named)
        return known[name]

    for lines in pages:
        for line in lines:
            total = sum(line.fonts.values())
            share = sum(n for name, n in line.fonts.items() if fixed(name))
            line.mono = bool(total) and share >= 0.6 * total
            if not (line.mono and share >= 0.95 * total):
                line.grid = ""  # a line of mixed fonts has no one grid: it keeps its words


def line_pitch(lines: list[Line]) -> float | None:
    """How far apart the fixed-width lines stand, top to top, where no line is left empty between
    them: the median step. On a page of short paragraphs most steps cross an empty line: where
    the median is 1.8 line heights or more and a whole number of a smaller step that an eighth
    of the pairs share, that smaller step. None when fewer than four pairs say."""
    steps = sorted(b.top - a.top for a, b in zip(lines, lines[1:]) if a.mono and b.mono and b.top - a.top >= 0.5 * (b.bottom - b.top))
    if len(steps) < 4:
        return None
    usual = steps[len(steps) // 2]
    heights = sorted(l.bottom - l.top for l in lines if l.mono)
    if usual < 1.8 * heights[len(heights) // 2]:
        return usual
    for i, s in enumerate(steps):
        j = bisect_left(steps, 1.25 * s)
        if j - i >= max(2, len(steps) // 8):
            times = usual / steps[(i + j) // 2]
            return steps[(i + j) // 2] if round(times) >= 2 and abs(times - round(times)) <= 0.15 else usual
    return usual


def dropped(text: str, top: float, height: float, drop: list) -> bool:
    """Whether a line is left out. drop holds regexes, or (regex, where) with where one of
    anywhere, margin (the top 15% or the bottom 20% of the page), top, bottom."""
    for d in drop:
        rx, where = d if isinstance(d, tuple) else (d, "anywhere")
        f = top / height if height else 0.5
        if (where == "top" and f > 0.15) or (where == "bottom" and f < 0.8) or (where == "margin" and 0.15 < f < 0.8):
            continue
        if rx.search(text):
            return True
    return False


def make_blocks(read_pages: list[list[Line]]) -> tuple[list[Block], list[Line]]:
    """The blocks of fixed-width lines, in reading order, from lines already marked; and every line."""
    every = [l for lines in read_pages for l in lines]
    left = {col: min((l.x0 for l in every if l.mono and l.col == col), default=0.0) for col in (0, 1)}  # a right column has its own left edge
    usual = line_pitch(every)
    blocks: list[Block] = []
    open_block: Block | None = None
    for lines in read_pages:
        pitch = line_pitch(lines)
        heights = sorted(l.bottom - l.top for l in lines if l.mono)
        if pitch and usual and pitch >= 1.8 * max(usual, heights[len(heights) // 2]):
            pitch = usual  # every line of this page stands apart from the next: the document says how far one line is
        prev: Line | None = None
        for line in lines:
            if not line.mono:
                open_block, prev = None, line
                continue
            if open_block is None:
                open_block = Block(page=line.page, last_page=line.page, lines=[])
                blocks.append(open_block)
            elif prev is not None and prev.mono and line.top > prev.top:
                step = pitch or usual or 1.2 * max(1.0, prev.bottom - prev.top)
                open_block.lines += [""] * max(0, min(2, round((line.top - prev.top) / step) - 1))
            # on the grid a column is as wide as the line's characters stand apart; off it, as wide as the font's
            width = (line.unit if line.grid else 0.0) or (line.size or 8.0) * 0.6
            open_block.lines.append(" " * max(0, round((line.x0 - left[line.col]) / width)) + (line.grid or line.text))
            open_block.src.append(line)
            open_block.last_page = line.page
            prev = line
    return blocks, every


def drawn(text: str) -> bool:
    """A line drawn with characters: box characters, a column gap, or a ruler of single characters."""
    words = text.split()
    return bool(DRAWN.search(text.strip())) or (len(words) >= 8 and sum(len(w) == 1 for w in words) >= 0.8 * len(words))


def drawn_only(blocks: list[Block]) -> list[Block]:
    """Of each block, the paragraphs (parted by an empty line) with a drawn line in them."""
    out: list[Block] = []
    for block in blocks:
        src = iter(block.src)
        para: list[tuple[str, Line | None]] = []
        for ln in block.lines + [""]:
            if ln.strip():
                para.append((ln, next(src, None)))
                continue
            if para and any(drawn(t) for t, _ in para):
                lines = [l for _, l in para if l is not None]
                pages = [l.page for l in lines] or [block.page]
                out.append(Block(page=min(pages), last_page=max(pages), lines=[t for t, _ in para], src=lines))
            para = []
    return out


def read(pdf_path: Path, pages: tuple[int, int] | None, drop: list, named: list[re.Pattern], by_width: bool, in_tables: bool, drawn_paragraphs: bool = False,
         skip: set[int] | None = None, text_opts: dict | None = None, upright_only: bool = False, columns=None) -> tuple[list[Block], dict]:
    """The blocks of fixed-width lines of the document, in reading order, and what was counted.
    skip: pages (counted from 1) left out, as a converter leaves out a dropped page; text_opts:
    pdfplumber's options for the text of a line; upright_only: rotated characters left out;
    columns: a function that gives the parts of a page a converter reads one after another,
    each with 1 where it is a right column (else 0), so that a line is one column's; without
    it a page is read across."""
    import pdfplumber

    measures: dict[str, dict[float, set[str]]] = {}
    read_pages: list[list[Line]] = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        total = len(pdf.pages)
        for index, page in enumerate(pdf.pages):
            if (pages is None or pages[0] <= index + 1 <= pages[1]) and not (skip and index + 1 in skip):
                view = page.filter(lambda o: o.get("object_type") != "char" or o.get("upright", True)) if upright_only else page
                boxes = [] if in_tables else table_boxes(view)
                lines = []
                for part, col in columns(view) if columns else [(view, 0)]:
                    for l in page_lines(part, index + 1, measures, text_opts):
                        if not any(top - 1 <= l.top and l.bottom <= bottom + 1 for top, bottom in boxes):
                            l.col = col
                            lines.append(l)
                read_pages.append([l for l in lines if not dropped(l.text, l.top - float(page.bbox[1]), float(page.height), drop)])
            page.close()  # the library keeps a page's objects otherwise: gigabytes over a thousand pages
    measured = fixed_width_fonts(measures) if by_width else []
    mark_fixed_width(read_pages, measured, named)
    blocks, every = make_blocks(read_pages)
    if drawn_paragraphs:
        blocks = drawn_only(blocks)
    counts = {
        "pages": total,
        "blocks": len(blocks),
        "lines": sum(1 for b in blocks for l in b.lines if l),
        "off_grid": sum(1 for l in every if l.mono and not l.grid),
        "fixed_width_by_measure": [name for name in measured if not any(p.search(name) for p in named)],
    }
    return blocks, counts


def fold(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def check(blocks: list[Block], files: list[Path]) -> tuple[dict[str, int], dict[str, tuple[int, str]]]:
    """Every fixed-width line of the PDF against the lines of the converted files."""
    indents: dict[str, set[int]] = {}  # a line in a code fence, without its indentation -> the indentations it stands at
    outside: set[str] = set()  # the lines outside a fence, without their indentation
    folded: set[str] = set()
    for file in files:
        fenced = False
        for raw in file.read_text(encoding="utf-8").splitlines():
            ln = raw.rstrip().expandtabs()
            body = ln.lstrip(" ")
            if body.startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if body:
                folded.add(fold(body))
                if fenced:
                    indents.setdefault(body, set()).add(len(ln) - len(body))
                else:
                    outside.add(body)
    counts = {"kept": 0, "indent": 0, "unfenced": 0, "collapsed": 0, "missing": 0}
    first: dict[str, tuple[int, str]] = {}

    def note(kind: str, block: Block, line: str) -> None:
        counts[kind] += 1
        first.setdefault(kind, (block.page, line))

    for block in blocks:
        lines = [l.rstrip() for l in block.lines if l.strip()]
        shifts: set[int] | None = None  # by how many columns the block may stand moved as a whole
        for ln in lines:
            body = ln.lstrip(" ")
            if body in indents:
                own = {found - (len(ln) - len(body)) for found in indents[body]}
                shifts = own if shifts is None else shifts & own
        for ln in lines:
            body = ln.lstrip(" ")
            if body in indents:
                note("kept" if shifts or (len(ln) - len(body)) in indents[body] else "indent", block, ln)
            elif body in outside:
                note("unfenced", block, ln)
            elif fold(body) in folded:
                note("collapsed", block, ln)
            else:
                note("missing", block, ln)
    return counts, first


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--pages", default=None, help="a range of pages, counted from 1: 12-40")
    ap.add_argument("--mono-font", action="append", default=[], metavar="REGEX", help="one more font name read as fixed-width")
    ap.add_argument("--no-by-width", action="store_true", help="read a font as fixed-width by its name only")
    ap.add_argument("--in-tables", action="store_true", help="keep the fixed-width lines inside tables drawn with rules")
    ap.add_argument("--drop-line", action="append", default=[], metavar="REGEX", help="leave out the lines that match: a running header or footer")
    ap.add_argument("--drawn-only", action="store_true", help="keep only drawn paragraphs: the body itself is fixed-width")
    ap.add_argument("--json", action="store_true", help="print the blocks and the counts as JSON")
    ap.add_argument("--check", nargs="+", type=Path, default=None, metavar="FILE", help="converted Markdown files; a folder is read through")
    args = ap.parse_args(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")

    pages = None
    if args.pages:
        lo, _, hi = args.pages.partition("-")
        pages = (int(lo), int(hi or lo))
    named = [MONO_FONT, *(re.compile(p, re.I) for p in args.mono_font)]
    blocks, counts = read(args.pdf, pages, [re.compile(p) for p in args.drop_line], named, not args.no_by_width, args.in_tables, args.drawn_only)

    if args.check is not None:
        # in a folder, hidden folders (.convert/: the record, fresh copies) are not the pack
        files = [f for given in args.check for f in (sorted(p for p in given.rglob("*.md") if not any(part.startswith(".") for part in p.relative_to(given).parts[:-1]))
                                                     if given.is_dir() else [given])]
        found, first = check(blocks, files)
        if args.json:
            print(json.dumps({"counts": counts, "check": found, "first": {k: {"page": p, "line": l} for k, (p, l) in first.items()}}, ensure_ascii=False, indent=1))
        else:
            print(f"{counts['lines']} fixed-width lines in {counts['blocks']} blocks; in {len(files)} file(s): " + ", ".join(f"{n} {kind}" for kind, n in found.items()))
            for kind in ("indent", "unfenced", "collapsed", "missing"):
                if kind in first:
                    print(f"first {kind}, page {first[kind][0]}: {first[kind][1]}")
        return 0 if found["kept"] == counts["lines"] else 1

    if args.json:
        print(json.dumps({"counts": counts, "blocks": [{"page": b.page, "last_page": b.last_page, "lines": b.lines} for b in blocks]}, ensure_ascii=False, indent=1))
        return 0
    for b in blocks:
        where = f"page {b.page}" if b.page == b.last_page else f"pages {b.page}-{b.last_page}"
        print(f"<!-- {where}, {sum(1 for l in b.lines if l)} lines -->")
        print("```")
        print("\n".join(b.lines))
        print("```")
        print()
    by_measure = f"; fixed-width by measure: {', '.join(counts['fixed_width_by_measure'])}" if counts["fixed_width_by_measure"] else ""
    off = f"; {counts['off_grid']} of mixed fonts, written as their words" if counts["off_grid"] else ""
    print(f"{counts['lines']} fixed-width lines in {counts['blocks']} blocks over {counts['pages']} pages{off}{by_measure}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
