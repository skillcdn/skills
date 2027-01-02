#!/usr/bin/env python3
"""Times a block-town film by its voices, mixes its sound and writes it. Copy it into the film's folder as cut.py.

    python cut.py plan                 film.json and voice/<line id>.* -> build/plan.json, and the plan to read
    python cut.py sheet                build/looks and build/words -> build/sheet.jpg, the covered bands tinted,
                                       and build/beats.jpg, six frames in a row from just before each beat
    python cut.py film                 build/frames, words, voices -> out/film-9x16.mp4 and out/film-4x5.mp4
    python cut.py look                 the finished files -> build/film-9x16.jpg and build/film-4x5.jpg, two frames a second
    python cut.py hear                 speech-to-text over the finished film, each line beside what was heard;
                                       a line under 0.9 is read again from its voice alone

Needs numpy, pillow and av (PyAV, which brings its own ffmpeg libraries: no ffmpeg command is called);
`hear` needs faster-whisper, which fetches its model once. A line with no voice file is silent for a guessed
length, so the picture can be judged before the voices are made.

After any change of film.json or of a voice: plan, then render.mjs words and frames (looks for the sheet), then film.
"""
import glob, json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
import av
import numpy as np
from PIL import Image

os.chdir(os.path.dirname(os.path.abspath(__file__)))
FPS, SR, W, H = 30, 48000, 1080, 1920
BAND = 470                 # the title's black band; the picture (1080x1450, H in stage.js) is under it
COVERED = (190, 1440)      # above and below this the app's own buttons lie on the frame (seen on Reels, 2027-01)
ADVISED = (269, 1248)      # what the ads guide for Reels asks: 14 percent at the top, 35 at the bottom (2027-01)
CROP = (262, 1612)         # the rows that make the 4:5 version
film = json.load(open("film.json", encoding="utf-8"))
FIELDS = {"lines": "id say show kind gap hold deep bottom", "shots": "shot from beats", "cards": "kind text from to bottom"}
EFFECTS = "whoosh thud pop rise ding tick sting rumble".split()
TUNES = {  # a bass note and a music-box note every step, as MIDI numbers; 0 rests
    "dark": [(50, 74), (0, 77), (57, 81), (0, 77), (50, 76), (0, 73), (57, 76), (0, 0), (50, 74), (0, 77), (58, 82), (0, 81), (57, 79), (0, 76), (57, 73), (0, 0)],
    "bright": [(48, 76), (0, 79), (55, 84), (0, 79), (53, 81), (0, 84), (55, 83), (0, 79), (48, 88), (0, 86), (55, 84), (0, 79), (53, 81), (0, 83), (48, 84), (0, 0)],
    "silence": [],
}


def check():
    """Every name film.json uses, before anything is timed or drawn."""
    for part, known in FIELDS.items():
        for wrong in {k for item in film[part] for k in item} - set(known.split()):
            sys.exit(f"no such field in {part}: {wrong} (there are {known})")
    for part, known in (("sounds", EFFECTS), ("music", TUNES)):
        for name, _ in film.get(part, []):
            if name not in known:
                sys.exit(f"no such name in {part}: {name} (there are {', '.join(known)})")
    names = ["film"] + [line["id"] for line in film["lines"]] + [s["shot"] for s in film["shots"]]
    for name in names:
        if names.count(name) > 1 or not re.fullmatch(r"\w+", name):
            sys.exit(f"the name {name}: each line and each shot has its own, of letters, digits and _, and film is taken")


# ---- voices

