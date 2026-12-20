#!/usr/bin/env python3
"""Check that a pack of Markdown files kept the words of each page of a PDF.

    python pdf_check.py <pdf> <file or folder>...                      the Markdown to check
    python pdf_check.py <pdf> <set dir> --profile profile.json         with the profile it was made by
    python pdf_check.py <pdf> <set dir> --json                         the result as data
    options: --threshold 0.9 (the share of a page's words that must be found)

How it decides:

- A page's words are the tokens of its text layer (words, Hangul runs, numbers, case folded),
  less its running lines: the profile's drop_lines, or without a profile the lines at the same
  place on four in ten pages. Pages the profile drops (drop_pages, toc_pages) are not checked.
- The Markdown is the files whose front-matter source names this PDF, when there are any; else
  every file given. A word is found when a run of five words it stands in is found in one file
  (a run the document has n times and the Markdown m times counts min(1, m/n)), or, for a word
  used at most twice, the word alone: so common words do not hide a lost paragraph, and order
  across files does not matter. A page is also asked about when seven of ten words in a row are
  missing (words of three letters or more; a formula's symbols do not count). The words of a
  table drawn with rules count as a bag against the Markdown's tables, as cells are read across
  in the PDF and whole in the Markdown. A word hyphenated at a line end, or two words set
  without a space, is found joined or split. Lines are read per column, as pdf_convert reads
  them.
- A scanned page stays a page with no text layer, its transcription written or not: accept_loss
  it once its text is written, or, left untranscribed by pdf_convert.py --unseen, on the user's
  word with the reason the report gives. The line "*Transcribed from the image of page N ...*" (in Korean
  "*\uc6d0\ubcf8 N\ucabd\uc758 \uc774\ubbf8\uc9c0\uc5d0\uc11c \uc62e\uaca8 \uc801\uc740 \uae00.*") is neither a word of the pack nor an
  image.
- A page under the threshold gets the reasons the checker can see: no text layer (a scan), most
  words inside a figure, a contents page, only running lines. A page in the profile's accept_loss
  is not asked again; every other page under the threshold is an unexplained loss.
- Figures: each caption Figure N / Fig. N / 그림 N must stand in the Markdown within eight lines
  of an image link or a code fence (a figure drawn with characters); the counts are shown.
- Tables: each caption Table N / 표 N is looked for within eight lines of a Markdown table, a
  code fence or an image link; one that stands alone is named (not a loss: a table without rules
  is written as paragraphs, its words kept and its columns gone).
- What nobody has looked at yet is named, as pdf_convert.py --unseen writes it: a figure whose
  alternative text names its page alone ("Figure on page N of the original"), which is no loss
  the check counts, and a scanned page whose line says it is not transcribed, which stays a
  page with no text layer until it is accepted as above. Both are for a run with a model that
  sees, and for the delivery until then.
- Rotated characters (a margin stamp) are left out on both sides, as pdf_convert leaves them out.
- Bookmarks, and the entries of the contents pages (the profile's toc_pages; without a profile
  the pages that look like one; an entry is a line of such a page, read without its leaders and
  its page number): the ones whose title stands in no Markdown heading are named (not a loss).
- Fixed-width lines: fixed_width_text.py --check over the same files, with the profile's
  fixed-width options and each page read column by column; lines inside a figure or on a page
  left out are not counted.

Exit 1 when a loss is unexplained, a figure caption has no image, or a fixed-width line is not
kept; 0 otherwise; 2 on a usage error. Needs pdfplumber (MIT). Reads only the PDF, the profile
and the files named; runs nothing from them.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fixed_width_text as fwt  # noqa: E402
import pdf_convert  # noqa: E402
import pdf_figures  # noqa: E402
import pdfpack_common as common  # noqa: E402

IMAGE = re.compile(r"!\[[^\]]*\]\([^)]+\)")
CAPTION_WORD = re.compile(r"(?:Figure|FIGURE|Fig\.|FIG\.|Table|TABLE|\uadf8\ub9bc|\ud45c)[>\]]?\s*\d")  # a line that may name a caption, as common.CAPTION has them
CONTENTS_ENTRY = re.compile(r"^(\S.*?)(?:[\s.\u2026\u00b7]*\s|[.\u2026\u00b7]{2,})(?:\d{1,4}|[ivxl]+)$")  # a title, its leaders, its page number
FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


def markdown_files(given: list[Path]) -> list[Path]:
    out = []
    for g in given:
        if g.is_dir():
            out += sorted(p for p in g.rglob("*.md") if ".convert" not in p.parts)
        elif g.is_file():
            out.append(g)
    return out


def source_of(text: str) -> str:
    m = FRONT.match(text)
    if not m:
        return ""
    s = re.search(r"^source:\s*(.+?)\s*$", m.group(1), re.M)
    return s.group(1).strip("\"'") if s else ""


def pdf_pages(pdf_path: Path, drop: list | None, skip: set[int], tables: bool = True, named: list | None = None, by_width: bool = True,
              toc: set[int] | frozenset = frozenset()) -> tuple[list[dict], list[tuple[int, str]], list]:
    """Each page's lines (with places) and tokens, the bookmarks, the running lines as patterns.
    named, by_width: what makes a font fixed-width, as the profile says it; toc: the contents
    pages among skip, whose lines are read for their entries only."""
    import pdfplumber

    pages = []
    with pdfplumber.open(str(pdf_path)) as pdf:
        marks = common.outline(pdf)
        for i, whole in enumerate(pdf.pages):
            rec = {"page": i + 1, "lines": [], "chars": 0, "skip": i + 1 in skip, "height": 0.0,
                   "drawn": len(whole.images) + len(whole.curves) + len(whole.rects) + len(whole.lines)}
            if not rec["skip"] or i + 1 in toc:
                page = common.upright(whole)
                rec["chars"] = sum(1 for c in page.chars if str(c.get("text") or "").strip())
                h, top0 = float(page.height), float(page.bbox[1])
                rec["height"] = h
                regions = common.reading_regions(page, fwt.page_fixed_fonts(page, named or [fwt.MONO_FONT], by_width))
                ruled = pdf_figures.table_bboxes(page) if tables else []
                items = [it for r in regions for it in common.region_view(page, regions, r).extract_text_lines(layout=False, strip=True, **common.WORD_GAP)]
                for item in items:
                    t = (item.get("text") or "").strip()
                    if t:
                        box = (float(item["x0"]), float(item["top"]), float(item["x1"]), float(item["bottom"]))
                        rec["lines"].append({"text": t, "box": box, "table": any(pdf_figures.inside(box, b, 1.0) for b in ruled),
                                             "top": float(item["top"]) - top0, "key": common.repeat_key(t, float(item["top"]) - top0, h)})
            pages.append(rec)
            whole.close()
    if drop is None:  # no profile: running lines by repetition
        rep = common.repeated([{l["key"] for l in p["lines"]} for p in pages if not p["skip"]])
        drop = [(re.compile(common.as_pattern(k[0])), "margin") for k in sorted(rep)]
        for p in pages:
            p["lines"] = [dict(l, running=l["key"] in rep) for l in p["lines"]]
    else:
        for p in pages:
            p["lines"] = [dict(l, running=fwt.dropped(l["text"], l["top"], p["height"], drop)) for l in p["lines"]]
    return pages, marks, drop


RUN = 5  # words in a run: three let a paragraph of a repetitive text hide in its other passages


def grams(toks: list[str]) -> list[tuple]:
    return [tuple(toks[i:i + RUN]) for i in range(len(toks) - RUN + 1)]


def page_tokens(lines: list[dict], supply: Counter) -> tuple[list[str], list[bool]]:
    """The tokens of a page's lines, and which stand in a ruled table; a word hyphenated over a
    line end counts joined when the Markdown has it joined."""
    out: list[str] = []
    in_table: list[bool] = []
    texts = [l["text"] for l in lines]
    for i, t in enumerate(texts):
        toks = common.tokens(t)
        if out and i > 0 and re.search(r"[^\W\d_]-$", texts[i - 1]) and toks and texts[i][:1].islower():
            joined = out[-1] + toks[0]
            if supply.get(joined):
                out[-1] = joined
                toks = toks[1:]
        out += toks
        in_table += [bool(lines[i].get("table"))] * len(toks)
    return out, in_table


def body_of(text: str) -> str:
    """A file's Markdown without its front-matter and the lines a scanned page's text stands under."""
    return "\n".join(l for l in FRONT.sub("", text).splitlines() if not common.TRANSCRIBED.match(l.strip()) and not common.SCAN_LEFT.match(l.strip()))


def check(pdf_path: Path, files: list[Path], prof: dict | None, threshold: float) -> dict:
    texts = {f: f.read_text(encoding="utf-8") for f in files}
    mine = [f for f, t in texts.items() if Path(source_of(t)).name == pdf_path.name or (prof and prof.get("source") and source_of(t) == prof["source"])]
    files = mine or files
    md = "\n".join(body_of(texts[f]) for f in files)
    supply = Counter(common.tokens(md))
    supply3 = Counter(g for f in files for g in grams(common.tokens(body_of(texts[f]))))
    joined = Counter()  # two words of the Markdown read as one: a PDF writer set them without a space
    for line in md.splitlines():
        toks = common.tokens(line)
        for a, b in zip(toks, toks[1:]):
            if not a.isdigit() and not b.isdigit():
                joined[a + b] += 1

    import pdfplumber

    with pdfplumber.open(str(pdf_path)) as pdf:
        total = len(pdf.pages)
    dropped = set()
    accepted: dict[int, str] = {}
    toc_profile = set()
    if prof:
        toc_profile = common.page_set(prof.get("toc_pages"), total)
        dropped = common.page_set(prof.get("drop_pages"), total) | toc_profile
        for item in prof.get("accept_loss") or []:
            for n in common.page_set(item.get("pages"), total):
                accepted[n] = str(item.get("reason") or "accepted")
    fw = (prof or {}).get("fixed_width", {})
    named = prof["_mono"] if prof else [fwt.MONO_FONT]
    pages, marks, drop = pdf_pages(pdf_path, prof["_drop"] if prof else None, dropped, bool(prof["tables"]) if prof else True, named, fw.get("by_width", True), toc_profile)

    for p in pages:
        p["tokens"], p["in_table"] = page_tokens([l for l in p["lines"] if not l["running"] and not p["skip"]], supply)
    need = Counter(t for p in pages for t in p["tokens"])
    # a table's cells are read across in the PDF and whole in the Markdown: its words count as a bag
    need_t = Counter(t for p in pages for t, b in zip(p["tokens"], p["in_table"]) if b)
    supply_t = Counter(t for l in md.splitlines() if l.lstrip().startswith("|") for t in common.tokens(l))
    rt = {t: min(1.0, supply_t.get(t, 0) / n) for t, n in need_t.items()}
    need3 = Counter(g for p in pages for g in grams(p["tokens"]))
    r1 = {t: min(1.0, (supply.get(t, 0) + joined.get(t, 0)) / n) for t, n in need.items()}
    r3 = {g: min(1.0, supply3.get(g, 0) / n) for g, n in need3.items()}
    for p in pages:  # a word is found when a run of words it stands in is found; a rare word also alone
        toks = p["tokens"]
        score = [0.0] * len(toks)
        for i, g in enumerate(grams(toks)):
            for k in range(i, i + RUN):
                score[k] = max(score[k], r3[g])
        for i, t in enumerate(toks):
            if need[t] <= 2 or len(toks) < RUN:
                score[i] = max(score[i], r1[t])
            if p["in_table"][i]:
                score[i] = max(score[i], rt[t])
        p["score"] = score
    rows, low = [], []
    for p in pages:
        if p["skip"]:
            continue
        n = len(p["tokens"])
        share = sum(p["score"]) / n if n else None
        row = {"page": p["page"], "tokens": n, "found": None if share is None else round(share, 3), "reasons": []}
        if p["chars"] == 0 and p["drawn"]:
            row["reasons"].append("no text layer")
            share = 0.0
        elif n == 0:
            continue  # a blank page, or running lines only
        rows.append(row)
        # words of a letter or two (a formula's symbols) do not make a passage
        flags = [x < 0.5 for t, x in zip(p["tokens"], p["score"]) if len(t) >= 3 or (len(t) == 2 and not t.isascii())]
        run = any(sum(flags[i:i + 10]) >= 7 for i in range(0, max(1, len(flags) - 9)))  # a passage gone, on a page that is long
        if share < threshold or run:
            if run and share >= threshold:
                row["reasons"].append("a passage missing")
            if common.looks_like_toc([l["text"] for l in p["lines"]]):
                row["reasons"].append("looks like a contents page")
            if p["lines"] and all(l["running"] for l in p["lines"]):
                row["reasons"].append("only running lines")
            row["missing"] = [t for t, x in zip(p["tokens"], p["score"]) if x < 0.5][:8]
            row["accepted"] = accepted.get(p["page"], "")
            low.append(row)
    # reasons that need the page's drawings: only for the pages under the threshold
    if low:
        with pdfplumber.open(str(pdf_path)) as pdf:
            rep = pdf_figures.repeated_objects(pdf)
            for row in low:
                if row["tokens"] == 0:
                    continue
                page = pdf.pages[row["page"] - 1]
                figs = pdf_figures.page_figures(page, row["page"], rep)
                lines = [l for l in pages[row["page"] - 1]["lines"] if not l["running"]]
                inside = sum(len(common.tokens(l["text"])) for l in lines if any(pdf_figures.inside(l["box"], f.bbox, 1.0) for f in figs))
                if figs and inside >= 0.5 * max(1, row["tokens"]):
                    row["reasons"].append("most words inside a figure")
                page.close()
    for row in low:
        if not row["reasons"] or row["reasons"] == ["a passage missing"] and row["found"] is not None and row["found"] < threshold:
            row["reasons"].append("words missing from the Markdown")

    # figures and tables: every caption next to what it names
    md_lines = [l for f in files for l in body_of(texts[f]).splitlines()]
    image_at = [i for i, l in enumerate(md_lines) if IMAGE.search(l)]
    fence_at = [i for i, l in enumerate(md_lines) if l.lstrip().startswith(("```", "~~~"))]  # a figure or a table drawn with characters
    table_at = [i for i, l in enumerate(md_lines) if l.lstrip().startswith("|")]
    named_at = [i for i, l in enumerate(md_lines) if CAPTION_WORD.search(l)]
    captions, lonely, table_captions, bare = 0, [], 0, []
    for p in pages:
        if p["skip"]:
            continue
        for l in p["lines"]:
            cap = common.caption(l["text"])
            if not cap:
                continue
            rx = re.compile(re.escape(cap[2]) + r"\s*" + re.escape(cap[1]) + r"(?!\d|[-.]\d)")  # Table 1, not Table 1.2
            hits = [i for i in named_at if rx.search(md_lines[i])]
            if cap[0] == "figure":
                captions += 1
                if not any(abs(i - j) <= 8 for i in hits for j in image_at + fence_at):
                    lonely.append({"page": p["page"], "caption": f"{cap[2]} {cap[1]}", "accepted": accepted.get(p["page"], "")})
            else:
                table_captions += 1
                if not any(abs(i - j) <= 8 for i in hits for j in table_at + fence_at + image_at):
                    bare.append({"page": p["page"], "caption": f"{cap[2]} {cap[1]}"})

    # what nobody has looked at yet: a figure under a placeholder, a scanned page left untranscribed
    unseen_figures, unseen_scans = [], []
    for f in files:
        for l in texts[f].splitlines():
            m = pdf_convert.IMAGE_LINK.match(l.strip())
            if m and common.placeholder_page(m.group(1)):
                unseen_figures.append({"file": str(f), "page": int(common.placeholder_page(m.group(1))), "image": m.group(2)})
            elif common.scan_left_page(l):
                unseen_scans.append({"file": str(f), "page": int(common.scan_left_page(l))})

    # bookmarks and contents entries against headings
    norm = lambda s: re.sub(r"[^\w]+", "", s.casefold())  # noqa: E731
    heads = [norm(l.lstrip("#")) for l in md_lines if re.match(r"^#{1,6}\s", l)]
    headed = lambda t: not norm(t) or any(norm(t) in h or (h and h in norm(t)) for h in heads)  # noqa: E731
    unmatched = [t for _, t in marks if not headed(t)]
    entries: list[str] = []
    for p in pages:
        if p["page"] in toc_profile if prof else common.looks_like_toc([l["text"] for l in p["lines"]]):
            entries += [l["text"] for l in p["lines"] if not l["running"] and not common.TOC_TITLE.match(l["text"]) and re.search(r"[^\W\d_]", l["text"])]
    paged = {t: m.group(1) for t in entries for m in [CONTENTS_ENTRY.match(t)] if m}  # an entry without its leaders and its page number

    # fixed-width lines
    skip = dropped | set(accepted)
    def columns(page) -> list:  # a line is one column's, as pdf_convert reads it
        regions = common.reading_regions(page, fwt.page_fixed_fonts(page, named, fw.get("by_width", True)))
        return [(common.region_view(page, regions, r), common.right_column(page, r)) for r in regions]

    blocks, fw_counts = fwt.read(pdf_path, None, drop, named, fw.get("by_width", True), False, fw.get("drawn_only", False), skip, common.WORD_GAP, True, columns)
    on_pages = {l.page for b in blocks for l in b.src}
    if on_pages and (not prof or prof["figures"].get("on", True)):
        with pdfplumber.open(str(pdf_path)) as pdf:
            rep = pdf_figures.repeated_objects(pdf)
            regions = {}
            for n in on_pages:
                regions[n] = [f.bbox for f in pdf_figures.page_figures(pdf.pages[n - 1], n, rep, mono=lambda name: any(r.search(name) for r in named))]
        for b in blocks:
            keep = [(t, l) for t, l in zip([t for t in b.lines if t.strip()], b.src) if not any(pdf_figures.inside((l.x0, l.top, l.x1, l.bottom), r, 1.0) for r in regions.get(l.page, []))]
            b.lines, b.src = [t for t, _ in keep], [l for _, l in keep]
    fw_found, fw_first = fwt.check(blocks, files)
    fw_total = sum(1 for b in blocks for l in b.lines if l.strip())

    unexplained = [r for r in low if not r["accepted"]]
    lonely_open = [c for c in lonely if not c["accepted"]]
    checked = [r for r in rows if r["tokens"]]
    overall = sum((r["found"] or 0) * r["tokens"] for r in checked) / max(1, sum(r["tokens"] for r in checked))
    return {
        "pdf": pdf_path.name, "files": [str(f) for f in files], "pages": total, "pages_checked": len(rows), "pages_left_out": len(dropped),
        "found_overall": round(overall, 3), "threshold": threshold,
        "low_pages": sorted(low, key=lambda r: (bool(r["accepted"]), r["found"] or 0)), "unexplained": len(unexplained),
        "captions": captions, "image_links": len(image_at), "captions_without_image": lonely, "captions_open": len(lonely_open),
        "table_captions": table_captions, "table_captions_without_table": bare,
        "bookmarks": len(marks), "bookmarks_without_heading": unmatched,
        "contents_entries": len(entries), "contents_entries_without_heading": [paged.get(t, t) for t in entries if not headed(t) and not headed(paged.get(t, t))],
        "fixed_width": {"lines": fw_total, **fw_found, "first": {k: {"page": p, "line": t} for k, (p, t) in fw_first.items()}},
        "figures_not_described": unseen_figures, "scans_not_transcribed": unseen_scans,
        "ok": not unexplained and not lonely_open and fw_found["kept"] == fw_total,
    }


ADVICE = {
    "no text layer": "read its render (pdf_convert puts it in .convert/<stem>/pages/), write its text under its transcription line, then accept_loss it",
    "left unseen": f"left untranscribed by --unseen: on the user's word, accept_loss it with the reason \"{common.UNSEEN_REASON}\"",
    "most words inside a figure": "check the figure's words were written, or accept_loss it",
    "looks like a contents page": "add it to toc_pages",
    "only running lines": "check drop_lines is not too wide",
    "words missing from the Markdown": "read the page against its file: a drop_lines regex too wide, a region that swallowed text, a lost paragraph",
    "a passage missing": "seven of ten words in a row are not in the Markdown: find that passage on the page",
}


def report(r: dict) -> str:
    fw = r["fixed_width"]
    out = [f"{r['pdf']}: {r['pages_checked']} pages checked in {len(r['files'])} files, {r['found_overall']:.1%} of words found; "
           f"{len(r['low_pages'])} pages under {r['threshold']:.0%} ({r['unexplained']} unexplained); "
           f"figure captions {r['captions']}, image links {r['image_links']}, {r['captions_open']} captions without an image; "
           f"table captions {r['table_captions']}, {len(r['table_captions_without_table'])} without a table; "
           f"bookmarks {r['bookmarks'] - len(r['bookmarks_without_heading'])}/{r['bookmarks']} and contents entries "
           f"{r['contents_entries'] - len(r['contents_entries_without_heading'])}/{r['contents_entries']} with a heading; "
           f"fixed-width lines kept {fw['kept']}/{fw['lines']}" + ("" if r["ok"] else " -> NOT OK")]
    left_unseen = {c["page"] for c in r["scans_not_transcribed"]}
    for row in r["low_pages"][:20]:
        found = "-" if row["found"] is None else f"{row['found']:.0%}"
        what = (f"accepted: {row['accepted']}" if row["accepted"] else ADVICE["left unseen"] if row["page"] in left_unseen
                else "; ".join(ADVICE[x] for x in row["reasons"] if x in ADVICE))
        miss = f" (missing: {' '.join(row['missing'][:6])})" if row.get("missing") and not row["accepted"] else ""
        out.append(f"  p. {row['page']:>4} {found:>5} {', '.join(row['reasons'])}{miss}: {what}")
    if len(r["low_pages"]) > 20:
        out.append(f"  ... {len(r['low_pages']) - 20} more pages under the threshold (--json lists them)")
    for c in r["captions_without_image"][:10]:
        out.append(f"  p. {c['page']:>4} {c['caption']}: no image link or code fence within eight lines of it" + (f" (accepted: {c['accepted']})" if c["accepted"] else ""))
    for c in r["table_captions_without_table"][:10]:
        out.append(f"  p. {c['page']:>4} {c['caption']}: no table, code fence or image link within eight lines of it (not a loss); read the page: a table without rules is written as paragraphs")
    if len(r["table_captions_without_table"]) > 10:
        out.append(f"  ... {len(r['table_captions_without_table']) - 10} more table captions without a table (--json lists them)")
    for what in ("bookmarks", "contents_entries"):
        if r[what + "_without_heading"]:
            out.append(f"  {what.replace('_', ' ')} without a heading: {len(r[what + '_without_heading'])} (first: {r[what + '_without_heading'][0]}); a heading rule may be missing")
    if r["figures_not_described"]:
        first = r["figures_not_described"][0]
        out.append(f"  figures not described: {len(r['figures_not_described'])}, their alternative text names their page alone (first: {first['file']}, p. {first['page']}; --json lists them); "
                   "no loss the check counts: someone who sees each picture writes what it shows, and until then the delivery says so")
    if r["scans_not_transcribed"]:
        out.append(f"  scanned pages not transcribed: p. {common.ranges(sorted(c['page'] for c in r['scans_not_transcribed']))}; their text is in the original alone: "
                   "convert again without --unseen with a model that sees, and until then the delivery says so")
    for kind in ("indent", "unfenced", "collapsed", "missing"):
        if kind in fw["first"]:
            out.append(f"  fixed-width {kind}: {fw[kind]} lines, first on p. {fw['first'][kind]['page']}: {fw['first'][kind]['line'].strip()[:70]}")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("files", type=Path, nargs="+", help="Markdown files or folders")
    ap.add_argument("--profile", type=Path)
    ap.add_argument("--threshold", type=float, default=0.9)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if not args.pdf.is_file():
        ap.error(f"no such file: {args.pdf}")
    files = markdown_files(args.files)
    if not files:
        ap.error("no Markdown files in what was given")
    prof = None
    if args.profile:
        try:
            prof = pdf_convert.load_profile(args.profile)
        except pdf_convert.UsageError as e:
            ap.error(str(e))
    r = check(args.pdf, files, prof, args.threshold)
    print(json.dumps(r, ensure_ascii=False, indent=1) if args.json else report(r))
    return 0 if r["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
