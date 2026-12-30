# The reads: what is counted, on which index, and how a plan is read

What the daily report reads from the app's database and how each read is kept light: the inventory, the tables and columns it expects, what each number counts, the statements, how a query plan is read, what to do where no index serves, the rows a proof needs, the route to the live database, its first statements and each morning's reads.
The facts about D1 under load are [d1.md](/engineering/docs/cloudflare/d1.md); this page is the report's own use of them.
The numbers given as examples were measured on a made-up database of 4,670 sessions and 423 orders over a month (SQLite 3.54, 2026-12).

## The inventory

Phase 1 reads, from the checkout: the table that holds one row per visit or attempt and the columns that say where it came from; the orders table, its statuses, its two times and the column that ties an order to that row, and what the payments code writes there for each kind of product (credits and periods may leave it empty);
where a sent purchase event leaves its mark, and which locales' markets send one (a dataset id and its token set); how each time is written; whether the session's locale can be empty (`NOT NULL` in the migrations or not, the spec's `locale_nullable`), since a session with none needs keys of its own; every index on those tables;
the configuration's kind (Wrangler or typed), the database's id and the account's; the locales, from the project's configuration; the markets and their ad accounts (`META_AD_ACCOUNT_IDS`), with each account's zone read once as [report.md](report.md) "The platform's side" says; whether an admin Worker exists and whether it sends a digest.
An app the pack's skills built has the tie only where its orders point at the visit's row.

## The tables the report expects

An app the pack's skills built keeps these; another app is mapped to the same roles, and the spec holds the names.

| Role | Where the pack's skills put it | What to look for in another app |
|---|---|---|
| The session row | The table of what a visitor starts (a session, an item), with its `locale` and the columns [meta-ads-setup](/engineering/skills/meta-ads-setup/SKILL.md) adds: `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, `campaign_id`, `adset_id`, `ad_id`, `attribution_version` (1 captured, 2 opted out), and an index on `(locale, campaign_id, created_at)` | The row written at a visit's first meaningful act that keeps the landing URL's tags; an app that keeps them only on the order can report orders by ad and no sessions |
| The order row | `orders` from [stripe-payments](/engineering/skills/stripe-payments/SKILL.md): `status` (`pending`, `paid`, `refunded`, `disputed`, `expired`, `failed`), `created_at`, `paid_at`, `amount`, `discount_amount`, `refunded_amount`, `livemode`, `subject_id` (what the order unlocks: the session row's id where an order unlocks that row, empty for credits and periods, so read in the payments code what each product writes), with indexes on `(status, paid_at)` and `(subject_id)` | Two times (created, paid), a status, and a column that leads to the session row: its id, else a device or visitor id both rows carry and an index on it |
| The sent mark | A row `capi:<order id>` in `payment_events`, written after the purchase event was accepted and taken back when the send failed | Any record that the server's purchase event went out for an order; without one the report omits that line |

The orders row's `attribution` JSON holds the click ids and the request's address for the server event, not the campaign: the ad of an order is the ad of its session row.
Never select that column (hard rule 4).

Before a column is counted, read in the code how it is written: its default and any step that rewrites it.
Three that change a count: `status` leaves `paid` when an order is refunded or disputed; `discount_amount` is written at settlement, so a pending order shows none; `attribution_version` is empty on rows older than the migration that added it, which are neither captured nor opted out.

## How times are written

Read in the code that writes each time column (the data layer, the migrations' defaults) how it is written, and note its form in the spec's `timestamp_format`, one for each of the session's time, the order's creation and its payment, since two tables can write theirs differently: ISO with milliseconds and `Z`, ISO with seconds, `YYYY-MM-DD HH:MM:SS` in UTC, or Unix seconds or milliseconds.
The first live rows that carry a time confirm it, and a form other than the spec's stops the run before anything is counted.
A bound is written in exactly the stored form, because text compares character by character: a bound without milliseconds against values stored with them put the day's first instant into the day before (162 sessions counted of 163).

A day is `[midnight, next midnight)` in the business zone, each midnight converted to UTC by the zone's rules for that date, never by a fixed offset: the day the clocks change is 23 or 25 hours long.
The comparison day is seven calendar days earlier, not 168 hours (150 sessions counted of 157 for a day whose week held a clock change).
A day cut at UTC midnight counted 177 sessions where the business day held 163.
The time column is compared against the two bounds as it is; a function round it (`date(created_at)`) gives the index up.

## What each number counts

| Number | Counts | Day it belongs to |
|---|---|---|
| Sessions started | Session rows | The row's creation |
| Checkouts started | Order rows created at a price, whatever their status now | The order's creation |
| Paid orders | Orders whose status is any that a paid order can hold (`paid`, `refunded`, `disputed`) | `paid_at` |
| Platform purchases | The platform's one purchase action per ad | The platform's day ([report.md](report.md) "The platform's side") |

Left out of all three and counted apart in a note: orders of another mode than live (`livemode`), and orders completed at no charge (`discount_amount` at or above `amount`), which the pack's payment code also sends no purchase event for.
An order refunded since still counts as paid on its day, and the note says how many: `status = 'paid'` alone counted 9 of a day's 10 paid orders and 2 of another's 4.
Each count goes to the line of the order's session: its campaign and ad ids where present; else Meta's automatic parameters where they hold them (`utm_source` `fb`, `ig`, `msg` or `an` with a numeric `utm_campaign` as the campaign and `utm_content` as the ad, measurement.md "Attribution"), which the spec's `auto_sources` lists;
else its `utm_source` and `utm_campaign`; else "no tag"; a session marked opted out goes to a line of its own whatever else it holds.
A session counts when it starts, whatever its order became: the dashboard of [monitoring.md](/engineering/docs/meta-marketing-api/monitoring.md) "The second source" drops the sessions of zero-amount orders for its cost per session, which this report does not compute.

## The statements

Every statement is one `SELECT` or `WITH`, and every value it compares with (a time bound, a key, a status, an id) is a parameter, `?`, sent as "The live route" says.
The example script prints them from the spec (`keys`, `plan`, `sent`) and writes each as its request body and its statement file (`files`).
A statement is named by its kind, its day and its key written as JSON (`count:day:["en", null]`), never by a value as it is stored: a campaign id that reads `None` once took the empty key's name, and its sessions fell out of the totals with the checks passing.
Two statements of one name are refused.
The **window** runs from the comparison day less the lookback to the end of the day: every session a statement of the day reads.

1. **Keys.**
   The sessions index begins with the locale and the campaign id, so a statement must name both.
   First the locales, one seek per value: `WITH RECURSIVE k(v) AS (SELECT min(locale) FROM sessions UNION ALL SELECT (SELECT min(locale) FROM sessions WHERE locale > k.v) FROM k WHERE k.v IS NOT NULL) SELECT v FROM k WHERE v IS NOT NULL UNION ALL SELECT NULL WHERE EXISTS (SELECT 1 FROM sessions WHERE locale IS NULL)`, the last arm only where the locale can be empty;
   one the spec lacks stops the run until the user has it added.
   A session with no locale, the last row's `NULL`, makes no locale a locale of its own, read with `locale IS NULL`, which the index serves as it does a value, and written `null` in the statements' names: a locale no key named would drop its sessions from every count with the checks passing.
   Then, per locale, and per no locale where it can be empty (`campaigns:null`), every campaign id with whether it has sessions in the window:
   `WITH RECURSIVE k(v, i) AS (SELECT min(campaign_id), 1 FROM sessions WHERE locale = ? UNION ALL SELECT (SELECT min(campaign_id) FROM sessions WHERE locale = ? AND campaign_id > k.v), k.i + 1 FROM k WHERE k.v IS NOT NULL AND k.i < CAST(? AS INTEGER))
   SELECT v AS campaign, i AS walked, EXISTS (SELECT 1 FROM sessions WHERE locale = ? AND campaign_id = k.v AND created_at >= ? AND created_at < ?) AS active FROM k WHERE v IS NOT NULL`.
   The walk visits each campaign id ever stored, about three index entries each; the spec's `max_keys_walked` (10,000 by default) bounds it, and a walk that reaches it stops the run.
   The keys are the active ids, and per locale the key `campaign_id IS NULL`, where the untagged, the otherwise tagged and the opted out live.
   The platform's list of campaigns is not the list of keys: a campaign paused weeks ago still brings sessions through the attribution cookie, which lasts 90 days ([measurement.md](/engineering/docs/meta-marketing-api/measurement.md) "Attribution"), and the platform's answer has no row for an ad that did not deliver.
   A campaign id comes from a link anyone can write, so a made-up id with sessions in the window is a key too, and an id seen only weeks before is not.
   Each key takes six statements, three on each of the two days; the spec's cap (`max_statements`, 100 by default) bounds a morning, and a plan that would pass it stops the run before the first.
2. **The second count, per key and day, sent first.**
   `SELECT count(*) AS reach, count(CASE WHEN t >= <day start> THEN 1 END) AS n FROM (SELECT created_at AS t FROM sessions WHERE locale = ? AND campaign_id = ? AND created_at >= <day start minus the lookback> AND created_at < <day end> ORDER BY created_at DESC LIMIT <max_rows_per_statement + 1>)`, which the index answers alone, newest first, no row read.
   Its n is the day's sessions, what statement 3 reads, and equals the sum of statement 3's counts for that key and day, the check of every morning; its reach is the sessions statement 4 reads, over the whole lookback.
   The day's count alone does not tell that: a campaign paused two days before had 2 sessions on the day and 1,521 in the lookback.
   A reach or an n over `max_rows_per_statement` (the limit stops the count one past it) holds back the statement that would read it.
3. **Sessions, per key and day.**
   `SELECT campaign_id, adset_id, ad_id, utm_source, utm_medium, utm_campaign, utm_content, attribution_version, count(*) FROM sessions WHERE locale = ? AND campaign_id = ? AND created_at >= ? AND created_at < ? GROUP BY 1, 2, 3, 4, 5, 6, 7, 8`; it reads the n rows.
4. **Checkouts, per key and day.**
   No index of the pack's schema begins with the order's creation time, so the day's checkouts are reached from sessions:
   `SELECT <the session's columns>, o.id, o.amount, o.discount_amount, o.created_at FROM sessions s JOIN orders o ON o.subject_id = s.id WHERE s.locale = ? AND s.campaign_id = ? AND s.created_at >= <day start minus the lookback> AND s.created_at < <day end> AND o.created_at >= <day start> AND o.created_at < <day end> AND o.livemode = ?`.
   It reads the count's reach, the key's sessions over the lookback, and a seek into orders for each: one whose reach passes the spec's `max_rows_per_statement` (100,000 by default, shown in the plan for the user's OK) is not sent.
   An order from a session older than the lookback is missed: with two days, 15 of 16 checkouts were counted, with seven all 16.
   The lookback starts at seven days; the first report sets it from the paid statement's rows, which carry both times: the smallest number of days that covers the session-to-order gap of nearly all of last week's paid orders.
   A shorter lookback moves one bound and no plan; the local count is run once more with it, and the fold notes each paid order that fell outside.
