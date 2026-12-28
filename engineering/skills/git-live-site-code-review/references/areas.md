# Areas: the questions a finder carries to the end

One section an area.
The coordinator opens the sections of the areas the plan names and writes each finder an area note; a finder reads its own note and no other section.
A site that lacks an area's subject (nothing sold, nothing computed, no sister) has no finder for it, and the report says so.
The areas stand in the default order of what matters; the plan puts first the one that holds what would hurt this site's customers or its owner most.

## The area note

Some two thousand characters, handed over beside the brief:

```
Read <review folder>/BRIEF.md first and hold to it.
Your area is `<area>` (scratch/<area>, out/<area>.md): <the area> in `<site>`.
<What to follow, named one by one for this site: every product, credit, period, code, route or job the frame lists for the area.>
In the code: <the routes, configuration, schema, migrations and documents of the area, by path>.
Questions to carry to the end: <the area's section below, cut to what this site has>.
Go by the brief's order, then by how many customers meet it. Say at the end what you did not get to.
Your share is about <n, from the plan> tokens: plan it so that every question is taken once.
```

## Money

Follow each thing sold from the price on the screen to the row that unlocks it, and back through its undoing.

- What is limited (a slot, a seat, stock): can two people take the last one, and does an order given up or cancelled give it back?
- What does the client say that the server believes: amount, currency, locale, product, quantity, order, coupon, return address, member?
- Can a cheaper product's payment unlock a dearer one, one payment unlock two things, or a payment made for one order be claimed for another?
- The vendor's webhook: is the signature checked before anything is read, and what do a repeated, a late, an out-of-order and a missing event do, two at once, one that fails halfway?
- The return page and the webhook racing; an order pending and paid by a second checkout; a checkout opened before a price change or a coupon's end.
- Refund, partial refund, a dispute lost and won: what is taken away, from whom, and what if it is already used?
- Credits or a balance: counted before or after the delivery, by whom, two requests at once, a delivery that failed or was cut, a guest's against a member's, joining after paying as a guest.
- A subscription: every state the vendor can report against every state the database keeps.
- Currencies without decimals, and a second currency.
- Coupons, gift codes and free orders: used more often than meant, guessed, combined.
- What is delivered: paid and never made, or made twice at the site's cost; what stops a second maker when the first died.

## Access

List what opens what: each way to sign in, each session, token, key and link, and for each what it is good for, for how long, and how it ends.

- Does every route ask who is calling and whether this thing is theirs, the seldom used ones too: an export, a download, an older version of an API?
- The same thing under another address: an encoded form, a trailing character, another letter case or Unicode form, an old name, a second route.
  Does each layer (a proxy, a cache, the router, the database, the storage) read it the same way?
  A rule that compares names letter by letter (a block list, a private path) misses one that the storage behind it takes for the same: ask for a blocked one in another case.
- A token: wider than its purpose, never ending, alive after sign-out, a password change or the member's removal; shown in an address or a log.
- A cached permission: how long does what was taken away still open, and is a cached answer keyed by who asked?
- Sharing: what a link, an invitation or a role gives, to whom it can be passed on, how it is taken back.
- Private things leaving by another door: a search, a list, a count, a preview card, a feed, a suggestion, an error text.
- Sign-in through another service: whose address is believed, where the return may point, two accounts joined by an address nobody proved.
- A reset link: what it allows and for how long; an answer that tells whether an address is a member.

## Other people's data

List what the site keeps of a person (a name, an address, what they entered, what they bought, a conversation) and every route that returns any of it.

- Can an id be guessed or counted up, and where the link is the key, where does the link travel?
- What leaks through an address, a referrer, a log, an error message, a cached page, a measurement or ad signal?
- What a mail or an export holds that its reader need not see.
- Uploads: who can fetch one by its address.
- Deletion: what stays, and where.

## The admin and internal routes

List every route not meant for a customer: the admin, routes a schedule calls, webhooks, previews, debug and seed routes.

- What proves the caller, for each: is the guard on every action and API beneath the page, or on the page alone, or only in the client?
- A shared secret in an address, a default password, a guard that is off in one environment.
- An action sent with the admin's cookie from another site.
- What one action can do in quantity (refund, grant, mail, delete), and is it recorded?
- Do the admin's money figures agree with the ledger: refunds, currencies, test orders, the hour a day begins?

## What an outsider can make expensive or break

List every route that spends on each call: a model, a mail or a text message, storage, a paid service, a heavy query.

- Who can call it without paying or signing in, how often, and with how large an input?
- What bounds it for one caller, and in total for a day?
- A form that sends mail to an address the caller types.
- Free credits or a trial taken again and again by a script.
- A list, a search or an upload with no bound; a retry that multiplies; a queue an outsider can fill.

