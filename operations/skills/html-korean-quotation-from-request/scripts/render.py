#!/usr/bin/env python3
"""Renders a quote file (JSON) to a Korean quotation: one self-contained HTML file and an A4 PDF.

Usage:  python render.py <quote.json> [--out <folder>] [--png] [--no-seal] [--check-only] [--no-check]
        python render.py --browser-check

- Reads the quote file (references/quote-spec.md gives its shape) and works every amount out again:
  a line is quantity times unit price, an item with details is their sum, the tax is 10 percent of the
  supply total rounded down to the won and written once, under the table. A figure the file states
  (`amount`, an item's `unitPrice` beside its details, `total`) that differs from the helper's own stops
  the render, and so does a string outside the house style (the usual set unless `style` says
  otherwise), reported with its path in the file. --check-only stops after these checks; --no-check
  skips the house style for a look at a draft, never for a delivery.
- Writes <out>/<file>.html with the stylesheet inline and the logo and the seal embedded (paths relative
  to the file that names them; --no-seal, or `"seal": false` in the quote file, leaves the seal out),
  then prints <out>/<file>.pdf at A4 with
  Playwright from Python and the Chrome or Edge already installed (the channel "chrome", then
  "msedge", then Playwright's own Chromium). `vat: both` writes two sets, their names ending in
  " (부가세 별도)" and " (부가세 포함)". --out defaults to the folder of the quote file.
- `detailSheet: effort` on a split quote makes the detail sheet an effort sheet (산출내역서): each item
  as on the cover, its lines under it, and beside every amount the role and the M/M of the line's whole
  quantity. A line with no `role` or no `mm` stops the render (a discount line, priced below zero, has
  neither and is left out of the M/M), and so does a stated M/M (`mm` on an
  item with details, `totalMm`) that the lines do not come to.
- Measures every page before printing. A detail sheet (을지) longer than a page is continued on
  further pages; a one-page quote or a cover sheet (갑지) that does not fit is reported with how many
  millimetres it is over, and the helper exits 3 with the files written, for a look.
- --png saves a picture of each page: <file>-preview.png, or <file>-preview-1.png and on.
- --browser-check launches and closes the browser and names the channel that answered. Exit 0 or 1.
Exit: 0 written and every page fits; 1 the quote file has a problem, nothing written; 2 a wrong command
line; 3 written, a page is over; 4 the HTML alone was written, since no browser could measure and print.
Needs Python 3 alone for the checks and the HTML; Playwright for the measuring, the PDF and the pictures.
"""
import base64
import datetime
import html
import json
import mimetypes
import os
import pathlib
import re
import sys
from fractions import Fraction

# The usual house style of a document that leaves the organization, with the same keys as the minutes
# and the deck helpers of this pack: middle dots, long dashes, circled numbers, a head in brackets.
USUAL_FORBIDDEN = {
    "·": "middle dot", "•": "bullet", "‧": "hyphenation point", "∙": "bullet operator",
    "\u318d": "Hangul middle dot", "—": "em dash", "–": "en dash", "―": "horizontal bar",
}
for _i in range(20):
    USUAL_FORBIDDEN[chr(0x2460 + _i)] = "circled number"
CHECKED_KEYS = ("buyer", "attn", "title", "items", "terms")  # what the customer reads
FONT_FALLBACK = "'Malgun Gothic', 'Apple SD Gothic Neo', 'Noto Sans KR', 'Noto Sans CJK KR', sans-serif"
CHANNELS = ("chrome", "msedge", None)  # the installed browsers first, Playwright's own Chromium last
VAT_NAMES = {"separate": "별도", "included": "포함"}
SUPPLIER_ROWS = (("regNo", "등록번호"), ("name", "상 호"), ("ceo", "대표자"), ("address", "주 소"),
                 ("phone", "전 화"), ("email", "이메일"))

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; }
body { font-family: @FONT; color: #111; font-size: 9.5pt;
       -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; padding: 13mm 15mm 12mm; position: relative; overflow: hidden;
        break-after: page; }
