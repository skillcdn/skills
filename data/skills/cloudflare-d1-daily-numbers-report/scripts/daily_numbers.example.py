#!/usr/bin/env python3
"""Daily numbers from an app's own database, beside an ad platform's answer. An example an agent may run locally.

  keys  SPEC DAY                  print the statements that read the applied migrations and the live indexes, list
                                  the locales and, per locale of the spec and no locale where the column allows it,
                                  every campaign key of the sessions index with whether it has sessions in the window
  plan  SPEC DAY KEYS.json        print every statement of the day's read; KEYS.json is the keys statements' rows
  sent  SPEC DAY ROWS.json        print the statements that look up the sent marks of the day's paid orders
  files STATEMENTS.json DIR       write statement n as DIR/<n>.json, the query endpoint's body ({"sql", "params"}),
                                  and DIR/<n>.sql, the same with its values written in as SQL literals (a CLI's
                                  statement file and the local proof), with DIR/index.json; files are named by number;
                                  two statements of one name, or a DIR that holds answers already, are refused
  rows  SPEC DIR [PREVIOUS.json]  read the answers saved as DIR/<n>.out.json into DIR/rows.json and DIR/cost.json,
                                  check each statement's rows read against what it should read (PREVIOUS.json is
                                  the morning before's cost-DAY.json) and the live indexes against the spec's proven
  fold  SPEC DAY KEYS_DIR PLAN_DIR [SENT_DIR] [--accounts N --insights ACCOUNT_DIR ...]
                                  fold the answers into numbers-DAY.json, rows-DAY.csv, cost-DAY.json (each
                                  statement's rows read) and report-DAY.md here

It never touches a database or the network. Every value a statement compares with is a parameter: `sql` carries `?`
and `params` the values as text, because the keys and the ids come from the database, where a visitor's link put
them. A statement is named by its kind, its day and its key written as JSON, so that no stored value names two
statements. A statement is sent one at a time, with a pause, from its numbered file: the endpoint's body as the
request body, or the .sql file read by the CLI; never pasted into a shell line or a URL. Each answer is saved as it
came, DIR/<n>.out.json (the endpoint's {"result": [...]} or a CLI's JSON list), and `rows` is run after each one: a
STOP line on standard error (exit 5) stops the read before the next statement. DAY is the business day, YYYY-MM-DD.
SPEC is a file in the shape of assets/report-spec.example.json. ACCOUNT_DIR holds one ad account's answer at ad
level, one file a page (*.json), each the page's `data` alone ({"data": [...]}, one row per ad and day); a file with
a `paging` block or a token in it is refused. N is how many accounts the mapping names, one or more: fewer folders
than N, a .part folder or a folder with no page is refused, since an account not read would show as zero; an account
whose read or any page failed gets no folder, and the fold runs without --accounts and --insights, the platform's
side not read.
`plan` exits 2 when the read must not start (a locale the spec lacks, a key walk cut short, more statements than
max_statements). `rows` stops on a live index added, missing or changed against the spec's
proven.indexes. `fold` makes the plan again from the keys' answers and the paid rows, and exits 3 when a check
fails or the answers differ from that plan (a statement with no answer or a failed one, an answer the plan does not
name, a name twice, a body other than the plan's): it writes held-report-DAY.md instead, which is not sent. Every
line it prints for a person (STOP, FAILED, HOLD, a refusal) is cleaned of chat markup, since a key is text from a
visitor's link.
"""
import csv, json, os, re, sys
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

UTC = timezone.utc
DIGITS = re.compile(r"[0-9]+")
FORMATS = ("iso-ms-z", "iso-s-z", "sql-utc", "unix-s", "unix-ms")
# the session's columns a statement selects, by the spec's names; the order is the GROUP BY's
ATTR = ["campaign", "adset", "ad", "source", "medium", "utm_campaign", "utm_content"]


