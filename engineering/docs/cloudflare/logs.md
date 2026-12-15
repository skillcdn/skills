# Workers Logs through the API: reading and counting events

How the events Workers Logs keeps are read with the token when a question needs a count or a list the dashboard does not give: how many requests failed, on which routes, since when. Read before a figure is taken from the logs. Turning the logs on is the configuration table of [platform.md](platform.md), live logs are [automation.md](automation.md) "Deploy and logs".

## What is there to count

- Events are kept 7 days (Workers Logs limits, checked 2026-12): a question about an older day cannot be answered from them, and a count of "last week" ends at that edge, said so.
- Only what was logged is there. A `head_sampling_rate` below 1 in the Worker's configuration logs that share of requests, and an account past its daily ingestion limit loses events: read both before a count is called the number of requests.
- An event is not a request: a request leaves the event of its invocation and one for each line the code logged. Say which was counted, and count failed requests by one mark of the invocation (its status or its outcome), not by lines.

## The call

`POST /accounts/<account id>/workers/observability/telemetry/query`, with a token that holds Workers Observability Read (API reference, checked 2026-12; [tokens.md](tokens.md) has the row). The body's names are read from the API reference on the day; when checked it took a `timeframe` of `from` and `to` in Unix milliseconds, a `queryId`, a `view` (`events` for a list, `calculations` for aggregates), `parameters.filters`, a `limit`, and an `offset` that takes the `$metadata.id` of the last event returned.

## One call returns a part

- An `events` call returns at most `limit` events, 2,000 at most and 50 unless asked (API reference, checked 2026-12), and the list itself does not say that more matched.
- The response does: `events.count` is the number that matched, which may pass the number returned, and a `statistics.abr_level` above 1, or a `sampleInterval` above 1 on a calculation, says the figures come from a sample (API reference, checked 2026-12).
- Over a long timeframe what came back was a sample spread across it, so paging back from the oldest event returned skipped everything between the samples. Counts given from single calls were several times too low (seen 2026-12).

## Counting

1. Walk the period in short windows. 20 minutes held on a small app's traffic; a window is short enough when its `events.count` is no more than the pages return and nothing in the response says sampled.
2. Inside each window, page (by `offset`, or by moving `to` back to the oldest timestamp returned) until a page comes back short.
3. Deduplicate by the event's id.
4. Check one slice against a count known another way (the dashboard's figure, or the app's own table for that hour, read as [d1.md](d1.md) "Reads on a live database" says) before a total is given.

## What the events carry

Request URLs can carry customers' data in their query strings (a search that puts what was typed in `?q=`), and so can paths, headers and the app's own log lines. Strip query strings before events are printed or saved, and delete raw dumps once they are read.
