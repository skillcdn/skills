# The payments code

What the build phase writes into the project, file by file, so that a fresh agent produces the same shape: the price table, the ledger, the Stripe client, the checkout and return routes, the webhook, the entitlements and their hooks, the pages, the secrets' names and the tests.
The structure follows the layout `cloudflare-new-app` leaves (`src/config/`, `src/lib/`, `src/app/`, `migrations/`);
a project of another shape gets the same modules in its own places, and a piece this page leans on that the project lacks (a `Dict` type for locale-complete copy, a money formatter, an environment module, a guest cookie, a check script, legal pages) is added in its smallest form and named in the plan rather than skipped.
The facts behind each piece are in [checkout.md](/engineering/docs/stripe/checkout.md).

## The price table

`src/config/pricing.ts`, the one place a price lives; its shape as data is [pricing.example.json](../assets/pricing.example.json):

- `PROJECT`: the Worker's name from the project's configuration (`name` in a Wrangler file, `worker.name` in the typed one), the prefix of Stripe product ids (`<project>-<product id>`).
- `PRODUCTS`: one entry per thing sold, with `id` (lowercase, stable), `kind` (`once`, or `recurring` with `interval` `month` or `year`), `grant` (`{ type: 'unlock' }`, `{ type: 'credits', amount: 10 }`, `{ type: 'period' }`), `trialDays` when the plan asked for one, `prices` per currency as whole units (`{ USD: 10, JPY: 1000 }`), and `listPrices` per currency when a struck-through price is shown.
- `PRODUCT_COPY`: the name and description per locale, typed with the project's `Dict` so that a missing locale fails the typecheck; the name is what the buyer sees on Stripe's page.
- `lookupKey(productId, currency)`: `<productId>-<currency lowercase>-<once | month | year>`.
- `toMinorUnits(amount, currency)` and `fromMinorUnits`: whole units for the zero-decimal currencies on Stripe's list (`stripe docs currencies` prints it), hundredths otherwise; every amount that goes to or comes from Stripe passes through them.
- `currencyFor(locale)` from the project's locale table; the order's currency is fixed by the market the buyer is in, never by the browser.
- `MIN_CHARGE` per currency: Stripe's minimum charge amount in that currency, which a price must not go under; a discount is Stripe's (a coupon or a promotion code), never the app's.

## The ledger

A migration `migrations/<next>_payments.sql`:

