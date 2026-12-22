#!/usr/bin/env python3
"""An example watch for a machine that several agent accounts share.

Optional help for the skill console-agent-shared-machine-keeping: the skill works without it.
Standard library only. Run on macOS; its Linux paths were tried on made-up files alone, and
Windows is not covered (references/on-windows.md). Copy it into a folder of the keeper's own
and run it from there, by a scheduler that needs no login.

  sample     one line per account, one for the rest and one for the machine, appended to
             <dir>/YYYY-MM-DD.csv; earlier days are packed, and dropped after --keep-days
  alarm      prints one line for each problem that is new, or has lasted --again-hours since
             it was last said, and nothing otherwise. What stands still (swap, a full disk, old
             servers) is said again only once it is worse; a problem that comes back within
             --clear-min of going is the same problem; what <dir>/stays.txt names is left out.
             What it said is kept in <dir>/alarm-state.json
  report     mean and peak per account, the machine's worst minutes, the minutes with no sample
             and the load by hour of the day, for the days named
  leftovers  what each account has had running for long: servers, browsers, sessions, orphans;
             a row names the program and its options, never a value or another word of the line

Every number is the system's own rough measure. Memory is resident size summed over an account's
processes (shared pages are counted in each). The processor share has one core as 1.0: on macOS
it is ps's recent average; on Linux, where ps reports a share over a process's whole life, it is
read from the account's control group between two samples, and left empty where there is none.
"""
import argparse, collections, csv, datetime, glob, gzip, json, os, pwd, re, shutil, subprocess, sys, time

DARWIN = sys.platform == "darwin"
PROC, CGROUP = "/proc", "/sys/fs/cgroup"
FIELDS = ["time", "who", "cpu_cores", "rss_mb", "procs", "load1", "mem_avail_pct", "swap_used_mb", "pressure"]
DAY = re.compile(r"\d{4}-\d{2}-\d{2}\.csv$")
SERVERS = "vite,next-server,next dev,webpack,wrangler,workerd,esbuild,http.server,nodemon,runserver,rails server,uvicorn,gunicorn"
BROWSERS = "Google Chrome,Google Chrome for Testing,chrome-headless-shell,Chromium,chrome,chromium,msedge,firefox"
SESSIONS = "claude,codex"
# Where the system's own helpers live, which run in every account for as long as the machine does.
# Not /usr/bin: on a Mac that is ssh, tail and git, on Linux node, python and the browsers too.
MAC_HELPERS = ("/System/", "/usr/libexec/", "/usr/sbin/", "/sbin/", "/Library/Apple/")
LINUX_HELPERS = ("/lib/systemd/", "/usr/lib/systemd/")


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def seconds(etime):
    days, _, rest = etime.rpartition("-")
    parts = [int(x) for x in rest.split(":")]
    while len(parts) < 3:
        parts.insert(0, 0)
    return int(days or 0) * 86400 + parts[0] * 3600 + parts[1] * 60 + parts[2]


def processes():
    """Every process: owner, ids, age in seconds, resident KiB, ps's processor percent, command line."""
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
    """The accounts to report: those named, else every ordinary user that owns a process now."""
    if named:
        return [a for a in named.split(",") if a]
    floor = 500 if DARWIN else 1000
    return sorted({p["user"] for p in procs.values() if floor <= p["uid"] < 60000})