5. **Paid, once for the eight days ending with the day.**
   `SELECT o.id, o.status, o.paid_at, o.created_at, o.amount, o.discount_amount, s.created_at AS session_at, s.locale, <the session's columns> FROM orders o LEFT JOIN sessions s ON s.id = o.subject_id WHERE o.status IN (?, ?, ?) AND o.paid_at >= ? AND o.paid_at < ? AND o.livemode = ? LIMIT <max_rows_per_statement + 1>`, and an answer that reaches the limit stops the run.
   One statement serves the day, the comparison day and the seven days of the ratio; each row is put in its business day by its own `paid_at`.
   `status IN (...)` searches the index once per status; `status != 'pending'` scans the table.
6. **Sent marks.**
   `SELECT id FROM payment_events WHERE id IN (?, ...)`, the values `capi:<order id>` for the day's paid orders whose session's locale is among the spec's measured ones (`sent_events.locales`; an empty list measures none, and no mark is read), fifty to a statement.

For two locales and four campaigns that was 3 statements for the keys and 38 for a day.

## Reading a plan

`EXPLAIN QUERY PLAN <statement>` on the local database prints one line per table.

- Light: `SEARCH <table> USING INDEX <name> (<columns>)` where the parentheses hold the key columns and the time column (`locale=? AND campaign_id=? AND created_at>? AND created_at<?`), or a primary key (`id=?`).
  In a join every line must be light, by this bullet or the fourth.