def read(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def q(v):
    """A value as an SQL literal: for the .sql files of the CLI route and the local proof only."""
    return "NULL" if v is None else "'" + str(v).replace("'", "''") + "'"


def inline(sql, params):
    parts = sql.split("?")
    if len(parts) != len(params) + 1:
        raise SystemExit("placeholders and parameters differ in number")
    return parts[0] + "".join(q(p) + rest for p, rest in zip(params, parts[1:]))


def clean(v, n=40):
    """Text from a link or the platform, made safe for a chat: no markup, mention, link or table break, cut to n."""
    s = re.sub(r"[<>&@|*~`\\\[\]]", "", str(v)).replace("://", " ")
    s = re.sub(r"\s+", " ", re.sub(r"[\x00-\x1f\x7f]", " ", s)).strip()
    return s if len(s) <= n else s[:n - 1] + "…"


def say(s):
    """A line that may be passed on to a person or a chat: cleaned as a tag is, not cut short."""
    return clean(s, 10 ** 6)


def cell(v):
    """A CSV cell that a spreadsheet will not read as a formula."""
    return "'" + v if isinstance(v, str) and v[:1] in ("=", "+", "-", "@", "\t", "\r") else v


def twice(names):
    return sorted({n for n in names if names.count(n) > 1})


class Spec:
    def __init__(self, path):
        self.d = read(path)
        try:
            self.zone = ZoneInfo(self.d["zone"])
        except (KeyError, ValueError):
            raise SystemExit(f"no time zone data for {self.d.get('zone')!r}: check the name; on Windows install the "
                             f"data first, python -m pip install tzdata")
        self.s, self.o = self.d["sessions"], self.d["orders"]
        lacks = [k for k in ATTR + ["table", "id", "time", "locale", "optout"] if k not in self.s]
        if lacks:
            raise SystemExit(f"the spec's sessions lack {lacks}")
        # each time column's form: the session's time, the order's creation and its payment
        f = self.d["timestamp_format"]
        self.fmt = {k: f.get(k) if isinstance(f, dict) else f for k in ("session", "created", "paid")}
        bad = {k: v for k, v in self.fmt.items() if v not in FORMATS}
        if bad:
            raise SystemExit(f"the spec's timestamp_format lacks or misnames {bad}: one of {FORMATS} each")
        if not self.d.get("locales"):
            raise SystemExit("the spec lists no locales: write the project's locales into it first")

    def tp(self, col):
        """A bound's placeholder: a parameter travels as text, and a time stored as a number is compared as one."""
        return "CAST(? AS INTEGER)" if self.fmt[col].startswith("unix") else "?"

    def stamp(self, dt, col):
        """A moment written the way the app writes that column, so that the bound compares like a stored value."""
        u, f = dt.astimezone(UTC), self.fmt[col]
        if f == "iso-ms-z":
            return u.strftime("%Y-%m-%dT%H:%M:%S.000Z")
        if f == "iso-s-z":
            return u.strftime("%Y-%m-%dT%H:%M:%SZ")
        if f == "sql-utc":
            return u.strftime("%Y-%m-%d %H:%M:%S")
        if f == "unix-s":
            return str(int(u.timestamp()))
        if f == "unix-ms":
            return str(int(u.timestamp() * 1000))
        raise SystemExit(f"unknown timestamp_format {f}")

    def parse(self, v, col):
        f = self.fmt[col]
        if f == "unix-s":
            return datetime.fromtimestamp(int(v), UTC)
        if f == "unix-ms":
            return datetime.fromtimestamp(int(v) / 1000, UTC)
        return datetime.fromisoformat(str(v).replace(" ", "T").replace("Z", "")).replace(tzinfo=UTC)

    def bounds(self, day, col, days=1):
        """[start, end) of `days` business days from `day`: midnight to midnight in the zone, whatever the offset."""
        a = datetime.combine(day, time(0), self.zone)
        b = datetime.combine(day + timedelta(days=days), time(0), self.zone)
        return self.stamp(a, col), self.stamp(b, col)

    def local_day(self, v, col):
        return self.parse(v, col).astimezone(self.zone).date()

    def window(self, day):
        """From the comparison day less the lookback to the day's end: every session a statement of the day reads."""
        week = day - timedelta(days=7)
        a, _ = self.bounds(week - timedelta(days=self.d["lookback_days"]), "session")
        _, b = self.bounds(day, "session")
        return a, b


def attr_cols(sp, alias=""):
    p = alias + "." if alias else ""
    cols = [f"{p}{sp.s[k]} AS {k}" for k in ATTR]
    cols.append(f"{p}{sp.s['optout']['column']} AS optout_mark")
    return ", ".join(cols)


def st(name, expect, sql, params=()):
    return {"name": name, "expect": expect, "sql": sql, "params": [str(p) for p in params]}


def kname(kind, label, loc, camp):
    """A statement's name: its key as JSON, so that no stored value (a campaign id "None", say) names two."""
    return f"{kind}:{label}:{json.dumps([loc, camp])}"


def cmd_keys(sp, day):
    s = sp.s
    t, loc, camp, tm = s["table"], s["locale"], s["campaign"], s["time"]
    a, b = sp.window(day)
    cap = sp.d.get("max_keys_walked", 10000)
    tables = [sp.s["table"], sp.o["table"]] + ([sp.d["sent_events"]["table"]] if sp.d.get("sent_events") else [])
    mig = (sp.d.get("database") or {}).get("migrations_table") or "d1_migrations"
    # a locale column the migrations let be empty: no locale is a locale of its own (`IS NULL`), walked as one
    nullable = s.get("locale_nullable") is not False
    out = [st("migrations", "SCAN of the migrations table: a row per migration; compared with the spec's proven list",
              f"SELECT name FROM {mig} ORDER BY id"),
           st("indexes", "SCAN sqlite_master: a row per table and index; compared with the spec's proven indexes",
              f"SELECT name, tbl_name, sql FROM sqlite_master WHERE type = 'index' AND tbl_name IN "
              f"({', '.join('?' for _ in tables)})", tables),
           st("locales", "SEARCH on the sessions index at every step, under min(): one entry a step"
                         + ("; then one EXISTS for a session with no locale: its first entry" if nullable else ""),
              f"WITH RECURSIVE k(v) AS (SELECT min({loc}) FROM {t} UNION ALL SELECT (SELECT min({loc}) FROM {t} "
              f"WHERE {loc} > k.v) FROM k WHERE k.v IS NOT NULL) SELECT v AS locale FROM k WHERE v IS NOT NULL"
              + (f" UNION ALL SELECT NULL WHERE EXISTS (SELECT 1 FROM {t} WHERE {loc} IS NULL)" if nullable else ""))]
    for l in sp.d["locales"] + ([None] if nullable else []):
        lk, lp = ("IS NULL", []) if l is None else ("= ?", [l])
        out.append(st(f"campaigns:{'null' if l is None else l}", "SEARCH on the sessions index at every step, under min() "
                      "and EXISTS: about three entries a key",
                      f"WITH RECURSIVE k(v, i) AS (SELECT min({camp}), 1 FROM {t} WHERE {loc} {lk} UNION ALL SELECT "
                      f"(SELECT min({camp}) FROM {t} WHERE {loc} {lk} AND {camp} > k.v), k.i + 1 FROM k "
                      f"WHERE k.v IS NOT NULL AND k.i < CAST(? AS INTEGER)) SELECT v AS campaign, i AS walked, EXISTS (SELECT 1 FROM {t} "
                      f"WHERE {loc} {lk} AND {camp} = k.v AND {tm} >= {sp.tp('session')} AND {tm} < {sp.tp('session')}) AS active "
                      f"FROM k WHERE v IS NOT NULL",
                      lp + lp + [cap] + lp + [a, b]))
    return out


def cmd_plan(sp, day, keys):
    s, o = sp.s, sp.o
    if "locales" not in keys:
        raise SystemExit("the keys' answers lack the locales statement: send it first")
    known = set(sp.d["locales"])
    seen = {r["locale"] for r in keys["locales"]}
    if seen - known - {None}:
        raise SystemExit(f"the sessions hold locales the spec lacks: {sorted(seen - known - {None})}; add them on the "
                         f"user's word")
    cap_walk = sp.d.get("max_keys_walked", 10000)
    pairs = []
    for l in sp.d["locales"] + ([None] if None in seen else []):
        rows = keys.get(f"campaigns:{'null' if l is None else l}")
        if rows is None:
            raise SystemExit(f"no key walk for the locale {l}")
        if any(int(r["walked"]) >= cap_walk for r in rows):
            raise SystemExit(f"the key walk of {l} stopped at {cap_walk} keys: propose the index of reads.md "
                             f"\"When no index serves\"")
        pairs += [(l, r["campaign"]) for r in rows if int(r["active"])]
        pairs.append((l, None))
    live = f" AND o.{o['live']['column']} = ?" if o.get("live") else ""
    live_p = [o["live"]["value"]] if o.get("live") else []
    n_back = sp.d["lookback_days"]
    most = sp.d.get("max_rows_per_statement", 100000)
    tm, group = s["time"], ", ".join(str(i) for i in range(1, len(ATTR) + 2))
    out = []
    ts, tc, tpd = sp.tp("session"), sp.tp("created"), sp.tp("paid")
    for label, d in (("day", day), ("week", day - timedelta(days=7))):
        a, b = sp.bounds(d, "session")
        back, _ = sp.bounds(d - timedelta(days=n_back), "session")
        ca, cb = sp.bounds(d, "created")
        for loc, camp in pairs:
            lk, lp = ("IS NULL", []) if loc is None else ("= ?", [loc])
            cond, kp = ("IS NULL", lp) if camp is None else ("= ?", lp + [camp])
            key = f"{s['locale']} {lk} AND {s['campaign']} {cond}"
            key_s = f"s.{s['locale']} {lk} AND s.{s['campaign']} {cond}"
            day_s = f"{tm} >= {ts} AND {tm} < {ts}"
            out.append(st(kname("count", label, loc, camp),
                          "SEARCH USING COVERING INDEX (locale, campaign, time range) in a co-routine, newest first, "
                          "then SCAN of that subquery; reads its reach, at most max_rows_per_statement + 1 entries",
                          f"SELECT count(*) AS reach, count(CASE WHEN t >= {ts} THEN 1 END) AS n FROM (SELECT {tm} AS t "
                          f"FROM {s['table']} WHERE {key} AND {day_s} ORDER BY {tm} DESC LIMIT CAST(? AS INTEGER))",
                          [a] + kp + [back, b, most + 1]))
            out.append(st(kname("sessions", label, loc, camp), "SEARCH (locale, campaign, time range); reads the count's n rows",
                          f"SELECT {attr_cols(sp)}, count(*) AS n FROM {s['table']} WHERE {key} AND {day_s} "
                          f"GROUP BY {group}", kp + [a, b]))
            out.append(st(kname("checkouts", label, loc, camp), "SEARCH s (locale, campaign, time range), SEARCH o (session id); "
                          "reads the count's reach sessions and a seek for each",
                          f"SELECT {attr_cols(sp, 's')}, o.{o['id']} AS order_id, o.{o['amount']} AS amount, "
                          f"o.{o['discount']} AS discount, o.{o['created']} AS created_at FROM {s['table']} s JOIN {o['table']} o "
                          f"ON o.{o['session']} = s.{s['id']} WHERE {key_s} AND s.{tm} >= {ts} AND s.{tm} < {ts} "
                          f"AND o.{o['created']} >= {tc} AND o.{o['created']} < {tc}{live}", kp + [back, b, ca, cb] + live_p))
    a, b = sp.bounds(day - timedelta(days=7), "paid", 8)
    stat = o["paid_statuses"]
    out.append(st("paid", "SEARCH o (status, paid time range), one range a status; SEARCH s by its primary key; "
                  "at most max_rows_per_statement + 1 rows",
                  f"SELECT o.{o['id']} AS order_id, o.{o['status']} AS status, o.{o['paid']} AS paid_at, "
                  f"o.{o['created']} AS created_at, o.{o['amount']} AS amount, o.{o['discount']} AS discount, "
                  f"s.{tm} AS session_at, s.{s['locale']} AS locale, {attr_cols(sp, 's')} FROM {o['table']} o "
                  f"LEFT JOIN {s['table']} s ON s.{s['id']} = o.{o['session']} WHERE o.{o['status']} IN "
                  f"({', '.join('?' for _ in stat)}) AND o.{o['paid']} >= {tpd} AND o.{o['paid']} < {tpd}{live} "
                  f"LIMIT CAST(? AS INTEGER)", list(stat) + [a, b] + live_p + [most + 1]))
    cap = sp.d.get("max_statements", 100)
    if len(out) > cap:
        raise SystemExit(f"{len(out)} statements for {len(pairs)} keys, over the cap of {cap}: stop before the first, "
                         f"tell the user and propose the index of reads.md \"When no index serves\"")
    return out


def ids(sp, r):
    """The ad a row came from: its own ids, else Meta's automatic parameters where they hold the ids."""
    if r.get("campaign") or r.get("ad"):
        return r.get("campaign"), r.get("ad")
    auto = (sp.d.get("platform") or {}).get("auto_sources") or []
    c, a = str(r.get("utm_campaign") or ""), str(r.get("utm_content") or "")
    if (r.get("source") or "").lower() in auto and DIGITS.fullmatch(c):
        return c, (a if DIGITS.fullmatch(a) else None)
    return None, None


def bucket(sp, r):
    """Where a row came from: (kind, campaign, ad, label). The site keeps ids; names come from the platform."""
    if r.get("optout_mark") is not None and str(r.get("optout_mark")) == str(sp.s["optout"]["value"]):
        return ("opted_out", None, None, "opted out of measurement")
    camp, ad = ids(sp, r)
    if camp or ad:
        return ("platform", camp, ad, None)
    if r.get("source"):
        return ("tagged", r["source"], r.get("utm_campaign"), f"{clean(r['source'])} / {clean(r.get('utm_campaign') or '-')}")
    return ("untagged", None, None, "no tag (direct, search, links)")


def zero(r):
    return float(r.get("discount") or 0) >= float(r.get("amount") or 0)


def sendable(sp, day, rows):
    """The day's paid orders for which the app sends a purchase event, as the spec's sent_events describe it."""
    e = sp.d.get("sent_events") or {}
    # the measured markets' locales; an empty list is no market measured, and so no mark is looked for
    measured = set(sp.d["locales"] if e.get("locales") is None else e["locales"])
    out = []
    for r in rows["paid"]:
        if sp.local_day(r["paid_at"], "paid") != day or zero(r) or r.get("session_at") is None:
            continue
        if bucket(sp, r)[0] != "opted_out" and r.get("locale") in measured:
            out.append((r["order_id"], bucket(sp, r)[0]))
    return out


def cmd_sent(sp, day, rows, size=50):
    e = sp.d.get("sent_events")
    if not e:
        return []
    if "paid" not in rows:
        raise SystemExit("the answers lack the paid statement: send it first")
    ids_ = [e["id_prefix"] + str(i) for i, _ in sendable(sp, day, rows)]
    return [st(f"sent:{n // size}", f"SEARCH {e['table']} by its primary key, one seek an id",
               f"SELECT {e['id']} AS id FROM {e['table']} WHERE {e['id']} IN ({', '.join('?' for _ in ids_[n:n + size])})",
               ids_[n:n + size]) for n in range(0, len(ids_), size)]


def cmd_files(stmts, d):
    if twice([x["name"] for x in stmts]):
        raise SystemExit(f"two statements of one name, refused: {twice([x['name'] for x in stmts])}")
    if os.path.isdir(d) and any(f.endswith(".out.json") for f in os.listdir(d)):
        raise SystemExit(f"{d} holds answers already: write the statements into a new folder")
    os.makedirs(d, exist_ok=True)
    index = []
    for n, x in enumerate(stmts):
        write(os.path.join(d, f"{n}.json"), json.dumps({"sql": x["sql"], "params": x["params"]}))
        write(os.path.join(d, f"{n}.sql"), inline(x["sql"], x["params"]) + "\n")
        index.append({"n": n, "name": x["name"], "expect": x["expect"]})
    write(os.path.join(d, "index.json"), json.dumps(index, indent=1))
    print(f"{len(stmts)} statements written to {d}: send {d}/<n>.json as the body, or {d}/<n>.sql from the file")


def answer(path):
    """(rows, meta, error) of one saved answer, the endpoint's shape or a CLI's."""
    try:
        a = read(path)
    except ValueError:
        return None, {}, "an answer that is not JSON"
    if isinstance(a, dict) and "result" in a:
        if a.get("success") is False or a.get("errors"):
            return None, {}, json.dumps(a.get("errors"))[:300]
        a = a["result"]
    if isinstance(a, dict):
        a = [a]
    if not a or not isinstance(a, list) or not isinstance(a[0], dict):
        return None, {}, "an answer of an unknown shape"
    x = a[0]
    if x.get("success") is False or x.get("error"):
        return None, {}, str(x.get("error"))[:300]
    return x.get("results", []), x.get("meta", {}), None


def load(d):
    """A folder's statements and answers: (index, bodies, rows, cost, failed, missing, extra)."""
    index = read(os.path.join(d, "index.json"))
    bodies, rows, cost, failed, missing = {}, {}, {}, [], []
    for x in index:
        b = os.path.join(d, f"{x['n']}.json")
        bodies[x["name"]] = read(b) if os.path.exists(b) else None
        p = os.path.join(d, f"{x['n']}.out.json")
        if not os.path.exists(p):
            missing.append(x["name"])
            continue
        rs, meta, err = answer(p)
        if err:
            failed.append(f"{x['name']}: {err}")
            continue
        rows[x["name"]] = rs
        cost[x["name"]] = {"rows_read": meta.get("rows_read"), "duration": meta.get("duration")}
    known = {f"{x['n']}.out.json" for x in index}
    extra = sorted(f for f in os.listdir(d) if f.endswith(".out.json") and f not in known)
    return index, bodies, rows, cost, failed, missing, extra


def drift(sp, rows):
    """Every index of the spec's tables as the live database answers, against the proof's: added, missing, changed."""
    if "indexes" not in rows:
        return []
    want = (sp.d.get("proven") or {}).get("indexes") or []
    if not all(isinstance(x, dict) and x.get("name") for x in want):
        return ["the spec's proven.indexes is not the proof's indexes answer (name, tbl_name, sql): write it from there"]
    norm = lambda x: (x.get("tbl_name"), None if x.get("sql") is None else " ".join(str(x["sql"]).split()))
    a = {x["name"]: norm(x) for x in want}
    b = {x["name"]: norm(x) for x in rows["indexes"]}
    out = [f"index {n} is on the live database and not in the proof" for n in sorted(set(b) - set(a))]
    out += [f"index {n} of the proof is missing on the live database" for n in sorted(set(a) - set(b))]
    out += [f"index {n} differs from the proof's on the live database" for n in sorted(set(a) & set(b)) if a[n] != b[n]]
    return [s + ": build the proof again from the migrations the live database lists" for s in out]


def over(sp, rows, cost, pending=(), previous=None, bodies=None):
    """What stops the read: a live index other than the proof's, a statement that read far over what it should,
    or one not yet sent that would."""
    counts = {k.split(":", 1)[1]: (int(v[0]["n"]), int(v[0]["reach"])) for k, v in rows.items()
              if k.startswith("count:") and v and "n" in v[0] and "reach" in v[0]}
    most = sp.d.get("max_rows_per_statement", 100000)
    stop = drift(sp, rows)
    for name, c in cost.items():
        r = c["rows_read"]
        if r is None:
            continue
        kind, _, rest = name.partition(":")
        n, reach = counts.get(rest, (None, None))
        should = {"count": reach, "sessions": n, "checkouts": reach}.get(kind)
        if kind in ("locales", "campaigns"):
            should = 3 * len(rows.get(name, [])) + 3
        if kind == "paid":
            should = 2 * len(rows.get(name, []))
        if kind == "sent" and (bodies or {}).get(name):
            should = len(bodies[name]["params"])
        if should is not None and r > 4 * should + 1000:
            stop.append(f"{name} read {r} rows where about {should} were expected: the live plan differs")
        before = (previous or {}).get(name, {}).get("rows_read")
        if before is not None and r > 10 * before and r > 1000:
            stop.append(f"{name} read {r} rows, ten times the {before} of the morning before")
    if len(rows.get("paid", [])) > most:
        stop.append(f"paid reached the spec's max_rows_per_statement of {most}: the eight days hold more paid orders "
                    f"than one statement may read")
    for name in pending:
        kind, _, rest = name.partition(":")
        if kind in ("sessions", "checkouts") and rest in counts:
            k = counts[rest][0 if kind == "sessions" else 1]
            if k > most:
                stop.append(f"{name} would read about {k} rows, over the spec's max_rows_per_statement of {most}: not sent")
    return stop


def cmd_rows(sp, d, previous):
    index, bodies, rows, cost, failed, missing, extra = load(d)
    stop = over(sp, rows, cost, missing, previous, bodies)
    stop += [f"an answer that no statement of index.json names: {f}" for f in extra]
    stop += [f"two statements named {n}" for n in twice([x["name"] for x in index])]
    write(os.path.join(d, "rows.json"), json.dumps(rows))
    write(os.path.join(d, "cost.json"), json.dumps(cost, indent=1))
    print(f"{len(rows)} answered, {len(missing)} to send, {len(failed)} failed")
    blind = [n for n, c in cost.items() if c["rows_read"] is None]
    if blind:
        print(f"no rows_read in the answers of {len(blind)} statements: read this answer's own cost fields by hand",
              file=sys.stderr)
    for f in failed:
        print("FAILED " + say(f), file=sys.stderr)
    for s in stop:
        print("STOP " + say(s), file=sys.stderr)
    if stop:
        sys.exit(5)
    if failed:
        sys.exit(4)


def gather(sp, day, dirs):
    """The folders' answers, and every gap between them and the plan made again from the keys' answers."""
    rows, cost, bodies, names, gaps = {}, {}, {}, [], []
    for d in dirs:
        index, b, r, c, failed, missing, extra = load(d)
        names += [x["name"] for x in index]
        bodies.update(b)
        rows.update(r)
        cost.update(c)
        gaps += [f"no answer: {n}" for n in missing] + [f"failed: {f}" for f in failed]
        gaps += [f"an answer the plan does not name: {os.path.join(d, f)}" for f in extra]
    gaps += [f"named twice: {n}" for n in twice(names)]
    want = cmd_keys(sp, day)
    for make in (lambda: cmd_plan(sp, day, rows), lambda: cmd_sent(sp, day, rows)):
        try:
            want += make()
        except SystemExit as e:
            gaps.append(f"the plan cannot be made again from these answers: {e}")
    have = set(names)
    gaps += [f"not sent: {x['name']}" for x in want if x["name"] not in have]
    gaps += [f"sent but not in the plan: {n}" for n in sorted(have - {x["name"] for x in want})]
    gaps += [f"sent other than the plan: {x['name']}" for x in want
             if x["name"] in have and bodies.get(x["name"]) != {"sql": x["sql"], "params": x["params"]}]
    gaps += ["read check: " + s for s in over(sp, rows, cost, bodies=bodies)]
    return rows, cost, gaps


def page(path):
    """One page's data of the platform's answer; a file that kept its paging block or a token is refused."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    a = json.loads(text)
    if not isinstance(a, dict) or set(a) != {"data"} or not isinstance(a["data"], list) or "access_token" in text:
        raise SystemExit(f"{path}: keep only a page's data, {{\"data\": [...]}}, with no paging block and no token; "
                         f"delete the file and save that page's data alone")
    return a["data"]


def platform(dirs, accounts):
    """The platform's answer, one folder an account; fewer folders than the mapping names accounts are refused."""
    if accounts is None or accounts < 1 or len(dirs) != accounts or len({os.path.realpath(d) for d in dirs}) != accounts:
        raise SystemExit(f"{len(dirs)} account folder(s) for --accounts {'unset' if accounts is None else accounts}: give one folder for each account the "
                         f"mapping names; where it names none, or an account's read or one of its pages failed, fold "
                         f"without --accounts and --insights, the platform's side not read")
    data = []
    for d in dirs:
        if os.path.basename(os.path.realpath(d)).endswith(".part"):
            raise SystemExit(f"{d} is a read that did not finish (.part): fold without --accounts and --insights, the "
                             f"platform's side not read")
        files = sorted(f for f in os.listdir(d) if f.endswith(".json"))
        if not files:
            raise SystemExit(f"{d} holds no page: an account that delivered nothing still has its first page, "
                             f"whose data is an empty list")
        for f in files:
            data += page(os.path.join(d, f))
    return {"data": data}


def cmd_fold(sp, day, rows, insights, gaps=()):
    week = day - timedelta(days=7)
    days = {"day": day, "week": week}
    cnt = {}          # (label, bucket) -> {"sessions", "checkouts", "paid"}

    def add(label, b, what, n=1):
        cnt.setdefault((label, b), {"sessions": 0, "checkouts": 0, "paid": 0})[what] += n

    apart = {"free_checkouts": 0, "free_paid": 0, "refunded": 0, "no_session": 0, "sent": None, "unsent": []}
    failed = list(gaps)   # checks that hold the report
    seen = set()
    per_key, counted = {}, {}
    for name, rs in rows.items():
        kind, label, key = (name.split(":", 2) + ["", ""])[:3]
        for r in rs:
            if kind == "sessions":
                add(label, bucket(sp, r), "sessions", int(r["n"]))
                per_key[(label, key)] = per_key.get((label, key), 0) + int(r["n"])
            elif kind == "count":
                counted[(label, key)] = int(r["n"])
            elif kind == "checkouts" and r["order_id"] not in seen:
                seen.add(r["order_id"])
                if r.get("created_at") is not None and sp.local_day(r["created_at"], "created") != days.get(label):
                    failed.append(f"checkout {r['order_id']} created outside its {label}")
                if zero(r):
                    apart["free_checkouts"] += label == "day"
                else:
                    add(label, bucket(sp, r), "checkouts")
    for k in set(per_key) | set(counted):
        if per_key.get(k, 0) != counted.get(k):
            failed.append(f"sessions {k[0]} {k[1]}: {per_key.get(k, 0)} grouped, {counted.get(k)} counted")
    week7 = {"site_all": 0, "site_platform": 0}
    trail = [day - timedelta(days=n) for n in range(7)]
    late = []
    for r in rows.get("paid", []):
        d = sp.local_day(r["paid_at"], "paid")
        if not week <= d <= day:
            failed.append(f"paid order {r['order_id']} outside the eight days")
            continue
        if zero(r):
            apart["free_paid"] += d == day
            continue
        if r.get("session_at") is None:
            b = ("unknown", None, None, "order with no session row")
            apart["no_session"] += d == day
        else:
            b = bucket(sp, r)
        if d in trail:
            week7["site_all"] += 1
            week7["site_platform"] += b[0] == "platform"
        if d == day or d == week:
            add("day" if d == day else "week", b, "paid")
        if d == day:
            apart["refunded"] += r["status"] in sp.o.get("refunded_statuses", [])
            back = sp.local_day(r["created_at"], "created") - timedelta(days=sp.d["lookback_days"])
            if r.get("session_at") and sp.local_day(r["session_at"], "session") < back:
                late.append(r["order_id"])
    if any(n.startswith("sent:") for n in rows) and "paid" in rows:
        pre = sp.d["sent_events"]["id_prefix"]
        sent = {r["id"] for n, rs in rows.items() if n.startswith("sent:") for r in rs}
        expected = sendable(sp, day, rows)
        apart["unsent"] = [(i, k) for i, k in expected if pre + str(i) not in sent]
        apart["sent"] = len(expected) - len(apart["unsent"])

    # the platform's side: None when it was not read, which is never shown as zero
    read = insights is not None
    plat, names, plat7 = {}, {}, 0
    action = sp.d["platform"]["purchase_action"]
    for r in (insights or {}).get("data", []):
        d = date.fromisoformat(r["date_start"])
        n = sum(int(float(a["value"])) for a in r.get("actions", []) if a["action_type"] == action)
        names[("c", r["campaign_id"])] = r.get("campaign_name")
        names[("a", r["ad_id"])] = r.get("ad_name")
        if d in trail:
            plat7 += n
        if d in (day, week):
            k = ("day" if d == day else "week", r["campaign_id"], r["ad_id"])
            e = plat.setdefault(k, {"purchases": 0, "spend": 0.0})
            e["purchases"] += n
            e["spend"] += float(r.get("spend") or 0)

    # one line per place a visit came from
    blank = lambda: {"day": {"sessions": 0, "checkouts": 0, "paid": 0}, "week": {"sessions": 0, "checkouts": 0, "paid": 0}}
    lines = {}
    for (label, b), c in cnt.items():
        lines.setdefault(b, blank())[label] = c
    for (label, camp, ad), e in plat.items():
        lines.setdefault(("platform", camp, ad, None), blank())
    out, unnamed = [], []
    for b, v in lines.items():
        kind, camp, ad, label = b
        row = {"kind": kind, "campaign_id": camp if kind == "platform" else None, "ad_id": ad if kind == "platform" else None,
               "campaign": None, "ad": None, "label": label}
        if kind == "platform":
            row["campaign"], row["ad"] = names.get(("c", camp)), names.get(("a", ad))
            if read and (not row["ad"] or not row["campaign"]):
                unnamed.append(clean(ad or camp))
            parts = [clean(row["campaign"]) if row["campaign"] else ("campaign .." + clean(camp)[-4:] if camp else "no campaign id")]
            if row["ad"]:
                parts.append(clean(row["ad"]))
            elif ad:
                parts.append("ad .." + clean(ad)[-4:] + (" (no name yet)" if read else ""))
            row["label"] = " > ".join(parts)
        for label2 in ("day", "week"):
            for w in ("sessions", "checkouts", "paid"):
                # an order with no session row has no session or checkout read: not read, never zero
                row[f"{w}_{label2}"] = None if kind == "unknown" and w != "paid" else v[label2][w]
            p = plat.get((label2, camp, ad)) if kind == "platform" else None
            row[f"platform_purchases_{label2}"] = p["purchases"] if p else (0 if kind == "platform" and read else None)
            row[f"spend_{label2}"] = round(p["spend"], 2) if p else None
        out.append(row)
    order = {"platform": 0, "tagged": 1, "untagged": 2, "opted_out": 3, "unknown": 4}
    out.sort(key=lambda r: (order[r["kind"]], r["campaign"] or "~", -(r["sessions_day"] or 0)))
    tot = {f"{w}_{l}": sum(r[f"{w}_{l}"] or 0 for r in out) for w in ("sessions", "checkouts", "paid") for l in ("day", "week")}
    pl = [r for r in out if r["kind"] == "platform"]
    ratio = {"site_platform_day": sum(r["paid_day"] for r in pl), "site_all_day": tot["paid_day"],
             "site_platform_7d": week7["site_platform"], "site_all_7d": week7["site_all"],
             "platform_day": sum(r["platform_purchases_day"] for r in pl) if read else None, "platform_7d": plat7 if read else None}
    zones = sorted({z for z in (sp.d.get("platform", {}).get("zones") or {}).values() if z and z != sp.d["zone"]})
    return {"day": str(day), "week": str(week), "zone": sp.d["zone"], "platform_read": read, "platform_zones": zones,
            "totals": tot, "ratio": ratio, "apart": apart, "unnamed_ids": sorted(set(unnamed)), "late_orders": late,
            "failed_checks": [say(x) for x in failed], "rows": out}


def delta(a, b):
    if a is None:
        return "not read"
    if b == 0:
        return f"{a} (was 0)"
    if min(a, b) < 10 or a == b:
        return f"{a} (was {b})"
    return f"{a} (was {b}, {(a - b) / b:+.0%})"


def frac(a, b):
    return "no site purchase to set it against" if b == 0 else f"{a / b:.2f}"


def render(n):
    t, r, ap = n["totals"], n["ratio"], n["apart"]
    wd = date.fromisoformat(n["day"]).strftime("%A")
    head = f"Numbers for {wd} {n['day']} against {wd} {n['week']} ({n['zone']} days"
    head += f"; the platform's days are {', '.join(n['platform_zones'])} days)" if n["platform_zones"] and n["platform_read"] else ")"
    L = [head, "",
         f"Sessions started: {delta(t['sessions_day'], t['sessions_week'])}",
         f"Checkouts started: {delta(t['checkouts_day'], t['checkouts_week'])}",
         f"Paid orders: {delta(t['paid_day'], t['paid_week'])}", ""]
    if n["platform_read"]:
        L += [f"Platform purchases against the site's: {r['platform_day']} reported, {r['site_platform_day']} recorded from its ads "
              f"(ratio {frac(r['platform_day'], r['site_platform_day'])}); {r['site_all_day']} recorded in all.",
              f"Last 7 days: {r['platform_7d']} reported, {r['site_platform_7d']} recorded from its ads "
              f"(ratio {frac(r['platform_7d'], r['site_platform_7d'])}); {r['site_all_7d']} recorded in all.",
              "The platform's figure for the day may still rise for a few days; last week's has settled."]
    else:
        L += [f"The platform's side was not read, so it has no figures and no ratio here. The site recorded "
              f"{r['site_platform_day']} paid orders from its ads ({r['site_platform_7d']} in the last 7 days)."]
    L += ["", "| From | Sessions | Checkouts | Paid | Platform says |", "|---|---|---|---|---|"]
    for x in n["rows"]:
        p = "" if x["platform_purchases_day"] is None else f"{x['platform_purchases_day']} (was {x['platform_purchases_week']})"
        L.append(f"| {x['label']} | {delta(x['sessions_day'], x['sessions_week'])} | {delta(x['checkouts_day'], x['checkouts_week'])} | "
                 f"{delta(x['paid_day'], x['paid_week'])} | {p} |")
    if not n["rows"]:
        L.append("| nothing recorded on either day | 0 | 0 | 0 | |")
    notes = []
    if n["unnamed_ids"]:
        notes.append(f"Ids the platform's answer gave no name for: {', '.join(n['unnamed_ids'])}.")
    if ap["refunded"]:
        notes.append(f"{ap['refunded']} of the day's paid orders refunded since; still counted as paid on the day.")
    if ap["free_paid"]:
        notes.append(f"{ap['free_paid']} order(s) completed at no charge, counted nowhere above.")
    if ap["sent"] is not None and ap["unsent"]:
        notes.append(f"Purchase event marked as sent for {ap['sent']} of {ap['sent'] + len(ap['unsent'])} paid orders of measured "
                     f"markets; no mark found for: " + ", ".join(f"{clean(i, 80)} ({k})" for i, k in ap["unsent"])
                     + " (a send that failed, or one the app skipped: an opt-out at checkout, a currency it does not map).")
    if ap["no_session"]:
        notes.append(f"{ap['no_session']} paid order(s) tied to no session row (credits, periods, or a row since removed): "
                     f"their sessions and checkouts are not read, and Checkouts started leaves them out.")
    if n["late_orders"]:
        notes.append(f"{len(n['late_orders'])} paid order(s) came from a session older than the checkout read looks back; "
                     f"their checkout is not in the checkout count.")
    if notes:
        L += ["", "Notes:"] + [f"- {x}" for x in notes]
    L += ["", "Checked: sessions counted twice; checkouts and paid orders counted once, their counting proven on a local copy."]
    return "\n".join(L) + "\n"


FIELDS = ["kind", "campaign_id", "ad_id", "campaign", "ad", "label"] + [
    f"{w}_{l}" for l in ("day", "week") for w in ("sessions", "checkouts", "paid", "platform_purchases", "spend")]


def main(a):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    if len(a) < 2:
        raise SystemExit(__doc__)
    if a[0] == "files":
        return cmd_files(read(a[1]), a[2])
    sp = Spec(a[1])
    if a[0] == "keys":
        print(json.dumps(cmd_keys(sp, date.fromisoformat(a[2])), indent=1))
    elif a[0] == "plan":
        try:
            print(json.dumps(cmd_plan(sp, date.fromisoformat(a[2]), read(a[3])), indent=1))
        except SystemExit as e:
            print(say(e), file=sys.stderr)
            sys.exit(2)
    elif a[0] == "sent":
        print(json.dumps(cmd_sent(sp, date.fromisoformat(a[2]), read(a[3])), indent=1))
    elif a[0] == "rows":
        cmd_rows(sp, a[2], read(a[3]) if len(a) > 3 else None)
    elif a[0] == "fold":
        day, rest, dirs, accounts = date.fromisoformat(a[2]), a[3:], [], None
        for flag in ("--accounts", "--insights"):
            while flag in rest:
                i = rest.index(flag)
                if i + 1 >= len(rest):
                    raise SystemExit(f"{flag} names nothing")
                if flag == "--accounts":
                    accounts = int(rest[i + 1])
                else:
                    dirs.append(rest[i + 1])
                rest = rest[:i] + rest[i + 2:]
        insights = platform(dirs, accounts) if dirs or accounts is not None else None
        if not rest:
            raise SystemExit("fold takes the keys', the plan's and the sent marks' folders")
        rows, cost, gaps = gather(sp, day, rest)
        n = cmd_fold(sp, day, rows, insights, gaps)
        write(f"numbers-{day}.json", json.dumps(n, indent=1))
        write(f"cost-{day}.json", json.dumps(cost, indent=1))   # the next morning's PREVIOUS.json for rows
        with open(f"rows-{day}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows({k: cell(v) for k, v in x.items()} for x in n["rows"])
        held = bool(n["failed_checks"])
        stale = f"report-{day}.md" if held else f"held-report-{day}.md"
        if os.path.exists(stale):
            os.remove(stale)   # an earlier fold's file of the day is never sent in place of this one
        if held:
            write(f"held-report-{day}.md", render(n))
            print("HOLD, not to be sent: " + "; ".join(n["failed_checks"]), file=sys.stderr)
            sys.exit(3)
        write(f"report-{day}.md", render(n))
        print(render(n))
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except SystemExit as e:
        if isinstance(e.code, str) and e.code != __doc__:
            print(say(e.code), file=sys.stderr)   # a refusal can name a key or a locale read from the database
            sys.exit(1)
        raise
