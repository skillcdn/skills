#!/usr/bin/env python3
"""Survey the shape of PDFs as counts, before a profile for pdf_convert is written.

The output never holds the documents' body text, so it can be shared with someone who may not
read them: pages, bookmarks, numbering schemes, font sizes and fonts, pictures, tables and scans,
all as counts and page numbers. Running headers and footers are counted; --show-repeats prints
their text (it may hold a title). --lines prints text too, at the agent's asking.

    python pdf_survey.py <pdf>...                    a page of text per document
    python pdf_survey.py <pdf>... --json             the same, with every page, as data
    python pdf_survey.py <pdf> --show-repeats        also the running lines' text
    python pdf_survey.py <pdf> --lines               also the short lines (60 characters or fewer)
                                                     grouped by left edge, size, font and weight,
                                                     with counts, pages, where the next line
                                                     starts and a few examples: candidates for
                                                     headings without numbers, terms, field names

How it decides:

- Numbering at line starts: 1. 1.2 5.2.1 1.2.3.4, "1 Title", 1) (1), 가. (가) 가), 제1장 제1절
  제1조, Chapter N, Appendix A / 부록 A, Roman I. Each scheme is counted by the size and weight
  of its lines, with the share that follows in sequence (the next number, or 1 under a new
  parent) and the first pages where it breaks. Lines on contents pages and running lines are left
  out. A scheme is taken for headings when its lines are larger than the body or bold (or stand
  apart from the body's left edge, outdented or centred, in a body of one size and one column)
  and seven in ten follow in sequence; levels go by size, then depth. Lines are read per column,
  as pdf_convert reads them: a page whose text has a clear gutter is read in two columns.
- Contents pages: most lines end in a page number after leaders, or most lines are numbered (a
  contents list without page numbers).
- Body size: the size most characters are set in. A font is fixed-width by name or by measure
  (the rule of fixed_width_text.py), counted in lines.
- A page is a scan when it has no text and an image over half the page. Vector figures are
  groups of drawn shapes that are not table rules or running rules, and ruled tables are those
  pdfplumber finds less the grids of plots (the rules of pdf_figures.py).
- Glyphs a font gives no text for come out as (cid:N); they are counted, as the text there is
  garbled (often brackets or symbols drawn from a math font).
- Captions: lines starting Figure N, Fig. N, Table N, 그림 N, 표 N (N may be 2-1 or 2.1), counted
  by the word, with their numbers.
- Words under each level-1 heading: the words from one heading of the top level to the next
  (running lines and contents pages aside), by the heading's place (#1, #2) and page; its text
  only with --lines.
- A running line stands in the top 15% or bottom 20% of four in ten pages, at one place, digits
  and page numbers in roman numerals aside; or it stands there on three pages in a row or more
  (two, where two other texts do so at the same place), with only running lines between it and
  the page's edge (a section's name over its pages), unless the same text is set larger or bold
  elsewhere (a heading).
- --lines leaves out running lines, contents pages, and a line that ends a paragraph (under a
  long line at the same left edge).
- "look here" lists the pages to read before writing a profile: breaks in the heading numbering,
  scans, pages with vector figures.

Exit 0, or 2 on a usage error. Needs pdfplumber (MIT). Reads nothing but the PDFs; runs nothing
from them.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fixed_width_text as fwt  # noqa: E402
import pdf_figures  # noqa: E402
import pdfpack_common as common  # noqa: E402

DEPTH = {"decimal2": 2, "decimal3": 3, "decimal4": 4}
LIST_SCHEMES = {"paren", "paren_close", "hangul_paren", "hangul_close", "bare"}


def short_lines(per_page: list[dict], pages_lines: list[list], skip: set) -> list[dict]:
    """Short lines grouped by left edge, size, font and weight, with where the next line starts."""
    groups: dict[tuple, dict] = {}
    lengths = sorted(len(l.text) for lines in pages_lines for l in lines)
    long = 0.75 * lengths[int(0.9 * (len(lengths) - 1))] if lengths else 0
    for p, lines in zip(per_page, pages_lines):
        if p["toc"]:
            continue
        for i, (line, key) in enumerate(zip(lines, p["repeat_keys"])):
            text = " ".join(line.text.split())
            if key in skip or not text or len(text) > 60:
                continue
            prev = lines[i - 1] if i else None
            if prev is not None and abs(prev.x0 - line.x0) < 2 and len(prev.text) >= long and 0 < line.top - prev.bottom < prev.size:
                continue  # the end of a paragraph
            font = common.base_font(max(line.fonts, key=line.fonts.get)) if line.fonts else ""
            g = groups.setdefault((round(line.x0), round(line.size * 2) / 2, font), {
                "x0": round(line.x0), "size": round(line.size * 2) / 2, "font": font, "bold": bool(common.BOLD.search(font)),
                "count": 0, "pages": [], "next_x0": Counter(), "examples": [], "_lines": []})
            g["count"] += 1
            g["pages"].append(p["page"])
            g["_lines"].append((p["page"], text))  # for --init's question, which lines a rule catches; not printed
            nxt = next((l for l, k in zip(lines[i + 1:], p["repeat_keys"][i + 1:]) if k not in skip), None)
            if nxt is not None:
                g["next_x0"][round(nxt.x0 - line.x0)] += 1
            if len(g["examples"]) < 3:
                g["examples"].append({"page": p["page"], "text": text, "next": " ".join(nxt.text.split())[:40] if nxt is not None else ""})
    out = sorted((g for g in groups.values() if g["count"] >= 2), key=lambda g: (-g["count"], g["x0"]))[:25]
    for g in out:
        g["pages"] = common.ranges(sorted(set(g["pages"])))
        g["next_x0"] = [{"dx": dx, "count": n} for dx, n in g["next_x0"].most_common(2)]
    return out


def survey(pdf_path: Path, show_repeats: bool = False, with_lines: bool = False) -> dict:
    """The shape of one PDF as counts."""
    import pdfplumber

    started = time.time()
    measures: dict = {}
    pages_lines: list[list] = []
    per_page: list[dict] = []
    sizes, fonts = Counter(), Counter()
    with pdfplumber.open(str(pdf_path)) as pdf:
        marks = common.outline(pdf)
        rep_objects = pdf_figures.repeated_objects(pdf)
        n_pages = len(pdf.pages)
        for i, whole in enumerate(pdf.pages):
            page = common.upright(whole)
            regions = common.reading_regions(page, fwt.page_fixed_fonts(page, [fwt.MONO_FONT]))  # lines are read per column, as pdf_convert reads them
            lines = []
            for r in regions:
                got = fwt.page_lines(common.region_view(page, regions, r), i + 1, measures, common.WORD_GAP)
                for line in got:
                    line.cols = len(regions) > 1
                lines += got
            chars = [c for c in page.chars if str(c.get("text") or "").strip()]
            for c in chars:
                sizes[round(float(c.get("size") or 0) * 2) / 2] += 1
                fonts[common.base_font(str(c.get("fontname", "")))] += 1
            tables = pdf_figures.table_bboxes(page)
            scan = pdf_figures.is_scan(page)
            figs = [] if scan else pdf_figures.page_figures(whole, i + 1, rep_objects, tables)
            height = float(page.height)
            per_page.append({
                "page": i + 1, "chars": len(chars), "images": len(page.images),
                "vector_objects": len(page.lines) + len(page.rects) + len(page.curves),
                "vector_figures": sum(1 for f in figs if f.kind != "raster"), "raster_figures": sum(1 for f in figs if f.kind == "raster"),
                "tables": len(tables), "scan": scan, "no_text": not chars, "columns": len(regions) > 1,
                "unmapped": sum(1 for c in chars if str(c.get("text")).startswith("(cid:")),
                "toc": common.looks_like_toc([l.text for l in lines]),
                "repeat_keys": [common.repeat_key(l.text, l.top - float(page.bbox[1]), height) for l in lines],
            })
            pages_lines.append(lines)
            whole.close()
    measured = fwt.fixed_width_fonts(measures)
    fwt.mark_fixed_width(pages_lines, measured, [fwt.MONO_FONT])
    rep = common.repeated([set(p["repeat_keys"]) for p in per_page])
    runs = common.repeated_in_runs([[(l.top, k) for l, k in zip(lines, p["repeat_keys"])] for p, lines in zip(per_page, pages_lines)], rep)
    if runs:  # not a section's name set larger or bold elsewhere, where it is a heading
        size_of = {k: max(l.size for ls, p in zip(pages_lines, per_page) for l, kk in zip(ls, p["repeat_keys"]) if kk == k) for k in runs}
        for ls, p in zip(pages_lines, per_page):
            for l, kk in zip(ls, p["repeat_keys"]):
                if kk in runs:
                    continue
                norm = re.sub(r"\d+", "#", " ".join(l.text.split()))
                font = max(l.fonts, key=l.fonts.get) if l.fonts else ""
                for k in [k for k in runs if k[0] == norm and (l.size > size_of[k] + 0.5 or common.BOLD.search(font))]:
                    runs.discard(k)
    body = sizes.most_common(1)[0][0] if sizes else 0.0

    fixed_fonts = sorted({f for f in fonts if fwt.MONO_FONT.search(f)} | {common.base_font(m) for m in measured})
    body_font = fonts.most_common(1)[0][0] if fonts else ""
    body_mono = body_font in fixed_fonts
    font_lines, mono_lines, numbered, captions = Counter(), Counter(), [], defaultdict(list)
    repeat_lines, repeat_text = 0, Counter()
    lines_found = short_lines(per_page, pages_lines, rep | runs) if with_lines else None
    flow = []  # the words of each line in reading order, running lines and contents pages aside
    for pi, (p, lines) in enumerate(zip(per_page, pages_lines)):
        for li, (line, key) in enumerate(zip(lines, p["repeat_keys"])):
            main = common.base_font(max(line.fonts, key=line.fonts.get)) if line.fonts else ""
            font_lines[main] += 1
            if line.mono:
                mono_lines[main] += 1
            if key in rep or key in runs:
                repeat_lines += 1
                repeat_text[key[0]] += 1
                continue
            if not p["toc"]:
                flow.append((pi, li, p["page"], len(common.tokens(line.text))))
            cap = common.caption(line.text)
            if cap:
                captions[cap[0] + ":" + cap[2]].append((p["page"], cap[1]))
            if p["toc"] or (line.mono and not body_mono):
                continue  # a contents page, or a character-drawn block in a proportional body
            num = common.numbering(line.text)
            if num:
                bold = bool(common.BOLD.search(main))
                numbered.append({"scheme": num[0], "value": num[1], "size": round(line.size * 2) / 2, "bold": bold, "page": p["page"], "x0": round(line.x0, 1), "len": len(line.text), "cols": line.cols,
                                 "text": " ".join(line.text.casefold().split()), "at": (pi, li), "line": " ".join(line.text.split())})
        del p["repeat_keys"]

    # numbering: by scheme, then by the size and weight its lines are set in
    single = [l.x0 for lines in pages_lines for l in lines if not l.cols]
    body_x0 = statistics.median(single) if single else 0.0
    left_x0 = min((l.x0 for lines in pages_lines for l in lines), default=0.0)
    schemes: dict[str, dict] = {}
    for item in numbered:
        s = schemes.setdefault(item["scheme"], {"label": common.SCHEME_LABEL[item["scheme"]], "count": 0, "styles": {}})
        s["count"] += 1
        style = f"{item['size']:g}{'b' if item['bold'] else ''}"
        g = s["styles"].setdefault(style, {"size": item["size"], "bold": item["bold"], "count": 0, "next": 0, "restart": 0, "break": 0, "break_pages": [], "_prev": None, "_x0": [], "_len": [], "_text": set(), "_cols": 0})
        g["_text"].add(item["text"])
        how = common.step(g["_prev"], item["value"])
        g["_prev"] = item["value"]
        g["count"] += 1
        g[how] += 1
        g["_x0"].append(item["x0"])
        g["_cols"] += item["cols"]
        g["_len"].append(item["len"])
        if how == "break" and len(g["break_pages"]) < 5:
            g["break_pages"].append(item["page"])
    headings = []
    for key, s in schemes.items():
        for style, g in s["styles"].items():
            share = (g["next"] + g["restart"]) / g["count"]
            g["in_sequence"] = round(share, 2)
            xs = g.pop("_x0")
            x0, length = statistics.median(xs), statistics.median(g.pop("_len"))
            g.pop("_prev")
            larger = g["size"] >= body + 0.5 or g["bold"]
            # same size as the body: a heading stands apart by its place (outdented or centred)
            moved = not larger and abs(g["size"] - body) < 0.5 and key not in LIST_SCHEMES and length <= 50 and abs(x0 - body_x0) >= 3 and not g.pop("_cols")
            g.pop("_cols", None)
            enough = g["count"] >= 2 or (g["next"] == 1 and (larger or moved))  # one Appendix A, one 1.1.1
            if enough and share >= 0.7 and length <= 90 and (larger or moved):
                headings.append({"scheme": key, "label": s["label"], "size": g["size"], "bold": g["bold"], "by": "size" if larger else "position",
                                 "count": g["count"], "break_pages": g["break_pages"], "pattern": common.SCHEME_PATTERN[key],
                                 "x0_min": min(xs), "x0_max": max(xs), "body_x0": body_x0, "_text": g["_text"]})
            g.pop("_text")
    # a group placed apart whose lines repeat the headings set by size is a contents list
    styled = set().union(*[h["_text"] for h in headings if h["by"] == "size"])
    headings = [h for h in headings if h["by"] == "size" or len(h["_text"] & styled) < 0.5 * len(h["_text"])]
    for h in headings:
        h.pop("_text")
    headings.sort(key=lambda h: (-h["size"], not h["bold"], DEPTH.get(h["scheme"], 1)))
    level, last = 0, None
    for h in headings:
        k = (h["size"], h["bold"], DEPTH.get(h["scheme"], 1))
        if k != last:
            level, last = level + 1, k
        h["level"] = level

    # the words under each level-1 heading, so the split can be decided without a count by hand
    top = [h for h in headings if h["level"] == 1]
    starts = {it["at"]: it for it in numbered if any(it["scheme"] == h["scheme"] and it["size"] == h["size"] and it["bold"] == h["bold"]
                                                     and (h["by"] == "size" or h["x0_min"] <= it["x0"] <= h["x0_max"]) for h in top)}
    sections, before = [], 0
    for pi, li, page, n in flow:
        if (pi, li) in starts:
            sections.append({"n": len(sections) + 1, "page": page, "words": 0, **({"text": starts[(pi, li)]["line"]} if with_lines else {})})
        elif sections:
            sections[-1]["words"] += n
        else:
            before += n

    scans = [p["page"] for p in per_page if p["scan"]]
    no_text = [p["page"] for p in per_page if p["no_text"] and not p["scan"]]
    vec = [p["page"] for p in per_page if p["vector_figures"]]
    breaks = sorted({pg for h in headings for pg in h["break_pages"]})
    out = {
        "file": pdf_path.name, "pages": n_pages, "chars": sum(p["chars"] for p in per_page),
        "bookmarks": {"count": len(marks), "depth": max((m[0] for m in marks), default=0)},
        "sizes": [{"size": s, "chars": n} for s, n in sizes.most_common()], "body_size": body,
        "fonts": [{"font": f, "chars": n, "lines": font_lines.get(f, 0), "fixed_width": f in fixed_fonts,
                   "by": ("name" if fwt.MONO_FONT.search(f) else "measure") if f in fixed_fonts else "", "fixed_width_lines": mono_lines.get(f, 0)} for f, n in fonts.most_common()],
        "body_fixed_width": body_mono, "body_x0": round(body_x0, 1),
        "language": common.language_of(" ".join(l.text for lines in pages_lines for l in lines)),
        "numbering": schemes, "headings": headings,
        "top_sections": {"labels": sorted({h["label"] for h in top}), "words_before_first": before, "sections": sections},
        "toc_pages": [p["page"] for p in per_page if p["toc"]],
        "scan_pages": scans, "no_text_pages": no_text,
        "raster_pages": [p["page"] for p in per_page if p["raster_figures"]], "raster_figures": sum(p["raster_figures"] for p in per_page),
        "vector_figure_pages": vec, "vector_figures": sum(p["vector_figures"] for p in per_page),
        "table_pages": [p["page"] for p in per_page if p["tables"]], "tables": sum(p["tables"] for p in per_page),
        "column_pages": [p["page"] for p in per_page if p["columns"]],
        "unmapped_glyphs": {"count": sum(p["unmapped"] for p in per_page), "pages": [p["page"] for p in per_page if p["unmapped"]]},
        "captions": {k: {"count": len(v), "pages": common.ranges(sorted({pg for pg, _ in v})), "numbers": [n for _, n in v]} for k, v in sorted(captions.items())},
        "running_lines": {"kinds": len(rep | runs), "lines": repeat_lines, "on_runs_of_pages": len(runs)},
        "look_here": {"numbering_breaks": breaks, "scans": scans, "vector_figures": vec},
        "per_page": per_page, "seconds": round(time.time() - started, 1),
    }
    if show_repeats:
        out["running_lines"]["text"] = sorted(repeat_text)
    if lines_found is not None:
        out["short_lines"] = lines_found
    return out


def text_report(s: dict) -> str:
    r = common.ranges
    lines = [f"{s['file']}: {s['pages']} pages, {s['chars']:,} characters, bookmarks {s['bookmarks']['count']} (depth {s['bookmarks']['depth']}); {s['seconds']} s"]
    sz = s["sizes"]
    lines.append("sizes by characters: " + ", ".join(f"{x['size']:g}{' body' if x['size'] == s['body_size'] else ''} ({x['chars']:,})" for x in sz[:8]) + (f", {len(sz) - 8} more" if len(sz) > 8 else ""))
    fl = []
    for f in s["fonts"][:8]:
        mono = f", fixed-width by {f['by']}, {f['fixed_width_lines']} lines" if f["fixed_width"] else ""
        fl.append(f"{f['font']} {f['chars']:,} chars in {f['lines']} lines{mono}")
    lines.append("fonts: " + "; ".join(fl) + (f"; {len(s['fonts']) - 8} more" if len(s["fonts"]) > 8 else ""))
    if s["body_fixed_width"]:
        lines.append("the body itself is set in a fixed-width font: convert with fixed_width.drawn_only")
    if s["numbering"]:
        lines.append("numbering at line starts (size, b = bold: lines, in sequence, restarts):")
        for key, n in sorted(s["numbering"].items(), key=lambda kv: -kv[1]["count"]):
            parts = []
            for style, g in sorted(n["styles"].items(), key=lambda kv: -kv[1]["count"])[:4]:
                brk = f", breaks p. {', '.join(map(str, g['break_pages']))}" if g["break_pages"] else ""
                parts.append(f"{style}: {g['count']}, {g['in_sequence']:.0%}" + (f", {g['restart']} restarts" if g["restart"] else "") + brk)
            lines.append(f"  {n['label']:<10} {n['count']:>5}  " + "; ".join(parts))
    if s["headings"]:
        lines.append("headings, as the survey reads them: " + "; ".join(f"{h['label']} at {h['size']:g}{' bold' if h['bold'] else ''}{' by position' if h['by'] == 'position' else ''} = level {h['level']}" for h in s["headings"]))
    else:
        lines.append("headings: no numbering scheme stands out by size, weight or position")
    lines.append(f"contents pages: {r(s['toc_pages']) or 'none'}; pages read in two columns: {r(s['column_pages']) or 'none'}")
    lines.append(f"pictures: raster figures {s['raster_figures']} on p. {r(s['raster_pages']) or '-'}; vector figures {s['vector_figures']} on p. {r(s['vector_figure_pages']) or '-'}; ruled tables {s['tables']} on p. {r(s['table_pages']) or '-'}")
    lines.append(f"no text layer: scans p. {r(s['scan_pages']) or '-'}" + (f"; empty p. {r(s['no_text_pages'])}" if s["no_text_pages"] else ""))
    if s["unmapped_glyphs"]["count"]:
        lines.append(f"glyphs with no text mapping, read as (cid:N): {s['unmapped_glyphs']['count']} on p. {r(s['unmapped_glyphs']['pages'])}")
    if s["captions"]:
        lines.append("captions: " + "; ".join(f"{k.split(':')[1]}: {v['count']} caption{'s' if v['count'] > 1 else ''}, numbered "
                                              + ", ".join(v["numbers"][:8]) + (", ..." if len(v["numbers"]) > 8 else "") + f" (p. {v['pages']})" for k, v in s["captions"].items()))
    ts = s["top_sections"]
    if ts["sections"]:
        shown = ts["sections"][:40]
        lines.append(f"words under each level-1 heading ({', '.join(ts['labels'])}): {ts['words_before_first']:,} before the first; "
                     + "; ".join(f"#{x['n']} p. {x['page']}" + (f" {x['text']!r}" if "text" in x else "") + f": {x['words']:,}" for x in shown)
                     + (f"; {len(ts['sections']) - 40} more" if len(ts["sections"]) > 40 else ""))
    rl = s["running_lines"]
    lines.append(f"running lines: {rl['kinds']} kinds, {rl['lines']} lines" + (f", {rl['on_runs_of_pages']} kinds on runs of pages" if rl["on_runs_of_pages"] else "")
                 + ("" if "text" in rl else " (--show-repeats prints them)"))
    for t in rl.get("text", []):
        lines.append(f"  {t}")
    if "short_lines" in s:
        lines.append("short lines by left edge, size and font (text printed as --lines asks):")
        for g in s["short_lines"]:
            nxt = ", ".join(f"{n['dx']:+d} in {n['count']}" for n in g["next_x0"])
            lines.append(f"  x0 {g['x0']:>4} {g['size']:g} {g['font']}: {g['count']} lines, p. {g['pages']}" + (f"; next line x0 {nxt}" if nxt else ""))
            for e in g["examples"]:
                lines.append(f"      p. {e['page']}: {e['text']!r}" + (f" -> {e['next']!r}" if e["next"] else ""))
    lh = s["look_here"]
    look = []
    if lh["numbering_breaks"]:
        look.append(f"heading numbering breaks on p. {r(lh['numbering_breaks'])}")
    if lh["scans"]:
        look.append(f"scans p. {r(lh['scans'])} (pdf_figures.py --page N, read by vision)")
    if lh["vector_figures"]:
        look.append(f"vector figures p. {r(lh['vector_figures'])}")
    lines.append("look here: " + ("; ".join(look) if look else "nothing stands out"))
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path, nargs="+")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--show-repeats", action="store_true", help="print the running lines' text")
    ap.add_argument("--lines", action="store_true", help="print the short lines grouped by left edge, size and font")
    args = ap.parse_args(argv)
    for p in args.pdf:
        if not p.is_file():
            ap.error(f"no such file: {p}")
    results = [survey(p, args.show_repeats, args.lines) for p in args.pdf]
    for s in results:
        for g in s.get("short_lines", []):
            g.pop("_lines", None)
    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], ensure_ascii=False, indent=1))
    else:
        print("\n\n".join(text_report(s) for s in results))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
