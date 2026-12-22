#!/usr/bin/env python3
"""An example watch for a machine that several agent accounts share.

Optional help for the skill console-agent-shared-machine-keeping: its references/watch.md says how this is
run, and why it does what it does. Standard library only. Run on macOS; its Linux paths were tried on
made-up files alone; Windows is not covered.

  sample     a row for each account, one for the rest and one for the machine, added to
             <dir>/YYYY-MM-DD.csv; earlier days are packed, and dropped after --keep-days
  alarm      a line for each problem that is new or due again, and nothing otherwise; keeps what it said
             in <dir>/alarm-state.json, and leaves out what <dir>/stays.txt names
  report     each account's sizes, what all may hold, the machine's worst minutes, the lines it came near, the
             minutes with no sample, the quiet hours; for the last seven whole days and today, or what is named
  leftovers  what each account has had running for long: servers, browsers, sessions, orphans

Every number is the system's own rough measure. Memory is resident size summed over processes. The
processor share has one core as 1.0: on macOS ps's recent average; on Linux what the account's control group
used between two samples, and empty where there is none.
"""
import argparse, collections, csv, datetime, glob, gzip, json, os, pwd, re, shutil, subprocess, sys, time

DARWIN = sys.platform == "darwin"
PROC, CGROUP = "/proc", "/sys/fs/cgroup"
FIELDS = ["time", "who", "cpu_cores", "rss_mb", "procs", "load1", "mem_avail_pct", "swap_used_mb", "pressure", "top"]
DAY = "????-??-??"
SERVERS = "vite,next-server,next dev,webpack,wrangler,workerd,esbuild,http.server,nodemon,runserver,rails server,uvicorn,gunicorn"
BROWSERS = "Google Chrome,Google Chrome for Testing,chrome-headless-shell,Chromium,chrome,chromium,msedge,firefox"
SESSIONS = "claude,codex"
# Where the system's own helpers live. Not /usr/bin, which holds ssh and git, and on Linux node and browsers.
HELPERS = (("/System/", "/usr/libexec/", "/usr/sbin/", "/sbin/", "/Library/Apple/") if DARWIN
           else ("/lib/systemd/", "/usr/lib/systemd/"))


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def kept(path):
    try:
        with open(path) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def seconds(etime):
    days, _, rest = etime.rpartition("-")
    h, m, s = ([0, 0] + [int(x) for x in rest.split(":")])[-3:]
    return int(days or 0) * 86400 + h * 3600 + m * 60 + s


def processes():
    """Every process, its age in seconds and its resident size in KiB."""
    rows = {}
    for line in run("ps", "-A", "-o", "uid=,pid=,ppid=,etime=,rss=,pcpu=,args=").splitlines():
        f = line.split(None, 6)
        if len(f) < 7:
            continue
        try:
            user = pwd.getpwuid(int(f[0])).pw_name
        except KeyError:
            user = f[0]
        rows[int(f[1])] = {"user": user, "uid": int(f[0]), "pid": int(f[1]), "ppid": int(f[2]),
                           "age": seconds(f[3]), "rss": int(f[4]), "cpu": float(f[5]), "cmd": f[6]}
    return rows


def accounts(named, procs):
    """The accounts named, else every ordinary user that owns a process now."""
    if named:
        return [a for a in named.split(",") if a]
    return sorted({p["user"] for p in procs.values() if (500 if DARWIN else 1000) <= p["uid"] < 60000})


def program(cmd):
    """A command line's program, by its file's name; an application and its helpers by the application's."""
    app = re.match(r"/(?:[^/]+/)*?([^/]+)\.app/", cmd)  # its name may hold spaces
    return app.group(1) if app and not re.search(r" [-/]", app.group(0)) else os.path.basename(cmd.split()[0])


