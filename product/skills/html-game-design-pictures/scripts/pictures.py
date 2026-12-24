# -*- coding: utf-8 -*-
"""Design pictures for a game: pages of labelled, marked boxes, filled from the game's data and shot to PNG.

The page format and the reasons are in ../references/pages.md. Nothing to install; python3 where python is older.

  python pictures.py init   <tool folder>                        settings, style and a copy of this file, where absent
  python pictures.py check  <tool folder>                        build every page, shoot none (no browser needed)
  python pictures.py draw   <tool folder> [<page> ...] [--small] build all, shoot the pages named (all by default)
  python pictures.py labels <tool folder>                        print the ledger of labels

The tool folder
  pictures.json   "title"; "data": a name for each data file or folder, as a path from the repository's root (.json,
                  .csv, .toml, .ini, .cfg; a folder is read as its files by name); "out": the output folder, from the
                  root; "width" in CSS pixels and "scale" (1440 at 2 is a PNG 2880 pixels wide); "marks": the four
                  marks' words as drawn; "legend": what each means. "root", from the tool folder, only where the
                  root is neither the git top level nor, under no git, the nearest folder above that holds the data.
  pages/*.html    a picture each: header lines (title, set, question, sources), a blank line, the boxes as HTML, then
                  optionally a line "arrows:" and an arrow a line (D1 -> D2, D3 ..> D1 : words, D4.bottom -> D7.left).
  style.css       the look of every picture; the repository's own once written.
  labels.tsv      the ledger: every label ever given, its page, its mark (or "retired"), its key and its heading.
  reader.py       optional, def read(root) -> dict: data this script has no reader for, joined to the rest by name.
  helpers.py      optional, def helpers(data) -> dict: the repository's own names for page expressions.

In a page
  {{ expression }}                 Python over the data: each name under "data" is a value
  {% for x in expression %} ... {% end %}    what lies between, once for each item; loops nest
  get("a.b.c")                     an entry by dots; the build stops where the data has none
  holds(condition, "claim")        stops the build once a claim written in words is no longer true of the data
  wanted("a.b.c", value)           a line marked decided with the value, for as long as the data differs from it
  label("K", key)                  the label of a box drawn from the data: one for each key, kept in the ledger
  mark("open")                     a mark's word inside a line
  art(path, scale, missing=None)   an image file, by its path from the root; with missing="why", an empty frame
                                   saying so where the file is absent
  cut(path, x, y, w, h, scale)     one frame of a sheet
  no_art(name, why)                an empty frame for art the game does not have
  drawn_from, drawn_on             the commit the data was read at, and the day of the draw

A box is an element with label="D4" and mark="built|decided|open|proposed"; both are needed, and an element of class
cell, member or cluster without them stops the build. After a shot the page is read back from the browser and its
findings are printed: spill, overlap, arrow crosses, arrow words over, arrow names no box, art not loaded.
The browser is the one BROWSER names, else the first Chrome, Chromium or Edge found.
"""
import argparse
import configparser
import csv
import datetime
import html
import importlib.util
import json
import os
import re
import shutil
import string
import struct
import subprocess
import sys
import tempfile
import zlib
from pathlib import Path

MARKS = ("built", "decided", "open", "proposed")
SETTINGS = {
    "title": "The game",
    "data": {},
    "out": "out/design-pictures",
    "width": 1440,
    "scale": 2,
    "marks": {"built": "built", "decided": "decided", "open": "open", "proposed": "proposed"},
    "legend": {
        "built": "in the game today, read from its data for this picture",
        "decided": "agreed by whoever decides, not in the game yet",
        "open": "a question nobody has answered",
        "proposed": "a suggestion waiting for a yes or a no",
    },
}

