# An app that takes orders: the buyer's result without sign-in, its mail, the data rules, age

What an app adds once it sells each buyer a result of their own without an account (a report, a reading, a file made from what they typed):
the result's row and its private address, what is kept of what the buyer types and for how long, the ages a market sets, the legal pages' facts, what is counted, and, once payments exist, the order number, the mail, the way back to a lost link and the rules every screen that reads the data keeps.
The orders, their settlement and their hooks are [stripe-payments](/engineering/skills/stripe-payments/SKILL.md)'s, a later phase on the launched app (intake.md's must-haves): its build owns the `orders` table, and this page adds to it in its terms, never a second one.
The operator's screen is [cloudflare-admin-dashboard](/engineering/skills/cloudflare-admin-dashboard/SKILL.md)'s.
Read it before the plan where the brief sells a buyer a result: the plan's **Keeps** line names the result's link and how long what the buyer types is kept, its **Also** line the mail and the age rule.
Those later runs never read this page, so the first build writes all they are to build into the project ("For the later runs").

## The result and its address

- The result is the app's own row (`results`: id, key, what the buyer typed, the result, the terms version they agreed to, its times), and once payments exist it is the order's subject: the results row's id is the `subjectId` stripe-payments' `POST /api/orders` takes, and the product grants an unlock of it.
  The route that writes the row gives the key back to the buyer's tab, which keeps it in `sessionStorage`:
  the payments' success page links to `/r/<key>` from there in the same tab, and elsewhere shows the order's state and that the link comes by mail, since a key in the `success_url` would sit in the payment provider's records and a link by the order's id would hand the key to whoever holds the id.
- It is made once it is paid for, so that no unpaid order costs a model's call, and made once: stripe-payments' paid hook (`onPaid`) starts it in the background, and the result's page starts it on a view that finds it unlocked and not made, since a hook's run may stop.
  Whoever starts it first claims the row as the mails are claimed ("Once payments exist": a stamped `status = 'making'` that returns after a few minutes), so that two settlement paths and many views call the model once;
  a result that fell back (no key, the daily cap reached, a refusal) is marked so and not made, and the sweep tries it again up to the attempts `config/` allows, then marks it `failed` for the operator's notice to report and the operator to settle, its page saying it could not be made.
  The page shows the result only where stripe-payments' `isUnlocked(subjectId)` holds; before that it shows the order's state and the way to pay, and makes nothing, so that the key alone never opens a paid result.
  Before payments, and while stripe-payments' `PAYMENTS_ENABLED` is off, the result is made once the buyer's input is written and shown whole, and marked as made free, so that it stays open as made once the switch turns on.
  A row the periods below emptied is marked `expired`: its page says so, makes nothing and offers no payment.
- It is reached by an address with a key of its own (`/r/<key>`): at least 128 random bits from `crypto.getRandomValues`, written as base64url, made with the row, and never the order's id (`ord_<random>`, which goes to Stripe's metadata, the logs and the operator's screen) or an order number shown to the buyer (below): whoever reads either must not be able to open the result.
- The result's page is private (seo-geo.md "Metadata on every public page") and keeps its address in.
  The Worker's own response carries `Referrer-Policy: no-referrer` and `Cache-Control: no-store, no-transform`, set in the code (the request interceptor localization.md "Routing and detection" names, or the framework's headers configuration), not by a `_headers` rule, which may not reach a page the Worker makes (tool-notes.md "Static files"),
  and its layout has `<meta name="referrer" content="no-referrer">`: a link followed from it then hands the key to no other site and to no public page of the site, where `same-origin` would still give the whole address to the next page and a pixel there reads `document.referrer`.
