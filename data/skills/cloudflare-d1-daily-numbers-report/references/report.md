# The report: the platform's side, the fold, the ratio and the message

How the ad platform's figures are read and set beside the site's, how the answers of the statements become lines, what the ratio of reported to recorded purchases means, what the morning message holds, and how the schedule sends it.
The statements are [reads.md](reads.md).
The platform here is Meta, whose reporting the pack documents in [monitoring.md](/engineering/docs/meta-marketing-api/monitoring.md); another platform takes the same place with its own purchase figure per ad and day.

## The platform's side

One read per ad account of the mapping `META_AD_ACCOUNT_IDS` (`<market>:act_<id>[@YYYY-MM-DD]`).
The mapping and the read-only token are read from the secrets file (the spec's `platform.token.file`) by the command that uses them, and are never printed, typed into a command or written into a spec, file or message; of the mapping, an account's number and its market may be printed, the market keying the spec's `platform.zones`, and its id never is.
The lines below print an account's number at most:

```sh
# how many accounts the mapping names: fold's --accounts; none, and the platform's side is not read
sed -n 's/^META_AD_ACCOUNT_IDS=//p' <secrets file> | tr -d "\"'\r\n " | tr ',' '\n' | grep -c .
# each account by its number, its id checked as act_ and digits before it goes into a URL
sed -n 's/^META_AD_ACCOUNT_IDS=//p' <secrets file> | tr -d "\"'\r\n " | tr ',' '\n' | grep -n . |
while IFS=: read -r n market rest; do
  id=${rest%%@*}; from=; case $rest in *@*) from=${rest#*@};; esac
  printf %s "$id" | grep -Eqx 'act_[0-9]+' || { echo "account $n: not act_ and digits, not read"; continue; }
  since=$(printf '%s\n' <comparison day> "$from" | sort | tail -n 1)
  mkdir <read folder>/$n.part; ok=1    # inside the run folder, which is private already
  if [ "$(printf '%s\n' <day> "$since" | sort | tail -n 1)" != <day> ]; then
    printf '{"data": []}' > <read folder>/$n.part/0.json    # counts for the project from after the day
  else
    : # the call below for "$id" from "$since", each page saved into $n.part by its number; a failed page: ok=0; break
  fi
  [ "$ok" = 1 ] && mv <read folder>/$n.part <read folder>/account-$n    # a failed read stays $n.part, never folded
done
```

The token goes in the header, never the URL, and reaches curl on its standard input, where no other account of the machine lists it: `printf 'Authorization: Bearer %s\n' "$(sed -n 's/^META_ADS_ACCESS_TOKEN=//p' <secrets file> | tr -d "\"'\r\n ")" | curl -H @- …`.
The `@` day, where one is written, is the day from which the account counts for the project (its spend before that day is not the project's, [monitoring.md](/engineering/docs/meta-marketing-api/monitoring.md) "The spend cache"), so the read starts at the later of it and the comparison day.
The call, that header piped in: `curl -sG "https://graph.facebook.com/<version>/$id/insights" -H @-` (the version the project keeps, else as [access.md](/engineering/docs/meta-marketing-api/access.md) "The API version" says), each parameter its own `--data-urlencode '<name>=<value>'` and none written into the URL,
where curl reads `{…}` as a pattern (`fields=name,campaign{name}` went out as `campaignname`, a `time_range` as two requests; checked 2026-12):
`level=ad`, `time_increment=1`, `time_range={"since":"<since>","until":"<day>"}`, `fields=campaign_id,campaign_name,adset_id,adset_name,ad_id,ad_name,spend,actions`,
`filtering=[{"field":"ad.effective_status","operator":"IN","value":["ACTIVE","PAUSED","DELETED","PENDING_REVIEW","DISAPPROVED","PREAPPROVED","PENDING_BILLING_INFO","CAMPAIGN_PAUSED","ARCHIVED","ADSET_PAUSED","IN_PROCESS","WITH_ISSUES"]}]`, and `action_report_time` and `action_attribution_windows` as the list below says.
The filter names every `effective_status` the Ad reference lists (checked 2026-12): without it a read at `level=ad` leaves out every ad deleted or archived since it delivered (Meta's "Manage your ad object's status", checked 2026-12), and its purchases fall out of both days and the ratio.
A page past the first is the same request with `after` set to the last page's `paging.cursors.after`, which the program that saved the page writes to a file with no line break and curl reads from it (`--data-urlencode after@<file>`), until a page has no `paging.next`.
That link is never followed or kept: it can carry the token as `access_token`, and it is a URL from an answer.
Only each page's `data` is saved, `{"data": [...]}`, one file a page in its account's folder, and no answer is saved with a token in it.
The script's `fold` takes the folders as `--insights`, with `--accounts` the number of accounts the mapping names, and refuses fewer folders, a `.part` folder, a folder with no page, or a file with a `paging` block or a token: an account whose id, read or any page failed gets no folder, and the platform's side is then not read. monitoring.md "The insights call" has the parameters.

- **One purchase action.**
  `actions` lists the same purchase under several types (`purchase`, `offsite_conversion.fb_pixel_purchase`, `omni_purchase`); the spec names one and only it is summed, since summing every type that contains "purchase" counts one purchase once per type (monitoring.md "The insights call").
  The one is the type that counts the site's own purchase event: for a site that sends it as a web event, the pixel or the Conversions API with `action_source` `website` as the pack's wiring does, `offsite_conversion.fb_pixel_purchase`; the plan names it.
- **The day a purchase is reported on.**
  `action_report_time` takes `impression`, `conversion`, `mixed` or `lifetime` (Insights reference, checked 2026-12).
  The site counts an order on the day it was paid, so ask for `conversion` and write it in the spec; do not rely on the default.
- **The window.**
  `action_attribution_windows` is fixed in the spec so that two mornings compare like with like; the reference gives the default as 7-day click and 1-day view (checked 2026-12).
- **The zone.**
  The platform's days are the ad account's zone, its `timezone_name` (`GET /act_<id>?fields=timezone_name`, with the loop and the header above), read once in the inventory and kept in the spec by market.
  Where it differs from the business zone, read hourly and re-bucket as monitoring.md "Time zones" says; whether the hourly breakdown takes `action_report_time=conversion` was not checked (Meta's breakdowns page is silent on it, checked 2026-12), so the first such read confirms it.
  Where the re-bucketing is not done, as in the example script, which reads daily, the message says which zone each side's day is in.
- **Rows exist only for ads that delivered.**
  An ad made yesterday evening, or a campaign paused weeks ago whose links still bring visits, has sessions on the site and no row.
  Its line shows the id's last digits and "no name yet", and the note lists the full ids; `curl -sG "https://graph.facebook.com/<version>/<ad id>" --data-urlencode 'fields=name,campaign{name}'` with the same header names one, for an id of digits alone (a link can carry any text as an id).
- An ad with spend and no session on the site gets a line too, with zeros on the site's side.

Without the token or the mapping, or when an account's read or one of its pages fails, the platform's side is not read: the message says so where its figures would stand, with no ratio, no figure in the platform's column and no note of unnamed ids; a side not read is never shown as zero.

## The fold

1. Each sessions row goes to its line with its count; each checkout row once (an order reached through two keys' statements counts once, by its id); each paid row to the business day of its own `paid_at`.
2. Lines, in this order: the platform's ads grouped by campaign, named from the platform's answer; other tagged sources by `utm_source` and `utm_campaign`; no tag; opted out; paid orders with no session row (credits, periods, or a row since removed), whose sessions and checkouts are not read and show so, never as zero.
3. Each line holds, for the day and for the comparison day: sessions, checkouts, paid, and for an ad the platform's purchases.
4. Checks before anything is shown: the answers match the plan, made again from the keys' answers and the paid rows: a statement it names with no answer or a failed one, an answer it does not name, a name twice or a body other than its own is a gap;
   the sessions of each key and day equal its second count (reads.md "The statements"); the day's paid rows equal the paid total plus the zero-amount orders set apart; every row's day is one of the days asked for.
   A gap or a failed check holds the report: a missing paid answer once folded to "Paid orders: 0" with every other check passing.

The example script's `fold` does this from the keys', the plan's and the sent marks' folders and writes the message, the rows as CSV and the numbers as JSON.

## The ratio

Reported purchases divided by the site's paid orders whose session carries that platform's ids, for the day and for the seven days ending with it, with the site's paid orders in all beside it.
A day's ratio moves on one order; the seven days' is the one to read.

| The seven days' ratio | Usually means | Look at |
|---|---|---|
| Near one | The two agree | Nothing |
| Somewhat above one | Purchases the platform credits to an ad that the site tied to no ad: a view with no click, another device, a session that began untagged | The "no tag" line's paid orders; the window in the spec |
| Near two | The same purchase counted twice: the browser's event and the server's did not share an id; an app the pack built sends the purchase from the server alone, so this reading is for other apps | The event ids in the app's code ([measurement.md](/engineering/docs/meta-marketing-api/measurement.md) "The browser pixel") |
| Below one | First, the two windows: the site gives an order to the last tagged visit for up to 90 days (measurement.md "Attribution"), the platform within the spec's window (7-day click, 1-day view), so an order from an older click is the site's alone; then purchase events that did not arrive or were not credited | The paid rows' session ages; then the sent marks: a paid order of a measured market with none, apart from opted-out visitors and orders at no charge, is a send that failed or one the app skipped (an opt-out at checkout, a currency it does not map), which the mark cannot tell apart |
| No site purchase to divide by | Too few orders | The counts as they are |

These are readings to offer, not findings: the report says "the platform reports 41 where the site recorded 37 from its ads" and what would explain it, and leaves the decision on the ads to the people who run them and to monitoring.md's rules, which act on the site's figures.

## The message

Short enough to read on a phone, in the readers' language (the script writes its fixed lines in English; put them in the readers' language before the send, the numbers, ids, names and table as they are), in this order:

1. One line with the day, its weekday, the comparison day and the zone.
2. The three totals, each as "today's (was last week's, change)".
   A percentage is given only where both counts are ten or more; below that the two counts stand alone.
   A count that was zero is "was 0".
3. The ratio line for the day and for the seven days, in counts first, and a line that the platform's figure for the day may still rise for a few days as it corrects it (monitoring.md "The spend cache"), where the comparison day's has settled; or, where the platform's side was not read, the line that says so.
4. The lines that moved most, or the whole table where the chat renders one; the full table always goes as the file.
5. Notes, only those that apply: ids with no name; paid orders refunded since; orders at no charge; paid orders of a measured market with no sent mark, by order id and line, leaving out opted-out visitors, for whom none is sent; paid orders whose session was older than the lookback; paid orders with no session row, whose checkouts "Checkouts started" leaves out; a side that could not be read.
6. One line of what was checked: sessions counted twice, checkouts and paid orders counted once on the live database, their counting proven on a local copy.

No order's buyer, no email and no link that opens a customer's page appears.
A count is never rounded into a rate without its counts beside it.
Tag values (`utm_source`, `utm_campaign`) are text any visitor can put in a link: they are shown with the chat's markup characters taken out (`<`, `>`, `&`, `@`, `|`, `*`, `~`, `[`, `]`, the backtick, the backslash, line breaks, and `://` broken), cut to 40 characters, so that none becomes a mention, a markup link or a broken table;
names from the platform pass the same filter, and so does every line the script prints for the user (`STOP`, `FAILED`, `HOLD`, a refusal), which can name a key.
In the file, a cell that begins with `=`, `+`, `-`, `@`, a tab or a carriage return starts with an apostrophe, so that a spreadsheet does not run a tag as a formula.

## What is kept

In the project: the spec, the script where Python is there, and `docs/daily-numbers.md`.
Outside the repository, in the run's own folder, made private as reads.md "The live route" says: each day's numbers as JSON, its rows as CSV and what each statement read (`cost-<day>.json`, the next morning's `PREVIOUS.json`), which are the record a later question ("what did Tuesday show") is answered from without reading the database again, and the next morning's comparison.
A held report (`held-report-<day>.md`) is kept there and never sent.
Answers of single statements, the insights pages and Wrangler's and npm's logs there are removed once folded.

## The schedule

`docs/daily-numbers.md` in the project says what the report counts, in the plan's words, where the spec is, which route sends it and how to stop it.
The route:

| Condition | Route | Why |
|---|---|---|
| The agent's host can start it at an hour (an agent account woken by its console, an app's scheduled task, a cron entry that starts a session) and it can post in the chat | The agent runs "Each morning" itself, from the spec | No code is added to the app, and a person can answer the message where it lands |
| No such host, and the project has the admin Worker | The same statements as a job of that Worker's cron, built by [cloudflare-admin-dashboard](/engineering/skills/cloudflare-admin-dashboard/SKILL.md)'s panel contract (`docs/admin.md` in the project) with its deploy checkpoint, sent by its digest's sender (a Telegram bot unless the admin has another chat), and joining that digest where it already goes to the readers | It reads through the database binding with no token outside; it is the one route that changes the app, code and a deploy |
| Neither | The user asks for the report each morning ("yesterday's numbers") | The spec makes it one request |

A host that takes one wake at a time gets the next morning's wake at the start of each run, and a wake two hours on when a read waits on an overloaded database.