CSS = """\
/* The look of every design picture. A mark shows as a word and a border, so it survives a grey print. */
*, *::before, *::after { box-sizing: border-box; }
html, body { margin: 0; background: #ffffff; }
body { font: 19px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, "Noto Sans", sans-serif; color: #20242c; word-break: keep-all; overflow-wrap: break-word; }
.sheet { position: relative; padding: 44px 52px 36px; }
.top { display: flex; align-items: flex-start; justify-content: space-between; gap: 40px; margin-bottom: 46px; }
.titles h1 { margin: 0; font-size: 40px; line-height: 1.2; }
.titles .set { font-size: 18px; color: #667085; margin: 0 0 4px; }
.titles .question { font-size: 23px; margin: 10px 0 0; max-width: 44em; }
.key { flex: none; margin: 0; padding: 12px 16px; list-style: none; border: 2px solid #20242c; border-radius: 8px; font-size: 16px; }
.key li { display: grid; grid-template-columns: 2.2ch auto 1fr; gap: 10px; align-items: baseline; padding: 2px 0; }
.key b { text-align: right; }
.row { display: flex; gap: var(--gap, 40px); align-items: stretch; margin: 0 0 46px; }
.row > * { flex: 1 1 0; min-width: 0; }
.grid { display: grid; grid-template-columns: repeat(var(--per-row, 4), minmax(0, 1fr)); gap: var(--gap, 40px); margin: 0 0 46px; }
.stack { display: flex; flex-direction: column; gap: 22px; }
.row:last-child, .grid:last-child, .cluster:last-child { margin-bottom: 0; }
.cell, .member, .cluster { position: relative; border: 3px solid #20242c; border-radius: 10px; background: #ffffff; padding: 38px 18px 16px; }
.cell h3, .member h3 { margin: 0 0 6px; font-size: 21px; line-height: 1.25; }
.cell p, .member p { margin: 4px 0; }
.member { display: grid; grid-template-columns: auto 1fr; column-gap: 16px; align-items: start; }
.member > .pixel, .member > .no-art { grid-column: 1; grid-row: 1 / span 9; }
.member > :not(.pixel):not(.no-art):not(.corner):not(.state) { grid-column: 2; }
.cluster { background: #f6f7f9; padding-top: 46px; margin: 0 0 46px; }
.cluster > h2 { margin: 0 0 18px; font-size: 23px; }
.cluster > .row { margin-bottom: 0; --gap: 28px; }
.corner { position: absolute; top: 0; left: 0; padding: 5px 10px 6px; border-radius: 6px 0 8px 0; background: #20242c; color: #ffffff; font: 700 15px/1 ui-monospace, "SF Mono", Menlo, Consolas, monospace; }
.state { position: absolute; top: 7px; right: 12px; font-size: 13px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; }
.mark-word { display: inline-block; padding: 0 7px; border: 2px solid #20242c; border-radius: 5px; background: #ffffff; font-size: 13px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; white-space: nowrap; }
[data-mark="decided"] { background: #e8ecf3; }
[data-mark="open"] { border-style: dashed; background: #fff6d6; }
[data-mark="proposed"] { border-style: dotted; background: #e3f1ff; }
.facts { width: 100%; border-collapse: collapse; font-size: 17px; }
.facts td, .facts th { padding: 4px 12px 4px 0; border-top: 1px solid #c8ccd4; text-align: left; vertical-align: top; }
.facts td:first-child, .facts th:first-child { white-space: nowrap; color: #4b5565; }
.big { font-weight: 700; font-variant-numeric: tabular-nums; white-space: nowrap; }
.quiet { font-size: 16px; color: #4b5565; }
.want { font-size: 16px; }
.row > .cluster, .grid > .cluster { margin-bottom: 0; }
.part { border: 2px solid #8b93a1; border-radius: 8px; background: #ffffff; padding: 12px 16px; }
.part h3 { margin: 0 0 4px; font-size: 20px; }
.part p { margin: 4px 0; }
.differs { background: #ffd966; box-shadow: 0 0 0 4px #ffd966; border-radius: 3px; }
tr.differs > td { background: #ffd966; box-shadow: none; }
.same { margin: 0 0 46px; font-size: 19px; color: #4b5565; }
.temp { position: relative; display: inline-block; outline: 3px dashed #b54708; outline-offset: 3px; }
.temp::after { content: attr(data-note); position: absolute; left: 0; bottom: 0; padding: 1px 6px; background: #b54708; color: #ffffff; font-size: 12px; font-weight: 700; }
.pixel { image-rendering: pixelated; vertical-align: middle; }
.no-art { display: inline-flex; align-items: center; justify-content: center; width: 112px; min-height: 92px; padding: 6px; border: 2px dashed #8b93a1; background: repeating-linear-gradient(135deg, #ffffff 0 9px, #eef0f3 9px 18px); color: #4b5565; font-size: 13px; line-height: 1.25; text-align: center; }
.bottom { display: flex; justify-content: space-between; gap: 24px; margin-top: 38px; font-size: 15px; color: #667085; }
svg.arrows { position: absolute; left: 0; top: 0; width: 100%; height: 100%; pointer-events: none; overflow: visible; }
svg.arrows polyline { fill: none; stroke: #20242c; stroke-width: 3; }
svg.arrows polyline.sometimes { stroke-dasharray: 10 7; }
svg.arrows text { font: 600 14px system-ui, sans-serif; fill: #20242c; stroke: #ffffff; stroke-width: 5px; paint-order: stroke; }
"""

