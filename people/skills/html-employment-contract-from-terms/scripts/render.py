#!/usr/bin/env python3
"""Renders employment documents from their files: numbered clauses, references, tables, consents, signature blocks, a PDF.

Usage:  python render.py <document.json>... --law <law.json> [--out <folder>] [--draft] [--png] [--check-only]
        python render.py --law-table <law.json> [--out <folder>] [--png]
        python render.py --browser-check

- A document file (references/document-file.md gives its shape) holds the words. The helper numbers the clauses,
  turns every @key@ and @key.paragraph@ into the number it has today, and prints <file>.html and <file>.pdf.
- It stops, with nothing written, on: a law table or a document of another shape than it reads; a row of the table that
  still holds a placeholder (<...>); a cell left empty beside its heading, or a party with no name; a mark it cannot read,
  or a reference to no clause; a clause with no basis; a basis that is not in the law table, that is the law of another
  place, or that the table says does not apply; a table whose last row is not the sum it says it is; a character outside
  the house style, but in a quoted law; Hangul in a document in English; a blank to fill by hand where the signing is
  electronic; and, without --draft, a value still open ([?name]) or, where the signing is electronic, a consent nobody answered.
- It then says what the review reads: the clauses that rest on a row nobody read in full or that depends on something,
  and the rows of the law table that apply and that no clause of the files given cites.
- --draft lets open values and unanswered consents through, marked, with the word draft in the foot of each page.
- With `signed` in the file it writes <file>-signed-fields.pdf: the same document with the signature cells filled.
- --law-table prints the law table itself, a row a rule, for the person who decides.
- --png writes a picture of each page beside the PDF (needs PyMuPDF, which --browser-check tries too; without it, open the PDF and look).
Exit: 0 written; 1 a file has a problem, nothing written; 2 a wrong command line; 4 the HTML alone was written.
Needs Python 3 alone for the checks and the HTML, and Playwright with an installed Chrome or Edge for the PDF.
"""
import argparse
import collections
import datetime
import html
import importlib.util
import json
import os
import re
import sys
import unicodedata

USUAL_FORBIDDEN = {"·": "middle dot", "•": "bullet", "‧": "hyphenation point", "∙": "bullet operator",
                   "\u318d": "Hangul middle dot", "—": "em dash", "–": "en dash", "―": "horizontal bar"}
for _i in range(20):
    USUAL_FORBIDDEN[chr(0x2460 + _i)] = "circled number"
HANGUL = re.compile("[\u1100-\u11ff\u3130-\u318f\uac00-\ud7a3]")
KEY = "[a-zA-Z][a-zA-Z0-9_]*"
REF = re.compile(rf"@({KEY})(?:\.({KEY}))?@")
OPEN = re.compile(r"\[\?([^\]]*)\]")
HAND = "[_]"
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
STRAY = re.compile(r"@[^@\s](?:[^@]*[^@\s])?@|\[\s*[?\uff1f][^\]]*\]?|\[[\s_]*\]|\*\*")  # what is left of a mark that was not written as one
KINDS = ("keep", "key", "heading", "plain", "lines", "quote", "table", "confirm", "signature", "break")
READ = {"original": ("원문 확인", "Original read"), "copy": ("사본 확인", "Copy read"),
        "summary": ("요약만 확인", "Summary only"), "unconfirmed": ("확인 못 함", "Not confirmed")}
APPLIES = {"yes": ("적용", "Applies"), "no": ("적용 안 됨", "Does not apply"), "if": ("조건부", "Depends")}
LAW_KEYS = ("id", "place", "topic", "provision", "inForce", "applies", "why", "effect", "source", "read", "checked")
LETTERS = {"ko": "가나다라마바사아자차카타파하", "en": "abcdefghijklmnopqrstuvwxyz"}
WORDS = {
    "ko": dict(yes="동의함", no="동의하지 않음", signed="(전자서명)", unsigned="(전자서명 예정)", mark="(서명 또는 인)", draft="초안", clause="조항",
               content="내용", confirm="확인", date="날짜"),
    "en": dict(yes="I agree", no="I do not agree", signed="(signed electronically)", unsigned="(to be signed electronically)", mark="", draft="Draft",
               clause="Section", content="What it says", confirm="Confirmed", date="Date"),
}
FONTS = {"ko": "'Malgun Gothic', 'Apple SD Gothic Neo', 'Noto Sans KR', 'Noto Sans CJK KR', sans-serif",
         "en": "Cambria, Georgia, 'Times New Roman', 'Liberation Serif', serif"}
CHANNELS = ("chrome", "msedge", None)

CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; }
body { font-family: @FONT; color: #111; font-size: @SIZE; line-height: @LINE; word-break: keep-all;
       overflow-wrap: break-word; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1 { text-align: center; font-size: 1.95em; font-weight: 700; margin: 0 0 5mm; line-height: 1.3; }
h1.wide { letter-spacing: 9px; text-indent: 9px; }
h2 { font-size: 1.1em; font-weight: 700; margin: 4.6mm 0 1.1mm; break-after: avoid; }
p { margin: 0 0 1.6mm; }
p.lines { white-space: pre-line; margin-bottom: 4mm; }
.par { display: flex; margin: 0 0 1mm; }
.par > .n { flex: none; width: 5.6mm; }
.en .par > .n { width: 9mm; }
.par > .t { flex: 1; }
.sub { display: flex; margin: .5mm 0 .4mm; }
.sub > .n { flex: none; width: 5.4mm; }
.en .sub > .n { width: 7mm; }
.sub > .t { flex: 1; }
table { width: 100%; border-collapse: collapse; margin: 1.4mm 0 2.4mm; font-size: .96em; line-height: 1.5; }
tr { break-inside: avoid; }
th, td { border: .25mm solid #555; padding: 1.3mm 2.2mm; text-align: left; vertical-align: middle; }
th { background: #f3f3f3; font-weight: 700; text-align: center; }
.c { text-align: center; } .r { text-align: right; font-variant-numeric: tabular-nums; }
tr.sum td { font-weight: 700; background: #f8f8f8; }
.keep, .sign { break-inside: avoid; }
.sign { margin-top: 6mm; }
.sign .day { text-align: center; font-size: 1.12em; margin: 0 0 4mm; }
.sign table td { height: 11mm; }
.sign .to { text-align: center; margin-top: 4mm; }
.en .sign .day, .en .sign .to { text-align: left; font-size: 1em; }
.sign .mark { float: right; }
.es b { font-size: 1.15em; margin-right: 1.5mm; }
.es i { font-style: normal; font-size: .85em; color: #444; margin-left: 1mm; white-space: nowrap; }
.lineset { display: flex; gap: 12mm; break-inside: avoid; }
.en .sign { margin-top: 8mm; }
.quote { margin-left: 5.6mm; font-size: .95em; }
.en .quote { margin-left: 9mm; }
.en .quote .quote { margin-left: 7mm; font-size: 1em; }
.lineset > div { flex: 1; }
.lineset .cell { display: flex; align-items: baseline; padding-top: 2.4mm; margin-bottom: 1mm; }
.lineset .cell > span:first-child { flex: none; width: 19mm; color: #333; font-size: .92em; }
.lineset .cell > span:last-child { flex: 1; border-bottom: .25mm solid #555; min-height: 5mm; padding-bottom: .4mm; }
.open { background: #ffe9a8; padding: 0 .8mm; }
.hand { display: inline-block; min-width: 42mm; border-bottom: .25mm solid #777; }
.nb { white-space: nowrap; }
.note { font-size: .92em; color: #333; }
.dense h2 { margin-top: 3.8mm; } .dense .par { margin-bottom: .7mm; }
.compact h1 { margin-bottom: 3mm; font-size: 1.7em; } .compact h2 { margin: 2.8mm 0 .8mm; }
.compact .par { margin-bottom: .5mm; } .compact p { margin-bottom: 1mm; }
.compact table { line-height: 1.38; margin: 1mm 0 1.4mm; } .compact th, .compact td { padding: .8mm 2mm; }
.compact .sign { margin-top: 3mm; } .compact .sign .day { margin-bottom: 2mm; } .compact .sign table td { height: 8.5mm; }
.law td, .law th { font-size: 8.4pt; line-height: 1.42; padding: 1.2mm 1.6mm; vertical-align: top; }
.law .src { overflow-wrap: anywhere; word-break: normal; font-size: 7.4pt; color: #333; }
.law tr.weak td { background: #f6f6f6; }
"""
SIZES = {"normal": ("9.8pt", "1.62"), "dense": ("9.4pt", "1.55"), "compact": ("8.9pt", "1.45")}
EN_SIZES = {"normal": ("11pt", "1.42"), "dense": ("10.4pt", "1.36"), "compact": ("9.6pt", "1.32")}


class Problem(Exception):
    pass


def chain(place):
    """US-CA-SF is governed by its own rules, by US-CA's and by US's."""
    parts = str(place).split("-")
    return {"-".join(parts[:i]) for i in range(1, len(parts) + 1)}


def read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError) as err:
        raise Problem(f"{path}: cannot be read: {err}")
    if not isinstance(data, dict):
        raise Problem(f"{path}: the file is one JSON object")
    return data


def is_day(s):
    try:
        return bool(re.fullmatch(r"\d{4}-\d\d-\d\d", str(s)) and datetime.date.fromisoformat(s))
    except ValueError:
        return False


def check_law(law, path):
    out, seen = [], set()
    if not isinstance(law.get("rows"), list) or not law["rows"] or not all(isinstance(r, dict) for r in law["rows"]):
        return [f"{path}: rows is a list, and each row an object"]
    for i, row in enumerate(law["rows"]):
        where = f"{path}: rows[{i}] {row.get('id', '')}"
        lacks = [k for k in LAW_KEYS if not str(row.get(k, "")).strip()]
        if lacks:
            out.append(f"{where}: no {', '.join(lacks)}" + (" (write 'not shown' where the source gives no day)" if "inForce" in lacks else ""))
        for k in LAW_KEYS:
            if re.match(r"\s*<(?!\s*\d)", str(row.get(k, ""))) or k == "source" and re.search("<[^<>]+>", str(row.get(k, ""))):
                out.append(f"{where}: {k} is still the placeholder {row[k]}: write what the source shows")
        if "checked" not in lacks and not is_day(row["checked"]):
            out.append(f"{where}: checked is the day the text was read, as 2027-02-20, not {row['checked']}")
        if row.get("id") in seen:
            out.append(f"{where}: the id is used twice")
        seen.add(row.get("id"))
        if row.get("read") not in READ:
            out.append(f"{where}: read is one of {', '.join(READ)}")
        if row.get("applies") not in APPLIES:
            out.append(f"{where}: applies is one of {', '.join(APPLIES)}")
        if row.get("read") in ("original", "copy") and not str(row.get("source", "")).startswith("http"):
            out.append(f"{where}: a text that was read has the address it was read at")
        if row.get("place") and row["place"] not in chain(law.get("place", "")):
            out.append(f"{where}: {row.get('place')} is not a place whose law governs {law['place']}")
    return out


def style_of(doc):
    style = doc.get("style")
    if style is None:
        return dict(USUAL_FORBIDDEN), True
    usual = bool(style.get("usual"))
    forbidden = dict(USUAL_FORBIDDEN) if usual else {}
    own = style.get("forbidden", {})
    for chars, name in (own if isinstance(own, dict) else {c: c for c in own}).items():
        for ch in chars:
            forbidden[ch] = name
    return forbidden, bool(style.get("no_bracket_heads", usual))


def strings(value, path):
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from strings(v, f"{path}[{i}]")
    elif isinstance(value, dict):
        for k, v in value.items():
            if k not in ("key", "basis", "as", "align", "consent"):
                yield from strings(v, f"{path}.{k}")


class Document:
    def __init__(self, doc, law, draft):
        self.d, self.law, self.draft = doc, law, draft
        self.lang = doc.get("lang") or "en"
        self.place = str(doc.get("place", ""))
        self.electronic = doc.get("signing") == "electronic"
        self.numbering = doc.get("numbering") or ("article" if doc.get("lang") == "ko" else "section")
        self.w = WORDS.get(self.lang, WORDS["en"])
        self.letters = LETTERS.get(self.lang, LETTERS["en"])
        self.problems, self.weak, self.cited = [], [], set()
        self.num, self.par, self.single, self.here = {}, {}, set(), None

    def bad(self, text):
        if text not in self.problems:
            self.problems.append(text)

    # shape ---------------------------------------------------------------------------------------------------
    def shape(self):
        """A file of another shape prints something nobody wrote: each fault is said, and nothing is rendered."""
        d, text = self.d, lambda v: isinstance(v, str)
        said = lambda v: text(v) and bool(v.strip())
        empty = "is empty: write [?name] for an open value, [_] for a blank to fill by hand, or that there is none"
        for k in ("file", "place", "lang", "title", "blocks", "signing"):
            if not d.get(k):
                self.bad(f"no {k}")
        for k, known in (("signing", ("paper", "electronic")), ("numbering", ("article", "section", "none")), ("density", tuple(SIZES)), ("lang", tuple(WORDS))):
            if d.get(k) and d[k] not in known:
                self.bad(f"{k} is {' or '.join(known)}, not {d[k]}")
        for k, v in (d.get("consents") or {}).items():
            if v is not True and v is not False and v is not None:
                self.bad(f"consent {k}: true, false, or null while nobody has answered, not {json.dumps(v, ensure_ascii=False)}")
        for k in ("file", "title", "footer", "number"):
            if k in d and not text(d[k]):
                self.bad(f"{k} is a string")
        if text(d.get("file")) and re.search(r"[\\/]|\[\s*\?", d["file"]):
            self.bad("file: a name with no folder and no open value in it")

        def cells(row, at, heads=(), total=False):
            label = None  # the heading the cell before this one is
            for j, c in enumerate(row if isinstance(row, list) else [None]):
                if not text(c) and not (isinstance(c, dict) and (text(c.get("consent")) or text(c.get("text", "")))):
                    self.bad(f"{at}: a row is a list of cells, each a string, a consent or a text with th or span")
                words, head = (c.get("text", "") if isinstance(c, dict) else c), j in heads or isinstance(c, dict) and bool(c.get("th"))
                if label and not total and not head and not said(words) and not (isinstance(c, dict) and "consent" in c):
                    self.bad(f"{at}: the cell beside {label} {empty}")
                label = words if head and said(words) else None

        def key(k, at):
            if not text(k) or not re.fullmatch(KEY, k):
                self.bad(f"{at}: the key {k} is no letter followed by letters, digits or _, so no reference finds it")

        def body(items, at):
            if not isinstance(items, list) or not items:
                return self.bad(f"{at}: body is a list of paragraphs and blocks")
            for i, it in enumerate(items):
                here = f"{at}.body[{i}]"
                if text(it):
                    continue
                if isinstance(it, dict) and "text" in it:
                    subs = it.get("items", [])
                    if not text(it["text"]) or not isinstance(subs, list) or not all(text(x) for x in subs):
                        self.bad(f"{here}: a paragraph is a text, and its items are strings: a list inside a list is a clause of its own")
                    elif len(subs) > len(self.letters):
                        self.bad(f"{here}: {len(subs)} items, and the letters end at {len(self.letters)}")
                    if "key" in it:
                        key(it["key"], here)
                elif isinstance(it, dict) and "key" in it:
                    self.bad(f"{here}: a clause stands in blocks, not in another block")
                else:
                    block(it, here, False)

        def block(b, at, top=True):
            kinds = [k for k in KINDS if isinstance(b, dict) and k in b]
            if len(kinds) != 1:
                return self.bad(f"{at}: a block is one of {', '.join(KINDS)}: {json.dumps(b, ensure_ascii=False)[:60]}")
            kind = kinds[0]
            v = b[kind]
            if kind == "key":
                if not top:
                    self.bad(f"{at}: a clause stands in blocks, not in another block")
                key(v, at)
                if not b.get("title") or not text(b["title"]):
                    self.bad(f"{at}: the clause {v} has no title")
                if b.get("basis") and not isinstance(b["basis"], list):
                    self.bad(f"clause {v}: basis is a list, [\"agreed\"] too")
                body(b.get("body"), at)
            elif kind == "heading":
                body(b.get("body"), at)
            elif kind == "keep" or kind in ("lines", "quote"):
                if not isinstance(v, list) or not v:
                    self.bad(f"{at}: {kind} is a list")
                for i, x in enumerate(v if isinstance(v, list) else []):
                    if kind == "keep":
                        block(x, f"{at}.keep[{i}]", top)
                    elif not text(x) and not (kind == "quote" and isinstance(x, list) and all(text(y) for y in x)):
                        self.bad(f"{at}.{kind}[{i}]: a string{', or one list of strings' if kind == 'quote' else ''}")
            elif kind == "table":
                if not isinstance(v, dict) or not isinstance(v.get("rows"), list) or not v["rows"]:
                    return self.bad(f"{at}: a table has rows")
                for i, row in enumerate(v["rows"]):
                    cells(row, at, v.get("th") or (), v.get("sum") is not None and i == len(v["rows"]) - 1)
                if v.get("head"):
                    cells(v["head"], at)
                if v.get("sum") is not None and not all(isinstance(r, list) and v["sum"] < len(r) for r in v["rows"]):
                    self.bad(f"{at}: sum names a column every row has, counted from 0")
            elif kind == "break" and v != "page":
                self.bad(f"{at}: break is page")
            elif kind == "confirm":
                if not isinstance(v, dict) or not v.get("title") or not all(isinstance(r, list) and len(r) == 2 and all(map(text, r)) for r in v.get("rows") or [0]):
                    self.bad(f"{at}: confirm has a title and rows, each a clause and what it says")
                else:
                    for label, x in [("name", v.get("name", "-")), *v["rows"]]:
                        if not said(x):
                            self.bad(f"{at}: confirm, {label} {empty}")
            elif kind == "signature":
                people = v.get("parties") if isinstance(v, dict) else None
                if not people or not all(isinstance(p, dict) and all(text(p.get(k)) for k in ("as", "heading", "name")) for p in people):
                    self.bad(f"{at}: signature has parties, each with as, heading and name")
                elif not all(isinstance(r, list) and len(r) == 2 for p in people for r in p.get("rows", [])):
                    self.bad(f"{at}: a party's rows are pairs, a label and what stands there")
                else:
                    for p in people:
                        for label, x in [("name", p["name"]), *p.get("rows", [])]:
                            if x is None or not str(x).strip():
                                self.bad(f"{at}: {label} of {p['as']} {empty}")

        for i, b in enumerate(d["blocks"] if isinstance(d.get("blocks"), list) else [d.get("blocks")]):
            block(b, f"blocks[{i}]")
        return not self.problems

    def marks(self, at, s, refs=True):
        """A mark written almost right would be printed as it stands."""
        rest = EMAIL.sub(".", OPEN.sub(".", (REF.sub(".", s) if refs else s).replace(HAND, ".")))
        lone = [m.group(0) for m in re.finditer(rf"@{KEY}", rest) if refs and m.group(0)[1:] in self.num]
        for m in [m.group(0) for m in STRAY.finditer(re.sub(r"\*\*(.+?)\*\*", r"\1", rest) if refs else rest)] + lone:
            self.bad(f"{at}: {m[:40]} is no mark as it is written: @key@, @key.paragraph@, [?what is open], [_] or **bold**" + ("" if refs else ", and none but an open value stands here"))

    # numbers -------------------------------------------------------------------------------------------------
    def clauses(self, blocks):
        for b in blocks:
            if "keep" in b:
                yield from self.clauses(b["keep"])
            elif "key" in b:
                yield b

    def number(self):
        for i, b in enumerate(self.clauses(self.d.get("blocks", [])), 1):
            if b["key"] in self.num:
                self.bad(f"clause {b['key']}: the key is used twice")
            self.num[b["key"]] = i
            n = 0
            for item in b.get("body", []):
                if isinstance(item, str) or "text" in item:
                    n += 1
                    if isinstance(item, dict) and item.get("key"):
                        self.par[(b["key"], item["key"])] = n
            if n == 1:  # a clause of one paragraph has no paragraph number, and a reference to it names the clause
                self.single.add(b["key"])

    def name(self, clause, par=None):
        n = self.num[clause]
        if self.numbering == "none":  # a letter has no numbers: its part is named by its title
            if par is not None:
                self.bad(f"@{clause}.{par}@: with numbering none no paragraph has a number; name the part alone, @{clause}@")
            return next(html.escape(b["title"]) for b in self.clauses(self.d["blocks"]) if b["key"] == clause)
        if clause in self.single:
            par = None
        if self.lang == "ko" and self.numbering == "article":
            if par is None:
                return f"제{n}조"
            return f"제{self.par[(clause, par)]}항" if clause == self.here else f"제{n}조 제{self.par[(clause, par)]}항"
        head = f"{n}." if self.lang == "ko" else f"Section {n}"
        return head if par is None else f"{head}{'' if head.endswith('.') else '.'}{self.par[(clause, par)]}"

    # words ---------------------------------------------------------------------------------------------------
    def t(self, s):
        """A string of the file as HTML: escaped, **bold**, references, open values, blanks to fill by hand."""
        out = html.escape(str(s), quote=False)
        out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)

        def ref(m):
            clause, par = m.groups()
            if clause not in self.num or (par and (clause, par) not in self.par):
                self.bad(f"{m.group(0)}: no clause or paragraph has this key")
                return m.group(0)
            return f"<span class='nb'>{self.name(clause, par)}</span>"

        def gap(m):
            if not self.draft:
                self.bad(f"[?{m.group(1)}]: still open; ask for it, never fill it in")
            return f"<span class='open'>{m.group(1) or '?'}</span>"

        out = OPEN.sub(gap, REF.sub(ref, out))
        if HAND in out:
            if self.electronic:
                self.bad(f"{HAND}: a blank to fill by hand in a document signed electronically; ask the person instead")
            out = out.replace(HAND, "<span class='hand'>&nbsp;</span>")
        return out

    def cell(self, c, tag, cls=""):
        attrs = f" class='{cls}'" if cls else ""
        if isinstance(c, dict):
            if "consent" in c:
                return f"<{tag}{attrs}>{self.consent(c['consent'])}</{tag}>"
            if c.get("th"):
                tag, attrs = "th", ""
            cols, rows = c.get("span", [1, 1])
            attrs += f" colspan='{cols}'" * (cols > 1) + f" rowspan='{rows}'" * (rows > 1)
            c = c.get("text", "")
        return f"<{tag}{attrs}>{self.t(c)}</{tag}>"

    def consent(self, key):
        answers = self.d.get("consents", {})
        v = answers.get(key)
        if key not in answers:
            self.bad(f"consent {key}: not in consents (true, false, or null while nobody has answered)")
        elif v is None and self.electronic and not self.draft:
            self.bad(f"consent {key}: nobody has answered; only the person answers it")
        box = lambda on, word: f"<span class='nb'>{chr(0x25a0) if on else chr(0x25a1)} {word}</span>"
        return f"{box(v is True, self.w['yes'])} &nbsp; {box(v is False, self.w['no'])}"

    # blocks --------------------------------------------------------------------------------------------------
    def table(self, tb):
        align, heads = tb.get("align", ""), set(tb.get("th", []))
        cols = "".join(f"<col style='width:{w}%'>" for w in tb.get("widths", []))
        rows = tb.get("rows", [])
        out = "<tr>" + "".join(self.cell(c, "th") for c in tb["head"]) + "</tr>" if tb.get("head") else ""
        for i, row in enumerate(rows):
            last = tb.get("sum") is not None and i == len(rows) - 1
            out += f"<tr{' class=sum' if last else ''}>" + "".join(
                self.cell(c, "th") if j in heads else self.cell(c, "td", align[j] if j < len(align) and align[j] in "cr" else "")
                for j, c in enumerate(row)) + "</tr>"
        if tb.get("sum") is not None:
            self.check_sum(rows, tb["sum"])
        keep = " class='keep'" if len(rows) <= 12 else ""
        return f"<table{keep}><colgroup>{cols}</colgroup>{out}</table>"

    def check_sum(self, rows, col):
        def amount(c):
            m = re.search(r"-?\d[\d,]*(?:\.\d+)?", c if isinstance(c, str) else str(c.get("text", "")))
            return round(float(m.group(0).replace(",", "")) * 100) if m else None
        values = [amount(r[col]) for r in rows]
        if None in values:
            if not self.draft:
                self.bad(f"table with sum: a row has no amount in column {col}")
        elif sum(values[:-1]) != values[-1]:
            self.bad(f"table with sum: the rows come to {sum(values[:-1]) / 100:,.2f} and the last row says {values[-1] / 100:,.2f}")

    def paragraphs(self, items, clause=None):
        out, n, plain = "", 0, self.numbering == "none" or clause is None or clause in self.single
        for it in items:
            if isinstance(it, dict) and "text" not in it:
                out += self.block(it)
                continue
            n += 1
            text, subs = (it, []) if isinstance(it, str) else (it["text"], it.get("items", []))
            body = self.t(text) + "".join(
                f"<div class='sub'><div class='n'>{self.letters[i] + '.' if self.lang == 'ko' else '(' + self.letters[i] + ')'}</div>"
                f"<div class='t'>{self.t(s)}</div></div>" for i, s in enumerate(subs))
            if plain:
                out += f"<div class='plain'>{body}</div>" if subs else f"<p>{body}</p>"
            else:
                mark = f"{n}." if self.lang == "ko" else f"{self.num[clause]}.{n}"
                out += f"<div class='par'><div class='n'>{mark}</div><div class='t'>{body}</div></div>"
        return out

    def block(self, b):
        if "keep" in b:
            return "<div class='keep'>" + "".join(self.block(x) for x in b["keep"]) + "</div>"
        if "key" in b:
            self.here = b["key"]
            self.basis(b)
            n, title = self.num[b["key"]], self.t(b.get("title", ""))
            head = title if self.numbering == "none" else f"제{n}조 ({title})" if self.numbering == "article" else f"{n}. {title}"
            out = f"<h2>{head}</h2>" + self.paragraphs(b.get("body", []), b["key"])
            self.here = None
            return out
        if "heading" in b:
            return f"<h2>{self.t(b['heading'])}</h2>" + self.paragraphs(b.get("body", []))
        if "plain" in b:
            return f"<p{' class=note' if b.get('small') else ''}>{self.t(b['plain'])}</p>"
        if "lines" in b:
            return "<p class='lines'>" + "\n".join(self.t(x) for x in b["lines"]) + "</p>"
        if "quote" in b:
            return self.quote(b["quote"])
        if "table" in b:
            return self.table(b["table"])
        if "confirm" in b:
            return self.confirm(b["confirm"])
        if "signature" in b:
            return self.signature(b["signature"])
        return "<div style='break-before: page'></div>"

    def basis(self, b):
        ids = b.get("basis")
        if not ids:
            return self.bad(f"clause {b['key']}: no basis (ids of the law table, or \"agreed\" for what the parties alone settle)")
        if self.law is None:
            return
        rows = {r.get("id"): r for r in self.law.get("rows", [])}
        for i in ids:
            if i == "agreed":
                continue
            r = rows.get(i)
            if r is None:
                self.bad(f"clause {b['key']}: basis {i} is not in the law table")
            elif r["place"] not in chain(self.place):
                self.bad(f"clause {b['key']}: basis {i} is the law of {r['place']}, and the document is for {self.place}")
            elif r["applies"] == "no":
                self.bad(f"clause {b['key']}: basis {i} does not apply here ({r['why']})")
            else:
                self.cited.add(i)
                if r["read"] in ("summary", "unconfirmed"):
                    self.weak.append(f"clause {b['key']} ({b['title']}) rests on {i}: {READ[r['read']][1].lower()}, so no figure stands on it, and its wording only on the user's word")
                if r["applies"] == "if":
                    self.weak.append(f"clause {b['key']} ({b['title']}) rests on {i}, which depends: {r['why']}")

    def confirm(self, c):
        at = self.d.get("signed", {}).get(c.get("signer", "employee"))
        mark = f"{self.t(c.get('name', ''))} {self.w['signed']}" if at else self.w["unsigned"] if self.electronic else ""
        rows = "".join(f"<tr><td class='c'>{self.t(a)}</td><td>{self.t(b)}</td><td class='c'>{mark}</td></tr>" for a, b in c["rows"])
        return (f"<div class='keep'><h2>{self.t(c['title'])}</h2><p>{self.t(c.get('lead', ''))}</p><table><colgroup><col style='width:14%'><col>"
                f"<col style='width:24%'></colgroup><tr><th>{self.w['clause']}</th><th>{self.w['content']}</th><th>{self.w['confirm']}</th></tr>"
                f"{rows}</table></div>")

    def quote(self, parts):
        return "<div class='quote'>" + "".join(self.quote(x) if isinstance(x, list) else f"<p>{self.t(x)}</p>" for x in parts) + "</div>"

    def signature(self, s):
        signed = self.d.get("signed", {})
        def mark(p):
            at = signed.get(p["as"])
            if at:
                return f"<span class='es'><b>{html.escape(p['name'])}</b>{self.w['signed']}<i>{html.escape(at)}</i></span>"
            return f"<span class='es'>{self.t(p['name']) + ' ' if self.lang == 'ko' and p.get('printName') else ''}{self.w['unsigned']}</span>" if self.electronic else ""
        day = f"<p class='day'>{self.t(s['date'])}</p>" if s.get("date") else ""
        to = f"<p class='to'>{self.t(s['to'])}</p>" if s.get("to") else ""
        if self.lang == "ko":
            cols = s["parties"]
            depth = max(len(p.get("rows", [])) for p in cols)
            widths = "".join(f"<col style='width:{16 if i % 2 == 0 else 100 / len(cols) - 16}%'>" for i in range(2 * len(cols)))
            out = "<tr>" + "".join(f"<th colspan='2'>{self.t(p['heading'])}</th>" for p in cols) + "</tr>" if len(cols) > 1 else ""
            for i in range(depth):
                out += "<tr>" + "".join(f"<th>{self.t(p['rows'][i][0])}</th><td>{self.t(p['rows'][i][1])}</td>" if i < len(p.get("rows", []))
                                        else "<th></th><td></td>" for p in cols) + "</tr>"
            out += "<tr>" + "".join(
                f"<th>{self.t(p.get('label', '서명'))}</th><td>" + (mark(p) or f"{self.t(p['name']) if p.get('printName') else ''}"
                f"<span class='mark'>{self.t(p.get('mark', self.w['mark']))}</span>") + "</td>" for p in cols) + "</tr>"
            return f"<div class='sign'>{day}<table><colgroup>{widths}</colgroup>{out}</table>{to}</div>"
        cols = ""
        for p in s["parties"]:
            line = lambda k, v: f"<div class='cell'><span>{self.t(k)}</span><span>{v}</span></div>"
            cols += (f"<div><p><b>{self.t(p['heading'])}</b></p>" + line(p.get("label", "Signature"), mark(p)) + line("Name", self.t(p["name"]))
                     + "".join(line(a, self.t(b)) for a, b in p.get("rows", []))
                     + ("" if self.electronic else line(self.w["date"], "")) + "</div>")
        return f"<div class='sign'>{day}<div class='lineset'>{cols}</div>{to}</div>"

    # the whole -----------------------------------------------------------------------------------------------
    def html(self):
        d = self.d
        if not self.shape():
            return ""
        if self.law is not None and self.place and self.place != str(self.law.get("place")):
            self.bad(f"the document is for {self.place} and the law table for {self.law.get('place')}")
        self.number()
        forbidden, no_bracket = style_of(d)
        for path, s in strings({k: d[k] for k in ("title", "footer", "number", "blocks") if k in d}, "$"):
            head, quoted = path in ("$.title", "$.footer", "$.number"), ".quote[" in path  # a law's own words keep the law's characters
            self.marks(path, s, refs=not head)
            if head and OPEN.search(s) and not self.draft:
                self.bad(f"{path}: {OPEN.search(s).group(0)} is still open; ask for it, never fill it in")
            found = sorted({ch for ch in s if ch in forbidden}) if not quoted else []
            if found:
                self.bad(f"{path}: {', '.join(f'{forbidden[c]} ({c})' for c in found)}: {s[:50]}")
            if no_bracket and not quoted and s.lstrip().startswith("[") and not s.lstrip().startswith(("[?", HAND)):
                self.bad(f"{path}: a head in brackets: {s[:50]}")
            if self.lang == "en" and HANGUL.search(s):
                self.bad(f"{path}: Hangul in a document in English: {s[:50]}")
        body = "".join(self.block(b) for b in d.get("blocks", []))
        density = d.get("density") or "normal"
        size, line = (SIZES if self.lang == "ko" else EN_SIZES)[density]
        css = CSS.replace("@FONT", d.get("font") or FONTS.get(self.lang, FONTS["en"])).replace("@SIZE", size).replace("@LINE", line)
        wide = " class='wide'" if self.lang == "ko" and len(d.get("title", "")) <= 6 else ""
        return (f"<!doctype html><html lang='{self.lang}'><head><meta charset='utf-8'><title>{html.escape(d.get('title', ''))}</title><style>{css}</style>"
                f"</head><body class='{density} {self.lang}'><h1{wide}>{self.t(d.get('title', ''))}</h1>{body}</body></html>")

    def foot(self):
        d = self.d
        left = OPEN.sub(r"\1", d.get("footer") or d["title"])
        mid = " ".join(x for x in (OPEN.sub(r"\1", d.get("number", "")), self.w["draft"] if self.draft else "") if x)
        return foot(left, mid, d.get("font") or FONTS.get(self.lang, FONTS["en"]))


def foot(left, mid, font):
    return (f"<div style=\"width:100%;font-size:7.5px;color:#777;padding:0 17mm;display:flex;justify-content:space-between;font-family:{font.replace(chr(34), chr(39))}\">"
            f"<span>{html.escape(left)}</span><span>{html.escape(mid)}</span><span><span class='pageNumber'></span> / <span class='totalPages'></span></span></div>")


def law_html(law, lang):
    k = 0 if lang == "ko" else 1
    heads = (["주제", "조문", "시행일", "적용", "계약에 미치는 것", "확인 수준", "출처"],
             ["Topic", "Provision", "In force", "Here", "What it does to the documents", "Read", "Source"])[k]
    order = {"yes": 0, "if": 1, "no": 2}
    rows = ""
    for r in sorted(law["rows"], key=lambda r: order[r["applies"]]):
        e = {x: html.escape(str(v)) for x, v in r.items()}
        rows += (f"<tr{' class=weak' if r['read'] in ('summary', 'unconfirmed') else ''}><td>{e['topic']}</td><td>{e['provision']}<br><span class='src'>{e['id']}</span></td>"
                 f"<td>{e['inForce']}</td><td><b>{APPLIES[r['applies']][k]}</b><br>{e['why']}</td><td>{e['effect']}</td>"
                 f"<td class='c'>{READ[r['read']][k]}<br>{e['checked']}</td><td class='src'>{e['source']}</td></tr>")
    widths = "".join(f"<col style='width:{w}%'>" for w in (10, 15, 9, 17, 24, 9, 16))
    title = html.escape(law.get("title") or ("법 확인표", "Law table")[k])
    css = CSS.replace("@FONT", FONTS[lang if lang in FONTS else "en"]).replace("@SIZE", "9.4pt").replace("@LINE", "1.5")
    return (f"<!doctype html><html lang='{lang}'><head><meta charset='utf-8'><title>{title}</title><style>{css}</style></head><body class='law'>"
            f"<h1>{title}</h1><p>{html.escape(law.get('about', ''))}</p><table><colgroup>{widths}</colgroup><thead><tr>"
            + "".join(f"<th>{h}</th>" for h in heads) + f"</tr></thead>{rows}</table></body></html>")


# printing ------------------------------------------------------------------------------------------------------
def browser_env():
    # Chrome on macOS keeps its app data under this folder, so it does not wait for an on-screen approval in an account with no screen.
    if sys.platform != "darwin" or os.environ.get("CFFIXED_USER_HOME"):
        return None
    home = os.path.join(os.path.expanduser("~"), ".cache", "chrome-devtools-mcp", "home")
    os.makedirs(home, mode=0o700, exist_ok=True)
    return {**os.environ, "CFFIXED_USER_HOME": home}


def launch(p):
    for channel in CHANNELS:
        try:
            return p.chromium.launch(timeout=30000, env=browser_env(), **({"channel": channel} if channel else {})), channel or "chromium"
        except Exception:  # not installed, or it does not start in time: the next one
            continue
    return None, None


def write(jobs, png):
    """jobs: (stem, html, foot, page, landscape). Writes each HTML, then each PDF."""
    for stem, page_html, *_ in jobs:
        with open(stem + ".html", "w", encoding="utf-8") as f:
            f.write(page_html)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("pdf: skipped, Playwright is not in this Python (pip install playwright, in a virtual environment); the HTML is written")
        return 4
    with sync_playwright() as p:
        browser, _ = launch(p)
        if browser is None:
            print("pdf: skipped, no Chrome, Edge or Chromium could be launched; the HTML is written")
            return 4
        for stem, page_html, foot_html, size, landscape in jobs:
            tab = browser.new_page()
            tab.set_content(page_html)
            tab.evaluate("document.fonts.ready")
            sign = tab.evaluate("[...document.querySelectorAll('.sign')].map(e => e.innerText).pop() || ''")
            side = "12mm" if landscape else "17mm" if size == "A4" else "22mm"
            tab.pdf(path=stem + ".pdf", format=size, landscape=landscape, print_background=True, display_header_footer=True,
                    header_template="<span></span>", footer_template=foot_html.replace("0 17mm", f"0 {side}"),
                    margin=dict(top="17mm", bottom="17mm", left=side, right=side))
            tab.close()
            print("pdf:", stem + ".pdf")
            if png:
                pictures(stem, sign)
        browser.close()
    return 0


def pictures(stem, sign=""):
    try:
        import fitz
    except ImportError:
        print("png: skipped, PyMuPDF is not in this Python; open the PDF and look at every page")
        return
    with fitz.open(stem + ".pdf") as pdf:
        for i, page in enumerate(pdf, 1):
            page.get_pixmap(dpi=110).save(f"{stem}-{i}.png")
        old = pdf.page_count + 1
        while os.path.exists(f"{stem}-{old}.png"):  # pages of an earlier, longer render
            os.remove(f"{stem}-{old}.png")
            old += 1
        last = pdf[pdf.page_count - 1]
        # above the foot, and by the letters each side has, since the PDF gives the cells of a table in an order of its own
        page, block = (collections.Counter(unicodedata.normalize("NFKC", x).replace(" ", "").replace("\n", "")) for x in
                       (last.get_text(clip=(0, 0, last.rect.width, last.rect.height - 48)), sign.replace("\t", "")))
        if pdf.page_count > 1 and page and not page - block:
            print("  to look at: the signature stands alone on the last page; try another density")
        print(f"png: {stem}-1.png to -{pdf.page_count}.png")


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*")
    ap.add_argument("--law")
    ap.add_argument("--law-table")
    ap.add_argument("--out")
    for flag in ("--draft", "--png", "--check-only", "--browser-check"):
        ap.add_argument(flag, action="store_true")
    a = ap.parse_args(argv)
    if a.browser_check:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            print("browser check: Playwright is not in this Python")
            return 1
        with sync_playwright() as p:
            browser, channel = launch(p)
            print(f"browser check: {'ok (' + channel + ')' if browser else 'no Chrome, Edge or Chromium could be launched'}")
            print(f"page pictures: {'ok' if importlib.util.find_spec('fitz') else 'PyMuPDF is not in this Python, so --png writes none'}")
            return 0 if browser else 1
    if not a.files and not a.law_table:
        ap.print_usage()
        return 2
    try:
        law_path = a.law or a.law_table
        law = read_json(law_path) if law_path else None
        problems = check_law(law, law_path) if law is not None else []
        if problems:  # nothing is held against a table that is wrong itself
            raise Problem("nothing written, the law table first:\n  - " + "\n  - ".join(problems))
        docs = [(path, Document(read_json(path), law, a.draft)) for path in a.files]
    except Problem as err:
        print(err)
        return 1
    jobs = []
    if a.law_table:
        lang = law.get("lang", "en")
        stem = os.path.join(a.out or os.path.dirname(os.path.abspath(a.law_table)), law.get("file") or "law-table")
        jobs.append((stem, law_html(law, lang), foot(law.get("title") or "", law.get("asOf", ""), FONTS.get(lang, FONTS["en"])), law.get("page", "A4"), True))
    for path, doc in docs:
        page = doc.html()
        problems += [f"{path}: {x}" for x in doc.problems]
        if doc.problems:
            continue
        stem = os.path.join(a.out or os.path.dirname(os.path.abspath(path)), doc.d["file"] + ("-signed-fields" if doc.d.get("signed") else ""))
        size = doc.d.get("page") or ("Letter" if doc.place.split("-")[0] == "US" else "A4")
        jobs.append((stem, page, doc.foot(), size, False))
    if problems:
        print("nothing written:")
        for x in problems:
            print("  -", x)
        return 1
    for path, doc in docs:
        print(f"{path}: {len(doc.num)} clauses" + ("" if law else "; no --law, so no basis was checked"))
        for x in doc.weak:
            print("  to confirm:", x)
    if docs and law:
        cited = set().union(*(doc.cited for _, doc in docs))
        for r in law["rows"]:
            if r["id"] not in cited and (r["applies"] == "yes" or r["applies"] == "if" and a.draft):
                print(f"  cited by no clause{', and depends' if r['applies'] == 'if' else ''}: {r['id']} ({r['provision']}): {r['effect']}")
    if a.check_only:
        return 0
    if a.out:
        os.makedirs(a.out, exist_ok=True)
    return write(jobs, a.png)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
