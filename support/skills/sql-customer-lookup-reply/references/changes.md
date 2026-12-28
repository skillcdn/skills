# Changes: a deletion or a correction the customer asked for

A change to a customer's data is apart from the lookup: it runs only where the customer asked for it, under a rule the operator set, on the operator's word, one statement at a time.
A withdrawal with deletion is the usual case; correcting an address, or moving a purchase to the account the customer now uses, goes the same way.
Putting a right result in the place of a wrong one has its own, shorter way: "A corrected result" below.

## What it reaches

Every table with a column that leads to the person, found in the schema by its columns and not only among the map's roles: a member id, a device id, an address, or the id of a row already in the change (an order's grants and payment events, a usage record's messages).
In an app the pack's skills built these are the map's roles and `entitlements`, `subscriptions`, `payment_events` and the project's `credit_uses` ([lookups.md](lookups.md) "The map"); the map lists them once they are found.

And every object the app stores for the person outside the database: a file in R2 (an upload, a generated image), a value in KV.
A column that names one (a key, a URL of the app's bucket) leads to it, and the code that writes it says the key's form, so that an object no row names (a key made from a usage record's id) is found too; without a checkout, the key forms are asked of whoever keeps the code.
The map lists each store, its key forms and its jurisdiction where the binding has one.
The agent does not delete these objects: the plan checks and lists them, and the operator deletes them at the dashboard ("The plan").

Whose rows they are: the plan names each account it reaches, by its sign-in provider and the day it was made, and how it is tied to the requester: signed in with the address the request came from;
tied only by an order paid with that address, or by the payment provider naming it (lookups.md "Finding the person" 2); or, for a guest's rows, by a device id one of their orders carries, which another person on the same device also leaves.
The first is the requester's own; any other goes into the plan only on the operator's word, asked with the plan.
A row reached through another row's id, such as a usage record through an order's `subject_id` (a shared item, or someone else's result they paid for), goes into the plan only where its own member or device column is the requester's; otherwise it is a line for the operator.
A row with no such column, such as a usage record's messages, goes with the row it hangs on.

## The rule comes first

The change follows the operator's rule for its kind: their privacy policy, a rule kept with the lookup map from an earlier case, the erasure rule the app's own documents state (`docs/orders.md` in an app the pack's new-app skill built to take orders), put to the operator to confirm, or their word now.
With none, ask for it in one message before any plan, naming every table and store above: "There is no rule yet for <the kind of change>.
For each of these, should I delete it, keep it and cut its link to the person, or keep it as it is? <Each table, with what it holds; each store, with the files it keeps for them.> How long are payment records kept, and under which law?
Should their address go on your marketing opt-out list, which keeps it so that no campaign reaches them?
Are there copies at other services to remove, such as the payment provider's customer record or a mailing list, which you remove there?
How is the person who asked confirmed as the holder of the address: is it enough that the request came from it and the reply goes to it, or is more needed, such as a sign-in to the account?"
The rule, once given, is kept with the map; it holds no customer's data.
The plan says how this requester was confirmed under it.

## What a deletion keeps

- Payment records (the orders, the payment events) are kept for the period the law of the seller's country sets for transactions; the rule names the law and the period.
  They stay, and their link to the account is cut: the member id emptied, the rest of the row as the rule says.
  A kept row's own personal columns are named in the rule's question one by one, in the pack's schema the order's `buyer_email` and its `attribution` (the buyer's IP, browser and click ids): a row kept with them still names the person.
  Where the app moves rows to an account at sign-in by a device id or an address (the guest path the pack's new-app skill builds), the device id of a kept row is emptied too, and the rule says whether its address stays, since a later sign-in with that address may claim the row again.
- A subscription that is still active bills again whatever the app's rows say: the plan waits until the operator has cancelled it at the payment provider, which is theirs to do.
  Its row cannot be unlinked where `member_id` may not be empty (`subscriptions` in the pack's schema): the rule deletes it or keeps it as it is.
  There `member_id` has no index, so the person's rows are not counted by it: they are read, deleted and counted again by `stripe_subscription_id` (unique), the ids the person's complete Checkout Sessions carry in `subscription` (lookups.md "Finding the person") or the operator reads at the dashboard.
  A row the payment provider does not name is not scanned for, and the record says so.
- The address goes on the marketing opt-out list only where the rule says so.
  The app's own unsubscribe table is a line of the plan, counted first by the address as the table keeps it (`SELECT count(*) FROM <table> WHERE <address column> = ?`, by a key as the other lines): where it is there already, the line says already listed and nothing is run; else the line is its `INSERT`, counted as 1.
  A mail service's suppression list is the operator's to add the address to, at the service's dashboard: the plan and the change record list it as they list the stored objects, and the agent writes nothing to the service.
  The opt-out table itself is never among the tables deleted or unlinked: the person's row there stays as the listing.
  Where the rule asks for it and the app keeps no such list and sends through no mail service, the record says so.

## The plan

Before the counts, read in the schema (on D1 the `sql` of `sqlite_master`) every `REFERENCES` clause on the tables of the plan, with an `ON DELETE` or `ON UPDATE` action or none, and every trigger.
What an action or a trigger would change is a line of its own, counted like the others: the database reports only the rows a statement changed itself, and SQLite's count of changes leaves out the rows a foreign key action or a trigger changed (on a made-up schema, deleting a member reported 1 change while its cascade removed 3 orders; SQLite 3.54, 2026-12).
D1 enforces foreign keys by default (D1's documentation, read 2026-12), so a reference with no action makes the delete of the row it points at fail while a row still points there (on a made-up schema, an order's `subject_id` declared to reference the usage record: the usage record's delete failed with "FOREIGN KEY constraint failed" after the order had been unlinked; SQLite 3.54, 2026-12).
Where an action or a trigger reaches a kept table, such as a cascade from the member into the orders, or where a kept row references a row the plan deletes and the rule does not empty that column, the plan stops there and says so: what to do about it is the operator's, and nothing is run around it, such as foreign keys turned off.

Then one line per statement, in this order: the kept rows unlinked first, with every column the rule empties; then the rows that hang on the person, each deleted before any row it names, by the references declared and by the columns that hold another row's id where none is declared, so that a stop half-way leaves no row pointing at one that is gone (in the pack's schema:
messages, then `entitlements`, whose `subject_id` names a usage record, then the usage records, then the member); then the opt-out into the app's own table, where the rule has one.
Each line carries what it will change, counted now: the rows with `SELECT count(*)` and the same `WHERE`, read as light as [lookups.md](lookups.md) says, each `WHERE` by a key as the reads are.
A delete or an unlink by a row's id carries the person's own column too, where the table has one (`WHERE id = ? AND member_id = ?`), so that a wrong id changes nothing.
Each delete's own plan is read as well, on the local copy with `PRAGMA foreign_keys = ON`: for the row it deletes, the database looks through every table that references it, and where the referencing column has no index the plan shows a `SCAN` of that table (SQLite 3.54, 2026-12; on a live app one such delete read a whole table and took a third of a second).
The scan is repeated for each row deleted, so such a line, counted like the others, says how many rows it deletes and about how large the scanned table is, and the operator says when it runs: now where that is little, else at a quiet hour or after the app's keeper has added the index.
Below the statements, the stored objects by store and key, each marked found or not found as the last paragraph of this section says, for the operator to delete at the dashboard once the statements have run, and a mail service's suppression list the rule names, for the operator to add the address to there.
The plan is the phase's checkpoint, with each account it reaches and its tie ("What it reaches"), how the requester was confirmed, what is kept and why, and nothing is written before the operator says yes to it.

A table where no index reaches the person's rows, neither by the person's columns nor by the id of a row already in the plan, is a line of its own marked not reachable by a key, with no count and nothing run on it:
in the pack's schema `entitlements` by `order_id` and a usage table by a device id no index holds (an order's own grant is read by its primary key, `ent_<order id>`, and a guest's grants on the owner index as `member_id IS NULL AND device_id = ?`; SQLite 3.54, 2026-12).
The operator decides each such line: a scan at a quiet hour they choose, counted by the same `WHERE` first; an index the app's keeper adds first; or the rows left, said in the record.
`subscriptions`, whose `member_id` no index holds, goes by the payment provider's ids ("What a deletion keeps").

Each stored object is asked for before the plan is shown, with the check token (lookups.md "The secrets"), so that the long-lived read token never reads the account's files.
The request is the one Wrangler's own `get` makes (its source, read 2026-12), sent by curl, since Wrangler takes a key only on its command line: the key is checked and its URL written to `object.curl` as lookups.md "Values, files and logs" says, then `printf 'Authorization: Bearer %s\n' "$(tr -d '\r\n ' < <secrets>/.cf-check-token)" | curl -s -K object.curl -H @- -o /dev/null -w '%{http_code}\n'`.
In R2 the URL is `https://api.cloudflare.com/client/v4/accounts/<account id>/r2/buckets/<bucket>/objects/<key>`, and the call adds `-H "cf-r2-jurisdiction: <jurisdiction>"` where the binding has one; in KV it is `https://api.cloudflare.com/client/v4/accounts/<account id>/storage/kv/namespaces/<namespace id>/values/<key, percent-encoded>`.
Found where it prints 200; not found at 404, which in R2 a wrong bucket or a missing jurisdiction answers too (run against a local server, where Wrangler 4.176 sent the same two requests, 2026-12; neither on R2 or KV).
The object goes to `/dev/null`, never into a file.
A key not found is listed as not found and never said to be deleted; any other status, such as an authentication error's, lists it as unknown, with the status; a key that fails its check is listed for the operator to look for.
Another store is asked for by its own commands, read on the day, its values passed from files in the same way.

## A corrected result

Where the result the app gave was wrong, by a fault of the app's or an input the customer mistyped, and the operator grants a right one, the customer's page is mended without ever standing empty.
No rule is asked for, only the operator's yes to this one row.

1. **Made outside the live system**, into a file of the case folder, in the exact shape the old one has: by hand from the source that proved the old one wrong (lookups.md "A result the customer says is wrong"), or by a local copy of the app with the fault mended there first and its local database in the case folder.
   A model's call that costs is estimated and asked first.
   Never by deleting the old one so that the app makes it again: the customer's page is empty until it does, and for good where it fails.
2. **Checked there:** against that source (with none, the stop says "on your word, not checked" in its place), and, where there is a local copy, on its page, in the customer's language, beside the old one.
3. **The old one kept:** the whole row as it was, in a file, and each value the write replaces in a file of its own (`jq -j`).
   They are kept until the customer is content or a day the operator names (two weeks in the one live run), and past the close they move to a folder of their own, `mkdir -p -m 700`, outside any repository and any temporary folder, which a system clears by itself.
   The same statement with the values exchanged puts the old one back, with write access asked for again.
4. **Then stop**, with whichever of the three answers is still open: "This replaces <what> on the customer's page: <old, in short> becomes <new, in short>, checked against <source>.
   One row, and I keep the old one until <the day>, in a private folder on this machine, to put it back if needed.
   OK?"
5. **Swapped in one guarded write**, by "Running it" below: `UPDATE <usage table> SET <result column> = ? WHERE id = ? AND <result column> = ?`, its body made with the old value to the letter, only the other two losing a last line break:
   `jq -n --rawfile sql swap.sql --rawfile n new.txt --rawfile i id.txt --rawfile o old.txt '{sql: $sql, params: [($n | sub("[\r\n]+\\z"; "")), ($i | sub("[\r\n]+\\z"; "")), $o]}' > body.json`.
   An old value that is NULL is `IS NULL` in the statement, with no parameter.
   Where the input was wrong too, input and result change in the one statement, each with its old value in the `WHERE`; a column that says the row is being made at this moment goes there too, with the value it has at rest.
   1 changed row is right; 0 is a row that is no longer the one read: read it again, and ask again.
6. **Read again** by its id: the new value stands and every other column is as in the kept row.
   The operator looks at the page, by its link or the admin's view of it in the direct message, before the reply says it is mended.

A result that lies in several rows, or in a stored object, is not swapped so: whoever keeps the code says how the app makes one again.

## Running it

- Write access for this step alone, asked for with the yes: "To run it I need a D1 Edit token for this step, which you delete afterwards; or I give you the statements in a file to paste into the database's console at the dashboard."
  The token is `.cf-write-token` of lookups.md "The secrets".
  A statement the operator runs has its values written in by jq, each as `"\u0027" + ($n | gsub("\u0027"; "\u0027\u0027")) + "\u0027"`, SQL's quoted text, and the operator is asked for the number of changed rows the console shows.
- For a deletion or a correction, the person's rows are counted again, table by table and by the person's key, just before the first statement or before the file is handed over: where a count is not the plan's (the person bought or wrote something in between), nothing is run and the plan is made and shown again.
- One statement at a time, by the route of lookups.md "The read route" with the write token (on D1 its header, at the query endpoint), each statement and its values from their files as lookups.md "Values, files and logs" says.
  The changed rows the database returns (`meta.changes` in D1's answer; not `meta.rows_written`, which counts the index writes too) equal the line's count, or everything stops and the operator is told which statement changed what.
- The stored objects are the operator's to delete, at the dashboard, once the statements have run, and a suppression list the rule names theirs to add the address to: the message after the last statement lists them again by store and key, with the list, and the operator says which were deleted and whether the address was added.
- Any error stops everything: nothing more is sent, and the operator is told which statement failed, its message, and what ran before it.
  A write that timed out or lost its connection is unknown, not failed: its rows are counted again, by a read, before the operator is told ([d1.md](/engineering/docs/cloudflare/d1.md) "Writes are not retried for you").
- Afterwards, count again: no row of the person left in any table above where the rule deletes; the kept rows with no link; the address in the app's own opt-out table where the rule put it there, and on a service's list as the operator said.
  Each line marked not reachable by a key is named with what the operator decided for it, and its rows are said to be not counted unless the scan they chose ran.
- Nothing here is undone by this skill, but for a corrected result, whose old row is kept.
  D1 itself offers Time Travel: a restore of the whole database to a minute within the last 30 days (7 on the Workers Free plan), which overwrites everything written since, every other customer's writes too (D1's documentation, read 2026-12).
  Whether to use it is the operator's; no step here relies on it.

## The change record

Per table, the rows deleted or unlinked; per store, the objects listed, found or not found, and those the operator confirmed deleted; the opt-out: already listed, added to the app's table, or added by the operator to the service's list; each table not reachable by a key and what was decided for it; and the rule followed.
It stays in the case folder until the close; the case log keeps the counts and the rule, with no address, name or id.