- It loads no script from another host, the ad pixel and the analytics beacon among them, since each reports the page's address.
  On a `workers.dev` address the beacon is the root layout's (seo-geo.md "Analytics"): it is rendered by a small client component that loads nothing on a private path, the paths `robots.txt` disallows.
  On a domain where Cloudflare injects it at the edge, `no-transform` stops the injection (Cloudflare's Web Analytics FAQ, whose example is `public, no-transform`, checked 2026-12); after the deploy, the live page's HTML is read with `curl` for a `cloudflareinsights` script.
- A public page links to the result with a plain `<a>`, a full page load, so that a pixel's tracking of client-side navigation never sees the private path.

## What the buyer types

It stays in the tab until they order: in `sessionStorage`, never in `localStorage` or a cookie, so that it lasts through a reload and is not found by the next person on a shared phone.
When they order, it is sent: the app's own route checks it (the age rule below) and writes the result row before the order is made, so that a buyer who comes back from the payment page in another tab or browser still has a paid order with its input.
The tab's copy of the input is cleared once the row exists; the key the route gave back stays ("The result and its address").

## How long each thing is kept

Each period is a value in `config/`, the privacy page states it ("The legal pages' facts"), and one sweep keeps it, the same that sends due mail and tries a fallen-back result again:
it runs in the background (`waitUntil`) on the first request after a few minutes have passed and records its last run, the way platform.md "The runtime" gives for work due at a time on a framework entry with no scheduled handler, since a cron Worker would need a deploy no step makes and a route it calls.

| What | Kept | Then |
|---|---|---|
| What the buyer typed, the result | The period the plan names | Emptied on the result row, marked `expired` |
| What was typed for a result with at least one order, all of them ended unpaid (stripe-payments' `expired` or `failed`); never while one is `pending`, which a delayed payment method keeps for days, or `paid`, nor for a row with no order | Until then | Emptied |
| The order's `buyer_email` | As long as the result | Emptied on the order row |
| The request's IP, user agent and click ids that meta-ads-setup keeps, in the order's `attribution` and in the columns it adds to the results row (its per-attempt row) | A few days from the order's end (paid, expired or failed), past the purchase event meta-ads-setup sends at settlement; never while it is `pending` | Emptied; the campaign fields stay |
| A mail's row, sent or failed | The days the plan names | Deleted |
| A lost-link attempt's row | A day | Deleted |

## Age

Where the brief or the law of a market sets an age (one below which the app takes no order, and the age of majority, below which a guardian's notice is shown):

- The rule is one module (`lib/age.ts`) with its ages per market in `config/`, applied as the buyer types and again on the server before each of these: the result row is written, the checkout opens (stripe-payments' `POST /api/orders`), the result is made.
  Every person the order names is checked.
  A screen alone is passed by anyone who sends the request themselves.
- An order for anyone under the age of majority, a minor, sends no ad signal: its results row and order are written as opted out (meta-ads-setup's `attribution_version` 2, no measurement fields), which that skill's server events (`Lead`, `InitiateCheckout`, `Purchase`) already skip, and its pages send nothing through `track()`.

## The legal pages' facts

The facts the terms, privacy and refund pages state come from `config/` and are rendered from it, never typed into their text:
the operator and the seller, the companies that handle the buyers' data on the operator's behalf (the host, the payment provider, the mail sender, the AI provider), what is kept and for how long (the table above), the ages; a test fails when one is missing from a locale's page.
A terms version in `config/` is written on each result row when the buyer orders, and changes in the same commit as the pages' text, which the same test holds by comparing a hash of that text with the one recorded beside the version: what each buyer agreed to is then known.

## Counting the steps

- The steps of the flow (the form started, the input sent, the checkout opened, the result opened) are counted by the app itself, anonymously: `navigator.sendBeacon`, which the browser sends even as the page is left, posts the step's name to one route, which adds one to a row per day, step and locale and keeps no cookie, id or address.
  The counts carry no campaign: the campaign a visit came from is on the results row and the order, where meta-ads-setup writes it, never on a step.
- Ad signals are [meta-ads-setup](/engineering/skills/meta-ads-setup/SKILL.md)'s, which honours Global Privacy Control; the app adds what only it knows: a minor's order is opted out ("Age"), and only the browser events of one list in `config/` leave, which a test holds by failing on any other name passed to `track()`.

## Once payments exist

These join at stripe-payments' phase, in its terms:

- **The order number.**
  Where the buyer is to see one (the success page, the mail), it is a column this app adds to stripe-payments' `orders` by its own migration (`order_number`, short, unique), set where `POST /api/orders` makes the row; never the `ord_` id.
- **The link mail.**
  The paid hook that starts the result also writes a row to a `mails` table with an id made from the order (`link_<order id>`, `ON CONFLICT DO NOTHING`), so that the two settlement paths, which may both run the hooks, queue it once; the hook retries the write once itself, since stripe-payments' hooks never throw into the settlement.
  Receipts stay Stripe's emails; this mail carries the result's address.
- **The "ready" mail** is queued when the result is made (`ready_<result id>`, `ON CONFLICT DO NOTHING`), only where it took longer than a buyer waits on the page (a threshold in `config/`) and the result has not been opened (`opened_at`, set by the first view of the finished result, not of the waiting page); the sender reads `opened_at` again before it sends.
- **One function sends what is due** (`sendDueMails`).
  It claims a row with a conditional update that stamps the claim (`SET status = 'sending', claimed_at = ? WHERE id = ? AND (status = 'due' OR (status = 'sending' AND claimed_at < ?))`), so that two runs never send one mail and a claim left by a Worker that stopped returns after a few minutes;
  it sends through stack.md's Email row and marks the row sent, or due again with the error and one more attempt, and `failed` after the number of attempts `config/` allows, so that an address that always fails stops being tried.
  It runs in the background after the hook and after a result is made, and in the sweep.
  With no sender key it sends nothing and the rows wait; the first sweep after the key is set sends them.
- **A lost link.**
  A page (`/find`), offered once a sender is set, takes the order number and the email the buyer paid with, sends the result's address to the order's `buyer_email` when both match, and answers the same either way, since both travel widely.
  Attempts are counted per requester: the client address Cloudflare passes (`CF-Connecting-IP`), an IPv6 address cut to its /64 first, since one subscriber often holds a whole /64, stored only as an HMAC with `SESSION_SECRET` (a secret the app already has, so nothing new is generated or handed over), cut to its first 16 hex characters; past a few attempts the page refuses until the day has passed.
  The address is the buyer's personal data, so it is kept signed, short and for a day.
- **A stalled queue** says nothing itself, so each paid hook reads the mail rows and the results: a due mail older than its time, a claim past its few minutes, a `failed` mail, a result that fell back or one marked `failed` since the last notice;
  where it finds one, the app's notice to the operator says so (where the app has one: a chat message or a mail), at most once an hour per kind, with the kind and a count and never an order number, a result's address or a buyer's data, which a chat or a mailbox keeps longer and shows more people than the database.

## The data rules every screen keeps

The operator's screen (cloudflare-admin-dashboard) and a support lookup read these tables, and keep:

- What the buyer typed and the result's text are in no query of a screen.
  The buyer's email shows where the operator's work needs it, as the dashboard skill shows it (a search for it sent as a `POST`, one order's row), and never in an address, a list sent on, or a chat message.
  A split by a personal trait (an age band) shows only where it holds five orders or more, so that no row points at one buyer.
- An order the buyer asks to erase keeps stripe-payments' order row with its amounts, status and ids, which the books, refunds and disputes need; one write empties its `buyer_email` and `attribution`, the result row's input, result and key, and deletes its mail rows, so that the old link opens nothing.

## For the later runs, and the opening

- At phase 4, step 5, write `docs/orders.md` in the project, in its names:
  what the first build made and the rules it keeps, then what is still to build, everything of this page that the payments run, meta-ads-setup's run and the dashboard run must build and keep (the result as the order's subject, made once by the paid hook and claimed, shown only where `isUnlocked` holds,
  the success page's link from the tab, the age rule before `POST /api/orders`, a minor's order opted out with no server event, no pixel or beacon on a private page, "Once payments exist", the periods, "The data rules every screen keeps" and the checks below), and the test data for the opening.
  Name it on the brief's line of what is kept, so that those runs, which read the project's documents and never this page, find it.
- The test data: the rows of `results`, `mails`, the step counts and the lost-link attempts made while the deploy skill keeps the site closed.
  `docs/orders.md` lists them with their query.
  The handover of phase 6 adds, in the deploy skill's terms, that `DEPLOY.md`'s Launch section names `docs/orders.md` beside `docs/payments.md` as the list of this test data, so that the opening (the deploy skill's launch page), a later run with no handover, finds them and cleans them with the payments' sandbox rows.

## Checks

In the first build, at step 8: the age rule refuses on the server what it refuses on the screen; the legal pages' test and the events test pass; a row the period emptied shows `expired` and calls no model.
At step 9: the result's page answers `Referrer-Policy: no-referrer`, `Cache-Control: no-store, no-transform` and `noindex` from the Worker and loads no script from another host.
Once payments exist, beside stripe-payments' own verification: a key whose order is not paid shows no result and makes none; a result whose paid hooks run on both settlement paths, and is viewed at once, calls the model once; a delayed payment still pending after the sweep keeps its input; the order number and the `ord_` id open nothing under `/r/`; two settlement paths queue one link mail;
with no sender key it waits, and goes once the key is set; a claim left `sending` returns, and a row that keeps failing ends `failed`; a result that keeps falling back ends `failed` and is counted in the notice; `/find` answers the same for a wrong pair, refuses past its attempts, and its table holds no plain address; an erased order's old address opens nothing and its order row holds no email.