- Not light, though it says `SEARCH`: parentheses that stop before the time column, outside the cases of the fourth bullet.
  `SEARCH sessions USING COVERING INDEX ... (locale=?)` for a day of one locale visited that locale's 3,755 index entries to count 135 rows; with the campaign named too, a key's day visited 60.
  Read the parentheses, not the first word.
- Not light: `SCAN <table>`, with or without `USING COVERING INDEX`; the second walks the whole index and grows with the table.
- Light though the parentheses stop before a range: a step of the key walk, `(locale>?)`, `(locale=?)` or `(locale=? AND campaign_id>?)` under a `min()`, or none at all for the first locale, which stops at the first entry (one entry read a step, measured); the `EXISTS` under the walk, and the locales read's `SEARCH ... EXISTS ... (locale=?)` on a missing locale, which stop at their first entry;
  the inner side of a join, `SEARCH o USING INDEX ... (subject_id=?)` or `SEARCH s USING INDEX sqlite_autoindex_... (id=?)`, one seek for each row of an outer side that is itself light; the paid read, `(status=? AND paid_at>? AND paid_at<?)`, one range a status; and `SCAN sqlite_master` or `SCAN d1_migrations`, the schema read and the migrations read, a row per table, index or migration.
- `SCAN k` on the recursive walk's own name is the walk reading itself, a row per key.
  `CO-ROUTINE`, `SETUP`, `RECURSIVE STEP` and `CORRELATED SCALAR SUBQUERY` name its parts, and `COMPOUND QUERY`, `LEFT-MOST SUBQUERY` and `UNION ALL` the locales read's.
  `USE TEMP B-TREE FOR GROUP BY` sorts the rows already found.
  In the second count, `SCAN (subquery-1)` reads what its `CO-ROUTINE`'s light `SEARCH` found, the limit at most; a `USE TEMP B-TREE FOR ORDER BY` there sorts the whole range before the limit, and is rewritten.

