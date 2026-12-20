"""What the pdf_* scripts share: page ranges, numbering schemes, captions, running lines, tokens.

Not run on its own. Standard library only; the scripts import it from their own folder.
"""

from __future__ import annotations

import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass


# pdfplumber parts two words where the gap is over 0.15 of the font size, not over 3 pt: a
# justified line of a TeX paper has narrower gaps than 3 pt between its words.
WORD_GAP = {"x_tolerance_ratio": 0.15}


def upright(page):
    """The page without its rotated characters (a margin stamp, a sideways label)."""
    return page.filter(lambda o: o.get("object_type") != "char" or o.get("upright", True))


# --- pages -------------------------------------------------------------------------------------


def page_set(spec, total: int) -> set[int]:
    """Pages counted from 1 from "1-3, 7, 10-" or a list of such strings and numbers."""
    if spec is None or spec == "":
        return set()
    items = spec if isinstance(spec, (list, tuple)) else [spec]
    out: set[int] = set()
    for item in items:
        for part in str(item).split(","):
            part = part.strip()
            if not part:
                continue
            lo, dash, hi = part.partition("-")
            a = int(lo) if lo.strip() else 1
            b = (int(hi) if hi.strip() else total) if dash else a
            out.update(range(max(1, a), min(total, b) + 1))
    return out


def ranges(pages) -> str:
    """1, 2, 3, 5, 7, 8 -> "1-3, 5, 7-8"."""
    nums = sorted(set(pages))
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if i == j else f"{nums[i]}-{nums[j]}")
        i = j + 1
    return ", ".join(out)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


# --- numbering at line starts --------------------------------------------------------------------

HANGUL_ORDER = "가나다라마바사아자차카타파하"
_H = f"[{HANGUL_ORDER}]"
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}

# key, how it is shown, the pattern at a line start (groups: the number), the pattern a profile uses
SCHEMES = [
    ("chapter_ko", "제N장", r"^제\s*(\d+)\s*장", r"^제\s*\d+\s*장"),
    ("section_ko", "제N절", r"^제\s*(\d+)\s*절", r"^제\s*\d+\s*절"),
    ("article_ko", "제N조", r"^제\s*(\d+)\s*조(?!의)", r"^제\s*\d+\s*조"),
    ("chapter", "Chapter N", r"^(?:Chapter|CHAPTER)\s+(\d+)\b", r"^(?:Chapter|CHAPTER)\s+\d+\b"),
    ("appendix", "Appendix A", r"^(?:Appendix|APPENDIX|부록)\s*([A-Z]|\d{1,2})\b", r"^(?:Appendix|APPENDIX|부록)\s*(?:[A-Z]|\d{1,2})\b"),
    ("roman", "I.", r"^([IVXLC]{1,6})\.\s+\S", r"^[IVXLC]{1,6}\.\s"),
    ("decimal4", "N.N.N.N", r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.?\s+\S", r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\.?\s"),
    ("decimal3", "N.N.N", r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.?\s+\S", r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.?\s"),
    ("decimal2", "N.N", r"^(\d{1,3})\.(\d{1,3})\.?\s+\S", r"^\d{1,3}\.\d{1,3}\.?\s"),
    ("decimal1", "N.", r"^(\d{1,3})\.\s+\S", r"^\d{1,3}\.\s"),
    ("bare", "N Title", r"^(\d{1,2})\s+[A-Z가-힣]", r"^\d{1,2}\s+[A-Z가-힣]"),
    ("paren_close", "N)", r"^(\d{1,3})\)\s*\S", r"^\d{1,3}\)"),
    ("paren", "(N)", r"^\((\d{1,3})\)\s*\S", r"^\(\d{1,3}\)"),
    ("hangul_dot", "가.", rf"^({_H})\.\s*\S", rf"^{_H}\.\s"),
    ("hangul_paren", "(가)", rf"^\(({_H})\)\s*\S", rf"^\({_H}\)"),
    ("hangul_close", "가)", rf"^({_H})\)\s*\S", rf"^{_H}\)"),
]
_COMPILED = [(k, label, re.compile(p), prof) for k, label, p, prof in SCHEMES]
SCHEME_LABEL = {k: label for k, label, _, _ in SCHEMES}
SCHEME_PATTERN = {k: prof for k, _, _, prof in SCHEMES}