```sql
CREATE TABLE orders (
  id TEXT PRIMARY KEY,                 -- ord_<random>, the Checkout's client_reference_id and metadata.order_id
  member_id TEXT,                      -- NULL for a guest
  device_id TEXT,                      -- the guest cookie's id, so that a guest's purchase is claimed on sign-in
  subject_id TEXT,                     -- what the order is about (an item, a document) when the grant is an unlock
  product_id TEXT NOT NULL,
  product_name TEXT NOT NULL,          -- the name shown at purchase, kept as it was
  amount INTEGER NOT NULL,             -- the price in whole units; the discount is kept apart
  currency TEXT NOT NULL,
  discount_amount INTEGER NOT NULL DEFAULT 0,   -- what Stripe's promotion code took off, written at settlement through fromMinorUnits, in whole units as amount is
  promotion_code TEXT,                          -- the code used, from the session, written at settlement
  status TEXT NOT NULL DEFAULT 'pending',       -- pending | paid | refunded | disputed | expired (the session expired unpaid) | failed (a delayed payment failed, or the session could not be created)
  payment_key TEXT,                    -- the PaymentIntent id (`free_<session id>` for an order Stripe completed with no payment)
  method TEXT,                         -- card, link, ... from the charge; 'code' for a free order
  buyer_email TEXT,                    -- from Checkout's customer_details for a guest
  refunded_amount INTEGER NOT NULL DEFAULT 0,  -- Stripe's cumulative amount_refunded through fromMinorUnits, in whole units as amount is; never Stripe's minor units
  hooks_done_at TEXT,                  -- set when the paid hooks finished; empty on a paid order, the next path that finds it runs them
  attribution TEXT,                    -- JSON written at creation by an integration (the ads skill): click ids, the request's IP and agent
  livemode INTEGER NOT NULL,           -- 1 when the order was created under the live mode variable
  created_at TEXT NOT NULL,
  paid_at TEXT
);
CREATE INDEX idx_orders_status ON orders(status, paid_at);
CREATE INDEX idx_orders_payment_key ON orders(payment_key);
CREATE INDEX idx_orders_subject ON orders(subject_id);
CREATE INDEX idx_orders_member ON orders(member_id);

CREATE TABLE payment_events (          -- the idempotency keys and the audit of what Stripe told us
  id TEXT PRIMARY KEY,                 -- the Stripe event id, or a guard key such as notify:<order id>
  order_id TEXT,
  type TEXT NOT NULL,
  amount INTEGER NOT NULL DEFAULT 0,
  detail TEXT,                         -- for a failed attempt: last_payment_error's code, decline_code and payment_method_type
  created_at TEXT NOT NULL,            -- when the event was received
  processed_at TEXT                    -- set when its handler finished; NULL: worked again on the next delivery
);
CREATE INDEX idx_payment_events_order ON payment_events(order_id, created_at);

CREATE TABLE disputes (                -- one row per Stripe dispute: a payment may have several, and a lost one may still be won
  id TEXT PRIMARY KEY,                 -- the Stripe dispute id
  order_id TEXT NOT NULL,
  grant_id TEXT NOT NULL,              -- the grant the disputed payment bought: ent_<order id>, or ent_<invoice id> for a renewal
  status TEXT NOT NULL,                -- the dispute's Stripe status, as the newest event about it carried it
  event_created INTEGER NOT NULL,      -- that event's created time, in Unix seconds
  updated_at TEXT NOT NULL
);
CREATE INDEX idx_disputes_grant ON disputes(grant_id, status);
CREATE INDEX idx_disputes_order ON disputes(order_id);

CREATE TABLE entitlements (            -- what a paid order granted, and to whom
  id TEXT PRIMARY KEY,                 -- ent_<order id> for an order's grant, ent_<invoice id> for a renewal's, so that each is written once
  order_id TEXT NOT NULL,
  product_id TEXT NOT NULL,
  member_id TEXT,                      -- the owner once known
  device_id TEXT,                      -- the guest owner until sign-in claims it
  subject_id TEXT,                     -- the thing unlocked, for an unlock grant
  kind TEXT NOT NULL,                  -- unlock | credits | period
  granted INTEGER NOT NULL DEFAULT 0,  -- credits granted, never changed (0 for an unlock)
  amount INTEGER NOT NULL DEFAULT 0,   -- credits the grant holds now, set from granted by refunds and disputes; what pages read
  invoice_id TEXT,                     -- the Stripe invoice a renewal's grant is for; NULL for an order's first grant
  payment_key TEXT,                    -- a renewal's PaymentIntent, written when a refund or dispute of it is first matched; NULL for an order's grant, whose payment is the order's
  paid_amount INTEGER NOT NULL DEFAULT 0,      -- a renewal's: its invoice's amount_paid through fromMinorUnits, in whole units
  refunded_amount INTEGER NOT NULL DEFAULT 0,  -- a renewal's: its charge's cumulative amount_refunded, in whole units
  status TEXT NOT NULL DEFAULT 'active',   -- active | revoked
  created_at TEXT NOT NULL,
  revoked_at TEXT
);
CREATE UNIQUE INDEX idx_entitlements_invoice ON entitlements(invoice_id) WHERE invoice_id IS NOT NULL;
CREATE INDEX idx_entitlements_subject ON entitlements(subject_id, status);
CREATE INDEX idx_entitlements_owner ON entitlements(member_id, device_id, status);
CREATE INDEX idx_entitlements_payment_key ON entitlements(payment_key);
```

When something recurs:

```sql
CREATE TABLE subscriptions (
  id TEXT PRIMARY KEY,                 -- sub_<random>
  member_id TEXT NOT NULL,             -- a subscription needs an account to follow the person
  product_id TEXT NOT NULL,
  stripe_subscription_id TEXT NOT NULL UNIQUE,
  stripe_customer_id TEXT,
  status TEXT NOT NULL,                -- Stripe's: active | trialing | past_due | canceled | ...
  cancel_at_period_end INTEGER NOT NULL DEFAULT 0,
  current_period_start TEXT,
  current_period_end TEXT,
  currency TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);
```