.page:last-child { break-after: auto; }
.head { position: relative; text-align: center; height: 21mm; }
.head img.logo { position: absolute; left: 0; top: 1.2mm; max-width: 30mm; max-height: 9mm; }
.head .title { font-size: 21pt; font-weight: 700; line-height: 1.15; display: inline-block;
               padding-bottom: 0.6mm; border-bottom: 0.7mm double #111; }
.head .tag { font-size: 8.5pt; color: #333; margin-top: 1.4mm; letter-spacing: 1px; }
table { width: 100%; border-collapse: collapse; table-layout: fixed; }
td, th { border: 0.25mm solid #444; padding: 0 2mm; vertical-align: middle; }
th { background: #f3f3f3; font-weight: 600; text-align: center; white-space: nowrap; }
.frame { border: 0.5mm solid #111; }
.top { display: flex; justify-content: space-between; align-items: stretch; gap: 6mm; margin-top: 2mm; }
.to { flex: 1; display: flex; flex-direction: column; }
.to .buyer { font-size: 13.5pt; font-weight: 700; padding-bottom: 1.6mm; border-bottom: 0.4mm solid #111;
             word-break: keep-all; }
.to .buyer span { font-size: 10.5pt; font-weight: 400; margin-left: 1.5mm; }
.to dl { margin: 2.6mm 0 0; display: grid; grid-template-columns: 17mm 1fr; row-gap: 1.3mm; }
.to dt { color: #555; letter-spacing: 0.5px; }
.to dd { margin: 0; }
.to .lead { margin-top: auto; padding-top: 3mm; font-size: 10pt; }
.supplier { width: 99mm; }
.supplier .side { width: 7mm; padding: 0; background: #f3f3f3; font-weight: 700; text-align: center; line-height: 1.6; }
.supplier th, .supplier td { height: 6.6mm; font-size: 9pt; }
.supplier td { white-space: nowrap; }
.supplier td.name { font-weight: 700; }
.supplier td.small { font-size: 8.4pt; }
.supplier .in { position: relative; display: inline-block; margin-left: 4mm; color: #666; font-size: 8.5pt; }
.supplier .in img { position: absolute; width: 11mm; left: 50%; top: 50%; transform: translate(-50%, -50%);
                    mix-blend-mode: multiply; opacity: .9; }
.sum { margin-top: 5mm; }
.sum th { width: 27mm; height: 9mm; letter-spacing: 1px; }
.sum td { height: 9mm; font-size: 10.5pt; word-break: keep-all; }
.sum td.b { font-weight: 700; }
.sum td.won span { font-weight: 400; font-size: 9pt; color: #444; margin-left: 2mm; }
.sum td.num { text-align: right; font-weight: 700; font-size: 13pt; width: 50mm; padding-right: 3mm;
              font-variant-numeric: tabular-nums; }
.cap { margin: 5.5mm 0 1.6mm; font-weight: 700; display: flex; justify-content: space-between; }
.cap span { font-weight: 400; color: #555; font-size: 8.5pt; }
.items th { height: 8mm; font-size: 9pt; padding: 0 1mm; }
.items td { font-size: 9.8pt; height: 8.4mm; }
.items td.c { text-align: center; word-break: keep-all; }
.items td.r { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
.items td.item { padding: 1.4mm 2mm 1.4mm 2.4mm; word-break: keep-all; overflow-wrap: break-word; line-height: 1.35; }
.items td.item .desc { font-size: 8.4pt; color: #555; margin-top: 0.4mm; }
.items td.s { font-size: 8.8pt; padding: 1mm 0.8mm; line-height: 1.3; overflow-wrap: anywhere; }
.items tr.group td.item { font-weight: 700; }
.items tr.group td.item .desc { font-weight: 400; }
.items tr.sub td { height: 7.4mm; font-size: 9.3pt; }
.items tr.sub td.s { font-size: 8.6pt; }
.items tr.sub td.item { padding-left: 6.5mm; }
.items tr.subtotal td { height: 7.4mm; font-size: 9.3pt; font-weight: 700; }
.items tr.subtotal td.lbl { text-align: right; padding-right: 3mm; font-weight: 600; color: #333; letter-spacing: 2px; }
.items tr.tot td { height: 8mm; font-weight: 600; }
.items tr.tot td.lbl { text-align: center; background: #f3f3f3; }
.items tr.tot td.lbl span { font-weight: 400; font-size: 8.5pt; color: #444; margin-left: 1.5mm; }
.items tr.grand td { font-weight: 700; background: #f3f3f3; height: 9mm; }
.items tr.grand td.r { font-size: 10.5pt; }
.items tr.first td { border-top: 0.5mm solid #111; }
.effort { table-layout: auto; }
.effort th { height: 5.6mm; }
.effort td { font-size: 9.3pt; }
.effort td.c, .effort td.r { padding: 0 1.5mm; }
.effort tr.it td { font-weight: 700; }
.effort tr.it td.item .desc { font-weight: 400; }
.effort tr td.role { font-size: 8.6pt; padding: 1mm 1.2mm; line-height: 1.3; }
.effort tr.grand td.r { font-size: 9.8pt; }
.sum td.date { width: 42mm; }
.fn { margin-top: 2mm; padding-left: 0.6mm; font-size: 8.5pt; color: #333; }
.terms { margin-top: 5mm; }
.terms th { width: 27mm; vertical-align: top; padding-top: 2.6mm; letter-spacing: 1px; }
.terms td { padding: 2.4mm 3.5mm 2.6mm; line-height: 1.8; word-break: keep-all; }
.foot { position: absolute; left: 15mm; right: 15mm; bottom: 10mm; font-size: 7.8pt; color: #777;
        display: flex; justify-content: space-between; border-top: 0.2mm solid #bbb; padding-top: 1.6mm; }
.nb { white-space: nowrap; }
"""

# Run in the page before printing. Moves the rows of a detail sheet that do not fit to a further page
# (a group's head stays with its first line, a subtotal and the totals with the line before them),
# numbers the pages, and returns how many millimetres each page's content is over its foot.
MEASURE_JS = """() => {
  const mm = 96 / 25.4;
  const limit = (p) => p.querySelector('.foot').getBoundingClientRect().top - 3 * mm;
  const bottom = (p) => Math.max(...[...p.children].filter((e) => !e.classList.contains('foot'))
    .map((e) => e.getBoundingClientRect().bottom));
  const has = (row, name) => row.classList.contains(name);
  const lines = (root) => [...root.querySelectorAll('table.items > tbody > tr')].filter((r) => !r.querySelector('th'));
  let sheet = document.querySelector('.page.detail');
  const effort = sheet && sheet.querySelector('table.effort');
  if (effort) {  // its columns stay as wide as the browser laid them out, on every page the sheet is continued on
    const widths = [...effort.querySelector('tr.it').children].map((c) => c.getBoundingClientRect().width);
    [...effort.querySelectorAll('col')].forEach((c, n) => { c.style.width = `${widths[n]}px`; });
    effort.style.tableLayout = 'fixed';
  }
  while (sheet && bottom(sheet) > limit(sheet)) {
    const rows = lines(sheet);
    let i = rows.findIndex((r) => r.getBoundingClientRect().bottom > limit(sheet));
    if (i < 0) i = rows.length - 1;  // the rows fit and the note under them does not: it goes on with the closing row
    while (i > 0 && (has(rows[i - 1], 'group') || has(rows[i], 'subtotal') || has(rows[i], 'tot'))) i--;
    if (i < 1) break;
    const next = sheet.cloneNode(true);
    next.querySelector('.sum')?.remove();
    sheet.querySelector('.fn')?.remove();
    lines(next).forEach((r) => r.remove());
    const body = next.querySelector('table.items > tbody');
    rows.slice(i).forEach((r) => body.appendChild(r));
    sheet.after(next);
    sheet = next;
  }
  const pages = [...document.querySelectorAll('.page')];
  if (pages.length > 1) pages.forEach((p, n) => { p.querySelector('.foot .no').textContent = `${n + 1} / ${pages.length}`; });
  return pages.map((p) => Math.ceil((bottom(p) - limit(p)) / mm));
}"""


def _e(s):
    """Escapes a string for HTML; a newline becomes a line break, and a group in parentheses never breaks inside."""
    out = "<br>".join(html.escape(line) for line in str(s).split("\n"))
    return re.sub(r"\([^()<>]{1,30}\)", lambda m: f"<span class='nb'>{m.group(0)}</span>", out)


def _img(path, base_dir, what):
    """An image file as a data URL, so that the HTML is one file; nothing for a path that does not exist."""
    if not path:
        return ""
    p = path if os.path.isabs(path) else os.path.join(base_dir, path)
    if not os.path.isfile(p):
        print(f"{what}: not found, left out: {path}")
        return ""
    mime = mimetypes.guess_type(p)[0] or "image/png"
    with open(p, "rb") as f:
        return f"data:{mime};base64,{base64.b64encode(f.read()).decode('ascii')}"


def won(n):
    return f"{n:,}"


def in_words(n, formal=False):
    """An amount in Korean words: 2340000 is 이백삼십사만. `formal` writes 일 before 천, 백, 십 and 만 as well."""
    if n == 0:
        return "영"
    digits, small, large = "일이삼사오육칠팔구", ("", "십", "백", "천"), ("", "만", "억", "조")
    out, group = [], 0
    while n:
        n, part = divmod(n, 10000)
        if part:
            if group > 3:
                raise ValueError("an amount of 10^16 won or more")
            word = ""
            for place in (3, 2, 1, 0):
                d = part // 10 ** place % 10
                if d:
                    word += ("" if d == 1 and place and not formal else digits[d - 1]) + small[place]
            if part == 1 and group == 1 and not formal:
                word = ""  # 만, not 일만; 일억 and 일조 keep their 일
            out.append(word + large[group])
        group += 1
    return "".join(reversed(out))


def as_date(value, path, problems):
    try:
        return datetime.date.fromisoformat(str(value))
    except ValueError:
        problems.append(f"{path}: a date as YYYY-MM-DD, not {value!r}")
        return None


def kdate(d):
    return f"{d.year}년 {d.month}월 {d.day}일"


def line_amount(line, path, problems):
    """Quantity times unit price for one line, in whole won; None when the line cannot be worked out."""
    for key in ("name", "qty", "unit", "unitPrice"):
        if line.get(key) in (None, ""):
            problems.append(f"{path}.{key}: missing")
            return None
    try:
        qty = Fraction(str(line["qty"]))
        price = int(line["unitPrice"])
    except (ValueError, TypeError):
        problems.append(f"{path}: qty is a number and unitPrice a whole number of won")
        return None
    if price != line["unitPrice"] or isinstance(line["unitPrice"], bool) or qty <= 0:
        problems.append(f"{path}: qty is above zero and unitPrice a whole number of won")
        return None
    amount = qty * price
    if amount.denominator != 1:
        problems.append(f"{path}: {line['qty']} x {price} is not a whole number of won")
        return None
    stated = line.get("amount")
    if stated is not None and stated != int(amount):
        problems.append(f"{path}.amount: the file says {stated}, qty x unitPrice is {int(amount)}")
    return int(amount)


def as_fraction(value):
    """A number of the quote file as an exact fraction; None for what is no number."""
    try:
        return None if isinstance(value, bool) else Fraction(str(value))
    except (ValueError, ZeroDivisionError):
        return None


def line_effort(line, path, problems):
    """The M/M of one line of an effort sheet, for the line's whole quantity; None when its role or its M/M is not usable."""
    if isinstance(line.get("unitPrice"), (int, float)) and line["unitPrice"] < 0 and line.get("role") is line.get("mm") is None:
        return Fraction(0)  # a discount line: no role and no M/M, outside the M/M sums
    role = line.get("role")
    named = isinstance(role, str) and bool(role.strip())
    if not named:
        problems.append(f"{path}.role: missing; every line of an effort sheet names the role that does the work")
    mm = line.get("mm")
    if mm in (None, ""):
        problems.append(f"{path}.mm: missing; the M/M is asked for, never estimated")
        return None
    value = as_fraction(mm)
    if value is None or value <= 0 or (value * 100).denominator != 1:
        problems.append(f"{path}.mm: the M/M of the line's whole quantity, above zero and with two decimals at most, not {mm!r}")
        return None
    return value if named else None


def mm_text(value):
    hundredths = int(value * 100)
    return f"{hundredths // 100:,}.{hundredths % 100:02d}"


def compute(spec):
    """Checks the quote file and works its amounts out. Returns (the computed quote, the problems)."""
    problems, q = [], {"items": []}
    for key in ("title", "date"):
        if not spec.get(key):
            problems.append(f"$.{key}: missing")
    if not (spec.get("buyer") or {}).get("name"):
        problems.append("$.buyer.name: missing")
    if not (spec.get("supplier") or {}).get("name"):
        problems.append("$.supplier.name: missing")
    q["layout"] = spec.get("layout", "single")
    if q["layout"] not in ("single", "split"):
        problems.append("$.layout: single or split")
    q["sheet"] = spec.get("detailSheet", "lines")
    if q["sheet"] not in ("lines", "effort"):
        problems.append("$.detailSheet: lines or effort")
    effort = q["sheet"] == "effort"
    if effort and q["layout"] != "split":
        problems.append("$.detailSheet: an effort sheet is a detail sheet, so layout is split")
    q["vat"] = spec.get("vat", "separate")
    if q["vat"] not in ("separate", "included", "both"):
        problems.append("$.vat: separate, included or both")
    q["date"] = as_date(spec["date"], "$.date", problems) if spec.get("date") else None
    q["until"] = None
    if spec.get("validUntil"):
        q["until"] = as_date(spec["validUntil"], "$.validUntil", problems)
    elif spec.get("validDays") and q["date"]:
        if isinstance(spec["validDays"], int):
            q["until"] = q["date"] + datetime.timedelta(days=spec["validDays"])
        else:
            problems.append("$.validDays: a whole number of days")
    items = spec.get("items")
    if not isinstance(items, list) or not items:
        problems.append("$.items: a list of at least one item")
        return q, problems
    for i, item in enumerate(items):
        at = f"$.items[{i}]"
        details = item.get("details") or []
        row = {"src": item, "details": []}
        if effort:  # every priced line carries its role and its M/M; an item with details is their sum
            priced = [(d, f"{at}.details[{j}]") for j, d in enumerate(details)] or [(item, at)]
            mms = [line_effort(d, path, problems) for d, path in priced]
            for d, path in priced if details else []:
                for key, column in (("spec", "규격"), ("note", "비고")):
                    if d.get(key):
                        problems.append(f"{path}.{key}: an effort sheet draws no {column} column; say it in desc")
            if details and item.get("role"):
                problems.append(f"{at}.role: an item with details has no role of its own; its lines name theirs")
            if None not in mms:
                row["mms"], row["mm"] = mms, sum(mms)
                if details and item.get("mm") is not None and as_fraction(item["mm"]) != row["mm"]:
                    problems.append(f"{at}.mm: the file says {item['mm']}, the details come to {mm_text(row['mm'])} M/M")
        if details:
            if not item.get("name"):
                problems.append(f"{at}.name: missing")
            amounts = [line_amount(d, f"{at}.details[{j}]", problems) for j, d in enumerate(details)]
            if None in amounts:
                continue
            row["details"] = list(zip(details, amounts))
            row["amount"] = sum(amounts)
            row["qty"], row["unit"] = item.get("qty", 1), item.get("unit", "식")
            price = Fraction(row["amount"]) / Fraction(str(row["qty"]))
            if price.denominator != 1:
                problems.append(f"{at}: the details come to {row['amount']}, which {row['qty']} {row['unit']} "
                                "does not divide into a whole unit price; make the item 1 식 or correct a line")
                continue
            row["price"] = int(price)
            if item.get("unitPrice") is not None and item["unitPrice"] != row["price"]:
                problems.append(f"{at}.unitPrice: the file says {item['unitPrice']}, the details come to "
                                f"{row['price']} a {row['unit']}")
            if item.get("amount") is not None and item["amount"] != row["amount"]:
                problems.append(f"{at}.amount: the file says {item['amount']}, the details come to {row['amount']}")
        else:
            row["amount"] = line_amount(item, at, problems)
            if row["amount"] is None:
                continue
            row["qty"], row["unit"], row["price"] = item["qty"], item["unit"], item["unitPrice"]
        q["items"].append(row)
    if problems:
        return q, problems
    q["supply"] = sum(r["amount"] for r in q["items"])
    q["tax"] = q["supply"] // 10  # 10 percent, rounded down to the won
    q["total"] = q["supply"] + q["tax"]
    if spec.get("total") is not None and spec["total"] not in (q["supply"], q["total"]):
        problems.append(f"$.total: the file says {spec['total']}; the lines come to {q['supply']} before tax "
                        f"and {q['total']} with it")
    if effort:
        q["mm"], q["roles"] = sum(r["mm"] for r in q["items"]), {}
        for r in q["items"]:
            for line, mm in zip([d for d, _ in r["details"]] or [r["src"]], r["mms"]):
                if mm:
                    q["roles"][line["role"].strip()] = q["roles"].get(line["role"].strip(), 0) + mm
        if spec.get("totalMm") is not None and as_fraction(spec["totalMm"]) != q["mm"]:
            problems.append(f"$.totalMm: the file says {spec['totalMm']}; the lines come to {mm_text(q['mm'])} M/M")
    lines = [r["src"] for r in q["items"]] + [d for r in q["items"] for d, _ in r["details"]]
    q["spec"] = any(x.get("spec") for x in lines)
    q["note"] = any(x.get("note") for x in lines)
    return q, problems


def _walk(value, path):
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for k, v in value.items():
            yield from _walk(v, f"{path}.{k}")
    elif isinstance(value, list):
        for i, v in enumerate(value):
            yield from _walk(v, f"{path}[{i}]")


def resolve_style(spec):
    """The set the check applies: the usual set, the usual set plus the file's own, or the file's own alone."""
    style = spec.get("style")
    if style is None:
        return dict(USUAL_FORBIDDEN), True, "the usual set"
    usual = bool(style.get("usual"))
    forbidden = dict(USUAL_FORBIDDEN) if usual else {}
    own = style.get("forbidden", {})
    if isinstance(own, list):
        own = {chars: chars for chars in own}
    for chars, name in own.items():
        for ch in chars:
            forbidden[ch] = name
    return forbidden, bool(style.get("no_bracket_heads", usual)), ("the usual set and the file's own" if usual else "the file's own set")


def check_style(spec):
    """The house-style check: every string the customer reads, against the resolved set."""
    forbidden, no_bracket, _ = resolve_style(spec)
    problems = []
    for path, s in _walk({k: spec[k] for k in CHECKED_KEYS if k in spec}, "$"):
        found = []
        for ch in s:
            if ch in forbidden and ch not in found:
                found.append(ch)
        if found:
            problems.append(f"{path}: {', '.join(f'{forbidden[ch]} ({ch})' for ch in found)}: {s[:60]}")
        if no_bracket and s.lstrip().startswith("["):
            problems.append(f"{path}: bracketed head: {s[:60]}")
    return problems


def qty_text(qty):
    return won(qty) if isinstance(qty, int) else str(qty)


def items_table(q, vat, summary):
    """The table of lines. `summary` is the cover sheet's: one line an item, its details left to the detail sheet."""
    shown = [r["src"] for r in q["items"]] + ([] if summary else [d for r in q["items"] for d, _ in r["details"]])
    spec, note = any(x.get("spec") for x in shown), any(x.get("note") for x in shown)  # a column only where a line fills it
    heads = ["NO", "품 명"] + (["규 격"] if spec else []) + ["수 량", "단 위", "단 가", "공급가액"] + (["비 고"] if note else [])
    widths = ["9mm", ""] + (["28mm"] if spec else []) + ["13mm", "13mm", "25mm", "28mm"] + (["18mm"] if note else [])
    before_price = 4 + (1 if spec else 0)
    tail = "<td></td>" if note else ""
    out = ["<table class='items frame'><colgroup>" + "".join(f"<col style='width:{w}'>" if w else "<col>" for w in widths)
           + "</colgroup><tr>" + "".join(f"<th>{h}</th>" for h in heads) + "</tr>"]

    def cells(src, numbers):
        name = _e(src["name"]) + (f"<div class='desc'>{_e(src['desc'])}</div>" if src.get("desc") else "")
        row = f"<td class='item'>{name}</td>"
        if spec:
            row += f"<td class='c s'>{_e(src.get('spec', ''))}</td>"
        if numbers:
            qty, unit, price, amount = numbers
            row += f"<td class='c'>{qty_text(qty)}</td><td class='c'>{_e(unit)}</td><td class='r'>{won(price)}</td><td class='r'>{won(amount)}</td>"
        else:
            row += "<td></td>" * 4
        return row + (f"<td class='c s'>{_e(src.get('note', ''))}</td>" if note else "")

    for n, r in enumerate(q["items"], 1):
        whole = (r["qty"], r["unit"], r["price"], r["amount"])
        if not r["details"] or summary:
            out.append(f"<tr><td class='c'>{n}</td>{cells(r['src'], whole)}</tr>")
            continue
        out.append(f"<tr class='group'><td class='c'>{n}</td>{cells(r['src'], None)}</tr>")
        for d, amount in r["details"]:
            out.append(f"<tr class='sub'><td></td>{cells(d, (d['qty'], d['unit'], d['unitPrice'], amount))}</tr>")
        out.append(f"<tr class='subtotal'><td></td><td class='lbl' colspan='{before_price}'>소 계</td>"
                   f"<td class='r'>{won(r['amount'])}</td>{tail}</tr>")

    def total(label, amount, cls):
        return (f"<tr class='tot {cls}'><td class='lbl' colspan='{before_price}'>{label}</td>"
                f"<td class='r' colspan='2'>{won(amount)}</td>{tail}</tr>")

    if vat == "included":
        out += [total("공급가액", q["supply"], "first"), total("부가가치세", q["tax"], ""),
                total("합 계<span>(부가가치세 포함)</span>", q["total"], "grand")]
    else:
        out.append(total("합 계<span>(부가가치세 별도)</span>", q["supply"], "grand first"))
    return "".join(out) + "</table>"


def effort_table(q):
    """The table of an effort sheet (산출내역서): each item as on the cover, its lines under it, and beside
    every amount the role and the M/M of the line's whole quantity. No subtotal: the item's own row is the sum."""
    widths = ("9mm", "", "10mm", "11mm", "19mm", "22mm", "20mm", "12mm")
    out = ["<table class='items effort frame'><colgroup>" + "".join(f"<col style='width:{w}'>" if w else "<col>" for w in widths)
           + "</colgroup><tr>" + "".join(f"<th rowspan='2'>{h}</th>" for h in ("NO", "품명 / 세부 작업", "수 량", "단 위", "단 가", "금 액"))
           + "<th colspan='2'>총 투입 공수</th></tr><tr><th>직 무</th><th>M/M</th></tr>"]

    def row(cls, no, src, qty, unit, price, amount, role, mm):
        name = _e(src["name"]) + (f"<div class='desc'>{_e(src['desc'])}</div>" if src.get("desc") else "")
        return (f"<tr class='{cls}'><td class='c'>{no}</td><td class='item'>{name}</td><td class='c'>{qty_text(qty)}</td>"
                f"<td class='c'>{_e(unit)}</td><td class='r'>{won(price)}</td><td class='r'>{won(amount)}</td>"
                f"<td class='c role'>{_e(role)}</td><td class='r'>{mm_text(mm) if mm else ''}</td></tr>")

    for n, r in enumerate(q["items"], 1):
        src = r["src"]
        out.append(row("group it" if r["details"] else "it", n, src, r["qty"], r["unit"], r["price"], r["amount"],
                       "" if r["details"] else src.get("role", ""), r["mm"]))
        for (d, amount), mm in zip(r["details"], r["mms"]):
            out.append(row("sub", "", d, d["qty"], d["unit"], d["unitPrice"], amount, d.get("role", ""), mm))
    out.append(f"<tr class='tot grand first'><td class='lbl' colspan='5'>합 계</td><td class='r'>{won(q['supply'])}</td>"
               f"<td></td><td class='r'>{mm_text(q['mm'])}</td></tr>")
    return "".join(out) + "</table>"


def render_html(spec, q, vat, base_dir, seal=True):
    theme = spec.get("theme") or {}
    stack = (f"'{theme['font']}', " if theme.get("font") else "") + FONT_FALLBACK
    font_import = f"<style>@import url('{html.escape(theme['font_css'])}');</style>" if theme.get("font_css") else ""
    sup = spec["supplier"]
    sup_dir = sup.get("_dir", base_dir)
    logo = _img(sup.get("logo"), sup_dir, "logo")
    seal_url = _img(sup.get("seal"), sup_dir, "seal") if seal else ""
    split = q["layout"] == "split"
    effort = split and q["sheet"] == "effort"
    buyer, title = _e(spec["buyer"]["name"]), _e(spec["title"])
    amount = q["total"] if vat == "included" else q["supply"]

    def head(text, gap, tag):
        img = f"<img class='logo' alt='{html.escape(sup['name'])}' src='{logo}'>" if logo else ""
        tag = f"<div class='tag'>{tag}</div>" if tag else ""
        return (f"<div class='head'>{img}<div class='title' style='letter-spacing:{gap}mm;text-indent:{gap}mm'>"
                f"{text}</div>{tag}</div>")

    def foot(no):
        return f"<div class='foot'><span>{_e(sup['name'])}</span><span class='no'>{no if split else ''}</span></div>"

    to = [f"<dt>참 조</dt><dd>{_e(spec['attn'])}</dd>"] if spec.get("attn") else []
    to.append(f"<dt>견적일자</dt><dd>{kdate(q['date'])}</dd>")
    if q["until"]:
        to.append(f"<dt>유효기간</dt><dd>{kdate(q['until'])}까지</dd>")
    rows = [(label, key) for key, label in SUPPLIER_ROWS if sup.get(key)]
    supplier = "<table class='supplier frame'><colgroup><col style='width:7mm'><col style='width:17mm'><col></colgroup>"
    for i, (label, key) in enumerate(rows):
        side = f"<td class='side' rowspan='{len(rows)}'>공<br>급<br>자</td>" if i == 0 else ""
        value = _e(sup[key])
        if key == "ceo":
            value += "<span class='in'>(인)" + (f"<img alt='' src='{seal_url}'>" if seal_url else "") + "</span>"
        cls = {"name": "name", "address": "small"}.get(key, "")
        supplier += f"<tr>{side}<th>{label}</th><td class='{cls}'>{value}</td></tr>"
    supplier += "</table>"
    terms = ""
    if spec.get("terms"):
        lines = "".join(f"<div>{n}. {_e(t['label'] + ' : ' + t['text'] if isinstance(t, dict) else t)}</div>"
                        for n, t in enumerate(spec["terms"], 1))
        terms = f"<table class='terms frame'><tr><th>견적 조건</th><td>{lines}</td></tr></table>"
    words = in_words(amount, bool(spec.get("formalNumerals")))
    cover = "".join([
        "<div class='page'>", head("견적서", 9, "(갑 지)" if split else ""),
        f"<div class='top'><div class='to'><div class='buyer'>{buyer}<span>귀하</span></div><dl>{''.join(to)}</dl>"
        f"<div class='lead'>아래와 같이 견적합니다.</div></div>{supplier}</div>",
        f"<table class='sum frame'><tr><th>건 명</th><td class='b' colspan='2'>{title}</td></tr><tr><th>견적금액</th>"
        f"<td class='b won'>일금 {words} 원정<span>(부가세 {VAT_NAMES[vat]})</span></td>"
        f"<td class='num'>&#8361; {won(amount)}</td></tr></table>",
        f"<div class='cap'>견적 내역<span>{('산출 내역은 을지 참조, ' if effort else '세부 내역은 을지 참조, ') if split else ''}단위 : 원</span></div>",
        items_table(q, vat, summary=split), terms, foot("1 / 2"), "</div>"])
    detail = ""
    if effort:  # the amounts of this sheet are before tax, which is said under the table only where the cover's are not
        note = "<div class='fn'>※ 금액은 공급가액(부가가치세 별도).</div>" if vat == "included" else ""
        detail = "".join([
            "<div class='page detail'>", head("산출내역서", 4, "(을 지)"),
            f"<table class='sum frame'><tr><th>수 신</th><td class='b'>{buyer} 귀하</td><th>견적일자</th>"
            f"<td class='date'>{kdate(q['date'])}</td></tr><tr><th>건 명</th><td class='b' colspan='3'>{title}</td></tr></table>",
            "<div class='cap'>세부 내역과 투입 공수<span>단위 : 원, M/M</span></div>", effort_table(q), note, foot("2 / 2"), "</div>"])
    elif split:
        detail = "".join([
            "<div class='page detail'>", head("견적내역서", 4, "(을 지)"),
            f"<table class='sum frame'><tr><th>수 신</th><td class='b'>{buyer} 귀하</td></tr><tr><th>건 명</th>"
            f"<td class='b'>{title}</td></tr><tr><th>견적일자</th><td>{kdate(q['date'])}</td></tr></table>",
            "<div class='cap'>세부 내역<span>단위 : 원</span></div>", items_table(q, vat, summary=False), foot("2 / 2"), "</div>"])
    return (f"<!doctype html><html lang='ko'><head><meta charset='utf-8'><title>{html.escape(spec.get('file') or spec['title'])}</title>"
            f"{font_import}<style>{CSS.replace('@FONT', stack)}</style></head><body>{cover}{detail}</body></html>")


LAUNCH_MS = 30000  # how long one channel may take to start before the next is tried


def browser_env():
    # Chrome on macOS keeps its app data under this folder, so it does not wait for an on-screen approval in an account with no screen.
    if sys.platform != "darwin" or os.environ.get("CFFIXED_USER_HOME"):
        return None
    home = os.path.join(os.path.expanduser("~"), ".cache", "chrome-devtools-mcp", "home")
    os.makedirs(home, mode=0o700, exist_ok=True)
    return {**os.environ, "CFFIXED_USER_HOME": home}


def launch(playwright):
    """The first Chromium-family browser that launches, with the name of its channel; the launch is the test."""
    env = browser_env()
    for channel in CHANNELS:
        try:
            options = {"channel": channel} if channel else {}
            browser = playwright.chromium.launch(timeout=LAUNCH_MS, env=env, **options)
            return browser, channel or "chromium"
        except Exception:  # a browser that is not installed, or one that does not start in time: try the next
            continue
    return None, None


NO_PLAYWRIGHT = "Playwright is not installed in this Python (pip install playwright, in a virtual environment)"
NO_BROWSER = ("no Chromium-family browser could be launched: install Chrome or Edge, "
              "or run `playwright install chromium` on the user's word")


def browser_check():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(f"browser check: {NO_PLAYWRIGHT}")
        return 1
    with sync_playwright() as p:
        browser, channel = launch(p)
        if browser is None:
            print(f"browser check: {NO_BROWSER}")
            return 1
        version = browser.version
        browser.close()
    print(f"browser check: ok ({channel} {version})")
    return 0


def to_pdf(html_path, pdf_path, png_stem):
    """Measures the pages, continues a long detail sheet, prints A4, and pictures each page when asked.
    Returns the millimetres each page is over (0 or less fits), or None when nothing was printed."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(f"pdf: skipped, pages not measured ({NO_PLAYWRIGHT}); or print the HTML from a browser at A4 "
              "with no margins and background graphics on, and look at every page for a cut")
        return None
    with sync_playwright() as p:
        browser, _ = launch(p)
        if browser is None:
            print(f"pdf: skipped, pages not measured ({NO_BROWSER})")
            return None
        page = browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
        page.goto(pathlib.Path(html_path).resolve().as_uri())
        page.wait_for_load_state("networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        before = page.locator(".page").count()
        over = page.evaluate(MEASURE_JS)
        if len(over) != before:  # the detail sheet was continued: the HTML is the pages as printed
            with open(html_path, "w", encoding="utf-8") as f:
                f.write("<!doctype html>" + page.evaluate("document.documentElement.outerHTML"))
        page.pdf(path=pdf_path, format="A4", print_background=True, prefer_css_page_size=True)
        print("pdf:", pdf_path, f"({len(over)} page{'s' if len(over) > 1 else ''})")
        if png_stem:
            for n in range(len(over)):
                path = f"{png_stem}-preview{'' if len(over) == 1 else f'-{n + 1}'}.png"
                page.locator(".page").nth(n).screenshot(path=path)
                print("png:", path)
        browser.close()
    return over


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")  # a Windows console otherwise stops at the first character it cannot encode
    args, flags, out_dir = [], set(), None
    it = iter(argv[1:])
    for a in it:
        if a == "--out":
            out_dir = next(it, None)
        elif a.startswith("--"):
            flags.add(a)
        else:
            args.append(a)
    if "--browser-check" in flags:
        return browser_check()
    if len(args) != 1 or ("--out" in argv and not out_dir):
        print(__doc__)
        return 2
    spec_path = os.path.abspath(args[0])
    base_dir = os.path.dirname(spec_path)
    try:
        with open(spec_path, encoding="utf-8") as f:
            spec = json.load(f)
        if not isinstance(spec, dict):
            raise ValueError("the quote file is one JSON object")
        if isinstance(spec.get("supplier"), str):  # the supplier record, a file of its own that every quote names
            sup_path = os.path.normpath(os.path.join(base_dir, spec["supplier"]))
            with open(sup_path, encoding="utf-8") as f:
                spec["supplier"] = {**json.load(f), "_dir": os.path.dirname(sup_path)}
    except (OSError, ValueError) as err:  # a file that is not there, or one that is not JSON
        print(f"quote file: cannot be read: {err}")
        return 1
    q, problems = compute(spec)
    if problems:
        print("quote file:")
        for p in problems:
            print("  -", p)
        return 1
    if "--no-check" in flags:
        print("house-style check skipped (--no-check): a draft for a look, not for a delivery")
    else:
        problems = check_style(spec)
        if problems:
            print("house-style check failed:")
            for p in problems:
                print("  -", p)
            return 1
        print(f"house-style check passed ({resolve_style(spec)[2]})")
    print(f"amounts: supply {won(q['supply'])}, tax {won(q['tax'])}, total {won(q['total'])} won; "
          f"{len(q['items'])} items, layout {q['layout']}, columns" + (" + 규격" if q["spec"] else "") + (" + 비고" if q["note"] else ""))
    if q["sheet"] == "effort":
        print(f"effort: {mm_text(q['mm'])} M/M in all; by role: " + ", ".join(f"{role} {mm_text(mm)}" for role, mm in q["roles"].items()))
    if "--check-only" in flags:
        return 0
    out_dir = os.path.normpath(out_dir or base_dir)
    os.makedirs(out_dir, exist_ok=True)
    name = spec.get("file") or os.path.splitext(os.path.basename(spec_path))[0]
    seal = "--no-seal" not in flags and spec.get("seal") is not False
    status = 0
    for vat in (("separate", "included") if q["vat"] == "both" else (q["vat"],)):
        stem = os.path.join(out_dir, name + (f" (부가세 {VAT_NAMES[vat]})" if q["vat"] == "both" else ""))
        amount = q["total"] if vat == "included" else q["supply"]
        print(f"quote amount: 일금 {in_words(amount, bool(spec.get('formalNumerals')))} 원정 (부가세 {VAT_NAMES[vat]}), {won(amount)} won")
        with open(stem + ".html", "w", encoding="utf-8") as f:
            f.write(render_html(spec, q, vat, base_dir, seal=seal))
        print("html:", stem + ".html")
        over = to_pdf(stem + ".html", stem + ".pdf", stem if "--png" in flags else None)
        if over is None:
            status = status or 4
        for n, mm in enumerate(over or [], 1):
            if mm > 0:
                status = 3
                print(f"overflow: page {n} is {mm} mm over: " + ("the cover sheet holds too many items or terms" if q["layout"] == "split"
                      else "set layout to split, so that the details move to a detail sheet"))
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv))