A statement that groups a key's day by the ad columns reads each of the day's rows, and a column added by a later migration sits after any large JSON the row held before it, so the read follows that row's overflow pages: what it costs grows with the key's day, which its count gives before it is sent.

## When no index serves

| What the plan shows | Do | Why |
|---|---|---|
| The sessions index begins with other columns than the day | Name those columns in every statement and list their values first, as "Keys" does | Works on the schema as it is |
| No index leads from the day to the orders created on it | Reach them from the day's sessions, with a lookback | The same |
| No column ties an order to a session, or no index on it | Report paid orders in total and by the order's own columns, say that orders by ad are missing, and propose the index or the column | A join without an index scans one table per row of the other |
| The reads above are too many: more statements than the spec's cap, a key walk that reaches `max_keys_walked`, or a checkouts statement over `max_rows_per_statement` | Propose a migration to whoever keeps the code: an index that begins with the time column, `sessions(created_at)` and `orders(created_at)` | With both, a day's sessions and a day's orders are one `SEARCH` each, no key is listed and no checkout is missed; an index is written on every insert, so it is the owner's choice |

A proposal names the statement, its plan today and its plan with the index, both from the local database.
Until it is deployed the report runs the first rows of this table.

## Rows the proof needs

Made-up rows over at least three weeks, written in the stored time form, with: a session at the first instant of the day and one at the last instant of the day before; a session on the day whose order is paid after midnight, and one from the day before whose order is created and paid on the day; a session older than the lookback that pays on the day;
sessions with no tag, with tags and no ids, with Meta's automatic parameters and no ids, with ids that the platform's fixture does not name, with a campaign id that reads `None`, with ids seen only weeks before the window, with no locale where the column allows it, with a tag value carrying chat markup (`<!channel>`, `|`, `*`), with campaign ids carrying a shell's and SQL's quoting (`$(…)`,
a backtick, `'`, `"`, a backslash) and a formula (`=…`), and opted out; a paid order refunded since and one disputed, a partial refund, a zero-amount order, an order of the other mode, pending, expired and failed orders;
an ad with sessions and no sale on the day; a campaign stopped two days before the day, whose lookback holds far more sessions than its day; a day on which the zone's clocks change; a content column of several kilobytes on the session rows.
The platform's side is a file in the shape of its answer, never a call.
On the local database a statement runs from its `.sql` file (`sqlite3 -json <database> < <n>.sql`) and its answer is saved as `<n>.out.json` in a CLI's shape, `[{"results": <the rows, [] where sqlite3 prints nothing>}]`, which the script's `rows` and `fold` read;
the migrations read needs the bookkeeping table (`d1_migrations`: `id`, `name`, `applied_at`), made by hand with the files' names, since `sqlite3` keeps none.
A shell with no `sqlite3` builds the database, prints each plan and writes each answer in that shape with Node's own SQLite ([d1.md](/engineering/docs/cloudflare/d1.md) "A shell without sqlite3 or jq, and Git for Windows").