def machine(disks):
    """The machine as a whole: what it can still give, swap in use, load, the system's own pressure sign."""
    total = avail = swap = 0
    pressure = ""
    if DARWIN:
        total = int(run("sysctl", "-n", "hw.memsize") or 0)
        pages = {}
        size = 4096
        for line in run("vm_stat").splitlines():
            m = re.search(r"page size of (\d+)", line)
            if m:
                size = int(m.group(1))
            name, _, value = line.partition(":")
            if value.strip().rstrip(".").isdigit():
                pages[name.strip('" ')] = int(value.strip().rstrip("."))
        # What can be handed out without compressing or swapping: free, speculative and file-backed pages.
        avail = (pages.get("Pages free", 0) + pages.get("Pages speculative", 0) + pages.get("File-backed pages", 0)) * size
        m = re.search(r"used = ([\d.]+)([MG])", run("sysctl", "-n", "vm.swapusage"))
        if m:
            swap = float(m.group(1)) * (1024 if m.group(2) == "G" else 1)
        pressure = {"1": "normal", "2": "warn", "4": "critical"}.get(
            run("sysctl", "-n", "kern.memorystatus_vm_pressure_level").strip(), "")
    else:
        info = {}
        with open(f"{PROC}/meminfo") as f:
            for line in f:
                name, _, value = line.partition(":")
                info[name] = int(value.split()[0]) * 1024
        total, avail = info.get("MemTotal", 0), info.get("MemAvailable", 0)
        swap = (info.get("SwapTotal", 0) - info.get("SwapFree", 0)) / 1048576
        try:  # Pressure stall information: the percent of the last minute some task waited for memory.
            with open(f"{PROC}/pressure/memory") as f:
                pressure = re.search(r"some .*?avg60=([\d.]+)", f.read()).group(1)
        except (OSError, AttributeError):
            pass
    free = {}
    for disk in disks.split(","):
        usage = shutil.disk_usage(disk)
        free[disk] = 100 * usage.free / usage.total
    return {"cores": os.cpu_count() or 1, "mem_gb": total / 2**30, "load1": os.getloadavg()[0],
            "mem_avail_pct": 100 * avail / total if total else 0, "swap_used_mb": swap,
            "pressure": pressure, "disk_free_pct": free}


def linux_cpu(folder, uids):
    """Cores each account used since the last sample, from its control group; "MACHINE" from the kernel's count."""
    now = {}
    for who, uid in uids.items():
        try:  # the account's slice is charged for all its processes, the ones that ended among them
            with open(f"{CGROUP}/user.slice/user-{uid}.slice/cpu.stat") as f:
                now[who] = int(re.search(r"usage_usec (\d+)", f.read()).group(1)) / 1e6
        except (OSError, AttributeError):
            pass
    try:
        with open(f"{PROC}/stat") as f:
            t = [int(x) for x in f.readline().split()[1:9]]
        now["MACHINE"] = (sum(t) - t[3] - t[4]) / os.sysconf("SC_CLK_TCK")  # all but idle and waiting on the disk
    except (OSError, ValueError):
        pass
    path = os.path.join(folder, "cpu-state.json")
    try:
        with open(path) as f:
            before = json.load(f)
    except (OSError, ValueError):
        before = {}
    with open(path, "w") as f:
        json.dump({"at": time.time(), "used": now}, f)
    took = time.time() - before.get("at", 0)
    if not 0 < took < 900:
        return {}
    return {who: max(0.0, used - before["used"][who]) / took for who, used in now.items() if who in before.get("used", {})}


def day_file(folder, day):
    return os.path.join(folder, f"{day}.csv")


def read_day(folder, day):
    for path, opener in ((day_file(folder, day), open), (day_file(folder, day) + ".gz", gzip.open)):
        if os.path.exists(path):
            with opener(path, "rt", newline="") as f:
                return list(csv.DictReader(f))
    return []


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
    path = day_file(args.dir, now.date().isoformat())
    sums = collections.defaultdict(lambda: [0.0, 0, 0])
    for p in procs.values():
        for who in (p["user"] if p["user"] in names else "other", "MACHINE"):
            sums[who][0] += p["cpu"] / 100
            sums[who][1] += p["rss"]
            sums[who][2] += 1
    cpu = {who: f"{sums[who][0]:.2f}" for who in names + ["other", "MACHINE"]}
    if not DARWIN:
        used = linux_cpu(args.dir, {p["user"]: p["uid"] for p in procs.values() if p["user"] in names})
        cpu = {who: f"{used[who]:.2f}" if who in used else "" for who in names + ["other", "MACHINE"]}
        if "MACHINE" in used and all(who in used for who in names):
            cpu["other"] = f"{max(0.0, used['MACHINE'] - sum(used[who] for who in names)):.2f}"
    m = machine(args.disk)
    fresh = not os.path.exists(path)
    with open(path, "a", newline="") as f:
        out = csv.writer(f)
        if fresh:
            out.writerow(FIELDS)
        at = now.strftime("%Y-%m-%dT%H:%M:%S%z")
        for who in names + ["other"]:
            out.writerow([at, who, cpu[who], f"{sums[who][1] / 1024:.0f}", sums[who][2], "", "", "", ""])
        out.writerow([at, "MACHINE", cpu["MACHINE"], f"{sums['MACHINE'][1] / 1024:.0f}", sums["MACHINE"][2],
                      f"{m['load1']:.2f}", f"{m['mem_avail_pct']:.0f}", f"{m['swap_used_mb']:.0f}", m["pressure"]])
    for old in glob.glob(os.path.join(args.dir, "*.csv")):  # a packed day is a fraction of its size
        if old != path and DAY.search(old):
            with open(old, "rb") as src, gzip.open(old + ".gz", "wb", 9) as dst:
                shutil.copyfileobj(src, dst)
            os.remove(old)
    for packed in glob.glob(os.path.join(args.dir, "*.csv.gz")):
        if time.time() - os.path.getmtime(packed) > args.keep_days * 86400:
            os.remove(packed)


