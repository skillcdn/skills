"""Measure pixel-art pictures, and mark those outside the spread of the accepted ones. Writes nothing.

Needs Python 3.9 or later with Pillow.

  python3 picture_measures.py new_1.png new_2.png
  python3 picture_measures.py new_1.png new_2.png --accepted good_1.png good_2.png good_3.png
  python3 picture_measures.py new_1.png --accepted good_1.png good_2.png --box 0,0,320,120

One line for each picture:
- colours: how many colours, the commonest first, fill 95% of it (in brackets, how many it has in all);
- run: how long one colour goes on, in pixels, on the average along the rows and the columns;
- near: of all pairs of neighbouring pixels, the share whose two colours differ, but by 24 or less in red, green
  and blue added together.

A picture shrunk softly from a larger one has thousands of colours, a short run and a high near. No single number
says it: thin strokes shorten the run as smaller pixels do.

--accepted gives the pictures the person said yes to. Each measure's lowest and highest among them is its spread,
and what lies outside it is marked OUT: look at it again beside them, it is no verdict. There are no limits in this
file. A spread from a few pictures is narrow and marks good ones too, so give every accepted picture of the same kind.
Drawn smoke, light and glow raise near, so compare stills with stills.
--box x,y,w,h measures that part alone, the same part of every picture, the accepted ones too.

Give the files as they were drawn (PNG), all at one scale: a JPEG or a screenshot scaled by a fraction brings colours
of its own. A picture whose every pixel is a block of one colour (enlarged by a whole number, or drawn small and
doubled) is measured as it is and marked "zoomed", and is OUT where the accepted ones are not zoomed alike. Pixels
less than half opaque are not counted. Of an animated file, the first frame is measured.

Exit status: 0 when no picture is out, 1 when one is, 2 when one could not be measured.
"""

import argparse
import sys

from PIL import Image, ImageChops

FILL = 0.95  # the share of the picture that the counted colours fill
NEAR = 24  # the most two colours differ by, red, green and blue together, to be nearly the same


def zoom(image):
    """The largest whole number the picture was enlarged by, every pixel a block of one colour."""
    w, h = image.size
    for k in range(min(w, h, 16), 1, -1):
        if w % k == 0 and h % k == 0:
            small = image.resize((w // k, h // k), Image.NEAREST)
            if small.resize((w, h), Image.NEAREST).tobytes() == image.tobytes():
                return k
    return 1


def measured(path, box):
    with Image.open(path) as source:
        image = source.convert("RGBA")
    zoomed = zoom(image)
    if box:
        x, y, w, h = box
        if x + w > image.width or y + h > image.height:
            raise ValueError(f"the box reaches past the picture ({image.width} x {image.height})")
        image = image.crop((x, y, x + w, y + h))
    w, h = image.size
    seen = image.getchannel("A").point(lambda a: 255 if a > 127 else 0)
    rgb = image.convert("RGB")

    counts = {}
    for count, (r, g, b, a) in image.getcolors(w * h):
        if a > 127:
            counts[r, g, b] = counts.get((r, g, b), 0) + count
    total = sum(counts.values())
    filled = filling = 0
    for count in sorted(counts.values(), reverse=True):
        filled += count
        filling += 1
        if filled >= FILL * total:
            break

    pairs = same = near = 0
    for dx, dy in ((1, 0), (0, 1)):
        here, there = (0, 0, w - dx, h - dy), (dx, dy, w, h)
        if w <= dx or h <= dy:
            continue
        r, g, b = ImageChops.difference(rgb.crop(here), rgb.crop(there)).split()
        apart = ImageChops.add(ImageChops.add(r, g), b)  # stops at 255, far above NEAR
        both = ImageChops.darker(seen.crop(here), seen.crop(there))
        steps = apart.histogram(both)
        pairs += sum(steps)
        same += steps[0]
        near += sum(steps[1 : NEAR + 1])
    if pairs == same:
        raise ValueError("one colour or nothing in it: there is nothing to measure")
    return {
        "colours": filling,
        "run": pairs / (pairs - same),
        "near": 100 * near / pairs,
        "all": len(counts),
        "zoom": zoomed,
    }


SHOWN = {"colours": "{:d}", "run": "{:.2f}", "near": "{:.1f}%"}


def spread(accepted):
    return {name: (min(m[name] for m in accepted), max(m[name] for m in accepted)) for name in SHOWN}


def line(path, m, limits, zooms):
    text = f"{path}: colours {m['colours']} ({m['all']} in all), run {m['run']:.2f}, near {m['near']:.1f}%"
    if m["zoom"] > 1:
        text += f", zoomed {m['zoom']}x"
    outside = []
    if zooms and m["zoom"] not in zooms:
        outside.append("another scale")
    for name, (low, high) in limits.items():
        if not low <= m[name] <= high:
            form = SHOWN[name]
            side = "under" if m[name] < low else "over"
            outside.append("{} {} {}".format(name, side, form.format(low if side == "under" else high)))
    return text + (" -> OUT: " + ", ".join(outside) if outside else ""), bool(outside)


def box(text):
    try:
        x, y, w, h = (int(v) for v in text.split(","))
    except ValueError:
        raise argparse.ArgumentTypeError("four whole numbers: x,y,w,h")
    if x < 0 or y < 0 or w < 1 or h < 1:
        raise argparse.ArgumentTypeError("x and y from 0, w and h from 1")
    return x, y, w, h


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("picture", nargs="+")
    parser.add_argument("--accepted", nargs="+", default=[], metavar="picture", help="the pictures that were accepted")
    parser.add_argument("--box", type=box, metavar="x,y,w,h", help="measure this part of every picture alone")
    args = parser.parse_args()

    failed = False

    def measure_all(paths):
        nonlocal failed
        for path in paths:
            try:
                yield path, measured(path, args.box)
            except (OSError, ValueError) as error:
                failed = True
                print(f"{path}: not measured: {error}", file=sys.stderr)

    accepted = [m for _, m in measure_all(args.accepted)]
    if args.accepted and not accepted:
        print("None of the accepted pictures could be measured, so nothing is compared.", file=sys.stderr)
    limits = spread(accepted) if accepted else {}
    zooms = {m["zoom"] for m in accepted}
    if accepted:
        parts = [f"{n} {SHOWN[n].format(low)} to {SHOWN[n].format(high)}" for n, (low, high) in limits.items()]
        print(f"accepted ({len(accepted)}): " + ", ".join(parts))
        if len(zooms) > 1:
            print("The accepted pictures are not all at one scale, so the spread is too wide.", file=sys.stderr)

    out = False
    for path, m in measure_all(args.picture):
        text, outside = line(path, m, limits, zooms)
        out |= outside
        print(text)
    return 2 if failed else 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