# Runs in the built page once everything has loaded. It lays the arrows over the boxes as they came out, then leaves
# a report (the sheet's height and whatever a reader would trip over) in a meta element for the builder to read back.
SCRIPT = """\
window.addEventListener("load", function () {
  var sheet = document.querySelector(".sheet"), base = sheet.getBoundingClientRect(), findings = [];
  var SIDE = { top: [0.5, 0], right: [1, 0.5], bottom: [0.5, 1], left: [0, 0.5] };
  function placed(el) { var r = el.getBoundingClientRect(); return { x: r.left - base.left, y: r.top - base.top, w: r.width, h: r.height }; }
  function meet(m, n, slack) { return m.x < n.x + n.w - slack && n.x < m.x + m.w - slack && m.y < n.y + n.h - slack && n.y < m.y + m.h - slack; }
  var box = {}, leaves = [], every = [];
  document.querySelectorAll("[data-label]").forEach(function (el) {
    var name = el.dataset.label;
    box[name] = placed(el);
    every.push([name, el]);
    if (!el.querySelector("[data-label]")) leaves.push(name);
  });
  function standsBetween(a, b) {
    var from = Math.min(a.x + a.w, b.x + b.w), to = Math.max(a.x, b.x);
    return leaves.some(function (name) {
      var r = box[name];
      return r !== a && r !== b && r.x >= from - 1 && r.x + r.w <= to + 1 && r.y < Math.min(a.y + a.h, b.y + b.h) && r.y + r.h > Math.max(a.y, b.y);
    });
  }
  function way(a, b, arrow) {
    var out = arrow.fromSide, into = arrow.toSide;
    if (!out && !into) {
      var oneRow = a.y < b.y + b.h && b.y < a.y + a.h, onward = b.x >= a.x;
      if (oneRow && standsBetween(a, b)) {
        var lift = Math.min(a.y, b.y) - 24, ax = a.x + a.w / 2 + (onward ? 40 : -40), bx = b.x + b.w / 2 + (onward ? -40 : 40);
        return [[ax, a.y], [ax, lift], [bx, lift], [bx, b.y]];
      }
      if (oneRow) { out = onward ? "right" : "left"; into = onward ? "left" : "right"; }
      else { out = b.y >= a.y ? "bottom" : "top"; into = b.y >= a.y ? "top" : "bottom"; }
    }
    out = out || (into === "top" ? "bottom" : into === "bottom" ? "top" : into === "left" ? "right" : "left");
    into = into || (out === "top" ? "bottom" : out === "bottom" ? "top" : out === "left" ? "right" : "left");
    var s = [a.x + a.w * SIDE[out][0], a.y + a.h * SIDE[out][1]], e = [b.x + b.w * SIDE[into][0], b.y + b.h * SIDE[into][1]];
    var outUpright = out === "top" || out === "bottom", intoUpright = into === "top" || into === "bottom";
    if (outUpright !== intoUpright) return [s, outUpright ? [s[0], e[1]] : [e[0], s[1]], e];
    if (Math.abs(s[0] - e[0]) < 1 || Math.abs(s[1] - e[1]) < 1) return [s, e];
    var half = outUpright ? (s[1] + e[1]) / 2 : (s[0] + e[0]) / 2;
    return outUpright ? [s, [s[0], half], [e[0], half], e] : [s, [half, s[1]], [half, e[1]], e];
  }
  function plain(text) { return String(text).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  var drawn = [], legs = [];
  (window.ARROWS || []).forEach(function (arrow) {
    var a = box[arrow.from], b = box[arrow.to];
    [arrow.from, arrow.to].forEach(function (name) { if (!box[name]) findings.push("arrow names no box: " + name); });
    if (!a || !b) return;
    var points = way(a, b, arrow), best = 1, bestLength = 0;
    for (var i = 1; i < points.length; i++) {
      legs.push([points[i - 1], points[i]]);
      var length = Math.abs(points[i][0] - points[i - 1][0]) + Math.abs(points[i][1] - points[i - 1][1]);
      if (length > bestLength) { bestLength = length; best = i; }
    }
    drawn.push('<polyline marker-end="url(#tip)"' + (arrow.dashed ? ' class="sometimes"' : "") + ' points="' +
      points.map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ") + '"/>');
    if (!arrow.words) return;
    var p = points[best - 1], q = points[best], level = Math.abs(p[1] - q[1]) < 1, x, y, anchor = "middle";
    if (bestLength >= arrow.words.length * 8 + 30) {
      x = (p[0] + q[0]) / 2 + (level ? 0 : 10); y = (p[1] + q[1]) / 2 + (level ? -8 : 5); if (!level) anchor = "start";
    } else if (a.y < b.y + b.h && b.y < a.y + a.h) {  // neighbours in a row: above them, over the space between
      x = (points[0][0] + points[points.length - 1][0]) / 2; y = Math.min(a.y, b.y) - 10;
    } else {  // one above the other: beside the arrow, in the space between the rows
      var far = Math.max.apply(null, points.map(function (pt) { return pt[0]; })), near = Math.min.apply(null, points.map(function (pt) { return pt[0]; }));
      var fits = far + 20 + arrow.words.length * 8 < base.width;
      x = fits ? far + 12 : near - 12; anchor = fits ? "start" : "end";
      y = (Math.min(a.y + a.h, b.y + b.h) + Math.max(a.y, b.y)) / 2 + 5;
    }
    drawn.push('<text data-of="' + arrow.from + " to " + arrow.to + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + anchor + '">' + plain(arrow.words) + "</text>");
  });
  sheet.insertAdjacentHTML("beforeend", '<svg class="arrows" xmlns="http://www.w3.org/2000/svg"><defs><marker id="tip" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><polygon points="0,0 10,5 0,10" style="fill:#20242c;stroke:none"/></marker></defs>' + drawn.join("") + "</svg>");
  every.forEach(function (pair) {
    var el = pair[1];
    if (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 2) findings.push("spill " + pair[0]);
  });
  for (var i = 0; i < every.length; i++) for (var j = i + 1; j < every.length; j++) {
    if (every[i][1].contains(every[j][1]) || every[j][1].contains(every[i][1])) continue;
    if (meet(box[every[i][0]], box[every[j][0]], 2)) findings.push("overlap " + every[i][0] + " " + every[j][0]);
  }
  leaves.forEach(function (name) {
    var r = box[name], inner = { x: r.x + 4, y: r.y + 4, w: r.w - 8, h: r.h - 8 };
    var crossed = legs.some(function (leg) {
      return meet(inner, { x: Math.min(leg[0][0], leg[1][0]), y: Math.min(leg[0][1], leg[1][1]), w: Math.abs(leg[0][0] - leg[1][0]), h: Math.abs(leg[0][1] - leg[1][1]) }, 0)
        || (leg[0][0] === leg[1][0] && leg[0][0] > inner.x && leg[0][0] < inner.x + inner.w && Math.min(leg[0][1], leg[1][1]) < inner.y + inner.h && Math.max(leg[0][1], leg[1][1]) > inner.y)
        || (leg[0][1] === leg[1][1] && leg[0][1] > inner.y && leg[0][1] < inner.y + inner.h && Math.min(leg[0][0], leg[1][0]) < inner.x + inner.w && Math.max(leg[0][0], leg[1][0]) > inner.x);
    });
    if (crossed) findings.push("arrow crosses " + name);
    sheet.querySelectorAll("svg.arrows text").forEach(function (words) {
      if (meet(inner, placed(words), 0)) findings.push("arrow words over " + name + " (" + words.dataset.of + ")");
    });
  });
  Array.prototype.forEach.call(document.images, function (image) {
    if (!image.naturalWidth) findings.push("art not loaded: " + image.getAttribute("alt"));
  });
  var report = document.createElement("meta");
  report.name = "picture-report";
  report.content = JSON.stringify({ height: Math.ceil(sheet.getBoundingClientRect().height), findings: findings });
  document.head.appendChild(report);
});
"""

