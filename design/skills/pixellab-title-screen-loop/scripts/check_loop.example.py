"""Check a loop's numbered PNG frames against its exports. Writes nothing.

Optional help for references/finish.md: every check here can be made by hand.
Needs Python 3.9 or later with Pillow; --video also needs ffprobe on the PATH.

  python3 check_loop.example.py --frames frames --fps 8 \
      --closing closing.png --painting painting.png --moving moving \
      --sheet sheet.png --columns 6 --webp loop.webp \
      --video loop.mp4 --video-scale 2 --baseline last-shown --allow allow.png

Only --frames and --fps are required. The sheet is read row by row, without
margins. RGB under fully clear pixels is ignored. An encoder may join held
frames that are identical, so the WebP is compared by time and not by count.
The video is checked for its size, rate and frame count, not for its pixels.

--moving and --allow are pictures of the frames' size, black where nothing may
differ: --moving from the painting (all that the loop moves or uncovers; one
picture, or a folder with one for each frame), --allow from the baseline (only
what this version was meant to change).
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

from PIL import Image, ImageChops


def require(condition, message):
    if not condition:
        raise ValueError(message)


def numbered(folder, pattern="*.png"):
    paths = [p for p in folder.glob(pattern) if p.is_file()]
    require(len(paths) >= 2, f"{folder}: fewer than two PNGs match {pattern}.")
    found = [re.fullmatch(r"(.*?)([0-9]+)", p.stem) for p in paths]
    require(all(found), f"{folder}: every file name must end in its frame number.")
    require(len({m[1] for m in found}) == 1, f"{folder}: more than one file name prefix, use --glob.")
    order = sorted((int(m[2]), p) for m, p in zip(found, paths))
    for (i, a), (j, b) in zip(order, order[1:]):
        require(j == i + 1, f"{folder}: missing or doubled frame between {a.name} and {b.name}.")
    return [p for _, p in order]


def load(source):
    """RGBA with the colour under fully clear pixels set to zero."""
    image = source.convert("RGBA")
    visible = image.getchannel("A").point(lambda a: 255 if a else 0)
    clean = Image.new("RGBA", image.size)
    clean.paste(image, (0, 0), visible)
    return clean


def read(path):
    with Image.open(path) as image:
        return load(image)


def changed(a, b):
    """A mask of the pixels where any channel differs."""
    mask = Image.new("L", a.size)
    for band in ImageChops.difference(a, b).split():
        mask = ImageChops.lighter(mask, band)
    return mask.point(lambda v: 255 if v else 0)


def count(mask):
    return mask.histogram()[255]


def same(a, b, what):
    require(a.size == b.size, f"{what}: size {b.size}, expected {a.size}.")
    mask = changed(a, b)
    require(not count(mask), f"{what}: {count(mask)} pixels differ, in box {mask.getbbox()}.")


def check_sheet(path, frames, columns):
    w, h = frames[0].size
    with Image.open(path) as image:
        sheet = load(image)
    cols, left_x = divmod(sheet.width, w)
    rows, left_y = divmod(sheet.height, h)
    require(cols and rows and not left_x and not left_y, "Sheet: not a whole number of frames.")
    require(columns in (None, cols), f"Sheet: {cols} columns, expected {columns}.")
    require(rows == -(-len(frames) // cols), f"Sheet: {rows} rows do not fit {len(frames)} frames.")
    for i, frame in enumerate(frames):
        x, y = i % cols * w, i // cols * h
        same(frame, sheet.crop((x, y, x + w, y + h)), f"Sheet cell {i}")
    print(f"PASS sheet {cols}x{rows}, {sheet.width}x{sheet.height}: check it against the engine's largest texture")


def check_webp(path, frames, fps):
    with Image.open(path) as web:
        require(web.format == "WEBP", "WebP: another format.")
        require(web.info.get("loop") == 0, "WebP: does not loop for ever.")
        shown, clock = [], 0
        for k in range(web.n_frames):
            web.seek(k)
            web.load()
            clock += web.info.get("duration", 0)
            shown.append((clock, load(web)))
    total = 1000 * len(frames) / fps
    require(abs(clock - total) < 1, f"WebP: lasts {clock} ms, expected {float(total):.1f} ms.")
    for i, frame in enumerate(frames):
        middle = 1000 * (i + Fraction(1, 2)) / fps
        picture = next(p for end, p in shown if end > middle)
        same(frame, picture, f"WebP at frame {i}")
    joined = len(frames) - len(shown)
    print(f"PASS WebP {clock} ms, loops for ever" + (f", {joined} held frames joined" if joined else ""))


def check_video(path, size, total, fps, scale):
    probe = shutil.which("ffprobe")
    require(probe, "Video: ffprobe is not installed, leave --video out.")
    require(path.is_file(), "Video: file not found.")
    done = subprocess.run(
        [probe, "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries",
         "stream=codec_name,pix_fmt,width,height,nb_read_frames,avg_frame_rate",
         "-of", "json", str(path.resolve())], capture_output=True, text=True, timeout=300)
    require(done.returncode == 0, "Video: ffprobe failed: " + done.stderr.strip())
    streams = json.loads(done.stdout)["streams"]
    require(len(streams) == 1, "Video: not exactly one picture stream.")
    v = streams[0]
    times, rest = divmod(v["width"], size[0])
    require(times and not rest and v["height"] == size[1] * times,
            f"Video: {v['width']}x{v['height']} is no whole multiple of {size[0]}x{size[1]}.")
    require(scale in (None, times), f"Video: scale {times}, expected {scale}.")
    require(int(v["nb_read_frames"]) == total, f"Video: {v['nb_read_frames']} frames, expected {total}.")
    require(Fraction(v["avg_frame_rate"]) == fps, f"Video: rate {v['avg_frame_rate']}, expected {fps}.")
    print(f"PASS video {v['codec_name']} {v['pix_fmt']}, {times}x, {total} frames. Its pixels are not compared")


def fixed(path, size):
    """A mask of the pixels that must stay: the black ones of the picture, or all without one."""
    if not path:
        return Image.new("L", size, 255)
    with Image.open(path) as image:
        require(image.size == size, f"{path}: size {image.size}, expected {size}.")
        return image.convert("L").point(lambda v: 0 if v else 255)


def leaks(pairs):
    """Each frame's pixels that differ where they must not, as lines to print."""
    found = []
    for i, (a, b, kept) in enumerate(pairs):
        outside = ImageChops.multiply(changed(a, b), kept)
        if count(outside):
            found.append(f"frame {i}: {count(outside)} pixels in box {outside.getbbox()}")
    return found


