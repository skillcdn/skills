# Workers Logs through the API: reading and counting events

How the events Workers Logs keeps are read with the token when a question needs a count or a list the dashboard does not give: how many requests failed, on which routes, since when.
Read before a figure is taken from the logs.
Turning the logs on is the configuration table of [platform.md](platform.md), live logs are [automation.md](automation.md) "Deploy and logs".

## What is there to count

- Events are kept 7 days (Workers Logs limits, checked 2026-12): a question about an older day cannot be answered from them, and a count of "last week" ends at that edge, said so.
- Only what was logged is there.
  A `head_sampling_rate` below 1 in the Worker's configuration logs that share of requests, and an account past its daily ingestion limit loses events: read both before a count is called the number of requests.
- An event is not a request: a request leaves the event of its invocation and one for each line the code logged.
  Say which was counted, and count failed requests by one mark of the invocation (its status or its outcome), not by lines.

## The call

`POST /accounts/<account id>/workers/observability/telemetry/query`, with a token that holds Workers Observability Read (API reference, checked 2026-12; [tokens.md](tokens.md) has the row).
The body's names are read from the API reference on the day; when checked it took a `timeframe` of `from` and `to` in Unix milliseconds, a `queryId`, a `view` (`events` for a list, `calculations` for aggregates), `parameters.filters`, a `limit`, and an `offset` that takes the `$metadata.id` of the last event returned.

## One call returns a part

- An `events` call returns at most `limit` events, 2,000 at most and 50 unless asked (API reference, checked 2026-12), and the list itself does not say that more matched.
- Nor does `events.count`, though the reference calls it the number that matched, which may pass the number returned (checked 2026-12): on two Workers it equalled the number returned at every `limit` asked (5, 200, 2,000), and read 2,000 over a window that held more (a fork's report, 2026-12).
  A list as long as its `limit` was cut.
- A `statistics.abr_level` above 1, or a `sampleInterval` above 1 on a calculation, says the figures come from a sample (API reference, checked 2026-12); a list cut at its `limit` still read `abr_level` 1 (a fork's report, 2026-12).
- Over a long timeframe what came back was a sample spread across it, so paging back from the oldest event returned skipped everything between the samples.
  Counts given from single calls were several times too low (seen 2026-12).

## Counting

1. Walk the period in short windows, short enough that nothing in the response says sampled; 20 minutes held on a small app's traffic.
   Ask each window first for an ungrouped `calculations` count of the same filter, the number its events are compared with: the reference calls it an estimate, the sum of the stored events' sample intervals, which equals the number of stored events when its `sampleInterval` is 1, as in a window short enough (checked 2026-12), and it gave the whole number (a fork's report, 2026-12).
2. Inside each window, page (by `offset`, or by moving `to` back to the oldest timestamp returned) until a page comes back shorter than its `limit`.
3. Deduplicate by the event's `$metadata.id` together with its `$metadata.requestId` and its message: requests logged in the same millisecond shared one id, which the reference calls unique, and by the id alone became one (a fork's report, 2026-12).
   Fewer events than the window's count, once deduplicated, means some were missed: read the window again in halves, or page on, until they meet, or a window of a minute or less still falls short, whose gap is then said with the total.
   Whether paging by `offset` skips an event that shares the last one's id is untested; that comparison is where it would show.
4. Check one slice against a count known another way (the dashboard's figure, or the app's own table for that hour, read as [d1.md](d1.md) "Reads on a live database" says) before a total is given.

## What the events carry

Request URLs can carry customers' data in their query strings (a search that puts what was typed in `?q=`), and so can paths, headers and the app's own log lines.
Strip query strings before events are printed or saved, and delete raw dumps once they are read.
