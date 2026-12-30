# Lookups: the map, the reads, and the ads

How one customer's records are read from a live app's database without the app's other customers feeling it: the route a read takes, how a value reaches a command and where the tools' logs go, where its secrets are kept, the map of the app, the statements that find the person and what they did, the pace, the times, and the ad ids turned into names and copy.
The facts about D1 under load are [d1.md](/engineering/docs/cloudflare/d1.md) "Reads on a live database"; this page is the lookup's own use of them.
The table and column names are those the pack's app skills leave, or made up; the map gives another app's.

## The read route

| The app's database | Read with | Plan read with |
|---|---|---|
| Cloudflare D1 | D1's query endpoint, `POST /accounts/<account id>/d1/database/<database id>/query`, by curl with the body "Values, files and logs" below makes, each value a parameter. A statement that holds no value of the case (the schema read of "The map") also by `npx wrangler d1 execute <database name> --remote --json --command "<statement>" > rows-<n>.json`, run in the case folder with that section's environment | `EXPLAIN QUERY PLAN` on a local SQLite database built from the migrations, or from the schema read below |
| Another SQL database | A read-only role, or a read replica, that the app's keeper gives, through the database's own client | The database's `EXPLAIN` without running the statement (never `EXPLAIN ANALYZE`, which runs it) |
| No database access | The operator's admin screens (a search by address, the order, the usage record), read by the operator or by the agent where it is signed in | None; what the screens do not show is said to be missing |

For D1 the token is the read token of "The secrets" below, and the account id is read from the Wrangler configuration, `cloudflare.config.ts` or `DEPLOY.md`.
The endpoint takes the database's id: `database_id` or `id` in the configuration, else the `uuid` that `GET /accounts/<account id>/d1/database?name=<database name>` answers.
Wrangler takes the database's name, with `CLOUDFLARE_ACCOUNT_ID` set so that it asks the token for nothing more; where it still does, use the endpoint.
Without a checkout, the database's name and the account are asked of the operator with the access.

The two answers differ in shape: the endpoint's is `{result: [{results, success, meta}], success, errors}`, and Wrangler's `--json` is the list inside it, `[{results, success, meta}]`.
A path into the rows or the `meta` starts `.result[0]` on the first and `.[0]` on the second.

## Values, files and logs

A value the case reads (the customer's address or words, a row's field, a stored object's key, an id in a service's answer) is never typed onto a shell line or into a URL, nor substituted into the arguments of a program the shell starts (`curl … "$(cat value.txt)"`).
Inside double quotes the shell expands `$(…)`, backquotes and `"`, which a valid address may hold, and a row holds what whoever made it typed: an ad column holds what a landing URL carried.
A program's arguments, besides, are listed with its process to every account of the machine while it runs (`ps`).
The value is written to a file in the case folder (a statement or a value with a file tool; a field of a saved answer with `jq -j '<path>' <answer>.json > <field>.txt`, which adds no line break), and the program that needs it, run in the case folder, reads the file itself:

- Into a D1 statement, as a parameter of its query endpoint and never as a literal.
  The statement file holds a `?` for each value, and jq makes the body from the files: `jq -n --rawfile sql statement.sql --rawfile v value.txt '{sql: $sql, params: [$v | sub("[\r\n]+\\z"; "")]}' > body.json`, a second value as `--rawfile w <file>` and `[$v, $w | sub(…)]`, in the statement's order, and a statement with no value as `jq -n --rawfile sql statement.sql '{sql: $sql}' > body.json`.
  `--rawfile` reads the file itself, where `--arg v "$(cat value.txt)"` would put the value among jq's arguments; the `sub` drops the line break a file tool leaves at the end.
  The body is sent by `printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < <secrets>/.cf-read-token)" | curl -s https://api.cloudflare.com/client/v4/accounts/<account id>/d1/database/<database id>/query -H "Content-Type: application/json" --data-binary @body.json -H @- > rows-<n>.json`, the token's header on curl's standard input ("The secrets").
  A parameter is text, as the endpoint's reference types `params` (read 2026-12): SQLite compares it as a number in a column declared with a number type and still searches its index, and finds no number in a column declared with no type, where `? + 0` in the statement does (SQLite 3.54, 2026-12).