## Jobs: after an order and on schedule

Follow an order to the thing delivered, where there are orders, and every job a schedule or an event starts.

- The maker fails halfway, times out, loses its client or is called twice: who retries, how often, and who is told?
- An order paid and stuck: what finds it, and when?
- A mail: sent once, sent at all, in the right language, with a link that works later.
- A scheduled job that runs twice, overlaps itself, does not run, stops at the first bad row, or counts its day in another time zone than the customer's.
- An outside service slow or down: is the customer charged all the same?
- Generated content: read the real material before you judge how often a fault shows.

## What the site computes

Where the site sells or shows a computed result, reading the code and finding it plausible proves nothing.

- Compute the answer another way (another library, a published table, by hand at the edges) and compare over the whole range a customer can enter, not a sample.
- The edges: the first and last value, a day's and a year's turn, time zones, leap days, rounding, units, an empty and an extreme input.
- Sister sites computed against each other: where they differ, one is wrong or a document says why.
- Where schools of the craft differ, choosing one is no defect; mixing two is.

## Content that is wrong or stale without anyone knowing

Where people or programs rely on what the site serves, follow each kind of content from its source to its reader.

- When is it fetched again, and what tells the reader its age?
- The source changed, moved or was deleted: how long is the old still served, and from which caches?
- A fetch that failed or was cut: is the old served as new, a part as the whole, an error as content with a good status?
- Content shortened to fit: is the cut marked?
- A search or an index behind what it points to; two copies that disagree; a fallback taken silently.
- Who would notice, and how: a check, a figure, an alarm, or the customer.

## The screens on a phone

Run a local copy and walk it with a headless browser in a phone profile, with an in-app browser's user agent too, at 320, 375 and 430 px, in every language the site has.
This area takes three to four times as long as another: it starts first.

- A button that does nothing, a spinner that never ends, typed text lost, a state with no way on.
- An error swallowed, shown raw or in another language; a wrong currency, date or name.
- Text under a fixed bar or running over; something announced that does not exist.
- Beside each API route, the status codes and fields it answers and what the client does with each.
- What an emulated phone cannot tell goes under "Not looked at": the back button of an in-app browser, the camera, an old device.

## The database

- What the code assumes and the schema does not hold: uniqueness, a row that must exist, steps that must land together.
- Migrations against the schema as it stands; a column the code still reads after it went.
- A query each request runs without an index at the size production has; a table that grows without end.
- Defects go in the brief's form.
  Improvements stand apart, after them, ordered by worth: what, where, the gain with the number you measured, the size of the change, its risk on a live site.
  No improvement without a number.

## The clock

Cheap, and soon done: in a local copy, set the clock to next month, the first day of next year, the last day of a month, a leap day and each side of a daylight-saving change.

- Run every test at each date and name those that fail: a test that fails from a day on stops every deploy from that day.
- A year or a date written into the code, a text shown to customers or a text sent to a model: draw that text at each date and compare.
- Whatever has an end: a price list, a coupon, an offer, a trial, a token, a certificate, a vendor's price that changes on a day.
- An age or a period counted across the year's turn; a day's boundary in the server's time zone and not the customer's.
- Jobs on the first day of a month and of a year.

## A sister site, and others who run the code

Where others host the code themselves, the question is what holds in the configuration they get: a setting that is safe on the live site and not by default is a finding for them.

For a site grown from the code of one already reviewed, in two parts.

1. For each finding of the first site, say whether this one has it: read this site's own lines and do not assume the code is the same.
   One table: finding id, present, absent or different, this site's file and lines, and what differs in effect.
   A finding that is the same is not written up twice.
2. What is this site's own.
   List the commits that fixed something on each side (`git log` by the words of a fix) and look for each on the other side: faster than comparing the trees, and it finds the fix that never crossed, in both directions.
   Then compare where the trees differ, the paths of money first.

## A small site, whole

One finder, or the agent alone, takes the sections above in their order, each cut to what the site has, and ends as every finder does.

## A later round

Its areas are the lines under "Not looked at" in the finders' files in `out/`, gathered by site: so almost nothing is read twice.
Each area takes a new name (`money-2`), so that no file or id is overwritten.
Its area note carries those lines, numbered, and the questions of the sections they come from; a finder answers each number.
Where the round comes after the report, pin the commit that is live by then and fill the brief again from the frame, the known list and what the first round found; what changed since the old pin (`git diff <old> <new>`) is one more line to read.
Its findings go through phases 4 to 6 into the same report, with the order made again.
