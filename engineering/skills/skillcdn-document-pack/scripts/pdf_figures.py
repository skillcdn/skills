#!/usr/bin/env python3
"""Find the figures of a PDF, render each to PNG, and print the Markdown for it.

A figure drawn with vector graphics has no image to extract: it is lines, curves and boxes, and
its labels are text a converter would pour into the body. This script finds such drawings, and
the raster images that cover a real area, renders each region to a PNG, and prints for each the
image link (alt text left empty for the agent to write), the caption when one is there, and the
words inside the region in reading order, marked as the figure's words.

    python pdf_figures.py <pdf> --out <dir>                 every figure, PNGs into <dir>
    python pdf_figures.py <pdf> --out <dir> --pages 3-9     only these pages
    python pdf_figures.py <pdf> --out <dir> --dpi 200       sharper (default 150)
    python pdf_figures.py <pdf> --out <dir> --page 6        the whole page 6, for a scan read by vision
    python pdf_figures.py <pdf> --out <dir> --json          the figures as data
    python pdf_figures.py <pdf> --out <dir> --language ko   the last line of each in Korean

How it decides:

- Lines, curves and rectangles are grouped by proximity (8 pt). Left out first: the rules of a
  table pdfplumber finds (not a grid of mostly empty cells, nor one around a plot's curves),
  anything at the same place on four in ten pages (running rules, logos), underlines under
  text, page frames and invisible or white shapes.
- A group is a figure when it is at least 36 x 24 pt, has three objects or a curve, and is not
  only parallel rules, stacked bands (row shading), a frame around text (a note, a shaded block)
  or rules next to a Table caption; a lone frame is a figure only with a caption. A few rules
  around mostly fixed-width text are a character-drawn block, left to the text.
- A raster image is a figure when it is at least 40 x 40 pt and under 85% of the page; a page with
  no text and a large image is a scan, named and not rendered unless --page asks.
- Labels just outside the shapes (axis ticks, side notes) join the region; a full body line does
  not. A caption (Figure 3, Fig. 3, 그림 3-1, ...) within 40 pt above or below joins it.
- Panels side by side under one caption are one figure. The PNG is the region with a 6 pt
  margin, rendered by pypdfium2; files are named
  <pdf stem>-p<page>-<n>.png, so a second run writes the same names.
- The figure's last line is "*Figure words, page N of the original:* ..." (or "*Figure, page N
  of the original.*"), in Korean when the figures' text is mostly Hangul (--language sets it):
  "*\uadf8\ub9bc \uc18d \uae00\uc790, \uc6d0\ubcf8 N\ucabd:* ...".

Exit 0, or 2 on a usage error. Needs pdfplumber (MIT) and pypdfium2 (Apache/BSD) to render.
Reads nothing but the PDF; runs nothing from it.
"""

from __future__ import annotations

import argparse
import json
import statistics
import struct
import sys
import zlib
from dataclasses import asdict, dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pdfpack_common as common  # noqa: E402

GAP = 8.0


@dataclass
class Figure:
    page: int
    bbox: tuple[float, float, float, float]  # x0, top, x1, bottom in PDF points from the page's top left
    kind: str  # vector or raster
    objects: int = 0
    caption: str = ""
    caption_bbox: tuple[float, float, float, float] | None = None
    words: list[str] = field(default_factory=list)  # the lines of words inside, in reading order
    file: str = ""


# --- geometry ------------------------------------------------------------------------------------


def box(o) -> tuple[float, float, float, float]:
    return float(o["x0"]), float(o["top"]), float(o["x1"]), float(o["bottom"])


def near(a, b, gx: float, gy: float | None = None) -> bool:
    gy = gx if gy is None else gy
    return a[0] - gx <= b[2] and b[0] - gx <= a[2] and a[1] - gy <= b[3] and b[1] - gy <= a[3]


def inside(pt_box, region, pad: float = 0.0) -> bool:
    cx, cy = (pt_box[0] + pt_box[2]) / 2, (pt_box[1] + pt_box[3]) / 2
    return region[0] - pad <= cx <= region[2] + pad and region[1] - pad <= cy <= region[3] + pad


def union(a, b):
    return min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])