A credits grant is the sum of `amount` over active `credits` entitlements minus what the project's own spend table consumed, floored at zero (the project keeps a `credit_uses` ledger when none exists).
An unlock is an active `unlock` entitlement for the subject whose order's `livemode` equals the deployment's mode; the same filter applies to credits and periods, so that sandbox test orders grant nothing once the site runs live.
A guest is identified by the project's guest cookie; a project without one gets `<app>_device`, a random id in a one-year `HttpOnly` cookie set by the orders route, and sign-in claims the entitlements of that device id as the new-app skill's guest path does.
The migration is applied locally in this phase and to the remote database before the code that needs it is pushed, as the deploy skill's rule says.
A ledger an earlier version of this skill built takes two more steps, both before the code that reads them is pushed.
A migration adds the `disputes` table and the three columns of `entitlements`, and sets `hooks_done_at` to `paid_at` on every order that has one (paid, refunded or disputed), or old orders run their paid hooks again; the old `dispute_status` column is left unread.
Then a one-off script reads Stripe and fills the rest.
Each renewal's grant takes, from its invoice's payment (`GET /v1/invoice_payments?invoice=<invoice_id>&status=paid`, or the invoice's own `payment_intent` and `amount_paid` on an API version before 2025-03-31), its `payment_key`, its `paid_amount` and,
from the charge (`GET /v1/payment_intents/<id>?expand[]=latest_charge`), its `refunded_amount` from `amount_refunded`, both amounts through `fromMinorUnits`: at 0 paid a refund of one unit revokes the whole grant, and a renewal's refunds were not recorded before.
Each subscription's order, whose `payment_key` stayed empty because its session had no PaymentIntent, takes its `payment_key` and `refunded_amount` the same way from the subscription's first invoice (`GET /v1/invoices?subscription=<stripe_subscription_id>`,
the one whose `billing_reason` is `subscription_create` and whose copy of the subscription's metadata names the order, paged to its oldest (`limit=100`, `starting_after`) since the list runs newest first, or read from the session found by the subscription (`GET /v1/checkout/sessions?subscription=<id>`, its `invoice`); none where a trial made it free).
Then every PaymentIntent key the ledger now holds, the orders' and the renewal grants' (a `free_` key has no payment and is skipped), gets its disputes (`GET /v1/disputes?payment_intent=<key>`) as `disputes` rows, with the script's time as `event_created`, so that no older event overwrites them.
Last, it runs `orderStateStatements` for every order and `renewalStateStatement` for every renewal grant it wrote a fact to, so that a fully refunded renewal is revoked and a dispute won on appeal gives its grant back.
The script runs with the sandbox key on the sandbox's ledger, and on the live one with the setup key and the rows access.md adds to it for this, rolled at the end of the phase as always.

## The Stripe client

`src/lib/payments/stripe.ts`: a `stripeFetch(path, { method, form, key?, idempotencyKey? })` over `fetch` with the key as a bearer header and `application/x-www-form-urlencoded` bodies (nested fields as `line_items[0][price]`), which throws an error carrying Stripe's `error.code`; no SDK, because the Workers bundle stays small and the REST shapes are what `stripe docs` prints.
On top of it: `createCheckoutSession(order, options)`, `retrieveCheckoutSession(id)` with `expand[]=payment_intent.latest_charge` and `expand[]=total_details.breakdown`, `findPrice(lookupKey)` (`GET /v1/prices?lookup_keys[]=<key>&active=true`,
cached for the request), `verifyWebhookSignature(rawBody, header, secret)` (HMAC-SHA256 over `<t>.<body>` with Web Crypto, five-minute tolerance, constant-time compare), and for subscriptions `getSubscription`, `cancelAtPeriodEnd`, `cancelNow`, `createPortalSession`.
The key comes from `STRIPE_SECRET_KEY` and the mode from `STRIPE_MODE` (`sandbox` or `live`, a var of the deployment and a line of the local secrets file) through the project's environment module;
`stripeConfigured()` is false when either is unset or when the key's prefix disagrees with the mode (`_live_` under `sandbox`, `_test_` under `live`), and then paid orders answer 503 "payments not ready" while free orders still work.
`expectedLivemode()` is true under `live`; every settlement compares it with the object's `livemode`.

`createCheckoutSession` builds the form of checkout.md "Hosted Checkout": the price by lookup key, else `price_data` with the product's name in the buyer's language; `mode` by the product's kind; `success_url` and `cancel_url` with the locale parameter the project uses; the order id in `client_reference_id`, `metadata` and `payment_intent_data` (or `subscription_data` for a recurring product);
`customer_email` for a member; `allow_promotion_codes=true`; `locale` from the buyer's locale when Stripe lists it; `managed_payments[enabled]` as the plan decided; `subscription_data[trial_period_days]` when the plan has a trial; `automatic_tax[enabled]=true` only when the plan says Stripe Tax is active.
The metadata carries the order id, the site's tag (`site`, the `PROJECT` of the price table, in each place the order id goes) and nothing about the buyer.
Where the plan says the account also takes payments for another site, the session carries the display name, the icon and logo by URL from the project's brand files (or none, where the account's are left unset) and, for a one-time product, the statement suffix of [access.md](/engineering/docs/stripe/access.md) "Several sites on one account", all set beside `PROJECT` and sent only when set;
a recurring product's whole descriptor is set there too, for the sync script.
The session names no `payment_method_types`, so that Checkout shows every method the account has on and the buyer's currency and country allow ([stripe-side.md](stripe-side.md) "Payment methods").

## The routes

- `POST /api/orders`: body `{ productId, subjectId?, locale? }`.
  Validates the product, finds the buyer (member session, else the guest cookie, set here when missing), fixes the currency from the market, runs the attribution providers (below) and stores their result in `attribution`,
  creates the order row as `pending` at the full price with the deployment's `livemode`, and creates the Checkout Session with the parameters of checkout.md's table (`adaptive_pricing[enabled]=false` among them) and answers `{ ok, orderId, url }`; the client navigates to `url`.
  One thing is paid for once, so before a row is made: a subject for which `isUnlocked` holds answers 409 with where it is, and, for a recurring product, a member for whom `hasActivePlan` holds is sent to the portal, since a second Checkout would bill them twice a period.
  A `pending` order of the same buyer, product, subject and currency made in the last day is used again, not made again (read by the subject's index, or the member's where there is no subject), and every session is created with its order's id as the `Idempotency-Key`:
  Stripe answers the first session to a repeated key while it keeps it, a day at least, which is a session's own default life (API reference "Idempotent requests", read 2026-12; not run), so a later press or tab opens the same payment page, and one session is paid once; two presses at one moment may still make two orders, settled and marked as two buyers' are.
  The saved answer is kept whatever it was, a `500` too, so an order whose session could not be created is set `failed`, its ended hooks run, and it is never used again; a repeat refused because the first is still in progress was not saved and is tried again.
  Where Stripe refuses the repeat because a parameter changed (the locale, a partner's code), a new order is made.
  Two buyers on two devices can still both pay for one subject: each is settled as it is, and the operator panel marks the later one.
  Rate limit: no more than six pending orders per subject or device in ten minutes.
  A partner link's code, when the project has them, is passed to Stripe as checkout.md says of promotion codes; an order Stripe completes with no payment (a 100 percent code) is settled by the same confirmation and webhook path, never by the app alone.
- `POST /api/payments/confirm`: body `{ sessionId }` from the success page.
  Retrieves the session, finds the order by `metadata.order_id` or `client_reference_id`, and settles as checkout.md "Confirming a payment" says: the session's `livemode` equals the deployment's; the currency equals the order's; `amount_subtotal` equals the order's amount in minor units;
  `amount_total` is the subtotal minus the discount Stripe reports, which is written to `discount_amount` with the code from the breakdown; `payment_status` is `paid`, or `no_payment_required` with a total of 0 for a free code; a session complete and `unpaid` (a delayed method) answers that the payment is being processed, and the webhook settles it later.
  A subscription sold with a trial is due nothing on its first day, so its session's amounts are not the price and the rule above would refuse it:
  there the price is checked on the subscription (`GET /v1/subscriptions/<id>`: its item's price `unit_amount` and `currency` equal the order's, its `trial_end` set, since by the time an event is worked the trial may be over), and the order is settled as a zero-amount one, the whole price as `discount_amount` and `method` `trial`, its money counted from the first paid renewal.
  Its `payment_status` is `paid`, for the trial's zero invoice (API reference, read 2026-12); what it carries in `amount_subtotal` and `amount_total` was not seen in a run: verification.md's subscription step reads them in the sandbox before this branch is trusted.
  Answers `{ ok }` to anyone with the session id and the order's product, grant and where to go next only when the caller's member session or guest cookie matches the order.
  An already paid order answers success without granting again; a refunded or disputed one answers 409, and the success page shows its own message for that case rather than "nothing was charged".
- `POST /api/webhooks/stripe`: raw body, signature check (503 when the secret is unset, 400 on a bad signature), an event whose `livemode` disagrees with the deployment's answered 200 ignored, then by event type as checkout.md "The webhook endpoint" lists;
  every handler first writes its `payment_events` row if it is absent (`INSERT ... ON CONFLICT(id) DO NOTHING`, with no `processed_at`), then reads the row's `processed_at`: set, the delivery answers 200 "duplicate event";
  unset, the event is worked, now or again, and `processed_at` is set when the work is done; a handler that throws leaves the row and answers 500; otherwise 200 with a one-word result.
  A row deleted on failure does not hold: a Worker stopped between the insert and the delete (a limit, an eviction, a delete that fails) leaves it, and the retry is answered 200 with the payment unsettled.
  The row is no lock, so an event may be worked twice, after a stop or by two deliveries at once, and every change a handler makes is a conditional write or one set from the row's own facts ("Settlement and entitlements", below).
  Unknown types answer 200 ignored, and so does an object tagged for another site, the tag read from the event's own object.
  The checkout handler applies the same amount rule as the confirmation, and so does `checkout.session.async_payment_succeeded`.
  The failures and expiries are recorded from the first build, since without them the figures show who paid and never why the others did not:
  each event finds its order by its own object's `metadata` (the session's, or the PaymentIntent's from `payment_intent_data`) and the site's tag, and writes its `payment_events` row with that order, a failed attempt's code, decline code and method in `detail`;
  `checkout.session.expired` then moves the order by `UPDATE orders SET status = 'expired' WHERE id = ? AND status = 'pending'`, `checkout.session.async_payment_failed` the same to `failed`, and `payment_intent.payment_failed` changes no status.
  An update of the two that changed the row (`meta.changes`) runs the ended hooks with the order ("Settlement and entitlements", below).
  A refund or a dispute event is matched by its `payment_intent` to the payment it concerns, the first of these that holds: an order's `payment_key` (the order's own payment); a grant's `payment_key` (a renewal's); the session found by it (`GET /v1/checkout/sessions?payment_intent=<id>`), whose order, still `pending`, is settled from it first, as checkout.md says;
  the invoice it paid (`GET /v1/invoice_payments?payment[type]=payment_intent&payment[payment_intent]=<id>`, or on an API version before 2025-03-31 the charge's `invoice`, a reader looking in both, where a dispute, whose object names no invoice, fetches its charge first with `GET /v1/charges/<id>`;
  then `GET /v1/invoices/<invoice>`), whose copy of the subscription's metadata names the order and the site (access.md "Several sites on one account" says where it sits).
  On that invoice, `billing_reason` `subscription_create` is the order's own payment: the `payment_intent` becomes the order's `payment_key` where it has none, and an order still `pending` is settled first from the session found by its subscription (`GET /v1/checkout/sessions?subscription=<id>`);
  `subscription_cycle` is a renewal's: its grant is written first as `invoice.paid` writes it, which changes nothing where it exists, and the `payment_intent` becomes the grant's `payment_key`; any other reason bought no grant, and the event is logged and answered 200.
  A dispute carries no tag, nor does a subscription's charge: the site is the one the matched order, session or invoice names, and an event that matches nothing of this site's is answered 200 ignored.
  Once a payment's key is written, its later events match without a call.