def roman_value(s: str) -> int | None:
    total, prev = 0, 0
    for ch in reversed(s):
        v = ROMAN[ch]
        total = total - v if v < prev else total + v
        prev = max(prev, v)
    return total if 0 < total < 200 and _to_roman(total) == s else None


def _to_roman(n: int) -> str:
    out = ""
    for v, s in ((100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v:
            out += s
            n -= v
    return out


def numbering(text: str) -> tuple[str, tuple[int, ...]] | None:
    """The scheme a line starts with and its number as a tuple, or None."""
    t = text.strip()
    for key, _, rx, _ in _COMPILED:
        m = rx.match(t)
        if not m:
            continue
        vals: list[int] = []
        for g in m.groups():
            if g.isdigit():
                vals.append(int(g))
            elif g in HANGUL_ORDER:
                vals.append(HANGUL_ORDER.index(g) + 1)
            elif key == "roman":
                v = roman_value(g)
                if v is None:
                    break
                vals.append(v)
            elif len(g) == 1 and g.isupper():
                vals.append(ord(g) - 64)
        else:
            return key, tuple(vals)
    return None


def step(prev: tuple[int, ...] | None, cur: tuple[int, ...]) -> str:
    """How a number follows the one before it in the same scheme: next, restart or break."""
    if prev is None:
        return "next" if cur[-1] == 1 else "break"
    if cur[:-1] == prev[:-1]:
        if cur[-1] == prev[-1] + 1:
            return "next"
        return "restart" if cur[-1] == 1 else "break"
    if cur[:-1] > prev[:-1] and cur[-1] == 1:
        return "next"  # a new parent, counted from one
    return "restart" if cur[-1] == 1 else "break"


# --- captions ------------------------------------------------------------------------------------

CAPTION = re.compile(r"^(Figure|FIGURE|Fig\.|FIG\.|Table|TABLE|그림|표|<그림>|<표>|\[그림\]|\[표\])\s*(\d+(?:[-.]\d+)?)(?![\d])")
FIGURE_KINDS = {"Figure": "figure", "FIGURE": "figure", "Fig.": "figure", "FIG.": "figure", "그림": "figure", "<그림>": "figure", "[그림]": "figure"}


def caption(text: str) -> tuple[str, str, str] | None:
    """(kind, label, word) for a caption line: ("figure", "3-1", "그림"); None when it is not one.
    A line that goes on in lower case after the number is a sentence that names a figure."""
    m = CAPTION.match(text.strip())
    if not m:
        return None
    rest = text.strip()[m.end():]
    if "\uac00" <= rest[:1] <= "\ud7a3":
        return None  # 그림 3과 같이: a sentence
    rest = rest.lstrip(" .:-")
    if rest[:1].isalpha() and rest[:1].islower():
        return None  # Figure 3 shows: a sentence
    return FIGURE_KINDS.get(m.group(1), "table"), m.group(2), m.group(1)


# --- lines that repeat on most pages -------------------------------------------------------------


ROMAN_PAGE = re.compile(r"(?i)(\bpage\s+)[ivxlcdm]+\b|^(\W*)[ivxlcdm]+(\W*)$")
PAGE_NUMBER = r"(?:\d+|[ivxlcdmIVXLCDM]+)"


def repeat_key(text: str, top: float, height: float) -> tuple[str, int] | None:
    """A line in the top 15% or the bottom 20% of a page (the margins of fixed_width_text.dropped),
    by its text with digits as # and its place; a page number in roman numerals ([Page ii], - iv -)
    is a # too."""
    if height <= 0 or 0.15 * height < top < 0.8 * height:
        return None
    norm = re.sub(r"\d+", "#", re.sub(r"\s+", " ", text.strip()))
    norm = ROMAN_PAGE.sub(lambda m: (m.group(1) or m.group(2) or "") + "#" + (m.group(3) or ""), norm)
    return (norm, int(round(top / 6.0))) if norm else None


def repeated(keys_by_page: list[set]) -> set:
    """The keys found on at least four in ten pages (and three pages at least)."""
    n = len(keys_by_page)
    if n < 3:
        return set()
    count = Counter(k for keys in keys_by_page for k in set(keys) if k is not None)
    return {k for k, c in count.items() if c >= max(3, 0.4 * n)}


def repeated_in_runs(pages: list[list[tuple[float, tuple | None]]], known: set, run: int = 3) -> set:
    """Keys at the edge of the page on `run` pages in a row or more (two, where two other texts
    do so at the same place), outside the four-in-ten share: a section's name over its pages. pages: per page, (top, key) of each line. A key counts
    on a page only when nothing but running lines stands between it and the page's edge."""
    edge_pages: dict[tuple, list[int]] = {}
    for n, lines in enumerate(pages):
        ordered = sorted(lines, key=lambda x: x[0])
        for seq in (ordered, ordered[::-1]):
            for _, key in seq:
                if key is None:
                    break
                if key not in known and len(key[0]) <= 60:
                    edge_pages.setdefault(key, []).append(n)
                    break
    best: dict[tuple, int] = {}
    for key, ns in edge_pages.items():
        ns = sorted(set(ns))
        longest = cur = 1
        for a, b in zip(ns, ns[1:]):
            cur = cur + 1 if b == a + 1 else 1
            longest = max(longest, cur)
        best[key] = longest
    # two pages in a row are enough where two other texts do the same at that place: a slot of section names
    slot = Counter(k[1] for k, n in best.items() if n >= 2)
    return {k for k, n in best.items() if n >= run or (n >= 2 and slot[k[1]] >= 3)}


def as_pattern(norm: str) -> str:
    """A running line's normalized text as a regex for drop_lines: # a number, a page number in
    roman numerals too where it stands after "Page" or alone."""
    parts = norm.split("#")
    out = re.escape(parts[0])
    for i, part in enumerate(parts[1:], 1):
        page = re.search(r"(?i)page\s*$", parts[i - 1]) or not re.sub(r"[\W#]", "", norm)
        out += (PAGE_NUMBER if page else r"\d+") + re.escape(part)
    return "^" + out.replace("\\ ", r"\s*") + "$"


# --- tables of contents --------------------------------------------------------------------------

TOC_LINE = re.compile(r"\S.*?(?:\.{3,}|\u2026{2,}|·{3,}|\s{2,}|\s)\s*\d{1,4}\s*$")
TOC_TITLE = re.compile(r"^\s*(contents|table of contents|목\s*차|차\s*례)\s*$", re.I)


def looks_like_toc(lines: list[str]) -> bool:
    """A page whose lines end in page numbers, most of them after leaders."""
    lines = [l for l in lines if l.strip()]
    if len(lines) < 4:
        return False
    ends = sum(1 for l in lines if TOC_LINE.match(l))
    leaders = sum(1 for l in lines if re.search(r"\.{3,}|\u2026{2,}|·{3,}", l))
    titled = any(TOC_TITLE.match(l) for l in lines[:5])
    numbered = sum(1 for l in lines if numbering(l))
    if len(lines) >= 8 and (numbered >= 0.8 * len(lines) or (titled and numbered >= 0.4 * len(lines))):
        return True  # a contents list without page numbers, as HTML-made PDFs have
    return ends >= 0.5 * len(lines) and (leaders >= 0.3 * len(lines) or (titled and ends >= 0.6 * len(lines)))


# --- tokens --------------------------------------------------------------------------------------

TOKEN = re.compile(r"[가-힣]+|[^\W\d_]+|\d+")


def tokens(text: str) -> list[str]:
    """Words, Hangul runs and numbers, case folded."""
    return [t.casefold() for t in TOKEN.findall(text)]


def slug(text: str, fallback: str = "section") -> str:
    words = re.findall(r"[A-Za-z0-9]+", text.lower())
    if words and any(re.search(r"[a-z]", w) for w in words):
        return "-".join(words)[:48].strip("-")
    nums = re.findall(r"\d+", text)
    return f"{fallback}-{'-'.join(nums[:3])}" if nums else fallback


# --- scanned pages ---------------------------------------------------------------------------

# The lines the converter writes, in the document's language; both forms are read in either.
MARKS = {
    "en": {"transcribed": "*Transcribed from the image of page {n} of the original.*",
           "figure_words": "*Figure words, page {n} of the original:* {words}", "figure": "*Figure, page {n} of the original.*",
           "figure_alt": "Figure on page {n} of the original", "scan_left": "*Page {n} of the original is a scanned image, not transcribed here.*"},
    "ko": {"transcribed": "*\uc6d0\ubcf8 {n}\ucabd\uc758 \uc774\ubbf8\uc9c0\uc5d0\uc11c \uc62e\uaca8 \uc801\uc740 \uae00.*",
           "figure_words": "*\uadf8\ub9bc \uc18d \uae00\uc790, \uc6d0\ubcf8 {n}\ucabd:* {words}", "figure": "*\uadf8\ub9bc, \uc6d0\ubcf8 {n}\ucabd.*",
           "figure_alt": "\uc6d0\ubcf8 {n}\ucabd\uc758 \uadf8\ub9bc", "scan_left": "*\uc6d0\ubcf8 {n}\ucabd\uc740 \uc2a4\uce94\ud55c \uc774\ubbf8\uc9c0\uc774\uba70, \uc5ec\uae30\uc5d0 \uc62e\uaca8 \uc801\uc9c0 \uc54a\uc558\uc2b5\ub2c8\ub2e4.*"},
}
LANGUAGES = tuple(MARKS)
TRANSCRIBED = re.compile(r"^\*(?:Transcribed from the image of page (\d+) of the original|\uc6d0\ubcf8 (\d+)\ucabd\uc758 \uc774\ubbf8\uc9c0\uc5d0\uc11c \uc62e\uaca8 \uc801\uc740 \uae00)\.\*\s*$")
FIGURE_END = re.compile(r"^\*(?:Figure words, page \d+ of the original:\*.*|Figure, page \d+ of the original\.\*|"
                        r"\uadf8\ub9bc \uc18d \uae00\uc790, \uc6d0\ubcf8 \d+\ucabd:\*.*|\uadf8\ub9bc, \uc6d0\ubcf8 \d+\ucabd\.\*)$")

# What stands in for words nobody could write: a figure's alternative text that only names its page, and
# the line of a scanned page left untranscribed (pdf_convert.py --unseen). Both forms are read in either.
FIGURE_ALT = re.compile(r"^(?:Figure on page (\d+) of the original|\uc6d0\ubcf8 (\d+)\ucabd\uc758 \uadf8\ub9bc)$")
SCAN_LEFT = re.compile(r"^\*(?:Page (\d+) of the original is a scanned image, not transcribed here|\uc6d0\ubcf8 (\d+)\ucabd\uc740 \uc2a4\uce94\ud55c \uc774\ubbf8\uc9c0\uc774\uba70, \uc5ec\uae30\uc5d0 \uc62e\uaca8 \uc801\uc9c0 \uc54a\uc558\uc2b5\ub2c8\ub2e4)\.\*\s*$")


# The reason a scanned page left untranscribed goes into the profile's accept_loss with, on the user's
# word; a later run with a model that sees finds the page by its line and rewrites the reason.
UNSEEN_REASON = "scanned, not transcribed: no model that takes pictures"


def placeholder_alt(page: int, lang: str = "en") -> str:
    """The alternative text of a figure nobody has looked at: its page, and nothing of what it shows."""
    return MARKS.get(lang, MARKS["en"])["figure_alt"].format(n=page)


def placeholder_page(alt: str) -> str | None:
    """The page a placeholder alternative text names, in either language; None for any other text."""
    m = FIGURE_ALT.match(alt.strip())
    return (m.group(1) or m.group(2)) if m else None


def scan_left_line(page: int, lang: str = "en") -> str:
    """The line that stands where a scanned page's text would, while nobody has read the page."""
    return MARKS.get(lang, MARKS["en"])["scan_left"].format(n=page)


def scan_left_page(line: str) -> str | None:
    """The page such a line names, in either language; None for another line."""
    m = SCAN_LEFT.match(line.strip())
    return (m.group(1) or m.group(2)) if m else None


def transcribed_line(page: int, lang: str = "en") -> str:
    """The line a scanned page's text is written under, in place of an image of the page."""
    return MARKS.get(lang, MARKS["en"])["transcribed"].format(n=page)


def transcribed_page(line: str) -> str | None:
    """The page number a transcription line names, in either language; None for another line."""
    m = TRANSCRIBED.match(line.strip())
    return (m.group(1) or m.group(2)) if m else None


def language_of(text: str) -> str:
    """ko when Hangul syllables make three in ten of the letters, else en."""
    hangul = len(re.findall("[\uac00-\ud7a3]", text))
    latin = len(re.findall("[A-Za-z]", text))
    return "ko" if hangul and hangul >= 0.3 * (hangul + latin) else "en"


# --- fonts ---------------------------------------------------------------------------------------

BOLD = re.compile(r"bold|black|heavy|semibold|demi|medi|,b$|-b$|bd$", re.I)


def base_font(name: str) -> str:
    """A font's name without its subset tag: ABCDEF+Gulim -> Gulim."""
    return re.sub(r"^[A-Z]{6}\+", "", name or "")


def outline(pdf) -> list[tuple[int, str]]:
    """The bookmarks of an open pdfplumber document: (depth from 1, title)."""
    try:
        from pdfminer.utils import decode_text

        out = []
        for level, title, *_ in pdf.doc.get_outlines():
            if isinstance(title, bytes):
                title = decode_text(title)
            out.append((int(level), str(title or "").strip()))
        return out
    except Exception:
        return []


# --- columns -------------------------------------------------------------------------------------


def reading_regions(page, fixed: set[str] | frozenset = frozenset()) -> list[tuple]:
    """The page cut into regions read in order: one, or bands of one or two columns. fixed: the
    page's fixed-width fonts by name. A row with characters of such a font on both sides of a
    gap may be a row of a table drawn with characters, so it says nothing of columns: twelve
    other rows have to show them."""
    x0p, y0p, x1p, y1p = (float(v) for v in page.bbox)
    whole = [(x0p, y0p, x1p, y1p)]
    chars = [c for c in page.chars if str(c.get("text") or "").strip()]
    rows: dict[int, list[tuple[float, float, bool]]] = {}
    for c in chars:
        rows.setdefault(int(float(c["top"]) // 3), []).append((float(c["x0"]), float(c["x1"]), str(c.get("fontname", "")) in fixed))
    if len(rows) < 12:
        return whole
    w = x1p - x0p
    best = None
    for x in range(int(x0p + 0.3 * w), int(x0p + 0.7 * w), 2):
        blocked = left = right = n = 0
        for spans in rows.values():
            if any(a - 3 < x < b + 3 for a, b, _ in spans):
                blocked += 1
            elif any(m and b < x for a, b, m in spans) and any(m and a > x for a, b, m in spans):
                continue
            else:
                left += any(b < x for a, b, _ in spans)
                right += any(a > x for a, b, _ in spans)
            n += 1
        if n >= 12 and blocked <= 0.05 * len(rows) and min(left, right) >= 0.3 * n and (best is None or blocked < best[0]):
            best = (blocked, x)
    if not best:
        return whole
    gx = best[1]
    bands: list[list] = []  # [spanning, top, bottom]
    for key in sorted(rows):
        span = any(a - 3 < gx < b + 3 for a, b, _ in rows[key])
        top, bottom = key * 3.0, key * 3.0 + 3.0
        if bands and bands[-1][0] == span:
            bands[-1][2] = bottom
        else:
            bands.append([span, top, bottom])
    out = []
    for i, (span, top, bottom) in enumerate(bands):
        top = y0p if i == 0 else (bands[i - 1][2] + top) / 2
        bottom = y1p if i == len(bands) - 1 else (bottom + bands[i + 1][1]) / 2
        out += [(x0p, top, x1p, bottom)] if span else [(x0p, top, gx, bottom), (gx, top, x1p, bottom)]
    return out


def right_column(page, r: tuple) -> int:
    """1 for a region that is the right column of a two-column band, else 0."""
    return int(r[0] > float(page.bbox[0]) + 1)


def region_of(regions: list[tuple], b: tuple) -> int:
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    for i, r in enumerate(regions):
        if r[0] <= cx <= r[2] and r[1] <= cy <= r[3]:
            return i
    return min(range(len(regions)), key=lambda i: abs((regions[i][1] + regions[i][3]) / 2 - cy))


def region_view(page, regions: list[tuple], r: tuple):
    """The page with only the characters whose centre is in region r (a crop would keep a line
    that crosses the region's edge in both regions)."""
    if len(regions) == 1:
        return page

    def keep(o) -> bool:
        if o.get("object_type") != "char":
            return True
        cx, cy = (float(o["x0"]) + float(o["x1"])) / 2, (float(o["top"]) + float(o["bottom"])) / 2
        return r[0] <= cx < r[2] and r[1] <= cy < r[3]

    return page.filter(keep)