- Never to Wrangler: its `d1 execute` takes a statement only as `--command`, on its command line, or as `--file`, which with `--remote` goes through D1's import and holds the database while it runs (Wrangler 4.176, its help and its source, read 2026-12).
  It serves a statement that holds no value, typed as it is.
- Into another database's statement, by its client's own way of binding a value from a file, read in its documentation on the day; the statement reaches the client as a file or on its standard input, never as an argument.
- Into a query string, by curl's `--data-urlencode "<name>@<file>"`, from a file with no line break at its end, which curl would send as `%0A` and match nothing with (seen 2026-12): `tr -d '\r\n' < value.txt > <name>.txt` before the call, with `<name>@<name>.txt`, makes sure.
  Curl's standard input is kept for the token's header ("The secrets").
- Into a URL's path, by a file of curl's options that holds the URL: `printf 'url = "<the URL, with %s where the value goes>"\n' "$(cat <field>.txt)" > <name>.curl`, then `curl -K <name>.curl` in place of the URL.
  `printf` is the shell's own (bash and zsh) and starts no program, so no process's arguments hold the value.
  Only a value that passed its check goes into a path:
  - An id, where it is digits alone: `jq -Rse 'sub("[\r\n]+\\z"; "") | test("\\A[0-9]+\\z")' id.txt` answers `true`.
  - An R2 key ([changes.md](changes.md) "The plan"), where `jq -Rse 'sub("[\r\n]+\\z"; "") | test("\\A[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*\\z") and (contains("..") | not) and (test("(^|/)\\.{1,2}(/|$)") | not)' key.txt` answers `true`:
    the key goes into the path as it is, and curl drops a `.` or `..` segment from a path and reads what follows a `?` as a query, so another key can reach another object (against a local server, 2026-12: `uploads/a?b.png` asked for `uploads/a`, and `uploads/./a.png` for `uploads/a.png`); a key that fails is named for the operator to look for at the dashboard.
  - A KV key, percent-encoded, `"$(jq -Rsj 'sub("[\r\n]+\\z"; "") | @uri' key.txt)"` in place of the `"$(cat …)"`, but never one that is `.` or `..` (`jq -Rse 'sub("[\r\n]+\\z"; "") | . == "." or . == ".."' key.txt` answers `true`), which the encoding leaves as it is and curl turns into the namespace's own path: it is named for the operator instead.

The app's own configuration ids (its account, its database's name and id, a bucket, a KV namespace), read from its configuration or given by the operator, are typed onto the line as they are.
A value that fails a check is reported as it is and sent nowhere.
These lines were run in zsh and bash on values holding `$(…)`, backquotes, quotes and a line break, against a local server, the process list read while each ran (2026-12).

Every tool a case runs keeps its log in the case folder or writes none, since a log elsewhere is a copy the close would miss:

- Wrangler writes all it prints, the rows of `--json` included, to a `wrangler-*.log` in the `logs` of its global configuration folder (`~/.wrangler/logs` where `~/.wrangler` exists,
  else `~/Library/Preferences/.wrangler/logs` on macOS and `~/.config/.wrangler/logs` on Linux) from Wrangler 3.17.1 on (the project's `.wrangler` folder in 3.17.0), and keeps it 30 days from 4.91.0 (an older one keeps it for good).
  `WRANGLER_WRITE_LOGS=false` stops it from 4.91.0 on, and an older one ignores it without a word; `npx wrangler` runs a Wrangler installed globally, whatever its version, rather than the latest (seen 2026-12).
  `WRANGLER_LOG_PATH=<case folder>`, read since 3.17.0, when the log began, puts it into the case folder, which the close removes (Wrangler's changelog and its source of 4.20 and 4.175, read 2026-12).
  A shell where these cannot be set takes the query endpoint, which writes no Wrangler log at all: its call is curl's.
- npm, which `npx` runs, writes each command line whole, the statement included, to a debug log in `~/.npm/_logs` and keeps the last ten; `npm_config_logs_dir=<case folder>` writes it into the case folder instead (seen 2026-12).
  Never `npm_config_logs_max=0`, which also deletes the person's other npm logs.
- curl and jq keep none.

So a Wrangler command of a case is `WRANGLER_WRITE_LOGS=false WRANGLER_LOG_PATH=<case folder> npm_config_logs_dir=<case folder> CLOUDFLARE_ACCOUNT_ID=<account id> CLOUDFLARE_API_TOKEN=$(tr -d '\r\n ' < <secrets>/<token file>) npx wrangler …`, run in the case folder, its answer saved there.

A shell with no `jq` or no `sqlite3` (the bash of Git for Windows has neither) takes Node.js for them: the plan and the request body as [d1.md](/engineering/docs/cloudflare/d1.md) "A shell without sqlite3 or jq, and Git for Windows" gives them, both made so on Node 26 (checked 2026-12),
and every other jq line of this skill, [changes.md](changes.md)'s too, as a Node script that reads the same files or the same standard input and prints or writes what the line does, saving only the fields the jq line keeps, no value among its arguments (untried).
On Git for Windows the skill's `mkdir -p -m 700` exits 1 with its folder made (a fork's report, 2026-12).
That section says what is private there, and by which name a folder is given to a file tool or a script.

## The secrets

Every secret of this skill is kept in one folder per app and nowhere else: `~/.config/sql-customer-lookup-reply/<app>/`, written `<secrets>` in the lines below.
It is made before the first secret is asked for, with `mkdir -p -m 700`, and checked with `git -C <secrets> rev-parse`: where it exits 0, the folder is inside a repository, and it goes into that repository's `.gitignore` before anything is saved in it.
Never the case folder, which is removed at the close, and never an app's checkout.
The one exception is the app's own read token of the ads, read where the app keeps it ("Ad ids to names and copy").
Each secret is one line in a file of its own there, saved by the person or given to the agent, who writes it there at once and never repeats it:

| File | What it may do | How it is made |
|---|---|---|
| `.cf-read-token` | Read the D1 databases of the app's account | Steps 1 to 4 of [tokens.md](/engineering/docs/cloudflare/tokens.md) "The steps the user takes" with no template and one row, Account, D1, Read, on the app's account |
| `.cf-check-token` | Read the R2 or KV objects a change plan lists, for that check alone | Steps 1 to 4 with one row, Account, Workers R2 Storage, Read, or Account, Workers KV Storage, Read, on the app's account, made only once a change plan lists objects in that store ([changes.md](changes.md)); deleted by the person at the token page when the case closes, and its file removed |
| `.cf-write-token` | Write them, for a change alone | Steps 1 to 4 with one row, Account, D1, Edit, on the app's account, and no other; deleted by the person at the token page when the step ends, and its file removed |
| `.stripe-read-key` | Read Checkout Sessions, and the attempts at a payment where a case needs them | A restricted key the operator creates at Stripe's dashboard with Checkout Sessions Read alone, for a guest's order; with Payment Intents Read and Charges Read too, for "A payment with no address, or one the app does not show" (the live runs read these lists with another key, so neither set is tried) |
| `.meta-read-token` | Read the ads (`ads_read`) | As "Ad ids to names and copy" says, where the app's local secrets file does not hold one |

Step 5 there saves a token as `.cf-token` in the app's folder; these are saved instead as `<secrets>/<file>` of this table, never as `.cf-token`, which is the app's deploy token and would be overwritten.
A token goes from its file into the request: `CLOUDFLARE_API_TOKEN=$(tr -d '\r\n ' < <secrets>/.cf-read-token)` in the command's environment, or the header on curl's standard input, `printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < <secrets>/<file>)" | curl -H @- …`, never on curl's command line, where any account of the machine lists it with its processes (`ps`, zsh and bash, 2026-12).
An app's `.cf-token` is its deploy token, which can write, and is never used here; nor is the admin token of the ads (`.meta-token`), which can change the person's campaigns.

## The map

From a checkout: the migrations, applied in order, give the tables, the columns and the indexes.
The code that writes each role gives what a value means: how an address is written (lowercased at sign-in, as typed at checkout), the form and zone of each time, each status and flag, a column's default and any later step that rewrites it ([d1.md](/engineering/docs/cloudflare/d1.md) "Before a pattern in stored rows is reported").
Without a checkout, `SELECT type, name, tbl_name, sql FROM sqlite_master` on D1 (on another database its catalog:
`information_schema` for the tables and columns, and its own view of the indexes, such as `pg_indexes` in PostgreSQL), one light read of a small table, gives the tables and indexes, and a local copy is built from it for the plans, leaving out the rows with no `sql` (the automatic indexes) and those named `sqlite_…`, which SQLite refuses to create ("object name reserved for internal use");
the meanings are asked of whoever keeps the code, and the report says which were not read from it.

| Role | In an app the pack's skills built | What to find in another app |
|---|---|---|
| Member | `members` from cloudflare-new-app: `id`, `email` unique (so indexed), the sign-in provider; a provider that gives no address (Kakao's basic consent, LINE without that permission) leaves a made-up one, `<id>@<provider>.local` | The account, its address and its index, and what is stored where a sign-in gave no address |
| Order | `orders` from stripe-payments: `member_id` (indexed, empty for a guest), `device_id` (the guest's cookie), `buyer_email` (not indexed), `subject_id` (indexed; the usage record), `payment_key` (indexed; the PaymentIntent id), `product_id`, `product_name`, `amount` (the price in whole units), `discount_amount` (kept apart), `currency`, `status`, `refunded_amount`, `livemode` (0 for a test order), `paid_at`; `attribution` holds click ids and the buyer's IP | The purchase, the address it was paid with, the account, the thing it was about, what was paid after a discount |
| Usage record | The row the order's `subject_id` names, with the tags and the campaign, ad set and ad ids meta-ads-setup adds | The input, the result, how they came, a lock, how far it was used |
| Message | The app's own table of what was said in a usage record, by its id and time | Who said what, and when |
| Other rows of the person | `entitlements` (what an order granted: `member_id`, `device_id`, `order_id`; indexed by owner), `subscriptions` (`member_id`, not indexed, never empty), `payment_events` (by `order_id`), the project's `credit_uses`, and any other table with a member, device or address column | Every table a deletion must reach, found in the schema by its columns, not by its name |

Each statement shape the lookups use is planned once per app and its plan kept in the map.
Light: `SEARCH <table> USING INDEX <name> (<key>=?)`, or a primary key.
Not light: `SCAN <table>`.
A statement must be written in the form its index has: on a made-up schema in the pack's shape, `WHERE lower(buyer_email) = ?` and `WHERE buyer_email = ?` both scanned `orders`, which has no index on that column;
with an index on `lower(buyer_email)` the first searched and the second, written without `lower`, still scanned; `members.email = ?` searched the unique index, and `email LIKE 'a%'` scanned (SQLite 3.54, 2026-12).
So the address is normalized as the app writes it and compared as the index holds it.

## Finding the person

1. Members by the address, exactly as the app writes it.
   Orders by the address only where an index serves it.
   Where none does, the address is not scanned for: the member's orders come by `member_id`, and a guest's order through the payment provider, then by its key.
   At Stripe's dashboard the operator searches by the address and gives the payment's id, which reads the order by `payment_key` (indexed in the pack's schema).
   Through Stripe's API, with the key of "The secrets", the list of Checkout Sessions takes the address as a filter (the call below the statements), and each session carries the order id in `client_reference_id`, and in `metadata.order_id` in an app the pack's payments skill built, read then by primary key;
   Stripe's search of charges and payments takes no address, and a guest's checkout makes no customer to search unless one is required (Stripe's API reference, read 2026-12; neither route has been tried on a live account by this skill).
   Without either, the report says that a guest's orders under that address were not looked for.
   The missing index is proposed to whoever keeps the code, as a migration of theirs.
2. The member of every order found.
   An order paid with one address and signed in with another belongs to the other address's member: read that member and their orders too.
   Where no member answers the address and the app signs some people in without one (the map says how it stores them), the member is the one an order found through the payment provider names; the report says there is no account only after that.
3. Their other account.
   Where the customer says something they bought is gone, or two accounts turn up, read both and say which holds what: a purchase made while signed in to another account was why one purchase seemed to have disappeared.
4. What they hold, where the question is about money, access or a deletion: their grants (`entitlements` by the member, on its owner index) and a subscription, by the member where an index serves it, else by `stripe_subscription_id` (unique), the id a complete session of the person carries in `subscription` or the operator reads at the dashboard.
   An active subscription goes into the report: it bills again whatever the app's rows say.

A `?` below is where a value goes, as a parameter of the query endpoint ("Values, files and logs").

```sql
SELECT id, provider, created_at FROM members WHERE email = ?;
SELECT id, member_id, subject_id, product_id, product_name, amount, discount_amount, currency, status, refunded_amount, livemode, paid_at FROM orders WHERE member_id = ?;
SELECT id, member_id, subject_id, product_id, product_name, amount, discount_amount, currency, status, refunded_amount, livemode, paid_at FROM orders WHERE id = ?;
SELECT id, member_id, subject_id, product_id, product_name, amount, discount_amount, currency, status, refunded_amount, livemode, paid_at FROM orders WHERE payment_key = ?;
```

The call to Stripe, run in the case folder, where `value.txt` holds the address:

```sh
tr -d '\r\n' < value.txt > email.txt
printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < <secrets>/.stripe-read-key)" | curl -sG https://api.stripe.com/v1/checkout/sessions -H @- --data-urlencode "customer_details[email]@email.txt" -d status=complete -d limit=100 > sessions-1.json
```

The key reaches curl on its standard input ("The secrets").
`-G` with `--data-urlencode` sends the address encoded, read from `email.txt`, which has any line break removed: written into the URL, curl stops at the brackets (exit 3), and a `+` in it would read as a space where the server decodes a query as a form does.
`status=complete` leaves out the sessions left open or expired.
While the answer's `has_more` is true, `jq -j '.data[-1].id' sessions-<n>.json > after.txt` takes the last session's id, and the same call with `--data-urlencode "starting_after@after.txt"` added reads the next page into the next `sessions-<n>.json`;
a guest's orders are said to be none only after the last page (the calls were sent to a local server, 2026-12; at Stripe, its matching of the address and the paging are not tried).

What was paid is `amount` less `discount_amount`: the pack's schema keeps the price in whole units and the discount apart, and the unit `refunded_amount` is kept in is read in the code that writes it.
An order with `livemode` 0 is a test order and is said so.

## A payment with no address, or one the app does not show

A message often holds a card's or a wallet's notice and no address.
The time and the amount are asked for where it lacks one of them, and the payment is looked for at the payment provider first; the database is read only then, by the order's key.
Never the other way round: the orders have no index on a time and an amount, so that search would scan them.

`since.txt` and `until.txt` hold the earliest and the latest moment the notice allows, in UTC (`2026-03-05T06:30:00Z`): the same moment twice where it shows the minute, the hour's or the day's two ends where it shows no more.
A "today" is the day of the mail, and a time with no zone is read in the operator's, said so in the report.
`amount.txt` holds the amount as the provider counts it: in the currency's smallest unit, whole for a currency without decimals (Stripe's API reference, read 2026-12).
A Checkout Session is created when the checkout opens, before the payment, so the window begins well before the notice:

```sh
jq -Rj 'fromdateiso8601 - 7200' since.txt > from.txt
jq -Rj 'fromdateiso8601 + 600' until.txt > to.txt
printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < <secrets>/.stripe-read-key)" | curl -sG https://api.stripe.com/v1/checkout/sessions -H @- --data-urlencode "created[gte]@from.txt" --data-urlencode "created[lte]@to.txt" -d limit=100 | jq --rawfile a amount.txt '{error, has_more, last: .data[-1].id, hits: [(.data // [])[] | select(.amount_total == ($a | gsub("[^0-9]"; "") | tonumber)) | {id, created, currency, status, payment_status, payment_intent, order: (.client_reference_id // .metadata.order_id)}]}' > window-1.json
```

- The window holds other customers' payments: jq keeps the ones of that amount, without a name or an address, and nothing else of the answer is saved or shown.
- An `error` that is not null is Stripe's, and says what is missing.
  While `has_more` is true, `jq -j .last window-<n>.json > after.txt` and the same call with `--data-urlencode "starting_after@after.txt"` read the next page.
- A live run searched so with a script (2026-12); these lines themselves, and the ones below, were run against a local server and made-up answers alone.
- With another provider, its own list of payments by time is read in its documentation on the day and filtered in the same way; without a key, the operator searches its dashboard by the time and the amount and gives the payment's id.

What the hits say:

- **One `paid` session:** its `order` is the order to read.
  Paid there and paid in the app, the case goes on as any other.
  Paid there and `pending` or missing in the app, the money reached the seller and the customer got nothing: the product's fault (a webhook missed, an order left open), and the report's first line.
  Mending that order is not a write of this skill: the app's keeper has the provider send its event again, or settles the order the app's own way; a refund is the operator's.
  Where the result is wrong too, it is corrected first: opening the order may make its paid part at once, from the same fault.
- **Two or more `paid`:** none is the customer's until something tells them apart: the minute, the product they name, or the card's last four digits or the wallet's name, which the attempts below give, joined by `payment_intent`.
  Where nothing does, the operator asks the customer; a reply about the wrong one tells a customer of another's order.
- **None `paid`, some `open` or `expired`:** the attempts below.
  A checkout opened twice leaves a session each time, so several of these may be one customer's.
- **No hit:** the window is widened once, to a day before; a customer who paid in another currency than the app's saw another amount than `amount_total`.
  Then the attempts below are read, since a payment made outside Checkout has no session: a charge there that `succeeded` reads as a paid session.
  With nothing there either, stop: "I found no payment of <amount> between <from> and <to>, <zone>.
  Could you ask them for the address they signed in or paid with, the link to their result, or the payment's number on the notice?"

The report says the order was found by its time and amount, not by the writer's address: whether the writer is the buyer is the operator's to judge.

The attempts are the same window at `/v1/payment_intents`, with the last charge of each beside it, which says by what they paid and why it failed:

```sh
printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < <secrets>/.stripe-read-key)" | curl -sG https://api.stripe.com/v1/payment_intents -H @- --data-urlencode "created[gte]@from.txt" --data-urlencode "created[lte]@to.txt" -d "expand[]=data.latest_charge" -d limit=100 | jq --rawfile a amount.txt '{error, has_more, last: .data[-1].id, hits: [(.data // [])[] | select(.amount == ($a | gsub("[^0-9]"; "") | tonumber)) | {id, created, currency, status, charge: (.latest_charge | .payment_method_details as $m | {id, created, status, failure_code, method: $m.type, last4: $m[$m.type // ""].last4})}]}' > attempts-1.json
```

- A session with no attempt is a checkout that was opened and left: it shows in the list of sessions alone.
- A charge that `failed`, from a wallet the customer opened and never approved, is written as expired about an hour after the wallet was opened (seen on a live account, 2026-12; Stripe's pages name the codes and not the hour).
  Its `created` less that hour is when the customer was at the wallet, and is what is compared with the time they give.
- "No money reached us" is said only of an attempt matched by its id: written to a file and sent as `payment_intent` to the list of sessions, it gives the session and its order.
  That order is theirs only where it, or the usage record it names, agrees with something they wrote (the product, what they entered): an expired charge of about the right time and amount may be another customer's.

## A result the customer says is wrong

Where the complaint is that the result itself is wrong, what the rows hold cannot answer it: they show what the app computed, not whether it is right.
Before any conclusion, compute it again from what the customer entered, by a source that is not the app's: a published table, another library, the rule worked by hand.
A result written by a model is checked in what can be checked: the facts and figures it was given, and whether the text agrees with them.

- Check first that the input stored is the input the customer means.
  Where their message does not say, the report gives what was stored, for the operator to ask: "The app has <what was stored>.
  Is that what they meant to enter?"
  An input the app read wrongly is the app's fault; one they mistyped is not, and a result for the right one is the operator's to grant.
- Where the two agree, the report says so with the source; where they differ, it says which is right and why, and for which other inputs the same fault would show, since every customer with one of those has it too.
- Where schools of the craft differ, name the one the app follows and whether it says so to its customers.
- Where no such source is at hand, the report says the result was not checked.

A result the operator wants mended is [changes.md](changes.md) "A corrected result"; the fault in the product is filed for whoever keeps the app.

## From the orders to what they did

```sql
SELECT id FROM <usage table> WHERE member_id = ?;
SELECT <the columns the question needs> FROM <usage table> WHERE id = ?;
SELECT count(*) FROM <message table> WHERE <usage id column> = ?;
SELECT role, content, created_at FROM <message table> WHERE <usage id column> = ? ORDER BY created_at;
```

- Gather the usage records of every order, and of the member where an index on the usage table's member column serves it, and read each by its id.
- Select the columns the question needs: what was entered, what it produced, how they came, a lock, how far it was used.
  Not a column of click ids, addresses or an IP (`orders.attribution`): no reply needs them.
  Only a corrected result reads a whole row, to keep it ([changes.md](changes.md)).
- Count a usage record's messages before reading them, and read those the question needs.
- Two orders stand side by side: what differs between them (often one field of the input) and how much of each was used (how far it was read, how many messages).

## The pace

- One statement at a time, a second or two apart.
  A statement whose own duration (`meta.duration` on D1, in milliseconds, in the endpoint's `result[0]`, seen live 2026-12) passes about two seconds, 2,000 there, ends the reading;
  the command is not timed, since the network's time is in it and Wrangler's start alone takes seconds: the report says what was found and what was not, and the statement is not tried again in another form on the live database.
- Small statements, each on one table by its key, rather than one wide join: a wide join run for an analysis once kept a live database busy until customers' requests failed.
- D1 returns what a statement cost with its rows (`meta.rows_read` and `meta.duration`, as D1's documentation names them; read the answer's own field names).
  Rows read far above the rows the key holds (the rows returned, or the number a `count(*)` returns) is a statement to stop and rewrite.

## Times

Every time is said in the operator's zone, with the zone named: the business's zone from the project's records (`DEPLOY.md`, the admin's configuration), else the ad account's, else the agent's own clock's, said so.
Each source has its own: the database's stored form (UTC with a `Z`, or a local time with none), the admin screen (one showed UTC beside a customer's mail in local time, nine hours apart), the payment provider's dashboard (the account's zone), the ad platform (the ad account's zone).

## Ad ids to names and copy

Read [access.md](/engineering/docs/meta-marketing-api/access.md) for the token, the header and the API version of the day before the first call.
The token is the employee system user's, with `ads_read` alone: where the app's local secrets file holds it (`META_ADS_ACCESS_TOKEN`, which the spend sync reads), from there;
else the person generates one on that user as access.md "The system users and their tokens" says, saved as `.meta-read-token` in the folder of "The secrets" (`.meta-read-token-<business>` where several businesses' ads may have brought the customer).
The copy on the dashboard's Worker cannot be read back.

Without a token, an app the pack's meta-ads-setup built keeps what it created in its checkout: each `scripts/meta/campaigns/*.json` has a `created` block with the ids and, per creative, the primary text, the headline and the text variants, and `docs/ads.md` "Campaigns" lists the objects.
The report quotes them as what was planned, not as what the platform showed, since an edit or a text enhancement since may differ.
Where neither is there, the report gives the ids and says the names and copy are missing.

```sh
jq -j '.result[0].results[0].<ad column>' rows-<n>.json > ad.txt
jq -Rse 'test("\\A[0-9]+\\z")' ad.txt && printf 'url = "https://graph.facebook.com/<version>/%s?fields=name,status,adset{name},campaign{name},creative{name,title,body,object_story_spec,asset_feed_spec}"\n' "$(cat ad.txt)" > ad.curl && printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < <secrets>/.meta-read-token)" | curl -sg -K ad.curl -H @- > ad-<n>.json
```

The first line reads the query endpoint's answer ("The read route").
The second writes the URL with the id into `ad.curl`, which `-K` reads, so that the id is on no command line ("Values, files and logs"); the token reaches curl on its standard input ("The secrets").
Where the token is the app's `META_ADS_ACCESS_TOKEN`, the header reads it from the app's local secrets file instead, by this part of the line, which prints nothing (zsh and bash, against a local server, 2026-12):
`printf 'Authorization: Bearer %s\n' "$(sed -n 's/^META_ADS_ACCESS_TOKEN=//p' <checkout>/.dev.vars | tr -d "\r\n \"'")" | curl … -H @-`, the app's other local secrets file in place of `.dev.vars` where it keeps them elsewhere.
Whether the file holds it is asked by `sed -n '/^META_ADS_ACCESS_TOKEN=./=' <checkout>/.dev.vars`, which prints a line number or nothing; never a command that shows the file or its line, such as `grep` or `cat`.
`-g` keeps curl from reading the braces as its own pattern: without it the line above goes out as five requests, each for the wrong fields.
The ad id comes from the database, never from the customer's message, and goes into the call only where it is digits alone, as Meta's ids are: an ad column holds what a landing URL carried, and one that holds anything else is reported as it is and not sent ("Values, files and logs").

- One ad gives its own name, its ad set's and its campaign's, and its copy: `title` and `body`, or the message and headline inside `object_story_spec` (its `link_data` or `video_data`), or, for an ad with several texts, the `bodies` and `titles` of `asset_feed_spec`.
  Quote every variant: which one the customer saw is not known.
  A claim that the result differed from the ad is answered from the copy, not from the names.
- An id that is not an ad (a campaign's or an ad set's, kept in a tag) answers an error that names a field it lacks: ask it for `name,status` alone.
- Each token sees its own business's accounts: try each token in turn.
  An id that no token can read stays an id, and the report says so.