def check_painting(path, frames, moving):
    painting, size = read(path), frames[0].size
    require(painting.size == size, f"Painting: size {painting.size}, expected {size}: bring it to the working grid.")
    if moving and moving.is_dir():
        kept = [fixed(p, size) for p in numbered(moving)]
        require(len(kept) == len(frames), f"{moving}: {len(kept)} pictures, expected {len(frames)}.")
    else:
        kept = [fixed(moving, size)] * len(frames)
    found = leaks((painting, frame, keep) for frame, keep in zip(frames, kept))
    require(not found, "Not the painting outside the moving area:\n  " + "\n  ".join(found))
    least = min(count(keep) for keep in kept)
    print(f"PASS outside the moving area every frame is the painting: {least} or more of {size[0] * size[1]} pixels")


def check_baseline(folder, frames, allow):
    old = [read(p) for p in numbered(folder)]
    require(len(old) == len(frames), f"Baseline: {len(old)} frames, expected {len(frames)}.")
    size = frames[0].size
    for i, a in enumerate(old):
        require(a.size == size, f"Baseline: frame {i} has another size.")
    kept = fixed(allow, size)
    moved = [i for i, (a, b) in enumerate(zip(old, frames)) if count(changed(a, b))]
    print(f"INFO frames changed against the baseline: {moved or 'none'}")
    found = leaks((a, b, kept) for a, b in zip(old, frames))
    require(not found, "Changed outside the allowed area:\n  " + "\n  ".join(found))
    print("PASS nothing changed outside the allowed area")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--frames", type=Path, required=True, help="folder of the numbered PNG frames")
    parser.add_argument("--glob", default="*.png", help="which PNGs of the folder, such as f*.png")
    parser.add_argument("--fps", type=Fraction, required=True, help="such as 8 or 24000/1001")
    parser.add_argument("--closing", type=Path, help="frame N, rendered apart: must equal the first frame")
    parser.add_argument("--painting", type=Path, help="the approved picture on the working grid")
    parser.add_argument("--moving", type=Path, help="picture, or folder of one for each frame, not black where a frame may differ from the painting")
    parser.add_argument("--sheet", type=Path)
    parser.add_argument("--columns", type=int)
    parser.add_argument("--webp", type=Path)
    parser.add_argument("--video", type=Path)
    parser.add_argument("--video-scale", type=int)
    parser.add_argument("--baseline", type=Path, help="folder of the last approved version's frames")
    parser.add_argument("--allow", type=Path, help="picture that is not black where a change against the baseline is allowed")
    args = parser.parse_args()
    try:
        require(args.fps > 0, "--fps must be above zero.")
        frames = [read(p) for p in numbered(args.frames, args.glob)]
        size, total = frames[0].size, len(frames)
        for i, frame in enumerate(frames):
            require(frame.size == size, f"Frame {i}: size {frame.size}, expected {size}.")
        print(f"PASS {total} frames, {size[0]}x{size[1]}, {float(total / args.fps):g} s at {args.fps} fps")
        steps = [count(changed(frames[i], frames[(i + 1) % total])) for i in range(total)]
        print(f"INFO pixels changed at each step, the last being the join: {steps}")
        if args.closing:
            same(frames[0], read(args.closing), "Closing frame")
            print("PASS the closing frame equals the first")
        if args.painting:
            check_painting(args.painting, frames, args.moving)
        if args.sheet:
            check_sheet(args.sheet, frames, args.columns)
        if args.webp:
            check_webp(args.webp, frames, args.fps)
        if args.video:
            check_video(args.video, size, total, args.fps, args.video_scale)
        if args.baseline:
            check_baseline(args.baseline, frames, args.allow)
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as error:
        print(f"FAIL {error}", file=sys.stderr)
        return 1
    print("Now watch the join, played in a loop: a count does not show a hitch.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