def machine(disks):
    total = avail = swap = 0
    pressure = ""
    if DARWIN:
        total = int(run("sysctl", "-n", "hw.memsize") or 0)
        stat = run("vm_stat")
        size = int((re.search(r"page size of (\d+)", stat) or [0, 4096])[1])
        pages = {name: int(n) for name, n in re.findall(r'^"?([^":]+)"?:\s+(\d+)\.?$', stat, re.M)}
        avail = size * sum(pages.get(k, 0) for k in ("Pages free", "Pages speculative", "File-backed pages"))
        used = re.search(r"used = ([\d.]+)([MG])", run("sysctl", "-n", "vm.swapusage"))
        if used:
            swap = float(used[1]) * (1024 if used[2] == "G" else 1)
        pressure = {"1": "normal", "2": "warn", "4": "critical"}.get(
            run("sysctl", "-n", "kern.memorystatus_vm_pressure_level").strip(), "")
    else:
        with open(f"{PROC}/meminfo") as f:
            info = {name: int(value.split()[0]) * 1024 for name, _, value in (line.partition(":") for line in f)}
        total, avail = info.get("MemTotal", 0), info.get("MemAvailable", 0)
        swap = (info.get("SwapTotal", 0) - info.get("SwapFree", 0)) / 1048576
        try:  # the percent of the last minute some task waited for memory
            with open(f"{PROC}/pressure/memory") as f:
                pressure = re.search(r"some .*?avg60=([\d.]+)", f.read())[1]
        except (OSError, TypeError):
            pass
    free = {}
    for disk in disks.split(","):
        usage = shutil.disk_usage(disk)
        free[disk] = 100 * usage.free / usage.total
    return {"cores": os.cpu_count() or 1, "mem_gb": total / 2**30, "load1": os.getloadavg()[0],
            "mem_avail_pct": 100 * avail / total if total else 0, "swap_used_mb": swap,
            "pressure": pressure, "disk_free_pct": free}


def linux_cpu(folder, uids):
    """Cores each account used since the last sample; "MACHINE" from the kernel's own count."""
    now = {}
    for who, uid in uids.items():
        try:  # charged for all the account's processes, the ones that ended among them
            with open(f"{CGROUP}/user.slice/user-{uid}.slice/cpu.stat") as f:
                now[who] = int(re.search(r"usage_usec (\d+)", f.read())[1]) / 1e6
        except (OSError, TypeError):
            pass
    try:
        with open(f"{PROC}/stat") as f:
            t = [int(x) for x in f.readline().split()[1:9]]
        now["MACHINE"] = (sum(t) - t[3] - t[4]) / os.sysconf("SC_CLK_TCK")  # all but idle and waiting on the disk
    except (OSError, ValueError):
        pass
    path = os.path.join(folder, "cpu-state.json")
    before = kept(path)
    with open(path, "w") as f:
        json.dump({"at": time.time(), "used": now}, f)
    took = time.time() - before.get("at", 0)
    if not 0 < took < 900:
        return {}
    return {who: max(0.0, used - before["used"][who]) / took for who, used in now.items() if who in before.get("used", {})}


def read(folder, day=DAY):
    for path in sorted(glob.glob(os.path.join(folder, f"{day}.csv*"))):
        with (gzip.open if path.endswith(".gz") else open)(path, "rt", newline="") as f:
            yield from csv.DictReader(f)


def number(row, key):
    try:
        return float(row.get(key) or "nan")
    except ValueError:
        return float("nan")


def stamp(row):
    return datetime.datetime.strptime(row["time"], "%Y-%m-%dT%H:%M:%S%z")