- Subscriptions: `POST /api/subscription/cancel` (period end), `POST /api/subscription/portal` (a portal session URL), both for the signed-in member.

## Settlement and entitlements

`src/lib/payments/settle.ts`: `settleOrder(order, session)` marks the row paid with the payment key, method, buyer's email, discount and code, inserts the entitlement row with `granted` and `amount` both what the product grants (or upserts the subscription from Stripe's object for a period grant), and calls the hooks.
Every change is a conditional write, so that a second run, or a run beside it, changes nothing.
A D1 `batch` is one transaction whose statements all run whatever the first one changed, so each statement carries its own condition.
The order moves by `UPDATE orders SET status = 'paid', ... WHERE id = ? AND status = 'pending'`, batched with its grant, `INSERT INTO entitlements (...) SELECT 'ent_' || id, ... FROM orders WHERE id = ? AND status = 'paid' ON CONFLICT(id) DO NOTHING`.
Then whoever finds the order `paid` with `hooks_done_at` empty runs the paid hooks, the caller whose update changed the row (its result's `meta.changes`) or any later path, and sets the mark once they returned (`UPDATE orders SET hooks_done_at = ? WHERE id = ? AND hooks_done_at IS NULL`), before the event's `processed_at`:
a Worker stopped between the settling update and the hooks leaves the mark empty, and the retry, whose conditional update changes nothing, still runs them.
A renewal's grant carries its `invoice_id` and what the invoice was paid (`amount_paid` through `fromMinorUnits`) as its `paid_amount`, under the id `ent_<invoice id>`, inserted with `ON CONFLICT DO NOTHING` and no conflict target, which covers the partial index and the primary key alike; a target would have to repeat the index's `WHERE` (`ON CONFLICT(invoice_id) WHERE invoice_id IS NOT NULL`).

A refund and a dispute follow one rule, so that their events, which come in any order and may be worked twice, end in the same grant.
Each concerns one payment, matched as the webhook route says: an order's own (a one-time order, or a subscription's first invoice), whose facts are kept on the order and whose grant is `ent_<order id>`, or a renewal's, whose facts are kept on its grant `ent_<invoice id>`.
First the event records its fact, and a fact only moves forward.
`charge.refunded` raises the refunded total to the event's `amount_refunded` in whole units (`fromMinorUnits`): `UPDATE orders SET refunded_amount = ?2 WHERE id = ?1 AND refunded_amount < ?2`, or the same on `entitlements` for a renewal.
A payment can have several disputes, each with its own id, and a lost one can still be won on appeal, so every `charge.dispute.*` event writes its dispute's status by the dispute's id with the event's `created` time, and only a newer event's status replaces the one there; within the same second a final status (`won`, `lost`, `warning_closed`, `prevented`) replaces an open one:

```sql
INSERT INTO disputes (id, order_id, grant_id, status, event_created, updated_at) VALUES (?1, ?2, ?3, ?4, ?5, ?6)
  ON CONFLICT(id) DO UPDATE SET status = excluded.status, event_created = excluded.event_created, updated_at = excluded.updated_at
  WHERE excluded.event_created > disputes.event_created
     OR (excluded.event_created = disputes.event_created
         AND excluded.status IN ('won', 'lost', 'warning_closed', 'prevented')
         AND disputes.status NOT IN ('won', 'lost', 'warning_closed', 'prevented'));
```

Then, in the same batch, the event sets the payment's status and grant from its facts as they now stand, by statements guarded only by the id.
For an order's own payment `orderStateStatements(orderId, now)` returns two, the first bound to `(orderId)` and the second to `(orderId, now)`; for a renewal's, `renewalStateStatement(grantId, now)` returns one, bound to `(grantId, now)`: D1 fails a batch whose statement is bound with more or fewer values than its parameters.
A discount or a refund in whole units can carry decimals (5.60 off a price of 8), and float sums of them miss an exact comparison (8 - 5.6 is 2.4000000000000004), so the statements compare and divide in thousandths, rounded, which holds every currency's minor unit:

```sql
UPDATE orders SET status = CASE
    WHEN EXISTS (SELECT 1 FROM disputes WHERE grant_id = 'ent_' || ?1
      AND status NOT IN ('won', 'warning_closed', 'prevented')) THEN 'disputed'
    WHEN round(refunded_amount * 1000) >= round((amount - discount_amount) * 1000) THEN 'refunded'
    ELSE 'paid' END
  WHERE id = ?1 AND status IN ('paid', 'refunded', 'disputed');
UPDATE entitlements SET
    status = CASE WHEN o.status = 'paid' THEN 'active' ELSE 'revoked' END,
    amount = CASE WHEN o.status = 'paid'
      THEN granted * CAST(round((o.amount - o.discount_amount - o.refunded_amount) * 1000) AS INTEGER)
        / CAST(round((o.amount - o.discount_amount) * 1000) AS INTEGER)
      ELSE 0 END,
    revoked_at = CASE WHEN o.status = 'paid' THEN NULL ELSE coalesce(revoked_at, ?2) END
  FROM orders AS o
  WHERE o.id = ?1 AND entitlements.id = 'ent_' || o.id;
```