def known(cmd, words):
    """The first of the words a command line holds as a word of its own ("vite", not "invite"), or nothing."""
    for word in words:
        if word and re.search(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", cmd):
            return word
    return ""


def booted():
    """When the machine last started, in seconds since 1970, or 0 where it cannot be read."""
    try:
        if DARWIN:
            return int(re.search(r"sec = (\d+)", run("sysctl", "-n", "kern.boottime")).group(1))
        with open(f"{PROC}/stat") as f:
            return int(re.search(r"^btime (\d+)", f.read(), re.M).group(1))
    except (OSError, AttributeError):
        return 0


def staying(folder, procs=None, seen=None):
    """What is meant to stay, a line each in <dir>/stays.txt, in one of two forms, each with the day it stays
    until (YYYY-MM-DD) where there is one, and then any words:

      <process id>             the top of a tree an owner said stays. After a restart an id names nothing, or
                               another process: the alarm remembers when the process behind each id started,
                               and the line counts only while that process is the same one
      @<account> <word>        what the record of what runs names: that account's processes whose command
                               holds the word, which is the same after a restart

    Gives the ids, the account and word pairs, and what to remember of the ids for the next run."""
    ids, marks, born, today = set(), [], {}, datetime.date.today().isoformat()
    path = os.path.join(folder, "stays.txt")
    try:
        fresh = os.path.getmtime(path) > booted()  # a file last written before this start names no id of it
        with open(path) as f:
            for line in f:
                words = line.split()
                rest = words[2:] if words and words[0].startswith("@") else words[1:]
                if not words or (rest and re.fullmatch(r"\d{4}-\d{2}-\d{2}", rest[0]) and rest[0] < today):
                    continue
                if words[0].startswith("@") and len(words) > 1:
                    marks.append((words[0][1:], words[1]))
                elif words[0].isdigit():
                    one = (procs or {}).get(int(words[0]))
                    started = time.time() - one["age"] if one else 0
                    # First seen, the line is tied to the process that has the id now; an id with no process
                    # then, or in a file older than this start, is tied to none, whoever gets the id later.
                    born[words[0]] = first = (seen or {}).get(words[0], started if fresh else 0)
                    if one and abs(first - started) < 60:
                        ids.add(int(words[0]))
    except OSError:
        pass
    return ids, marks, born


def stale_servers(procs, names, patterns, days, stays=((), ())):
    """How many server trees each account has had running for the days named: a tree once, by its topmost
    process that is a server, and none that is meant to stay."""
    ids, marks = stays[:2]
    found = collections.Counter()
    for p in procs.values():
        if p["user"] in names and p["age"] >= days * 86400 and known(p["cmd"], patterns):
            chain = [p]
            while chain[-1]["ppid"] in procs and len(chain) < 64:
                chain.append(procs[chain[-1]["ppid"]])
            inner = any(known(a["cmd"], patterns) for a in chain[1:])
            kept = any(a["pid"] in ids or any(a["user"] == who and known(a["cmd"], [word]) for who, word in marks)
                       for a in chain)
            if not inner and not kept:
                found[p["user"]] += 1
    return found


def pressed(row):
    """Whether a sample's pressure sign says memory no longer fits: the system's word, or a tenth of a minute spent waiting."""
    sign = row.get("pressure") or ""
    return sign in ("warn", "critical") or (sign.replace(".", "", 1).isdigit() and float(sign) >= 10)


def alarm(args):
    os.makedirs(args.dir, exist_ok=True)
    now = datetime.datetime.now().astimezone()
    rows = [r for r in read_day(args.dir, now.date().isoformat()) if r.get("who") == "MACHINE"]
    if not rows:
        rows = [r for r in read_day(args.dir, (now.date() - datetime.timedelta(days=1)).isoformat())
                if r.get("who") == "MACHINE"]
    last = rows[-args.sustain:]
    m = machine(args.disk)
    swap_line = args.swap_mb if args.swap_mb is not None else m["mem_gb"] * 1024 / 12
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
        if all(number(r, "load1") > m["cores"] * args.load_per_core for r in last):
            found["load"] = f"load over {m['cores'] * args.load_per_core:g} for {args.sustain} samples (now {last[-1]['load1']}, {m['cores']} cores)"
    if m["swap_used_mb"] > swap_line:
        found["swap"] = f"swap in use {m['swap_used_mb']:.0f} MB (line {swap_line:.0f} MB)"
    for disk, free in m["disk_free_pct"].items():
        if free < args.disk_free_pct:
            found[f"disk {disk}"] = f"{free:.0f}% free (line {args.disk_free_pct:g}%)"
    state_path = os.path.join(args.dir, "alarm-state.json")
    try:
        with open(state_path) as f:
            state = json.load(f)
    except (OSError, ValueError):
        state = {}
    procs = processes()
    stays = staying(args.dir, procs, state.get("stays"))
    stale = stale_servers(procs, accounts(args.accounts, procs), args.servers.split(","), args.stale_days, stays)
    if stale:
        found["servers"] = f"servers running for {args.stale_days:g} days or more: " + ", ".join(
            f"{who} {n}" for who, n in sorted(stale.items()))
    # A problem that is over is forgotten only once it has stayed away --clear-min: a value that hovers at
    # its line goes and comes back, and each return would otherwise be a new problem and a wake.
    said = {}
    for key, entry in state.get("said", {}).items():
        at, was, gone = ((entry if isinstance(entry, list) else [entry]) + [None, None])[:3]
        if key in found:
            said[key] = [at, was, None]
        elif time.time() - (gone or time.time()) < args.clear_min * 60:
            said[key] = [at, was, gone or time.time()]
    # What stands still is not said again for standing: swap stays counted until a restart, a full disk and
    # an old server stay until someone acts. Each has a number, and is due again only once that is worse.
    worse = {"swap": (m["swap_used_mb"], swap_line / 10), "servers": (sum(stale.values()), 0)}
    worse.update({f"disk {disk}": (-free, 1) for disk, free in m["disk_free_pct"].items()})
    due = []
    for key in found:
        at, was = said.get(key, [0, None])[:2]
        now_is, slack = worse.get(key, (None, 0))
        if key not in said or (time.time() - at > args.again_hours * 3600
                               and (now_is is None or was is None or now_is > was + slack)):
            due.append(key)
    # A scheduler that wakes when output begins does not wake for a second run that prints:
    # after a run that printed, one run stays silent, and what is new is said by the next.
    printed = bool(due) and not state.get("printed")
    if printed:
        for key in due:
            print(f"{key}: {found[key]}")
            said[key] = [time.time(), worse.get(key, (None, 0))[0], None]
    with open(state_path, "w") as f:
        json.dump({"said": said, "printed": printed, "stays": stays[2]}, f)


def report(args):
    days = args.days or [datetime.date.today().isoformat()]
    rows = [r for day in days for r in read_day(args.dir, day)]
    if not rows:
        sys.exit(f"no samples in {args.dir} for: {' '.join(days)}")
    m = machine(args.disk)
    print(f"{m['cores']} cores, {m['mem_gb']:.0f} GB. Days: {' '.join(days)}")
    per = collections.defaultdict(list)
    for r in rows:
        per[r["who"]].append(r)

    def mean(values):
        values = [v for v in values if v == v]  # an empty cell is not a number
        return sum(values) / len(values) if values else float("nan")

    print(f"{'who':<12}{'cpu mean':>9}{'cpu peak':>9}{'mem mean':>10}{'mem peak':>10}{'samples':>9}")
    for who, mine in sorted(per.items(), key=lambda kv: -mean([number(r, "rss_mb") for r in kv[1]])):
        cpu = [v for v in (number(r, "cpu_cores") for r in mine) if v == v]
        rss = [number(r, "rss_mb") for r in mine]
        print(f"{who:<12}{mean(cpu):>9.2f}{max(cpu, default=float('nan')):>9.2f}{mean(rss):>9.0f}M{max(rss):>9.0f}M{len(mine):>9}")
    whole = per.get("MACHINE", [])
    if not whole:
        return
    load = max(whole, key=lambda r: number(r, "load1"))
    low = min(whole, key=lambda r: number(r, "mem_avail_pct"))
    swap = max(whole, key=lambda r: number(r, "swap_used_mb"))
    tight = sum(1 for r in whole if number(r, "mem_avail_pct") < args.mem_avail_pct)
    busy = sum(1 for r in whole if number(r, "load1") > m["cores"])
    print(f"load: mean {mean([number(r, 'load1') for r in whole]):.2f}, peak {load['load1']} at {load['time']}; "
          f"{busy} of {len(whole)} samples over {m['cores']} (one runnable task a core)")
    print(f"memory: lowest available {low['mem_avail_pct']}% at {low['time']}; "
          f"{tight} samples under {args.mem_avail_pct:g}%; swap peak {swap['swap_used_mb']} MB at {swap['time']}")
    gaps = [(a, b) for a, b in zip(whole, whole[1:]) if (stamp(b) - stamp(a)).total_seconds() > 150]
    print(f"minutes with no sample: {sum(int((stamp(b) - stamp(a)).total_seconds() // 60) - 1 for a, b in gaps)}"
          + "".join(f"; none from {a['time']} to {b['time']}" for a, b in gaps[:5]))
    hours = collections.defaultdict(list)  # the hour of the day is characters 11 and 12 of a sample's time
    for r in whole:
        hours[r["time"][11:13]].append(number(r, "load1"))
    by_hour = {h: mean(v) for h, v in hours.items()}
    print("load by hour of the day: " + " ".join(f"{h}h {by_hour[h]:.2f}" for h in sorted(by_hour)))
    print("quietest hours: " + ", ".join(f"{h}h" for h in sorted(by_hour, key=by_hour.get)[:3]))


def unit_of(pid):
    """On Linux, the control group a process is in: a unit of the machine or of its account's service manager,
    or a session's scope. Nothing where the system has no such file."""
    try:
        with open(f"{PROC}/{pid}/cgroup") as f:
            return f.read().strip().splitlines()[-1].rpartition(":")[2]
    except (OSError, IndexError):
        return ""


def parentless(p, procs):
    """Whether nobody is left to end a process: its parent ended, and the system took it over.

    A parent of 1 says so, but for a unit of the machine that runs as the account. On Linux a process may be
    given to the account's own service manager instead: the first process of a unit there was started on
    purpose, and a later one in the same unit was left behind by something that ended."""
    group = unit_of(p["pid"])
    if p["ppid"] == 1:
        return "/system.slice/" not in group
    parent = procs.get(p["ppid"])
    if not (parent and parent["user"] == p["user"] and "systemd" in parent["cmd"].split()[0] and "--user" in parent["cmd"]):
        return False
    return not group or any(q["ppid"] == p["ppid"] and q["age"] > p["age"] and unit_of(q["pid"]) == group
                            for q in procs.values())


def shape(cmd, mark=""):
    """A command line as a row may show it: the program, the word of ours it was known by, and its options'
    names. No value and no other word of the line, any of which may be a secret someone passed."""
    app = re.match(r"/(?:[^/]+/)*?([^/]+)\.app/Contents/MacOS/", cmd)  # an application's name may hold spaces
    name = app.group(1) if app and " -" not in app.group(0) else os.path.basename(cmd.split()[0])
    options = []
    for word in cmd.split()[1:]:
        option = word.split("=")[0] if word.startswith("--") else word[:2]
        if re.fullmatch(r"--?[A-Za-z][A-Za-z0-9-]{0,30}", option) and option not in options:
            options.append(option)
    return " ".join([name] + ([f"[{mark}]"] if mark else []) + options[:3])


def leftovers(args):
    procs = processes()
    helpers_at = MAC_HELPERS if DARWIN else LINUX_HELPERS
    names = accounts(args.accounts, procs)
    kids = collections.defaultdict(list)
    for p in procs.values():
        if p["pid"] != p["ppid"]:
            kids[p["ppid"]].append(p["pid"])
    own, pid = set(), os.getpid()  # this run and the shells above it are nobody's leftovers
    while pid in procs and pid not in own:
        own.add(pid)
        pid = procs[pid]["ppid"]

    def tree(pid):
        return [pid] + [d for k in kids[pid] for d in tree(k)]

    def kind(p):
        cmd = p["cmd"]
        if args.runner and args.runner in cmd:
            return "runner"
        if os.path.basename(cmd.split(" -")[0]) in args.browsers.split(",") and "--type=" not in cmd:
            return "browser"  # the browser's main process; its helpers are counted in its tree
        if known(cmd, args.servers.split(",")):
            return "server"
        if os.path.basename(cmd.split()[0]) in args.sessions.split(","):
            return "session"
        return ""

    def above(p, wanted):
        seen = 0
        while p["ppid"] in procs and seen < 64:
            p = procs[p["ppid"]]
            seen += 1
            if kind(p) == wanted:
                return True
        return False

    for who in names:
        mine = [p for p in procs.values() if p["user"] == who and p["pid"] not in own]
        helpers = [p for p in mine if p["cmd"].startswith(helpers_at)]
        screen = any(os.path.basename(p["cmd"].split()[0]) == "loginwindow" for p in mine)
        print(f"{who}: {len(mine)} processes, {sum(p['rss'] for p in mine) / 1048576:.1f} GB; "
              f"{len(helpers)} of the system's own helpers, {sum(p['rss'] for p in helpers) / 1048576:.1f} GB"
              + (" (a graphical login is open: what it started is not listed)" if screen else ""))
        lines = []
        for p in mine:
            k = kind(p)
            if k == "runner" or (not k and p["cmd"].startswith(helpers_at)):
                continue  # a helper of the system's, unless it is a server, a browser or a session all the same
            size = sum(procs[d]["rss"] for d in tree(p["pid"])) / 1024
            orphan = not screen and parentless(p, procs)
            if p["age"] < args.min_hours * 3600 and not (orphan and size >= args.min_mb):
                continue
            if k in ("browser", "server") and not above(p, k):
                where = "no parent left" if orphan else "under a session" if above(p, "session") else "outside a session"
            elif k == "session":
                where = ("a session under a session" if above(p, "session") else "the runner's" if above(p, "runner")
                         else "no parent left" if orphan else "outside a runner")
            elif orphan and size >= args.min_mb:
                k, where = "orphan", "no parent left"
            else:
                continue
            words = shape(p["cmd"], known(p["cmd"], args.servers.split(",")) if k == "server" else "")
            lines.append((size, f"  {k:<8}pid {p['pid']:<7}{p['age'] // 86400}d {p['age'] % 86400 // 3600:02d}h "
                                f"{size:>6.0f} MB in {len(tree(p['pid']))} processes, {where}: {words}"))
        for _, line in sorted(lines, reverse=True):
            print(line)


def main():
    top = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = top.add_subparsers(dest="what", required=True)
    for name in ("sample", "alarm", "report", "leftovers"):
        p = sub.add_parser(name)
        p.add_argument("--accounts", default="", help="comma-separated OS accounts; every ordinary user where left out")
        p.add_argument("--disk", default="/", help="the volumes whose free space is read, comma-separated")
        p.add_argument("--servers", default=SERVERS, help="comma-separated words that mark a development server")
        if name != "leftovers":
            p.add_argument("--dir", required=True, help="the folder the record is kept in")
            p.add_argument("--mem-avail-pct", type=float, default=10)
    sub.choices["sample"].add_argument("--keep-days", type=int, default=30)
    a = sub.choices["alarm"]
    a.add_argument("--swap-mb", type=float, default=None, help="a twelfth of the machine's memory where left out")
    a.add_argument("--load-per-core", type=float, default=3)
    a.add_argument("--sustain", type=int, default=5, help="samples in a row a line must be crossed for")
    a.add_argument("--disk-free-pct", type=float, default=15)
    a.add_argument("--stale-days", type=float, default=3)
    a.add_argument("--silent-min", type=float, default=15)
    a.add_argument("--again-hours", type=float, default=6)
    a.add_argument("--clear-min", type=float, default=60, help="minutes a problem must stay away to count as over")
    sub.choices["report"].add_argument("days", nargs="*", help="YYYY-MM-DD, each day named; today where none is")
    l = sub.choices["leftovers"]
    l.add_argument("--runner", default="console runner", help="words that mark an account's runner")
    l.add_argument("--sessions", default=SESSIONS, help="comma-separated program names of the agent products")
    l.add_argument("--browsers", default=BROWSERS, help="comma-separated program names of the browsers")
    l.add_argument("--min-hours", type=float, default=24)
    l.add_argument("--min-mb", type=float, default=64)
    args = top.parse_args()
    {"sample": sample, "alarm": alarm, "report": report, "leftovers": leftovers}[args.what](args)


if __name__ == "__main__":
    main()