SHELL = string.Template("""\
<!doctype html>
<html><head><meta charset="utf-8">
<title>$game: $title</title>
<style>
$style</style>
</head><body>
<main class="sheet" style="width:${width}px">
<header class="top">
<div class="titles"><p class="set">$set</p><h1>$title</h1><p class="question">$question</p></div>
<ul class="key">
$key
</ul>
</header>
$body
<footer class="bottom"><span>$sources</span><span>$drawn</span></footer>
</main>
<script>window.ARROWS = $arrows;
$script</script>
</body></html>
""")


class Halt(Exception):
    """The set cannot be built as written; the message says where."""


# ---------------------------------------------------------------- the data

def read_file(path):
    kind = path.suffix.lower()
    if kind == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    if kind == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as lines:
            return [dict(row) for row in csv.DictReader(lines)]
    if kind == ".toml":
        try:
            import tomllib
        except ImportError:
            raise Halt("%s: this Python has no TOML reader; read the file in reader.py" % path) from None
        return tomllib.loads(path.read_text(encoding="utf-8"))
    if kind in (".ini", ".cfg"):
        parser = configparser.ConfigParser(interpolation=None)
        parser.read(path, encoding="utf-8")
        return {name: dict(parser[name]) for name in parser.sections()}
    raise Halt("%s: no reader for this kind of file here; read it in reader.py (def read(root) -> dict)" % path)


def read_tree(path):
    if path.is_file():
        return read_file(path)
    known = (".json", ".csv", ".toml", ".ini", ".cfg")
    return {item.stem: read_tree(item) for item in sorted(path.iterdir())
            if item.is_dir() or item.suffix.lower() in known}