```sql
UPDATE entitlements SET
    status = CASE WHEN r.revoke THEN 'revoked' ELSE 'active' END,
    amount = CASE WHEN r.revoke THEN 0
      ELSE granted * CAST(round((paid_amount - refunded_amount) * 1000) AS INTEGER)
        / CAST(round(paid_amount * 1000) AS INTEGER) END,
    revoked_at = CASE WHEN r.revoke THEN coalesce(revoked_at, ?2) ELSE NULL END
  FROM (SELECT e.id, EXISTS (SELECT 1 FROM disputes d WHERE d.grant_id = e.id
          AND d.status NOT IN ('won', 'warning_closed', 'prevented'))
        OR round(e.refunded_amount * 1000) >= round(e.paid_amount * 1000) AS revoke
      FROM entitlements AS e WHERE e.id = ?1) AS r
  WHERE entitlements.id = r.id;
```

Any of the payment's disputes still open (`needs_response`, `under_review`, `appeal_needs_response`, `appeal_under_review`, or an inquiry's `warning_needs_response`, `warning_under_review`) or `lost` revokes the grant, and so does a full refund; `won`, `warning_closed` and `prevented` hold nothing back.
Otherwise the grant is active and holds the share of `granted` that the unrefunded part of the payment leaves, worked out from `granted`, never from `amount`.
A refund or a dispute of a subscription's charge does not end the subscription by itself; the operator decides whether to, with the immediate cancellation of checkout.md "Subscriptions".
The handler whose fact write changed a row (its `meta.changes`) calls `onRefunded` or `onDisputed`, with the order and, for a renewal, its grant, and so does one that works its event again after a stop (its `payment_events` row was there without `processed_at`), since that retry's write changes nothing.