## The live route

The token: a user token, made on the token page of [tokens.md](/engineering/docs/cloudflare/tokens.md) as a custom token, not from its template (Create Custom Token: Account, D1, Read, and the account under Account Resources;
this path not checked by the skill), verified with `GET /user/tokens/verify`, its header on curl's standard input as the query endpoint's below (`printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < .cf-read-token)" | curl -s https://api.cloudflare.com/client/v4/user/tokens/verify -H @-`), which answers `active`;
an account token (`cfat_`) is verified at `/accounts/<account id>/tokens/verify` instead.
It is set on each call alone, so that neither an exported deploy token nor a CLI's saved login is used (both CLIs read `CLOUDFLARE_API_TOKEN` before any login, tokens.md "Verify and use").
The account and database ids come from the spec and are checked as ids (hexadecimal and hyphens) before they go into a URL.

One statement a call, sent from its numbered file; files are named by number, never by a key.
The run folder the spec names holds them: made private once (`mkdir -m 700 <run folder>`; on Git for Windows, where that command exits 1, as d1.md "A shell without sqlite3 or jq, and Git for Windows" says), with a new folder in it for each read, since `files` refuses one that holds answers.
What a command logs stays there too: Wrangler writes its debug log, the `--json` answers in it, to a folder of its own and keeps it 30 days unless `WRANGLER_WRITE_LOGS=false` (from 4.91; an older Wrangler keeps it without end and knows only `WRANGLER_LOG_PATH`, from 3.17, which puts it where it names;
changelog, checked 2026-12), and npm logs each `npx` command line, values and all, under `~/.npm/_logs` (both checked 2026-12), so every `npx` line carries `WRANGLER_WRITE_LOGS=false WRANGLER_LOG_PATH=<run folder> npm_config_logs_dir=<run folder>`; never `npm_config_logs_max=0`, which deletes the user's own npm logs.
The routes, the first the default, a CLI where curl is missing or the endpoint refuses the token:

- The query endpoint: the body `{"sql": "...", "params": ["...", ...]}`, written to a file by a program (the script's `files`, else `JSON.stringify` in Node.js), never typed on a command line, and sent as it is, the token's header on curl's standard input, where no other account of the machine lists it:
  `printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < .cf-read-token)" | curl -s -X POST "https://api.cloudflare.com/client/v4/accounts/<account id>/d1/database/<database id>/query" -H @- -H "Content-Type: application/json" --data-binary @<dir>/<n>.json -o <dir>/<n>.out.json`.
  The reference lists D1 Read among the permissions it accepts and types `params` as strings (checked 2026-12): a number goes as its text, which SQLite compares by the column's affinity, and a time stored as a number is compared with `CAST(? AS INTEGER)`, as the walk's bound is.
- A Wrangler project: `WRANGLER_WRITE_LOGS=false WRANGLER_LOG_PATH=<run folder> npm_config_logs_dir=<run folder> CLOUDFLARE_API_TOKEN=$(tr -d '\r\n ' < .cf-read-token) npx wrangler d1 execute <name> --remote --json --command "$(cat <dir>/<n>.sql)" > <dir>/<n>.out.json`, with `CLOUDFLARE_ACCOUNT_ID` set where the configuration has no `account_id`.
  The `.sql` file holds the same statement with its values written in as SQL literals, each `'` doubled; the shell does not read again what `$(cat …)` returns, so a value in it stays text.
- A typed project (`cloudflare.config.ts`): the same, its four variables included, with `npx cf d1 query <database id> --sql "$(cat <dir>/<n>.sql)"`, the id and never a name; statements joined by semicolons there run as one batch ([automation.md](/engineering/docs/cloudflare/automation.md) "A database" row), so each file holds one.

Whether D1 refuses a write under a D1 Read token, the reference does not say (checked 2026-12): the report sends only `SELECT` and `WITH`, and never tries a write on the live database to find out.

## The first live statements

A local plan shows that an index can serve a statement; the live planner goes by its own statistics, and the live database may lack a migration the checkout has.
First read the live indexes on the spec's tables, `SELECT name, tbl_name, sql FROM sqlite_master WHERE type = 'index' AND tbl_name IN (?, ?, ?)` (D1 serves `sqlite_master`, SQL statements page, checked 2026-12), and the migrations it has applied, `SELECT name FROM d1_migrations ORDER BY id` (Wrangler's bookkeeping table, which `cf` shares;
a Wrangler file's `migrations_table` renames it and its `migrations_dir` the folder, and the spec keeps both); the script's `keys` prints both first, the migrations before the indexes, into the keys' folder.
Compare them with the spec's `proven`: its `indexes` are every index of the three tables with its `sql`, the rows of the proof's own `indexes` statement on the local database, written into the spec before the proof's fold; its `migrations` the files the proof was built from, each by its name as `d1_migrations` lists it (`0001_init.sql`, no folder).
An index added, missing or changed (its `sql` compared with the spacing collapsed) stops the run, and the script's `rows` prints it as `STOP`; the proof is then built again from the migrations the live list names, and so it is where that list differs from the spec's.

Then send one statement of each shape, a key's count before its other two, and read the cost D1 returns with the rows: `meta.rows_read` and `meta.duration` in the endpoint's answer (API reference, checked 2026-12), and in a CLI's JSON as it prints it, which no run of this skill has read, so go by the answer's own field names.
Each should read about: a walk, three entries a key; a count, its reach; sessions, its count's n; checkouts, its count's reach and a seek for each; paid, two a paid order of the eight days (the order and its session); sent marks, one an id.
Near that: go on, one statement at a time, a second or so apart.
Far over it (four times and a thousand rows): stop.
The script's `rows`, run after each answer, makes this check and prints `STOP`.
`fold` keeps each statement's rows read as `cost-<day>.json` beside the day's numbers, and the next morning's `rows` takes it as `PREVIOUS.json`.

## Each morning's reads

1. Where the host takes one wake at a time, set the next morning's first.
   Send the keys' first statement, the migrations the live database lists, and compare them with the spec's list; where they differ, the proof runs again first, on the files the live list names, read without touching the user's working tree:
   `git fetch`, then, at the repository's root, `git ls-tree -r -z --name-only origin/<branch> -- <the spec's migrations_dir>` (NUL-separated, so that a name that is not plain ASCII comes unquoted, split on NUL by the program that compares), and `git show "origin/<branch>:<path>"` for each path of that list whose part after `<migrations_dir>/` a live name equals (the file name in a flat folder;
   a nested layout such as `<dir>/*/migration.sql` is checked against what Wrangler writes into `d1_migrations` at the first live run).
   The paths come from git alone: a live name is text the database holds and never goes on a command line, and one that names no file of that list stops the run.
2. Read the live indexes and the locales; then the keys.
   A locale the spec lacks, an index added, missing or changed against the spec's `proven.indexes`, or a walk that reaches `max_keys_walked`, stops the run, and so do more statements than `max_statements`, before the first.
3. Send the statements one at a time with the pause, each answer saved as it came and checked before the next (`rows`).
   Stop and tell the user, before the next statement, when one reads far over what it should, or ten times what it read the morning before and over a thousand rows, and before a sessions or checkouts statement whose count (n, reach) says it would read over `max_rows_per_statement`.
   A read run once more, after an overload, is written into new folders.
4. A run that stops sends the readers one line that today's numbers wait, and the user what stopped it with its counts, as the script printed it (its `STOP`, `FAILED`, `HOLD` and refusal lines are cleaned of chat markup, since a key is text from a link; a line written by hand passes report.md's filter too) and, where reads are too many, the index proposal of "When no index serves".

## What the first live run confirms

The route accepts the read token; the names of the cost fields (`rows_read`, `duration`) in a CLI's answer; the parameters, sent as text, against the live columns; the schema and migrations read, and the names `d1_migrations` holds against the files of `migrations_dir`; each shape's first statement reading what it should;
insights rows with `date_start` and `actions`, `action_report_time`, the window and the `filtering` on `ad.effective_status` with every status accepted, an ad archived or deleted since it delivered among the rows; the live indexes' `sql` equal to the local proof's; the message and file in the chat as shown, tags escaped; the wake at the hour.