def groups(boxes: list[tuple], gap: float) -> list[list[int]]:
    """Indexes of boxes grouped by proximity, through a grid of cells."""
    parent = list(range(len(boxes)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    cell, grid = 48.0, {}
    for i, b in enumerate(boxes):
        seen = set()
        for gx in range(int((b[0] - gap) // cell), int((b[2] + gap) // cell) + 1):
            for gy in range(int((b[1] - gap) // cell), int((b[3] + gap) // cell) + 1):
                bucket = grid.setdefault((gx, gy), [])
                for j in bucket:
                    if j not in seen and find(i) != find(j) and near(b, boxes[j], gap):
                        parent[find(i)] = find(j)
                    seen.add(j)
                bucket.append(i)
    out: dict[int, list[int]] = {}
    for i in range(len(boxes)):
        out.setdefault(find(i), []).append(i)
    return list(out.values())


def object_key(o) -> tuple:
    return (o.get("object_type", "image"), *(int(round(v)) for v in box(o)))


def repeated_objects(pdf, sample: int = 40) -> set:
    """Objects (and images) at the same place on four in ten of the sampled pages."""
    n = len(pdf.pages)
    if n < 3:
        return set()
    picks = sorted({round(i * (n - 1) / max(1, min(sample, n) - 1)) for i in range(min(sample, n))})
    keys = []
    for i in picks:
        page = pdf.pages[i]
        keys.append({object_key(o) for o in page.lines + page.rects + page.curves + page.images})
        page.close()
    return common.repeated(keys)


def segments(words: list[dict]) -> list[dict]:
    """Words joined into line segments: one row, no gap wider than twice the font size."""
    rows: list[list[dict]] = []
    for w in sorted(words, key=lambda w: (round(float(w["top"]) / 2.5), float(w["x0"]))):
        if rows and abs(float(rows[-1][-1]["top"]) - float(w["top"])) <= 2.5:
            rows[-1].append(w)
        else:
            rows.append([w])
    out = []
    for row in rows:
        row.sort(key=lambda w: float(w["x0"]))
        cur = [row[0]]
        for w in row[1:]:
            size = float(cur[-1].get("size") or (float(cur[-1]["bottom"]) - float(cur[-1]["top"])))
            if float(w["x0"]) - float(cur[-1]["x1"]) > 2.0 * max(size, 4.0):
                out.append(cur)
                cur = [w]
            else:
                cur.append(w)
        out.append(cur)
    return [
        {"text": " ".join(str(w["text"]) for w in seg), "x0": min(float(w["x0"]) for w in seg), "top": min(float(w["top"]) for w in seg),
         "x1": max(float(w["x1"]) for w in seg), "bottom": max(float(w["bottom"]) for w in seg), "size": float(seg[0].get("size") or 0)}
        for seg in out
    ]


# --- finding -------------------------------------------------------------------------------------


def white(color) -> bool:
    if color is None:
        return False
    vals = list(color) if isinstance(color, (list, tuple)) else [color]
    try:
        vals = [float(v) for v in vals]
    except (TypeError, ValueError):
        return False
    return (len(vals) == 4 and all(v <= 0.01 for v in vals)) or (len(vals) in (1, 3) and all(v >= 0.99 for v in vals))


def text_columns(page, bbox: tuple, bands: list[tuple] | None) -> list[list[str]] | None:
    """The rows of a table whose rules are only horizontal: columns where the words of most rows
    start after a wide gap. bands: the rows the rules draw, when there is a rule under every row."""
    try:
        words = page.crop(bbox).extract_words(**common.WORD_GAP)
    except Exception:
        return None
    if not words:
        return None
    lines: list[list[dict]] = []
    for w in sorted(words, key=lambda w: (round(float(w["top"]) / 2), float(w["x0"]))):
        if lines and abs(float(lines[-1][0]["top"]) - float(w["top"])) <= 2:
            lines[-1].append(w)
        else:
            lines.append([w])
    starts: list[float] = []
    for ln in lines:
        ln.sort(key=lambda w: float(w["x0"]))
        size = statistics.median(float(w["bottom"]) - float(w["top"]) for w in ln)
        starts += [float(w["x0"]) for i, w in enumerate(ln) if i == 0 or float(w["x0"]) - float(ln[i - 1]["x1"]) > 1.2 * size]
    cols: list[list[float]] = []
    for x in sorted(starts):
        if cols and x - cols[-1][-1] <= 4:
            cols[-1].append(x)
        else:
            cols.append([x])
    cols = [c for c in cols if len(c) >= max(2, 0.4 * len(lines))]
    if len(cols) < 2:
        return None
    edges = [min(c) - 2 for c in cols]
    use_bands = bands and len(bands) >= 0.7 * len(lines)
    groups = [[w for ln in lines for w in ln if b[1] - 1 <= float(w["top"]) and float(w["bottom"]) <= b[3] + 1] for b in bands] if use_bands else lines
    rows = []
    for g in groups:
        cells = [""] * len(edges)
        for w in sorted(g, key=lambda w: (round(float(w["top"]) / 2), float(w["x0"]))):
            i = max(k for k, e in enumerate(edges) if e <= float(w["x0"])) if float(w["x0"]) >= edges[0] else 0
            cells[i] = (cells[i] + " " + str(w["text"])).strip()
        if any(cells):
            rows.append(cells)
    return rows if len(rows) >= 2 else None


def ruled_tables(page) -> list[dict]:
    """The tables a page draws with rules: {"bbox", "rows"}. rows is None for rules that hold no
    columns of text (they are still no figure). A grid of mostly empty cells, or one around a
    plot's curves, is no table."""
    out = []
    try:
        found = page.find_tables()
    except Exception:
        return out
    curves = [box(c) for c in page.curves if min(float(c["x1"]) - float(c["x0"]), float(c["bottom"]) - float(c["top"])) >= 2]
    for t in found:
        try:
            rows = t.extract()
        except Exception:
            continue
        bbox = tuple(float(v) for v in t.bbox)
        if not rows or len(rows) < 2 or sum(1 for c in curves if c[0] >= bbox[0] - 1 and c[2] <= bbox[2] + 1 and c[1] >= bbox[1] - 1 and c[3] <= bbox[3] + 1) > 2:
            continue
        if max(len(r) for r in rows) < 2:
            bands = [tuple(float(v) for v in r.bbox) for r in getattr(t, "rows", [])]
            out.append({"bbox": bbox, "rows": text_columns(page, bbox, bands)})
            continue
        cells = [c for r in rows for c in r]
        if sum(1 for c in cells if not (c or "").strip()) > 0.5 * len(cells):
            continue
        out.append({"bbox": bbox, "rows": rows})
    return out


def table_bboxes(page) -> list[tuple]:
    return [t["bbox"] for t in ruled_tables(page)]


def edge_or_fill(b: tuple, region: tuple) -> bool:
    """An object that only frames a region: a rule along an edge, a rounded corner, the frame
    itself, or a fill behind it all."""
    near = lambda a, c: abs(a - c) < 2.0  # noqa: E731
    w, h, rw, rh = b[2] - b[0], b[3] - b[1], region[2] - region[0], region[3] - region[1]
    if w * h >= 0.8 * rw * rh:
        return True
    if h < 2.0:
        return near(b[1], region[1]) or near(b[3], region[3])
    if w < 2.0:
        return near(b[0], region[0]) or near(b[2], region[2])
    if w < 12 and h < 12:
        return (near(b[0], region[0]) or near(b[2], region[2])) and (near(b[1], region[1]) or near(b[3], region[3]))
    return near(b[0], region[0]) and near(b[2], region[2]) and near(b[1], region[1]) and near(b[3], region[3])


def page_figures(page, number: int, repeated: set = frozenset(), tables: list[tuple] | None = None, mono=None) -> list[Figure]:
    """The figures of one pdfplumber page. mono(fontname) -> bool says a font is fixed-width."""
    pw, ph = float(page.width), float(page.height)
    ox, oy = float(page.bbox[0]), float(page.bbox[1])
    tables = table_bboxes(page) if tables is None else tables
    chars = [c for c in page.chars if str(c.get("text") or "").strip()]
    flat = common.upright(page)  # the words read across; a sideways axis label only widens a region
    try:
        words = flat.extract_words(keep_blank_chars=False, use_text_flow=False, extra_attrs=["size"], **common.WORD_GAP)
    except Exception:
        words = flat.extract_words()
    segs = segments(words)
    sideways = [box(c) for c in chars if not c.get("upright", True)]

    objs = []
    for o in page.lines + page.rects + page.curves:
        b = box(o)
        w, h = b[2] - b[0], b[3] - b[1]
        if (w > 0.9 * pw and h > 0.8 * ph) or (w < 0.5 and h < 0.5):
            continue
        if not o.get("stroke", True) and (not o.get("fill", False) or white(o.get("non_stroking_color"))):
            continue  # invisible, or white on white
        if object_key(o) in repeated or any(near(b, t, 2.0) and b[0] >= t[0] - 2 and b[2] <= t[2] + 2 and b[1] >= t[1] - 2 and b[3] <= t[3] + 2 for t in tables):
            continue
        if h < 2.0 and w > 4 and any(-1.0 <= b[1] - float(c["bottom"]) <= 3.5 and float(c["x0"]) < b[2] and float(c["x1"]) > b[0] for c in chars):
            continue  # an underline
        objs.append((b, o.get("object_type", "")))
    if len(objs) > 6000:  # a page drawn in vectors throughout: one region
        objs = [(tuple((min(b[0] for b, _ in objs), min(b[1] for b, _ in objs), max(b[2] for b, _ in objs), max(b[3] for b, _ in objs))), "curve")]

    figures: list[Figure] = []
    for idx in groups([b for b, _ in objs], GAP):
        members = [objs[i] for i in idx]
        region = members[0][0]
        for b, _ in members[1:]:
            region = union(region, b)
        w, h = region[2] - region[0], region[3] - region[1]
        curves = sum(1 for _, t in members if t == "curve")
        if w < 36 or h < 24 or (len(members) < 3 and not curves):
            continue
        if all(b[3] - b[1] < 2.0 for b, _ in members) or all(b[2] - b[0] < 2.0 for b, _ in members):
            continue  # rules only
        if len(members) >= 2 and all(t == "rect" for _, t in members) and len({(round(b[0]), round(b[2])) for b, _ in members}) == 1:
            continue  # stacked bands: row shading
        inner = [c for c in chars if inside(box(c), region)]
        if mono and inner and not curves and len(members) <= 8 and sum(1 for c in inner if mono(str(c.get("fontname", "")))) >= 0.5 * len(inner):
            continue  # a frame around a character-drawn block
        density = sum((float(c["x1"]) - float(c["x0"])) * (float(c["bottom"]) - float(c["top"])) for c in inner) / max(1.0, w * h)
        frame = all(edge_or_fill(b, region) for b, _ in members)
        if (frame and density > 0.1) or (density > 0.18 and not curves and len(members) <= 8):
            continue  # a box of text: a note, a quotation, a shaded block
        figures.append(Figure(page=number, bbox=region, kind="frame" if frame else "vector", objects=len(members)))

    for im in page.images:
        b = box(im)
        b = (max(b[0], ox), max(b[1], oy), min(b[2], ox + pw), min(b[3], oy + ph))
        w, h = b[2] - b[0], b[3] - b[1]
        if w < 40 or h < 40 or w * h > 0.85 * pw * ph or object_key(im) in repeated:
            continue
        hit = next((f for f in figures if near(f.bbox, b, 2.0)), None)
        if hit:
            hit.bbox, hit.kind = union(hit.bbox, b), "raster"
        else:
            figures.append(Figure(page=number, bbox=b, kind="raster", objects=1))

    # labels next to the shapes join the region; a full body line does not
    for f in figures:
        for _ in range(2):
            for s in segs:
                sb = (s["x0"], s["top"], s["x1"], s["bottom"])
                width = f.bbox[2] - f.bbox[0]
                if common.caption(s["text"]) or s["x1"] - s["x0"] > 1.1 * width:
                    continue
                if near(sb, f.bbox, 12.0, 6.0) and sb[0] >= f.bbox[0] - 40 and sb[2] <= f.bbox[2] + 40:
                    f.bbox = union(f.bbox, sb)
            for cb in sideways:
                if near(cb, f.bbox, 12.0, 6.0):
                    f.bbox = union(f.bbox, cb)

    # merge regions that now touch
    merged: list[Figure] = []
    for f in sorted(figures, key=lambda f: (f.bbox[1], f.bbox[0])):
        hit = next((m for m in merged if near(m.bbox, f.bbox, 2.0)), None)
        if hit:
            hit.bbox, hit.objects = union(hit.bbox, f.bbox), hit.objects + f.objects
            hit.kind = "raster" if "raster" in (hit.kind, f.kind) else ("vector" if "vector" in (hit.kind, f.kind) else "frame")
        else:
            merged.append(f)

    # captions
    used: set[int] = set()
    for f in merged:
        best, table = None, None
        for i, s in enumerate(segs):
            cap = common.caption(s["text"])
            if i in used or not cap:
                continue
            if s["x1"] < f.bbox[0] - 20 or s["x0"] > f.bbox[2] + 20:
                continue
            below, above = s["top"] - f.bbox[3], f.bbox[1] - s["bottom"]
            dist = below if -2 <= below <= 40 else (above + 0.5 if -2 <= above <= 40 else None)
            if dist is not None and cap[0] != "figure":
                table = table if table is not None and table < dist else dist
            elif dist is not None and (best is None or dist < best[0]):
                best = (dist, i)
        if table is not None and (best is None or table < best[0]):
            f.kind = "table"  # rules next to a table's caption: a table pdfplumber did not find
            continue
        if best:
            i = best[1]
            used.add(i)
            lines, last = [segs[i]], segs[i]
            lo, hi = min(f.bbox[0], last["x0"]), max(f.bbox[2], last["x1"])  # the caption's column, not the one beside it
            below_it = sorted((s for s in segs if s["top"] > last["top"] + 1 and min(s["x1"], hi) - max(s["x0"], lo) >= 0.5 * (s["x1"] - s["x0"])), key=lambda s: (s["top"], s["x0"]))
            for s in below_it[:3]:
                gap = s["top"] - last["bottom"]
                if 0 <= gap < 0.8 * max(1.0, last["bottom"] - last["top"]) and not common.numbering(s["text"]) and not common.caption(s["text"]) and not inside((s["x0"], s["top"], s["x1"], s["bottom"]), f.bbox):
                    lines.append(s)
                    last = s
                else:
                    break
            f.caption = " ".join(s["text"] for s in lines)
            f.caption_bbox = (min(s["x0"] for s in lines), min(s["top"] for s in lines), max(s["x1"] for s in lines), max(s["bottom"] for s in lines))
    merged = [f for f in merged if f.kind != "table" and (f.kind != "frame" or f.caption)]
    # panels side by side under one caption are one figure
    for f in [f for f in merged if not f.caption]:
        for g in merged:
            if g is f or not g.caption_bbox:
                continue
            overlap = min(f.bbox[3], g.bbox[3]) - max(f.bbox[1], g.bbox[1])
            if overlap >= 0.5 * min(f.bbox[3] - f.bbox[1], g.bbox[3] - g.bbox[1]) and g.caption_bbox[0] < f.bbox[2] and g.caption_bbox[2] > f.bbox[0]:
                g.bbox, g.objects, f.kind = union(g.bbox, f.bbox), g.objects + f.objects, "merged"
                break
    merged = [f for f in merged if f.kind != "merged"]
    for f in merged:
        f.words = [s["text"] for s in segs if inside((s["x0"], s["top"], s["x1"], s["bottom"]), f.bbox, 1.0)]
    return merged


def is_scan(page) -> bool:
    """No text, and an image over half the page."""
    if any(str(c.get("text") or "").strip() for c in page.chars[:20]):
        return False
    area = float(page.width) * float(page.height)
    return any((float(i["x1"]) - float(i["x0"])) * (float(i["bottom"]) - float(i["top"])) > 0.5 * area for i in page.images)


def find_figures(pdf_path: Path, pages: set[int] | None = None, mono=None) -> tuple[list[Figure], list[int]]:
    """The figures of the document (or of the pages given) and the pages that are scans."""
    import pdfplumber

    figures, scans = [], []
    with pdfplumber.open(str(pdf_path)) as pdf:
        rep = repeated_objects(pdf)
        for i, page in enumerate(pdf.pages):
            if pages and i + 1 not in pages:
                continue
            if is_scan(page):
                scans.append(i + 1)
            else:
                figures += page_figures(page, i + 1, rep, mono=mono)
            page.close()
    return figures, scans


# --- rendering -----------------------------------------------------------------------------------


def write_png(path: Path, width: int, height: int, stride: int, data: bytes, channels: int) -> None:
    """A PNG from raw RGB, RGBA or gray rows, with the standard library."""
    ctype = {1: 0, 3: 2, 4: 6}[channels]
    raw = b"".join(b"\x00" + data[y * stride: y * stride + width * channels] for y in range(height))

    def chunk(tag: bytes, body: bytes) -> bytes:
        return struct.pack(">I", len(body)) + tag + body + struct.pack(">I", zlib.crc32(tag + body) & 0xFFFFFFFF)

    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, ctype, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def render(doc, page_no: int, out: Path, dpi: int, bbox: tuple | None = None, margin: float = 6.0) -> Path:
    """Render a region (x0, top, x1, bottom from the page's top left) or the whole page to PNG.
    doc is an open pypdfium2 PdfDocument."""
    page = doc[page_no - 1]
    pw, ph = page.get_size()
    crop = (0, 0, 0, 0)
    if bbox:
        x0, top, x1, bottom = max(0, bbox[0] - margin), max(0, bbox[1] - margin), min(pw, bbox[2] + margin), min(ph, bbox[3] + margin)
        crop = (x0, ph - bottom, pw - x1, top)
    bitmap = page.render(scale=dpi / 72.0, crop=crop, rev_byteorder=True)
    write_png(out, bitmap.width, bitmap.height, bitmap.stride, bytes(bitmap.buffer), bitmap.n_channels)
    page.close()
    return out


def render_all(pdf_path: Path, figures: list[Figure], out_dir: Path, dpi: int = 150) -> None:
    """Render every figure into out_dir and set its file name."""
    import pypdfium2 as pdfium

    out_dir.mkdir(parents=True, exist_ok=True)
    doc = pdfium.PdfDocument(str(pdf_path))
    count: dict[int, int] = {}
    for f in figures:
        count[f.page] = count.get(f.page, 0) + 1
        f.file = f"{pdf_path.stem}-p{f.page:03d}-{count[f.page]}.png"
        render(doc, f.page, out_dir / f.file, dpi, f.bbox)
    doc.close()


def snippet(f: Figure, link_dir: str = "images", alt: str = "", caption: str | None = None, lang: str = "en") -> str:
    """The Markdown for a figure: the image, the caption, the figure's words and its page, the
    last line in the document's language (en, ko)."""
    parts = [f"![{alt}]({link_dir}/{f.file})"]
    cap = f.caption if caption is None else caption
    if cap:
        parts.append(cap)
    words = " · ".join(f.words)
    marks = common.MARKS.get(lang, common.MARKS["en"])
    parts.append(marks["figure_words"].format(n=f.page, words=words) if words else marks["figure"].format(n=f.page))
    return "\n\n".join(parts)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--out", type=Path, required=True, help="the folder the PNGs go into")
    ap.add_argument("--pages", default=None, help="pages counted from 1: 3-9,12")
    ap.add_argument("--page", type=int, default=None, help="render this whole page, nothing else")
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--language", choices=common.LANGUAGES, help="the language of the figure-words line (default: ko when the figures' text is mostly Hangul, else en)")
    args = ap.parse_args(argv)
    if not args.pdf.is_file():
        ap.error(f"no such file: {args.pdf}")
    if args.page:
        import pypdfium2 as pdfium

        doc = pdfium.PdfDocument(str(args.pdf))
        if not 1 <= args.page <= len(doc):
            ap.error(f"page {args.page} is not in 1-{len(doc)}")
        args.out.mkdir(parents=True, exist_ok=True)
        out = render(doc, args.page, args.out / f"{args.pdf.stem}-page{args.page:03d}.png", args.dpi)
        print(json.dumps({"page": args.page, "file": str(out)}) if args.json else f"page {args.page}: {out}")
        return 0
    import pdfplumber

    with pdfplumber.open(str(args.pdf)) as pdf:
        total = len(pdf.pages)
    pages = common.page_set(args.pages, total) if args.pages else None
    from fixed_width_text import MONO_FONT

    figures, scans = find_figures(args.pdf, pages, mono=lambda name: bool(MONO_FONT.search(name)))
    render_all(args.pdf, figures, args.out, args.dpi)
    if args.json:
        print(json.dumps({"figures": [asdict(f) for f in figures], "scans": scans}, ensure_ascii=False, indent=1))
        return 0
    lang = args.language or common.language_of(" ".join([f.caption or "" for f in figures] + [w for f in figures for w in f.words]))
    for f in figures:
        print(f"<!-- {f.kind}, page {f.page}, {args.out / f.file} -->")
        print(snippet(f, lang=lang))
        print()
    tail = f"; pages without a text layer: {common.ranges(scans)} (render with --page N and read)" if scans else ""
    print(f"{len(figures)} figures ({sum(f.kind == 'raster' for f in figures)} raster, {sum(f.kind != 'raster' for f in figures)} vector), {sum(1 for f in figures if f.caption)} with a caption{tail}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