`src/lib/payments/entitlements.ts` is what pages ask: `isUnlocked(subjectId)`, `creditsOf(person)`, `hasActivePlan(memberId)` (status active or trialing, and the period end plus a 72-hour grace in the future).

`src/lib/payments/hooks.ts`: `onPaid`, `onRefunded`, `onDisputed`, `onEnded` as arrays of async functions `(order, context)` that never throw into the caller (each wrapped, failures logged),
and `attributionProviders` as functions `(request, draftOrder) => Record<string, string>` whose results are merged into the order's `attribution` JSON at creation, so that the webhook, which is not the buyer's request, finds there what the browser knew.
Both settlement paths, the return confirmation and the webhook, call the same paid hooks, by the order's `hooks_done_at` mark (above): a path that finds the order paid with the mark set returns without them and one that finds it empty runs them, so they run again after a stop and may run twice where two paths meet, and a hook that needs a retry retries itself;
a hook that must run once per order guards itself with a row in `payment_events` (`notify:<order id>`, `capi:<order id>`) written, with `processed_at`, after its work succeeded.
`onEnded` runs when an order leaves `pending` unpaid, to `expired` or `failed`: from the webhook's update that changed the row, and from the orders route where the session could not be created.
It is where what was stored with the order for a payment that will not come is emptied; its work is an update that may run twice.
The hooks are where other integrations attach: the ads integration adds an attribution provider, a paid hook that sends the purchase event and an ended hook that empties what it stored for that event;
a notification (an operator's chat message, a receipt email) is a guarded paid hook.

## The pages

- The buy surface where the plan put it: the product's name, price in the buyer's currency formatted by the project's money formatter, the list price struck through when there is one, a note on the payment page's provider, and the button that posts to `/api/orders` and navigates to the URL.
  Whether content is paid is decided by a configuration var, `PAYMENTS_ENABLED` (`false` while the user wants the content free before the live switch, `true` from the switch), never by whether a key is set:
  with the var on and the key or the mode missing, the paid part stays locked and the button says payments are unavailable (the orders route answers 503), so that a lost secret never gives paid content away.
- `/pay/success`: reads `session_id`, posts to confirm, shows what was bought and a link to it, or that a delayed payment is being processed; `noindex`, out of the sitemap.
  `/pay/fail`: a plain message and the way back; `noindex`.
  Receipts are Stripe's emails, not a page of the site.
- The refund page per locale with the policy the user chose, linked from the buy surface and the footer; the terms page names the seller of record; the privacy page's payments paragraph says that Stripe processes the card and what the site keeps (an email, an amount, never a card number).
  A project without legal pages gets them here, in their smallest honest form, because the payment page links them.
- An account page section, when members exist: the orders, the subscription's status and period, the cancel and portal buttons.

## Secrets and configuration

The project's local secrets example file gains the names with comments: `STRIPE_SECRET_KEY` (the sandbox's key locally, the restricted runtime key on the Worker), `STRIPE_WEBHOOK_SECRET` (the CLI listener's locally, the endpoint's on the Worker), `STRIPE_MODE` (`sandbox` locally; on the Worker a var in the Wrangler configuration, `sandbox` until the live switch sets `live`).
When the Wrangler configuration declares `secrets.required`, the two secret names are added there, since local development loads only the listed names.
On a typed project (`cloudflare.config.ts`, what `cloudflare-new-app` writes) the two secrets are declared with `bindings.secret()` and the mode is `STRIPE_MODE: bindings.text("sandbox")` ([platform.md](/engineering/docs/cloudflare/platform.md) "The configuration file"), and the secrets go to the Worker by automation.md's `cf` form;
its dev server handed a local webhook route the declared names alone (seen 2026-12; the text binding was not run).
`DEPLOY.md`'s secrets section and `docs/payments.md` list them.
No key goes into the configuration's plain variables (`vars`, or `bindings.text` in the typed file).

## The sync script

`scripts/stripe/sync.mjs` imports `src/config/pricing.ts` directly (Node strips types on the current LTS; `--experimental-strip-types` on an older one) and syncs products and prices as [stripe-side.md](stripe-side.md) says, with the key in `STRIPE_API_KEY`.