def load(path):
    """Any sound file as one channel at SR, its silent head and tail cut off, at one level."""
    with av.open(path) as f:
        to = av.AudioResampler(format="flt", layout="mono", rate=SR)
        x = np.concatenate([o.to_ndarray().ravel() for p in [*f.decode(audio=0), None] for o in to.resample(p)]).astype(float)
    loud = np.flatnonzero(np.abs(x) > 0.02 * np.abs(x).max())
    x = x[max(0, loud[0] - SR // 50):loud[-1] + SR // 12]
    return x * 0.8 / np.abs(x).max()


def voice(line):
    files = glob.glob(f"voice/{line['id']}.*")
    if files:
        x = load(files[0])
        k = line.get("deep", 1)  # 0.85 is a giant: lower and slower by the same step
        return np.interp(np.arange(int(len(x) / k)) * k, np.arange(len(x)), x)
    cjk = len(re.findall(r"[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7a3]", line["say"]))
    words = len(re.findall(r"[A-Za-z0-9']+", line["say"]))
    return np.zeros(int(max(0.6, cjk / 6.5 + words / 3) * SR))


def envelope(x, step=SR // 100):
    """Loudness every hundredth of a second."""
    return np.sqrt(np.convolve(x ** 2, np.ones(step * 4) / (step * 4), "same")[::step])


def pieces(line, x):
    """When each caption of a line begins: at its share of the letters, moved to the quietest moment near it."""
    show, e = line["show"], envelope(x)
    size = [len(re.sub(r"~.+?~|\W", "", s)) for s in show]  # the small label over a caption is not spoken
    at = [0.0]
    for k in range(1, len(show)):
        guess = int(len(e) * sum(size[:k]) / sum(size))
        low, high = max(0, guess - 25), guess + min(25, (len(e) - guess) // 2)  # short of the line's silent tail
        at.append((low + int(np.argmin(e[low:high]))) / 100 if e.any() else guess / 100)
    return at


# ---- the plan: voices first, then every cut, card, sound and beat hangs on them by an anchor

def make_plan():
    at, lines, words, clock = {"film": 0.0}, {}, [], 0.05
    for line in film["lines"]:
        x = V[line["id"]]
        start = clock + line.get("gap", 0.12) * (line is not film["lines"][0])
        clock = start + len(x) / SR
        at[line["id"]], at[line["id"] + ".end"] = start, clock
        starts = [start + p for p in pieces(line, x)]
        for k, (text, a) in enumerate(zip(line["show"], starts)):
            at[f"{line['id']}/{k + 1}"] = a
            words.append(dict(kind=line.get("kind", "say"), text=text, bottom=line.get("bottom", ADVISED[1] - 8),
                              start=a, end=clock, hold=line.get("hold", 0.4) if k + 1 == len(line["show"]) else None))
        e = envelope(x, SR // FPS)
        lines[line["id"]] = dict(frame=round(start * FPS), open="".join("1" if v > 0.25 * max(e.max(), 1e-9) else "0" for v in e))

    def when(anchor):
        name, sign, more = re.fullmatch(r"([^+\s-]+)(?:([+-])([\d.]+))?", anchor).groups()
        if name not in at:
            sys.exit(f"no such anchor: {anchor} (there are {', '.join(at)})")
        return max(0.0, at[name] + (float(more) * (1 if sign == "+" else -1) if more else 0))

    for shot in film["shots"]:
        at[shot["shot"]] = when(shot["from"])
    length = when(film["end"])
    cuts = [round(at[s["shot"]] * FPS) / FPS for s in film["shots"]] + [length]
    shots = [dict(shot=s["shot"], start=a, length=b - a, beats={k: when(v) - a for k, v in s.get("beats", {}).items()})
             for s, a, b in zip(film["shots"], cuts, cuts[1:])]
    for s in shots:
        if s["length"] <= 0:
            sys.exit(f"the shot {s['shot']} ends before it begins: its anchors are out of order")
    captions = list(words)
    for card in film["cards"]:
        words.append(dict(kind=card["kind"], text=card["text"], bottom=card.get("bottom", BAND - 10),
                          start=when(card["from"]), end=when(card["to"]) if "to" in card else length))
    for w in captions:  # a caption waits for a cut that comes right after it, so it never stands on the speaker before
        w["start"] = min([t for t in cuts if w["start"] < t <= w["start"] + 0.35], default=w["start"])
    for w, after in zip(captions, captions[1:] + [None]):
        said, hold = w["end"], w.pop("hold")  # the last of a line stands a moment after it, never into the next shot or card
        w["end"] = min([said + hold, length] + [t for t in cuts + [o["start"] for o in words] if t >= said - 1e-6]) if hold is not None else after["start"]
    frames = round(length * FPS)
    beats = [[f"{s['shot']} {name}", [f for f in range(first - 1, first + 5) if 0 <= f < frames]]
             for s in shots for name, t in s["beats"].items() for first in [round((s["start"] + t) * FPS)]]
    looks = [0, FPS] + [round(t * FPS) for s in shots for t in (s["start"] + 2 / FPS, s["start"] + s["length"] * 0.85)]
    looks += [round((w["start"] + w["end"]) / 2 * FPS) for w in words if w["kind"] != "title"]
    spread = []
    for f in sorted(min(frames - 1, f) for f in looks):
        if not spread or f - spread[-1] >= 4:
            spread.append(f)
    return dict(fps=FPS, frames=frames, length=length, font=film["font"], accent=film["accent"],
                shots=shots, lines=lines, words=words, looks=spread, beats=beats,
                sounds=[[n, when(a)] for n, a in film.get("sounds", [])], music=[[m, when(a)] for m, a in film.get("music", [])])


def show(plan):
    for s in plan["shots"]:
        print(f"{s['start']:6.2f}  {s['length']:5.2f} s  {s['shot']}")
    first = film["lines"][0]
    print(f"{plan['length']:.1f} s, {len(plan['shots'])} shots, one every {plan['length'] / len(plan['shots']):.1f} s; "
          f"the first line ends at {0.05 + len(V[first['id']]) / SR:.1f} s")
    for line in film["lines"]:
        if not glob.glob(f"voice/{line['id']}.*"):
            print(f"no voice yet: {line['id']}, a guessed length")
    for w in plan["words"]:
        if w["end"] - w["start"] < 0.3:
            print(f"short: \"{w['text']}\" shows for {w['end'] - w['start']:.2f} s")
        rows = re.sub(r"~.+?~\n?", "", w["text"]).split("\n")
        if w["kind"] in ("say", "quote") and len(rows) > 1 and len(rows[-1].split()) == 1 < len(rows[-2].split()):
            print(f"one word left on the last line, break it by sense: \"{' / '.join(rows)}\"")
    for line in film["lines"]:  # somebody speaks, no cut came with it, and one follows
        if line.get("kind") == "quote" and line["show"]:
            at = next(w["start"] for w in plan["words"] if w["text"] == line["show"][0] and w["start"] > plan["lines"][line["id"]]["frame"] / FPS - 0.1)
            if not any(-0.01 <= at - s["start"] < 0.6 for s in plan["shots"]):
                for s in plan["shots"]:
                    if 0 < s["start"] - at < 1:
                        print(f"early: {line['id']} shows {s['start'] - at:.2f} s before the cut to {s['shot']}: if that is who says it, cut sooner")


# ---- pictures

def same_plan(plan, folder, *sources):
    """Ends the run where a folder was drawn for another plan, or before its source files were last changed."""
    made = f"{folder}/plan.json"
    if not os.path.exists(made) or json.load(open(made, encoding="utf-8")) != plan or any(os.path.getmtime(s) > os.path.getmtime(made) for s in sources):
        sys.exit(f"{folder} is older than film.json, a voice or {' or '.join(sources)}. Run in this order: cut.py plan, "
                 "render.mjs words, render.mjs frames (looks for the sheet), and this again")


def art(plan):
    """Each caption and card as an image with its place; what the app would cover ends the run."""
    same_plan(plan, "build/words", "render.mjs")
    out = []
    for n, w in enumerate(plan["words"]):
        image = Image.open(f"build/words/{n}.png").convert("RGBA")
        box = image.getbbox()
        top = w["bottom"] - box[3]
        if top + box[1] < COVERED[0] or w["bottom"] > COVERED[1]:
            sys.exit(f"covered by the app: \"{w['text']}\" stands at {top + box[1]} to {w['bottom']}, outside {COVERED}")
        if top + box[1] < ADVISED[0] or w["bottom"] > ADVISED[1]:
            print(f"note: \"{w['text']}\" stands at {top + box[1]} to {w['bottom']}, outside the ads guide's {ADVISED}")
        out.append((w, image, top))
    return out


def compose(plan, words, i, folder):
    t, frame = i / FPS, Image.new("RGB", (W, H))
    frame.paste(Image.open(f"{folder}/{i}.jpg"), (0, BAND))
    for w, image, top in words:
        if not w["start"] - 1e-6 <= t < w["end"]:
            continue
        age, k = t - w["start"], 1.0
        if w["kind"] != "title" and age < 0.13:  # a caption arrives a little small, goes a little over, and stands
            k = 0.82 + 2.4 * age if age < 0.1 else 1.06 - 2 * (age - 0.1)
        shown = image if k == 1 else image.resize((int(image.width * k), int(image.height * k)), Image.BICUBIC)
        frame.paste(shown, ((W - shown.width) // 2, round(top + (image.height - shown.height) / 2)), shown)
    return frame


def columns(count, wide, high):
    """As many as make the page about square, so that it is not shrunk past reading when it is looked at."""
    return max(1, round((count * high / wide) ** 0.5))


def sheet(plan):
    same_plan(plan, "build/looks", "scenes.js", "stage.js")
    words, small = art(plan), (270, 480)
    drawn = {int(os.path.basename(f)[:-4]) for f in glob.glob("build/looks/*.jpg")}
    shots = sorted(drawn - {f for _, run in plan["beats"] for f in run if f not in plan["looks"]})
    across = columns(len(shots), 276, 486)
    page = Image.new("RGB", (across * 276, -(-len(shots) // across) * 486), "white")
    tint = Image.new("RGB", (W, H), (255, 0, 60))
    for n, i in enumerate(shots):
        frame = compose(plan, words, i, "build/looks")
        for a, b in ((0, COVERED[0]), (COVERED[1], H)):
            frame.paste(Image.blend(frame.crop((0, a, W, b)), tint.crop((0, a, W, b)), 0.35), (0, a))
        page.paste(frame.resize(small, Image.LANCZOS), (n % across * 276, n // across * 486))
    page.save("build/sheet.jpg", quality=88)
    print("build/sheet.jpg, left to right:", ", ".join(f"{i / FPS:.1f}" for i in shots), "s")
    beats = [(name, run) for name, run in plan["beats"] if drawn.issuperset(run)]
    if not beats:
        return
    page = Image.new("RGB", (2 * (6 * 204 + 20), -(-len(beats) // 2) * 190), "white")  # two beats beside each other, the free rows alone
    for n, (_, run) in enumerate(beats):
        for k, i in enumerate(run):
            shot = compose(plan, words, i, "build/looks").crop((0, BAND, W, COVERED[1])).resize((200, 180), Image.LANCZOS)
            page.paste(shot, (n % 2 * (6 * 204 + 20) + k * 204, n // 2 * 190))
    page.save("build/beats.jpg", quality=88)
    print("build/beats.jpg, left to right, six frames each:", ", ".join(name for name, _ in beats))


# ---- sound: effects and music made here, so nobody else's recording is in the film

rng = np.random.default_rng(4)
secs = lambda s: np.arange(int(s * SR)) / SR
sine = lambda f, t: np.sin(2 * np.pi * f * t)


def band(x, low, high):
    """Noise or a tone kept between two pitches, with soft edges."""
    f = np.fft.rfftfreq(len(x), 1 / SR) + 1
    return np.fft.irfft(np.fft.rfft(x) / (1 + (f / high) ** 4) / (1 + (low / f) ** 4), len(x))


hiss = lambda s, low, high: band(rng.standard_normal(int(s * SR)), low, high)


def effect(name):
    if name == "whoosh": t = secs(.34); return .7 * hiss(.34, 500, 2600) * np.sin(np.pi * t / .34) ** 2
    if name == "thud": t = secs(.6); return .9 * sine(44 + 60 * np.exp(-t * 30), t) * np.exp(-t * 9) + .4 * hiss(.6, 60, 900) * np.exp(-t * 40)
    if name == "pop": t = secs(.1); return .35 * sine(480 + 2400 * t, t) * np.exp(-t * 42)
    if name == "rise": t = secs(.5); return .3 * sine(260 + 900 * t, t) * np.exp(-t * 5) * np.minimum(1, t / .01)
    if name == "ding": t = secs(1.3); return .2 * (sine(1318.5, t) + .5 * sine(1975.5, t)) * np.exp(-t * 5)
    if name == "tick": t = secs(.05); return .8 * hiss(.05, 1800, 5200) * np.exp(-t * 110)
    if name == "sting": t = secs(1.3); return .13 * sum(sine(f, t) for f in (233, 246.9, 349.2, 370)) * np.exp(-t * 2.8) * np.minimum(1, t / .01)
    if name == "rumble": t = secs(1.2); return (.9 * hiss(1.2, 20, 120) + .3 * sine(36, t)) * np.sin(np.pi * t / 1.2)


def mix(plan):
    size = int(plan["length"] * SR)
    speech, hits, music = (np.zeros(size + 2 * SR) for _ in range(3))

    def add(track, t, x, level=1.0):
        i = int(max(0, t) * SR)
        x = x[:len(track) - i]
        track[i:i + len(x)] += x * level

    for line in film["lines"]:
        add(speech, plan["lines"][line["id"]]["frame"] / FPS, V[line["id"]])
    for name, t in plan["sounds"]:
        add(hits, t, effect(name))
    tunes = plan["music"] + [["", plan["length"]]]
    for (tune, t), (_, stop) in zip(tunes, tunes[1:]):
        part, over = np.zeros_like(music), int(stop * SR)
        for n in range(int((stop - t) / .39) if TUNES[tune] else 0):
            bass, bell = (440 * 2 ** ((m - 69) / 12) if m else 0 for m in TUNES[tune][n % 16])
            d = secs(.9)
            add(part, t + n * .39, sine(bass, d) * np.exp(-d * 11), .34)
            add(part, t + n * .39, sine(bell, d) * np.exp(-d * 4.5) + .35 * sine(bell * 3.01, d) * np.exp(-d * 9), .1)
        part[over:] *= np.clip(1 - np.arange(len(part) - over) / (SR * .1), 0, 1)  # a tune stops where the next begins
        music += part
    loud = np.convolve(np.repeat(envelope(speech), SR // 100)[:len(speech)], np.ones(SR // 10) / (SR // 10), "same")
    under = 1 - .6 * np.clip(loud * 6, 0, 1)  # music and effects both give way to a voice
    x = np.tanh(1.2 * (speech + (hits + music) * under))[:size]
    x *= .89 / np.abs(x).max()
    x[-SR // 4:] *= np.linspace(1, 0, SR // 4)
    return x


# ---- the files

class Writer:
    def __init__(self, path, height):
        self.out = av.open(path, "w", options={"movflags": "+faststart"})
        self.v = self.out.add_stream("libx264", rate=FPS)
        self.v.width, self.v.height, self.v.pix_fmt = W, height, "yuv420p"
        self.v.options = {"crf": "19", "preset": "veryfast"}
        self.a = self.out.add_stream("aac", rate=SR, layout="stereo")
        self.a.bit_rate = 160000

    def picture(self, image):
        self.out.mux(self.v.encode(av.VideoFrame.from_image(image)))

    def close(self, sound):
        self.out.mux(self.v.encode())
        pcm = (np.stack([sound, sound], 1) * 32767).astype("<i2")
        for i in range(0, len(pcm), 1024):
            f = av.AudioFrame.from_ndarray(pcm[i:i + 1024].reshape(1, -1), format="s16", layout="stereo")
            f.sample_rate, f.pts = SR, i
            self.out.mux(self.a.encode(f))
        self.out.mux(self.a.encode())
        self.out.close()


def write(plan):
    same_plan(plan, "build/frames", "scenes.js", "stage.js")
    os.makedirs("out", exist_ok=True)
    words = art(plan)
    tall, feed = Writer("out/film-9x16.mp4", H), Writer("out/film-4x5.mp4", CROP[1] - CROP[0])
    with ThreadPoolExecutor(4) as pool:
        for k in range(0, plan["frames"], 48):  # a batch at a time, so the whole film never sits in memory
            for frame in pool.map(lambda i: compose(plan, words, i, "build/frames"), range(k, min(plan["frames"], k + 48))):
                tall.picture(frame)
                feed.picture(frame.crop((0, CROP[0], W, CROP[1])))
    sound = mix(plan)
    for writer in (tall, feed):
        writer.close(sound)
    for path in ("out/film-9x16.mp4", "out/film-4x5.mp4"):
        with av.open(path) as f:
            v, a = f.streams.video[0], f.streams.audio[0]
            print(f"{path}: {v.width}x{v.height}, {float(v.duration * v.time_base):.2f} s, sound {float(a.duration * a.time_base):.2f} s, {os.path.getsize(path) // 1024} KB")


def look():
    for name in ("film-9x16", "film-4x5"):
        with av.open(f"out/{name}.mp4") as f:
            shots = [p.to_image().reduce(4) for i, p in enumerate(f.decode(video=0)) if i % (FPS // 2) == 0]
        wide, high = shots[0].size
        across = columns(len(shots), wide + 6, high + 6)
        page = Image.new("RGB", (across * (wide + 6), -(-len(shots) // across) * (high + 6)), "white")
        for n, shot in enumerate(shots):
            page.paste(shot, (n % across * (wide + 6), n // across * (high + 6)))
        page.save(f"build/{name}.jpg", quality=88)


def hear(plan):
    import difflib
    from faster_whisper import WhisperModel
    model = WhisperModel(os.environ.get("WHISPER", "small"), device="cpu", compute_type="int8", cpu_threads=4)
    listen = lambda sound: [w for s in model.transcribe(sound, language=film["language"], word_timestamps=True, vad_filter=False)[0] for w in s.words]
    heard = listen("out/film-9x16.mp4")
    bare = lambda s: re.sub(r"\W", "", s).lower()
    score = lambda line, said: difflib.SequenceMatcher(None, bare(line["say"]), bare(said)).ratio()
    begins = {i: line["frame"] / FPS for i, line in plan["lines"].items()}
    whose = lambda w: max(begins, key=lambda i: min(w.end, begins[i] + len(V[i]) / SR) - max(w.start, begins[i]))  # the line a word lies on most
    for line in film["lines"]:
        said = "".join(w.word for w in heard if whose(w) == line["id"]).strip()
        print(f"{score(line, said):.2f}  {line['id']}: {line['say']}  |  heard: {said}")
        if score(line, said) < 0.9:  # the voice as it is in the film, with nothing over it, at the model's 16 kHz
            x = np.pad(V[line["id"]], SR // 2)
            alone = "".join(w.word for w in listen(x[:len(x) // 3 * 3].reshape(-1, 3).mean(1).astype(np.float32))).strip()
            print(f"{score(line, alone):.2f}    its voice alone  |  heard: {alone}")


if __name__ == "__main__":
    check()
    V = {line["id"]: voice(line) for line in film["lines"]}
    mode, plan = (sys.argv + [""])[1], json.loads(json.dumps(make_plan()))  # as it is read back, so two plans compare
    if mode == "plan":
        os.makedirs("build", exist_ok=True)
        json.dump(plan, open("build/plan.json", "w"))
        show(plan)
    elif mode == "sheet":
        sheet(plan)
    elif mode == "film":
        write(plan)
    elif mode == "look":
        look()
    elif mode == "hear":
        hear(plan)
    else:
        sys.exit(__doc__)