def sample(args):
    os.makedirs(args.dir, exist_ok=True)
    procs = processes()
    names = accounts(args.accounts, procs)
    now = datetime.datetime.now().astimezone()
    path = os.path.join(args.dir, f"{now.date().isoformat()}.csv")
    sums = collections.defaultdict(lambda: [0.0, 0, 0, collections.Counter()])
    for p in procs.values():
        for who in (p["user"] if p["user"] in names else "other", "MACHINE"):
            one = sums[who]
            one[0] += p["cpu"] / 100
            one[1] += p["rss"]
            one[2] += 1
            one[3][program(p["cmd"])] += p["rss"]
    cpu = {who: f"{sums[who][0]:.2f}" for who in names + ["other", "MACHINE"]}
    if not DARWIN:
        used = linux_cpu(args.dir, {p["user"]: p["uid"] for p in procs.values() if p["user"] in names})
        cpu = {who: f"{used[who]:.2f}" if who in used else "" for who in cpu}
        if "MACHINE" in used and all(who in used for who in names):
            cpu["other"] = f"{max(0.0, used['MACHINE'] - sum(used[who] for who in names)):.2f}"
    m = machine(args.disk)
    whole = [f"{m['load1']:.2f}", f"{m['mem_avail_pct']:.0f}", f"{m['swap_used_mb']:.0f}", m["pressure"]]
    fresh = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        out = csv.writer(f)
        if fresh:
            out.writerow(FIELDS)
        for who in cpu:
            top = sums[who][3].most_common(1)
            out.writerow([now.strftime("%Y-%m-%dT%H:%M:%S%z"), who, cpu[who], f"{sums[who][1] / 1024:.0f}", sums[who][2]]
                         + (whole if who == "MACHINE" else [""] * 4) + [top[0][0] if top else ""])
    for old in glob.glob(os.path.join(args.dir, DAY + ".csv")):  # a packed day is a fraction of its size
        if old != path:
            with open(old, "rb") as src, gzip.open(old + ".gz", "wb", 9) as dst:
                shutil.copyfileobj(src, dst)
            os.remove(old)
    for packed in glob.glob(os.path.join(args.dir, DAY + ".csv.gz")):
        if time.time() - os.path.getmtime(packed) > args.keep_days * 86400:
            os.remove(packed)