def own_module(folder, name):
    path = folder / (name + ".py")
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location("pictures_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def git(root, *words):
    """A git command's output in the root, or None where git or a repository is missing."""
    try:
        done = subprocess.run(("git", "-C", str(root)) + words, capture_output=True, text=True)
    except OSError:
        return None
    return done.stdout.strip() if done.returncode == 0 else None


def alike(have, want):
    """Whether the data says what was wanted: a CSV gives "3" where a page writes 3."""
    if have == want:
        return True
    try:
        return float(have) == float(want)
    except (TypeError, ValueError):
        return str(have).strip() == str(want).strip()


def natural(name):
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", name)]


# ---------------------------------------------------------------- the ledger of labels

class Ledger:
    """labels.tsv: a label is given to one box and never to another."""
    HEAD = "label\tpage\tmark\tkey\theading"

    def __init__(self, path, written=()):
        self.path = path
        self.rows = {}
        if path.is_file():
            for line in path.read_text(encoding="utf-8").splitlines()[1:]:
                cells = (line.split("\t") + [""] * 5)[:5]
                if cells[0]:
                    self.rows[cells[0]] = cells
        self.before = self.text()
        self.written = set(written)   # labels typed into a page by hand: a loop never takes one of them
        self.met = {}

    @staticmethod
    def parts(label):
        found = re.match(r"([A-Z]+)(\d+)$", label)
        return (found.group(1), int(found.group(2))) if found else (label, 0)

    def text(self):
        return "\n".join([self.HEAD] + ["\t".join(self.rows[label]) for label in sorted(self.rows, key=self.parts)]) + "\n"

    def for_key(self, letter, key):
        key = str(key)
        for label, cells in self.rows.items():
            if cells[3] == key and self.parts(label)[0] == letter:
                return label
        taken = [self.parts(label)[1] for label in set(self.rows) | self.written if self.parts(label)[0] == letter]
        label = "%s%d" % (letter, max(taken or [0]) + 1)
        self.rows[label] = [label, "", "", key, ""]
        return label

    def meet(self, label, page, mark, heading):
        if label in self.met:
            raise Halt("%s: label %s is already on a box of %s; a label means one box" % (page, label, self.met[label]))
        old = self.rows.get(label)
        if old and old[2] == "retired":
            raise Halt("%s: label %s was retired and is on a box again; a new box takes the next number "
                       "(the same box come back: clear 'retired' in labels.tsv)" % (page, label))
        self.met[label] = page
        self.rows[label] = [label, page, mark, old[3] if old else "", heading]

    def close(self):
        for label, cells in self.rows.items():
            if cells[2] != "retired" and label not in self.met:
                raise Halt("label %s (%s, %s) is on no page any more: put its box back, or write 'retired' in the mark "
                           "column of its line in labels.tsv" % (label, cells[1] or "?", cells[4] or cells[3] or "no heading"))
        if self.text() != self.before:
            self.path.write_text(self.text(), encoding="utf-8")
            return True
        return False


# ---------------------------------------------------------------- a page's text, filled

PIECE = re.compile(r"(\{\{.*?\}\}|\{%.*?%\})", re.S)


def parse(source, page):
    """A page as a tree: plain strings, ("say", code, line) and ("each", targets, code, line, children)."""
    tree, parents, here, line = [], [], None, 1
    here = tree
    for piece in PIECE.split(source):
        if piece.startswith("{{"):
            here.append(("say", piece[2:-2].strip(), line))
        elif piece.startswith("{%"):
            words = piece[2:-2].strip()
            loop = re.match(r"for\s+(.+?)\s+in\s+(.+)$", words, re.S)
            if loop:
                node = ("each", loop.group(1).strip(), loop.group(2).strip(), line, [])
                here.append(node)
                parents.append(here)
                here = node[4]
            elif words == "end" and parents:
                here = parents.pop()
            else:
                raise Halt("%s, line %d: {%% %s %%} is neither a for ... in ... nor the end of one" % (page, line, words))
        elif piece:
            here.append(piece)
        line += piece.count("\n")
    if parents:
        raise Halt("%s: a {%% for %%} has no {%% end %%}" % page)
    return tree


def reckon(code, names, page, line):
    try:
        return eval(compile(code, "%s:%d" % (page, line), "eval"), dict(names))
    except Halt as stop:
        raise Halt("%s, line %d, %s: %s" % (page, line, code, stop)) from None
    except Exception as error:
        raise Halt("%s, line %d, %s: %s: %s" % (page, line, code, type(error).__name__, error)) from None


def render(tree, names, page, out):
    for node in tree:
        if isinstance(node, str):
            out.append(node)
        elif node[0] == "say":
            said = reckon(node[1], names, page, node[2])
            out.append("" if said is None else str(said))
        else:
            _, targets, code, line, children = node
            for item in reckon(code, names, page, line):
                inner = dict(names)
                try:
                    exec("%s = _item_" % targets, {"_item_": item}, inner)
                except Exception as error:
                    raise Halt("%s, line %d: for %s: %s" % (page, line, targets, error)) from None
                render(children, inner, page, out)
    return out


# ---------------------------------------------------------------- the set of pictures

OPENING = re.compile(r"<([A-Za-z][\w-]*)\b([^<>]*)>")
GIVEN = re.compile(r"""([\w:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')""")
ARROW = re.compile(r"^([A-Z]+\d+)(?:\.(top|bottom|left|right))?\s*(->|\.\.>)\s*([A-Z]+\d+)(?:\.(top|bottom|left|right))?\s*(?::\s*(.+))?$")
BOXES = {"cell", "member", "cluster"}


class Pictures:
    def __init__(self, folder):
        self.folder = Path(folder).resolve()
        settings = self.folder / "pictures.json"
        if not settings.is_file():
            raise Halt("%s has no pictures.json: python pictures.py init %s" % (self.folder, folder))
        self.config = dict(SETTINGS)
        self.config.update(json.loads(settings.read_text(encoding="utf-8")))
        self.root = self.find_root()
        self.out = (self.root / self.config["out"]).resolve()
        self.data = {}
        for name, where in self.config["data"].items():
            if not (self.root / where).exists():
                raise Halt("pictures.json: data \"%s\": %s is not there (paths start at %s)" % (name, where, self.root))
            self.data[name] = read_tree(self.root / where)
        reader = own_module(self.folder, "reader")
        if reader:
            self.data.update(reader.read(self.root))
        self.day = datetime.date.today().isoformat()
        self.revision = self.read_revision()
        self.sources = {}
        for path in (self.folder / "pages").iterdir() if (self.folder / "pages").is_dir() else ():
            if path.suffix == ".html":
                self.sources[path.stem] = path.read_text(encoding="utf-8").replace("\r\n", "\n")
        if not self.sources:
            raise Halt("%s/pages has no page yet" % self.folder)
        self.pages = sorted(self.sources, key=natural)
        typed = set()
        for text in self.sources.values():
            typed.update(re.findall(r"""label\s*=\s*["']([A-Z]+\d+)["']""", text))
        self.ledger = Ledger(self.folder / "labels.tsv", typed)
        self.notes = []
        self.in_lines = {}
        self.names = self.page_names()

    def find_root(self):
        """"root" of the settings; else the git top level; else the nearest folder above from which the data is found."""
        if self.config.get("root"):
            return (self.folder / self.config["root"]).resolve()
        top = git(self.folder, "rev-parse", "--show-toplevel")
        if top:
            return Path(top).resolve()
        paths = list(self.config["data"].values())
        for above in list(self.folder.parents)[:4]:
            if paths and all((above / path).exists() for path in paths):
                return above
        return self.folder.parent

    def read_revision(self):
        head = git(self.root, "rev-parse", "--short", "HEAD")
        if head is None:
            return "not under git"
        paths = list(self.config["data"].values())
        if paths and (git(self.root, "diff", "--name-only", "HEAD", "--", *paths)
                      or git(self.root, "ls-files", "--others", "--exclude-standard", "--", *paths)):
            return head + ", data changed since"
        return head

    def word(self, mark):
        return '<span class="mark-word" data-mark="%s">%s</span>' % (mark, html.escape(self.config["marks"][mark]))

    def page_names(self):
        data, tool = self.data, self

        def get(path):
            here = data
            for step in str(path).split("."):
                try:
                    here = here[int(step)] if isinstance(here, list) else here[step]
                except (KeyError, IndexError, ValueError, TypeError):
                    raise Halt("the data has no \"%s\" (it ends at \"%s\")" % (path, step)) from None
            return here

        def holds(condition, claim):
            if not condition:
                raise Halt("no longer true of the data: %s" % claim)
            return ""

        def mark(name):
            if name not in MARKS:
                raise Halt("\"%s\" is not a mark (%s)" % (name, ", ".join(MARKS)))
            tool.in_lines[name] = tool.in_lines.get(name, 0) + 1
            return tool.word(name)

        def wanted(path, value):
            if alike(get(path), value):
                tool.notes.append("%s is now %s, as decided: take its wanted(...) line out" % (path, value))
                return ""
            return '<p class="want">%s %s</p>' % (mark("decided"), html.escape(str(value)))

        def no_art(name, why=""):
            return '<span class="no-art">%s</span>' % html.escape("%s: %s" % (name, why) if why else str(name))

        def address(path):
            target = (tool.root / path).resolve()
            return target.as_uri() if target.is_file() else None

        def art(path, scale=1, missing=None):
            url = address(path)
            if url is None and missing is not None:
                return no_art(Path(str(path)).stem, missing)
            if url is None:
                raise Halt("no file at %s (paths start at %s); for art the game lacks: art(path, scale, missing=\"why\")" % (path, tool.root))
            return '<img class="pixel" src="%s" alt="%s" style="zoom:%s">' % (url, html.escape(str(path)), scale)

        def cut(path, x, y, w, h, scale=1):
            url = address(path)
            if url is None:
                raise Halt("no file at %s (paths start at %s)" % (path, tool.root))
            return ('<span class="pixel" style="display:inline-block;width:%dpx;height:%dpx;zoom:%s;'
                    'background:url(&quot;%s&quot;) -%dpx -%dpx no-repeat"></span>' % (w, h, scale, url, x, y))

        given = dict(get=get, holds=holds, wanted=wanted, label=self.ledger.for_key, mark=mark, art=art, cut=cut,
                     no_art=no_art, drawn_from=self.revision, drawn_on=self.day)
        clash = sorted(set(given) & set(data))
        if clash:
            raise Halt("pictures.json: the data name \"%s\" is also a helper's name; give the data another" % clash[0])
        names = dict(data, **given)
        mine = own_module(self.folder, "helpers")
        if mine:
            names.update(mine.helpers(data))
        return names

    def dress(self, body, page, tally):
        """Every box gets its label in the corner and its mark's word; the browser styles it by data-mark."""
        parts, done = [], 0
        for tag in OPENING.finditer(body):
            said = {found.group(1): found.group(2) if found.group(2) is not None else found.group(3)
                    for found in GIVEN.finditer(tag.group(2))}
            label, mark = said.get("label"), said.get("mark")
            if label is None and mark is None:
                if BOXES & set(said.get("class", "").split()):
                    raise Halt("%s: %s has no label and no mark; every box carries both" % (page, tag.group(0)[:60]))
                continue
            if not label:
                raise Halt("%s: a box marked %s has no label; nobody could point at it" % (page, mark))
            if not mark:
                raise Halt("%s: box %s has no mark" % (page, label))
            if mark not in MARKS:
                raise Halt("%s: box %s: \"%s\" is not a mark (%s)" % (page, label, mark, ", ".join(MARKS)))
            if not re.match(r"[A-Z]{1,3}\d{1,3}$", label):
                raise Halt("%s: \"%s\" is no label: one to three capital letters, then a number" % (page, label))
            ahead = body[tag.end():tag.end() + 500].split("label=")[0]
            heading = re.search(r"<h[1-4][^>]*>(.*?)</h[1-4]>", ahead, re.S)
            self.ledger.meet(label, page, mark, " ".join(html.unescape(re.sub(r"<[^>]*>?", " ", heading.group(1) if heading else ahead)).split())[:48])
            tally[mark] += 1
            opening = re.sub(r"(?<![\w-])(label|mark)(\s*=)", r"data-\1\2", tag.group(0))
            parts += [body[done:tag.start()], opening, '<span class="corner">%s</span><span class="state">%s</span>'
                      % (label, html.escape(self.config["marks"][mark]))]
            done = tag.end()
        return "".join(parts) + body[done:]

    def build(self, page):
        self.in_lines = {}
        text = "".join(render(parse(self.sources[page], page), self.names, page, []))
        head, _, rest = text.partition("\n\n")
        fields = {}
        for line in head.splitlines():
            key, colon, value = line.partition(":")
            if not colon:
                raise Halt("%s: the page begins with header lines (title: ..., set: ..., question: ..., sources: ...) "
                           "and a blank line; \"%s\" is none" % (page, line[:40]))
            fields[key.strip().lower()] = value.strip()
        if not fields.get("title"):
            raise Halt("%s: the header has no title" % page)
        body, arrows = rest, []
        split = re.search(r"^arrows:\s*$", rest, re.M)
        if split:
            body = rest[:split.start()]
            for line in filter(None, map(str.strip, rest[split.end():].splitlines())):
                found = ARROW.match(line)
                if not found:
                    raise Halt("%s: no arrow in \"%s\" (D1 -> D2, D3 ..> D1 : words, D4.bottom -> D7.left)" % (page, line))
                arrows.append({"from": found.group(1), "fromSide": found.group(2), "to": found.group(4),
                               "toSide": found.group(5), "dashed": found.group(3) == "..>", "words": found.group(6)})
        in_lines = dict(self.in_lines)
        tally = dict.fromkeys(MARKS, 0)
        body = self.dress(body, page, tally)
        style = self.folder / "style.css"
        built = SHELL.substitute(
            game=html.escape(self.config["title"]), title=fields["title"], width=int(self.config["width"]),
            style=style.read_text(encoding="utf-8") if style.is_file() else CSS,
            set=" · ".join(part for part in (html.escape(self.config["title"]), fields.get("set", "")) if part),
            question=fields.get("question", ""),
            key="\n".join("<li><b>%d</b>%s<span>%s</span></li>" % (tally[name], self.word(name), html.escape(self.config["legend"][name]))
                          for name in MARKS),
            body=body.strip("\n"), sources=fields.get("sources", ""), drawn="%s · %s" % (self.revision, self.day),
            arrows=json.dumps(arrows), script=SCRIPT)
        self.out.mkdir(parents=True, exist_ok=True)
        (self.out / (page + ".html")).write_text(built, encoding="utf-8")
        return tally, in_lines

    def build_all(self):
        total = dict.fromkeys(MARKS, 0)
        for page in self.pages:
            tally, in_lines = self.build(page)
            lines = ", ".join("%d %s" % (in_lines[name], name) for name in MARKS if in_lines.get(name))
            print("%-24s %s%s" % (page, "  ".join("%d %s" % (tally[name], name) for name in MARKS),
                                  "   (marked lines inside boxes: %s)" % lines if lines else ""))
            for name in MARKS:
                total[name] += tally[name]
        changed = self.ledger.close()
        print("%-24s %s" % ("the set", "  ".join("%d %s" % (total[name], name) for name in MARKS)))
        for note in self.notes:
            print("note: %s" % note)
        if changed:
            print("labels.tsv changed: commit it with the pages")


# ---------------------------------------------------------------- the browser

def browser_env():
    # Chrome on macOS keeps its app data under this folder, so it does not wait for an on-screen approval in an account with no screen.
    if sys.platform != "darwin" or os.environ.get("CFFIXED_USER_HOME"):
        return None
    home = os.path.join(os.path.expanduser("~"), ".cache", "chrome-devtools-mcp", "home")
    os.makedirs(home, mode=0o700, exist_ok=True)
    return {**os.environ, "CFFIXED_USER_HOME": home}


class Camera:
    SPARE = 200  # CSS pixels of window under the sheet, shot and then cut off
    NAMES = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge")
    PLACES = {
        "darwin": ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                   "/Applications/Chromium.app/Contents/MacOS/Chromium",
                   "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
        "win32": (r"%ProgramFiles%\Google\Chrome\Application\chrome.exe",
                  r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"),
    }

    def __init__(self, profile):
        self.profile = profile
        self.env = browser_env()
        named = os.environ.get("BROWSER")
        if named:
            self.program = shutil.which(named) or (named if os.path.isfile(named) else None)
            if not self.program:
                raise Halt("BROWSER names %s, and nothing is there" % named)
            return
        found = [shutil.which(name) for name in self.NAMES]
        found += [place for place in map(os.path.expandvars, self.PLACES.get(sys.platform, ())) if os.path.isfile(place)]
        self.program = next(filter(None, found), None)
        if not self.program:
            raise Halt("no Chrome, Chromium or Edge found. The built pages are in the output folder and any browser "
                       "opens them; to shoot them, name the browser: BROWSER=/path/to/it")

    def open(self, url, *flags):
        command = [self.program, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                   "--user-data-dir=" + self.profile] + list(flags) + [url]
        try:
            return subprocess.run(command, capture_output=True, text=True, timeout=180, env=self.env).stdout
        except subprocess.TimeoutExpired:
            raise Halt("%s: the browser did not finish in three minutes" % url) from None

    def report(self, url, width):
        found = re.search(r'<meta name="picture-report" content="([^"]*)"', self.open(url, "--window-size=%d,1000" % width, "--dump-dom"))
        if not found:
            raise Halt("%s: the page left no report; open it in a browser and read its console" % url)
        return json.loads(html.unescape(found.group(1)))

    def png(self, url, width, height, scale, target):
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            target.unlink()
        # The last rows of a headless shot are not to be trusted (cut short of the window, or filled with a second copy
        # of the page's top: Chrome 159, 2026-12), so the window is taller than the sheet and the picture is cut back.
        self.open(url, "--window-size=%d,%d" % (width, height + self.SPARE), "--force-device-scale-factor=%s" % scale, "--screenshot=%s" % target)
        if not target.is_file():
            raise Halt("the browser wrote no picture to %s" % target)
        keep_rows(target, int(height * scale + 0.5))


def keep_rows(path, rows):
    """Cut a PNG to its first rows. A row is filtered from the rows above it alone, so none is decoded."""
    data, at, head, body, rest = path.read_bytes(), 8, None, b"", []
    while at < len(data):
        size, kind = struct.unpack(">I4s", data[at:at + 8])
        chunk, at = data[at + 8:at + 8 + size], at + 12 + size
        if kind == b"IHDR":
            head = list(struct.unpack(">IIBBBBB", chunk))
        elif kind == b"IDAT":
            body += chunk
        elif kind != b"IEND":
            rest.append((kind, chunk))
    if not head or head[6] or rows >= head[1]:  # interlaced, or already no taller: left as the browser wrote it
        return
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[head[3]]
    line = 1 + (head[0] * channels * head[2] + 7) // 8
    head[1] = rows

    def piece(kind, chunk):
        return struct.pack(">I", len(chunk)) + kind + chunk + struct.pack(">I", zlib.crc32(kind + chunk) & 0xffffffff)
    path.write_bytes(data[:8] + piece(b"IHDR", struct.pack(">IIBBBBB", *head)) + b"".join(piece(*one) for one in rest)
                     + piece(b"IDAT", zlib.compress(zlib.decompress(body)[:rows * line], 6)) + piece(b"IEND", b""))


def shoot(pictures, pages, small):
    width, scale, troubled = int(pictures.config["width"]), float(pictures.config["scale"]), 0
    with tempfile.TemporaryDirectory(prefix="design-pictures-") as profile:
        camera = Camera(profile)
        for page in pages:
            url = (pictures.out / (page + ".html")).as_uri()
            report = camera.report(url, width)
            camera.png(url, width, report["height"], scale, pictures.out / (page + ".png"))
            print("%s  (%d x %d at %s)" % (pictures.out / (page + ".png"), width, report["height"], scale))
            if small:
                camera.png(url, width, report["height"], scale / 3, pictures.out / "small" / (page + ".png"))
                print("%s  (a third as wide, as a chat shows it)" % (pictures.out / "small" / (page + ".png")))
            for finding in report["findings"]:
                print("  finding: %s" % finding)
            troubled += 1 if report["findings"] else 0
    return troubled


def start(folder):
    (folder / "pages").mkdir(parents=True, exist_ok=True)
    fresh = {"pictures.json": json.dumps(SETTINGS, indent=2, ensure_ascii=False) + "\n", "style.css": CSS,
             "pictures.py": Path(__file__).read_text(encoding="utf-8")}
    for name, text in fresh.items():
        if not (folder / name).exists():
            (folder / name).write_text(text, encoding="utf-8")
            print("wrote %s" % (folder / name))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="pictures.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "check", "draw", "labels"):
        command = commands.add_parser(name)
        command.add_argument("folder", type=Path)
        if name == "draw":
            command.add_argument("pages", nargs="*")
            command.add_argument("--small", action="store_true")
    asked = parser.parse_args(argv)
    try:
        if asked.command == "init":
            start(asked.folder)
        elif asked.command == "labels":
            print(Ledger(asked.folder / "labels.tsv").text(), end="")
        else:
            pictures = Pictures(asked.folder)
            wanted_pages = getattr(asked, "pages", [])
            for page in wanted_pages:
                if page not in pictures.pages:
                    raise Halt("no page \"%s\" in %s/pages (there: %s)" % (page, asked.folder, ", ".join(pictures.pages)))
            pictures.build_all()
            if asked.command == "draw" and shoot(pictures, wanted_pages or pictures.pages, asked.small):
                return 1
        return 0
    except Halt as stop:
        print("stopped: %s" % stop, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