## Tests

`tests/payments.test.ts`, run by the project's test script: the minor-unit conversion in both directions for a zero-decimal and a decimal currency; the lookup key format; the signature check accepts a correct signature and rejects a wrong one and an old timestamp; the amount rule accepts a session whose total is the subtotal minus a discount and refuses one whose subtotal differs from the order;
a session or an event whose `livemode` disagrees with the mode variable settles nothing; a key of the other mode makes `stripeConfigured()` false; the webhook's idempotency (the same event twice settles once, an event whose row has no `processed_at` is worked again and settles once, and a renewal's invoice worked twice grants once) against an in-memory database;
an event tagged for another site settles nothing; an expiry moves only a `pending` order, to `expired`, and runs the ended hooks only when it moved one,
a failed attempt's row carries its codes and changes no order's status, and a delayed payment's success settles once by the amount rule; a settlement stopped after its update and before its hooks runs them on the event's retry, once the mark is set never again;
every order of a dispute's creation, its close as won or lost, a partial and a full refund, with redeliveries mixed in, ends in the same grant, the one the final facts call for, also on an order whose percent code left a discount with decimals; two disputes on one payment keep the grant revoked while either is open or lost, and a lost one won later restores it whichever of its events comes first;
a refund and a dispute of a subscription's first charge and of a renewal's are matched through the invoice (a stubbed Stripe answering the invoice payment and the invoice) and change only that payment's grant; each statement of those batches is bound with exactly as many values as its highest parameter number, which D1 requires:
the stack's in-memory D1 fails such a batch itself, and a test on a plain SQLite driver checks the count, since node:sqlite binds a missing one as NULL;
the Checkout form for a one-time and a recurring product carries the order id and the site's tag in every place, the promotion code switch and the Managed Payments field, and no buyer data in metadata; the confirmation reveals the grant only to the matching cookie;
the orders route refuses an unlocked subject and a member with an active plan, and gives a second press the pending order it has; a trial's session settles by the subscription's price and counts as no revenue; the dictionary of product copy has every locale.

## `docs/payments.md` template

```markdown
# Payments

Stripe account <id, country, settlement currency>; API version <from the probe>. Mode: <sandbox only | sandbox and live>. Seller of record: <the business | Stripe (Managed Payments)>. Refund policy: <the policy>. Site tag: <tag>; account shared with: <no other site | the sites>.

## What is sold
| Product | Kind | Grants | Prices | Lookup keys |
|---|---|---|---|---|

## Stripe objects
Sandbox: products <ids>, prices <ids>, promotion code <code> (test, free); webhook: the CLI listener locally, endpoint <id> at <url> while the deployed site ran on the sandbox key.
Live: products <ids>, prices <ids>, webhook endpoint <id> at <url>. Keys: the runtime key on the Worker; the setup key rolled on <day>. Live check: <a real purchase of <product> and its refund on <day> | declined on <day> | not offered yet>.
Sync: `node scripts/stripe/sync.mjs` with the mode's key in `STRIPE_API_KEY` (creates or updates by id and lookup key).

## Flow
Buy button on <page> -> POST /api/orders -> Stripe Checkout -> /pay/success -> POST /api/payments/confirm; backup and refunds through POST /api/webhooks/stripe (events: ...). The deployment's mode is STRIPE_MODE; nothing of the other mode settles.

## Money
Orders table: the funnel, with the checkouts that expired and the failed attempts' decline codes, which say why buyers did not pay; an order whose dispute took the money (a chargeback open or lost, not an inquiry) counts as refunded until the dispute is won. Settled revenue: Stripe's balance transactions (see the ledger page of the pack); the operator panel syncs them. Zero-amount orders are excluded from the numbers. On a shared account the ledger is read by this site's tag.

## Operator panel (spec)
Orders list (search by email or id, status, amounts, discount, refund and dispute state, a paid order whose subject an earlier paid order already unlocked marked as paid twice, failed attempts, the PaymentIntent id linked to Stripe's dashboard page); checkouts started, expired and failed by day, with the decline codes; a refund action that calls POST /v1/refunds with the order's payment key, confirmed and audited; revenue by day and market from the ledger; webhook health (last events, the endpoint's status); subscriptions with status and period. A key with Balance Transactions Read, Charges Read, PaymentIntents Read and Webhook Endpoints Read for the figures; a key with Refunds Write and PaymentIntents Read only where the panel refunds.

## Done by a person
<the dashboard checklist with the menu paths of the day, ticked as GET /v1/account shows them set>
```
