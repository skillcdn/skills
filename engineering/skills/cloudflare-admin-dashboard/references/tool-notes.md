# Tool notes: how the tools behaved in this skill's phases

By topic, in the order a run meets them.
A fact that can go stale names where it was seen and the month; a fact about how the tools work carries no date and changes when a run finds it wrong.
The platform-wide facts are in the Cloudflare pages of the pack; these are the edges of this skill's own phases.

## Access

- Every Access API call on an account without a Zero Trust organization answers `access.api.error.not_enabled` with the instruction to enable Access in the dashboard; the organization is created by a person, and the API token needs the Access rows before it can read the applications (seen 2026-10).
- The per-Worker setting lives on the Worker's own Access tab (Workers & Pages > the Worker > Access > Protect this Worker with Access), not under Settings;
  its dialog defaults to "Preview only", which leaves the production address public, so "All traffic" is chosen for an operator's Worker; the tab then shows the AUD tag and the JWKS URL, and enabling it on an account with no Zero Trust organization created one (seen 2026-10).
- The token arrives in `Cf-Access-Jwt-Assertion`; the cookie is not guaranteed on every request, so the guard reads the header only.

## Workers and D1

- Every read of the project's tables (a panel's at each view, a sync's, a rule's, the digest's) runs on the live database beside the customers' requests, so it is a light read ([d1.md](/engineering/docs/cloudflare/d1.md) "Reads on a live database"):
  bounded by the primary key or an indexed column (a date range, a status), no indexed column wrapped in a function, and no scan of a heavy table, one that holds large JSON or text columns or grows by visit or event.
  Heavy tables are named when the tables are inventoried.
  One wide `JOIN` run for an analysis failed customers' requests at the same moment (seen 2026-12).
- What no index serves stays off a heavy table: an all-time or wide-window figure over one is read from the admin's cache, which a sync adds to by day; a "contains" search (`instr()`, below) runs over the rows an indexed range has already narrowed, or on a table that is not heavy.
  A table that lacks the index a panel needs gets none from the admin, whose migrations add only its own tables: the figure is cached by a sync, or the index is put to the site's owner as a migration of the site's.
- Each statement's plan is checked before it ships, by `EXPLAIN QUERY PLAN` on the local database the tests build from the migrations: `SEARCH` by an index passes where the constraint in its parentheses reaches the range the statement bounds by (d1.md "Reads on a live database"), and one that stops short of it visits every entry of its prefix and is judged as a scan;
  a `SCAN` of a heavy table fails, with `USING COVERING INDEX` too, which reads no table row but walks every entry of the index and grows with the table; a covering-index scan passes only on a table that is not heavy.
- A figure taken from Workers Logs is counted in short windows, never from one call ([logs.md](/engineering/docs/cloudflare/logs.md)); the admin's own panels take none from there.
- Two Workers bind the same D1 database by id; the admin's `database_name` and `database_id` are copied from the site's configuration, and `npx wrangler d1 migrations apply` with the admin's configuration keeps its own migrations folder and table apart from the site's.
- D1 refuses a `LIKE` or `GLOB` pattern longer than 50 bytes and fails the whole query; "contains" search uses `instr()` (seen 2026-09 on a list that answered 500 for long search terms).
- Local development never fires a cron; `curl "http://localhost:8788/cdn-cgi/local/scheduled?cron=*+*+*+*+*"` against the dev server runs the scheduled handler by hand, and an empty `crons` array in the configuration removes every trigger on deploy (cron triggers page, checked 2026-10).
- A scheduled handler has the Worker's CPU limit per invocation; a sync that reads many pages keeps its calls sequential per account and its writes in batches, and `waitUntil` after a response is good for about thirty seconds, which is too short for a long sync (seen 2026-09).
- A CLI secret change on a Worker that Workers Builds deploys can roll the live code back to the version active at that moment; the deploy status is checked after each change (seen 2026-09).

- A project on Cloudflare's typed configuration (`cloudflare.config.ts`, the `cf` CLI) takes `wrangler` as a dev dependency for the admin; the two coexist, each with its own configuration file (seen 2026-10).
- `GET /user` with the deploy skill's user token answers the account owner's email, which served as the operators' list when the user said "me", written straight into `admin/.dev.vars` and never shown (seen 2026-10).

## Dashboards in production

- Figures bucketed by UTC in one place and by the business day in another made two tabs disagree by a day; one zone in one helper used everywhere was the fix.
- A column means what its writers made it: before a panel or a report reads a pattern from stored rows, check the field's default and any later step that rewrites it (d1.md "Before a pattern in stored rows is reported").
- A chart cut by row count instead of by date hid the empty days and shifted the x axis; filling empty days and cutting by date fixed it.
- A revenue sync that wrote a partial result at the page cap zeroed the oldest days, so the reader throws at the cap.
- A `'use client'` dashboard component that imported a value from a server module threw in production and worked in development; the admin here renders on the server and ships no client component, which removes the class of bug (seen 2026-10).
- A link from the admin to a customer's own page is a bearer link and can have side effects (work started on the customer's behalf, a locale cookie changed); the admin renders a read-only view instead.
- A provider that refuses calls (an exhausted balance) can make an app serve fallback content silently, and usage rows at zero tokens and zero cost are the signal; the costs panel flags those rows and the digest counts them.