def known(cmd, words):
    """The first of the words a command line holds by itself ("vite", not "invite"), or nothing."""
    for word in words:
        if word and re.search(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", cmd):
            return word
    return ""


def booted():
    """When the machine last started, or 0 where it cannot be read."""
    try:
        if DARWIN:
            return int(re.search(r"sec = (\d+)", run("sysctl", "-n", "kern.boottime"))[1])
        with open(f"{PROC}/stat") as f:
            return int(re.search(r"^btime (\d+)", f.read(), re.M)[1])
    except (OSError, TypeError):
        return 0


def staying(folder, procs, seen):
    """What is meant to stay, from <dir>/stays.txt, a line each: "<process id>", the top of a tree, or "@<account>
    <word of its command>"; then the last day it stays (YYYY-MM-DD), where there is one, and any words. Gives the
    ids, the account and word pairs, and when each id's process started, by which the next run knows it again."""
    ids, marks, born, today = set(), [], {}, datetime.date.today().isoformat()
    path = os.path.join(folder, "stays.txt")
    try:
        fresh = os.path.getmtime(path) > booted()
        with open(path) as f:
            lines = [line.split() for line in f]
    except OSError:
        return ids, marks, born
    for words in filter(None, lines):
        mark = words[0].startswith("@")
        until = (words[2 if mark else 1:] or [""])[0]
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", until) and until < today:
            continue
        if mark and len(words) > 1:
            marks.append((words[0][1:], words[1]))
        elif words[0].isdigit():
            one = procs.get(int(words[0]))
            started = time.time() - one["age"] if one else 0
            # A line counts for the process that had its id when first read, and for no later one; an id with no
            # process then, or in a file older than this start, for none.
            born[words[0]] = (seen or {}).get(words[0], started if fresh else 0)
            if one and abs(born[words[0]] - started) < 60:
                ids.add(int(words[0]))
    return ids, marks, born


def chain(p, procs):
    """What a process hangs under, its parent first."""
    out = []
    while p["ppid"] in procs and len(out) < 64:
        p = procs[p["ppid"]]
        out.append(p)
    return out


def stale_servers(procs, names, patterns, days, ids, marks):
    """How many server trees each account has had for so long: a tree once, by its topmost server."""
    found = collections.Counter()
    for p in procs.values():
        if p["user"] in names and p["age"] >= days * 86400 and known(p["cmd"], patterns):
            above = chain(p, procs)
            stays = any(a["pid"] in ids or any(a["user"] == who and known(a["cmd"], [word]) for who, word in marks)
                        for a in [p] + above)
            if not stays and not any(known(a["cmd"], patterns) for a in above):
                found[p["user"]] += 1
    return found


def pressed(row):
    """Whether a sample's sign says memory is short: the system's word, or a tenth of a minute spent waiting."""
    return row.get("pressure") in ("warn", "critical") or number(row, "pressure") >= 10


def lines_of(args, m):
    """The lines that go by the machine's size: swap in MB, and load."""
    return (args.swap_mb if args.swap_mb is not None else m["mem_gb"] * 1024 / 12), m["cores"] * args.load_per_core


def alarm(args):
    os.makedirs(args.dir, exist_ok=True)
    now = datetime.datetime.now().astimezone()
    for back in (0, 1):
        day = (now.date() - datetime.timedelta(days=back)).isoformat()
        rows = [r for r in read(args.dir, day) if r.get("who") == "MACHINE"]
        if rows:
            break
    last = rows[-args.sustain:]
    m = machine(args.disk)
    swap_line, load_line = lines_of(args, m)
    found = {}
    if not rows:
        found["sampler"] = "no sample today or yesterday: the sampler is not running"
    elif (now - stamp(rows[-1])).total_seconds() > args.silent_min * 60:
        found["sampler"] = f"no sample since {rows[-1]['time']}: the sampler stopped"
    elif len(last) == args.sustain:
        if all(number(r, "mem_avail_pct") < args.mem_avail_pct for r in last):
            found["memory"] = f"available memory under {args.mem_avail_pct:g}% for {args.sustain} samples (now {last[-1]['mem_avail_pct']}%)"
        if all(pressed(r) for r in last):
            found["pressure"] = f"the system reports memory pressure for {args.sustain} samples (now {last[-1]['pressure']})"
        if all(number(r, "load1") > load_line for r in last):
            found["load"] = f"load over {load_line:g} for {args.sustain} samples (now {last[-1]['load1']}, {m['cores']} cores)"
    if m["swap_used_mb"] > swap_line:
        found["swap"] = f"swap in use {m['swap_used_mb']:.0f} MB (line {swap_line:.0f} MB)"
    for disk, free in m["disk_free_pct"].items():
        if free < args.disk_free_pct:
            found[f"disk {disk}"] = f"{free:.0f}% free (line {args.disk_free_pct:g}%)"
    state_path = os.path.join(args.dir, "alarm-state.json")
    state = kept(state_path)
    procs = processes()
    ids, marks, born = staying(args.dir, procs, state.get("stays"))
    stale = stale_servers(procs, accounts(args.accounts, procs), args.servers.split(","), args.stale_days, ids, marks)
    if stale:
        found["servers"] = f"servers running for {args.stale_days:g} days or more: " + ", ".join(
            f"{who} {n}" for who, n in sorted(stale.items()))
    # Over only once it has stayed away --clear-min: a value that hovers at its line would be a wake each return.
    said = {}
    for key, (at, was, gone) in state.get("said", {}).items():
        if key in found:
            said[key] = [at, was, None]
        elif time.time() - (gone or time.time()) < args.clear_min * 60:
            said[key] = [at, was, gone or time.time()]
    # What stands still (swap, a full disk, old servers) has a number, and is due again only once that is worse.
    worse = {"swap": (m["swap_used_mb"], swap_line / 10), "servers": (sum(stale.values()), 0)}
    worse.update({f"disk {disk}": (-free, 1) for disk, free in m["disk_free_pct"].items()})
    due = []
    for key in found:
        at, was = said.get(key, [0, None])[:2]
        now_is, slack = worse.get(key, (None, 0))
        if key not in said or (time.time() - at > args.again_hours * 3600
                               and (now_is is None or was is None or now_is > was + slack)):
            due.append(key)
    # A scheduler that wakes when output begins would miss a second run that prints: the run after one is silent.
    printed = bool(due) and not state.get("printed")
    if printed:
        for key in due:
            print(f"{key}: {found[key]}")
            said[key] = [time.time(), worse.get(key, (None, 0))[0], None]
    with open(state_path, "w") as f:
        json.dump({"said": said, "printed": printed, "stays": born}, f)


def report(args):
    spans = [span.partition("/") for span in args.spans or [f"{datetime.date.today() - datetime.timedelta(days=7)}/"]]
    parts = [[] for _ in spans]
    for r in read(args.dir):
        at = r.get("time") or ""
        for part, (start, cut, end) in zip(parts, spans):
            end = end if cut else start
            if r.get("who") and at[:len(start)] >= start and (not end or at[:len(end)] <= end):
                part.append(r)
                break
    rows = sum(parts, [])
    parts = [part for part in ([r for r in part if r["who"] == "MACHINE"] for part in parts) if part]
    whole = sum(parts, [])
    if not whole:
        sys.exit(f"no samples for then in {args.dir}, as <YYYY-MM-DD>.csv with a row MACHINE and the columns {','.join(FIELDS)}")
    m = machine(args.disk)
    print(f"{m['cores']} cores, {m['mem_gb']:.0f} GB; " + ", ".join(f"{p[0]['time'][:16]} to {p[-1]['time'][:16]}" for p in parts))
    per = collections.defaultdict(list)
    for r in rows:
        per[r["who"]].append(r)

    def values(rows, key):
        return sorted(v for v in (number(r, key) for r in rows) if v == v) or [float("nan")]

    def mean(rows, key):
        return sum(values(rows, key)) / len(values(rows, key))

    def peak(rows, key, best=max):
        return best((r for r in rows if number(r, key) == number(r, key)), key=lambda r: number(r, key), default=rows[0])

    print(f"{'who':<12}{'cpu mean':>9}{'peak':>7}{'mem mean':>10}{'at work':>9}{'peak':>8}{'procs mean':>12}{'peak':>6}{'samples':>9}"
          "  at the memory's peak")
    work = {}
    for who, mine in sorted(per.items(), key=lambda kv: -mean(kv[1], "rss_mb")):
        sizes, top = values(mine, "rss_mb"), peak(mine, "rss_mb")
        work[who] = sizes[int(len(sizes) * 0.95)]  # at work: what it stayed under in 95 of 100 samples
        print(f"{who:<12}{mean(mine, 'cpu_cores'):>9.2f}{values(mine, 'cpu_cores')[-1]:>7.2f}{mean(mine, 'rss_mb'):>9.0f}M"
              f"{work[who]:>8.0f}M{sizes[-1]:>7.0f}M{mean(mine, 'procs'):>12.0f}{values(mine, 'procs')[-1]:>6.0f}{len(mine):>9}"
              f"  {top['time'][5:16]} {top.get('top') or ''}")
    load, low, swap = peak(whole, "load1"), peak(whole, "mem_avail_pct", min), peak(whole, "swap_used_mb")
    names = args.accounts.split(",") if args.accounts else [who for who in work if who not in ("other", "MACHINE")]
    held = collections.Counter()
    for r in rows:
        if r["who"] in names:
            held[r["time"]] += number(r, "rss_mb") / 1024
    most, least = max(held.values(), default=0), (number(low, "mem_avail_pct") - args.mem_avail_pct) / 100 * m["mem_gb"]
    print(f"{', '.join(names)}: held {most:.1f} GB together at the most, with {least:.1f} left above the memory line at the least, "
          f"so all may hold {most + least:.1f}; at work they add up to {sum(work.get(who, 0) for who in names) / 1024:.1f}")
    busy = sum(number(r, "load1") > m["cores"] for r in whole)
    print(f"load: mean {mean(whole, 'load1'):.2f}, peak {load['load1']} at {load['time']}; "
          f"{busy} of {len(whole)} samples over {m['cores']}, one a core")
    tight = sum(number(r, "mem_avail_pct") < args.mem_avail_pct for r in whole)
    print(f"memory: lowest available {low['mem_avail_pct']}% at {low['time']}; "
          f"{tight} samples under {args.mem_avail_pct:g}%; swap peak {swap['swap_used_mb']} MB at {swap['time']}")

    def lasted(over):
        for part in parts:
            for i in range(len(part) - args.sustain + 1):
                if all(over(r) for r in part[i:i + args.sustain]):
                    return part[i]["time"]

    swap_line, load_line = lines_of(args, m)
    load_at, pressed_at = lasted(lambda r: number(r, "load1") > load_line * 2 / 3), lasted(pressed)
    near = [words for words, yes in (
        (f"memory (line {args.mem_avail_pct:g}%)", number(low, "mem_avail_pct") < args.mem_avail_pct * 1.5),
        (f"swap (line {swap_line:.0f} MB)", number(swap, "swap_used_mb") > swap_line * 2 / 3),
        (f"load (line {load_line:g}), from {load_at}", load_at), (f"pressure, from {pressed_at}", pressed_at)) if yes]
    print("near a line of the alarm: " + ("; ".join(near) or "none"))
    absent = [key for key in FIELDS if not any(r.get(key) for r in rows)]
    if absent:
        print("not in the record, so not read: " + ", ".join(absent))
    gaps = [(a, b) for part in parts for a, b in zip(part, part[1:]) if (stamp(b) - stamp(a)).total_seconds() > 150]
    print(f"minutes with no sample: {sum(int((stamp(b) - stamp(a)).total_seconds() // 60) - 1 for a, b in gaps)}"
          + "".join(f"; none from {a['time']} to {b['time']}" for a, b in gaps[:5]))
    by_hour = {h: mean([r for r in whole if r["time"][11:13] == h], "load1") for h in {r["time"][11:13] for r in whole}}
    print("load by hour of the day, the quietest first: " + " ".join(f"{h}h {by_hour[h]:.2f}" for h in sorted(by_hour, key=by_hour.get)))


def unit_of(pid):
    """On Linux, the control group a process is in: a unit's, or a session's scope. Elsewhere nothing."""
    try:
        with open(f"{PROC}/{pid}/cgroup") as f:
            return f.read().strip().splitlines()[-1].rpartition(":")[2]
    except (OSError, IndexError):
        return ""


def parentless(p, procs):
    """Whether nobody is left to end a process: its parent ended, and the system took it over.

    A parent of 1 says so, but for a unit of the machine that runs as the account. On Linux it may be the account's
    own service manager instead: the oldest process of a unit there was started on purpose, a later one left behind."""
    group = unit_of(p["pid"])
    if p["ppid"] == 1:
        return "/system.slice/" not in group
    parent = procs.get(p["ppid"])
    if not (parent and parent["user"] == p["user"] and "systemd" in parent["cmd"].split()[0] and "--user" in parent["cmd"]):
        return False
    return not group or any(q["ppid"] == p["ppid"] and q["age"] > p["age"] and unit_of(q["pid"]) == group
                            for q in procs.values())


def shape(cmd, mark=""):
    """A command line as a row may show it: every other word of it may be a secret someone passed."""
    options = []
    for word in cmd.split()[1:]:
        option = word.split("=")[0] if word.startswith("--") else word[:2]
        if re.fullmatch(r"--?[A-Za-z][A-Za-z0-9-]{0,30}", option) and option not in options:
            options.append(option)
    return " ".join([program(cmd)] + ([f"[{mark}]"] if mark else []) + options[:3])


def leftovers(args):
    procs = processes()
    servers, browsers, sessions = (words.split(",") for words in (args.servers, args.browsers, args.sessions))
    kids = collections.defaultdict(list)
    for p in procs.values():
        if p["pid"] != p["ppid"]:
            kids[p["ppid"]].append(p["pid"])
    me = procs.get(os.getpid())  # this run and the shells above it are nobody's leftovers
    own = {p["pid"] for p in [me] + chain(me, procs)} if me else set()
    old = args.min_hours * 3600
    alone = min(old, args.orphan_min * 60)  # younger, it may be a check that a session started detached

    def tree(pid):
        return [pid] + [d for k in kids[pid] for d in tree(k)]

    def kind(p):
        cmd = p["cmd"]
        if args.runner and args.runner in cmd:
            return "runner"
        if os.path.basename(cmd.split(" -")[0]) in browsers and "--type=" not in cmd:
            return "browser"  # its main process; the helpers are counted in its tree
        if known(cmd, servers):
            return "server"
        return "session" if os.path.basename(cmd.split()[0]) in sessions else ""

    for who in accounts(args.accounts, procs):
        mine = [p for p in procs.values() if p["user"] == who and p["pid"] not in own]
        helpers = [p for p in mine if p["cmd"].startswith(HELPERS)]
        screen = any(program(p["cmd"]) == "loginwindow" for p in mine)
        print(f"{who}: {len(mine)} processes, {sum(p['rss'] for p in mine) / 1048576:.1f} GB; "
              f"{len(helpers)} of the system's own helpers, {sum(p['rss'] for p in helpers) / 1048576:.1f} GB"
              + (" (a graphical login is open: what it started is not listed)" if screen else ""))
        lines = []
        for p in mine:
            k = kind(p)
            if k == "runner" or (not k and p["cmd"].startswith(HELPERS)):
                continue
            whole = tree(p["pid"])
            size = sum(procs[d]["rss"] for d in whole) / 1024
            orphan = not screen and parentless(p, procs)
            if p["age"] < old and not (orphan and p["age"] >= alone and size >= args.min_mb):
                continue
            above = {kind(a) for a in chain(p, procs)}
            if k in ("browser", "server") and k not in above:
                where = "no parent left" if orphan else "under a session" if "session" in above else "outside a session"
            elif k == "session":
                where = ("a session under a session" if "session" in above else "the runner's" if "runner" in above
                         else "no parent left" if orphan else "outside a runner")
            elif orphan and size >= args.min_mb:
                k, where = "orphan", "no parent left"
            else:
                continue
            words = shape(p["cmd"], known(p["cmd"], servers) if k == "server" else "")
            lines.append((size, f"  {k:<8}pid {p['pid']:<7}{p['age'] // 86400}d {p['age'] % 86400 // 3600:02d}h "
                                f"{size:>6.0f} MB in {len(whole)} processes, {where}: {words}"))
        for _, line in sorted(lines, reverse=True):
            print(line)


def main():
    top = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = top.add_subparsers(dest="what", required=True)
    lines = dict(disk="/", mem_avail_pct=10.0, load_per_core=3.0, sustain=5)  # the alarm's, which the report reads too
    for does, options in (
            (sample, dict(disk="/", keep_days=30)),
            (alarm, dict(lines, disk_free_pct=15.0, servers=SERVERS, stale_days=3.0, silent_min=15.0, again_hours=6.0, clear_min=60.0)),
            (report, lines),
            (leftovers, dict(servers=SERVERS, browsers=BROWSERS, sessions=SESSIONS, runner="console runner",
                             min_hours=24.0, orphan_min=60.0, min_mb=64.0))):
        p = sub.add_parser(does.__name__)
        p.set_defaults(does=does)
        for name, default in dict(options, accounts="").items():  # a list is comma-separated
            p.add_argument("--" + name.replace("_", "-"), type=type(default), default=default, help=f"{default or 'all'} where left out")
        if does is not leftovers:
            p.add_argument("--dir", required=True, help="the folder the record is kept in")
        if "sustain" in options:
            p.add_argument("--swap-mb", type=float, help="a twelfth of the memory where left out")
        if does is report:
            p.add_argument("spans", nargs="*", metavar="day or from/to",
                           help="YYYY-MM-DD; from and to may be YYYY-MM-DDTHH:MM too, and no to is until now")
    args = top.parse_args()
    args.does(args)


if __name__ == "__main__":
    main()
