# The payments code

What the build phase writes into the project, file by file, so that a fresh agent produces the same shape: the price table, the ledger, the Stripe client, the checkout and return routes, the webhook, the entitlements and their hooks, the pages, the secrets' names and the tests. The structure follows the layout `cloudflare-new-app` leaves (`src/config/`, `src/lib/`, `src/app/`, `migrations/`); a project of another shape gets the same modules in its own places, and a piece this page leans on that the project lacks (a `Dict` type for locale-complete copy, a money formatter, an environment module, a guest cookie, a check script, legal pages) is added in its smallest form and named in the plan rather than skipped. The facts behind each piece are in [checkout.md](/engineering/docs/stripe/checkout.md).

## The price table

`src/config/pricing.ts`, the one place a price lives; its shape as data is [pricing.example.json](../assets/pricing.example.json):

- `PROJECT`: the Worker's `name` from the Wrangler configuration, the prefix of Stripe product ids (`<project>-<product id>`).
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
  status TEXT NOT NULL DEFAULT 'pending',       -- pending | paid | refunded | disputed | canceled
  payment_key TEXT,                    -- the PaymentIntent id (`free_<session id>` for an order Stripe completed with no payment)
  method TEXT,                         -- card, link, ... from the charge; 'code' for a free order
  buyer_email TEXT,                    -- from Checkout's customer_details for a guest
  refunded_amount INTEGER NOT NULL DEFAULT 0,  -- Stripe's cumulative amount_refunded through fromMinorUnits, in whole units as amount is; never Stripe's minor units
  dispute_status TEXT,                 -- the dispute's Stripe status: the first an event carried, then its final one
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
  detail TEXT,
  created_at TEXT NOT NULL,            -- when the event was received
  processed_at TEXT                    -- set when its handler finished; NULL: worked again on the next delivery
);
CREATE INDEX idx_payment_events_order ON payment_events(order_id, created_at);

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
  status TEXT NOT NULL DEFAULT 'active',   -- active | revoked
  created_at TEXT NOT NULL,
  revoked_at TEXT
);
CREATE UNIQUE INDEX idx_entitlements_invoice ON entitlements(invoice_id) WHERE invoice_id IS NOT NULL;
CREATE INDEX idx_entitlements_subject ON entitlements(subject_id, status);
CREATE INDEX idx_entitlements_owner ON entitlements(member_id, device_id, status);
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

A credits grant is the sum of `amount` over active `credits` entitlements minus what the project's own spend table consumed, floored at zero (the project keeps a `credit_uses` ledger when none exists). An unlock is an active `unlock` entitlement for the subject whose order's `livemode` equals the deployment's mode; the same filter applies to credits and periods, so that sandbox test orders grant nothing once the site runs live. A guest is identified by the project's guest cookie; a project without one gets `<app>_device`, a random id in a one-year `HttpOnly` cookie set by the orders route, and sign-in claims the entitlements of that device id as the new-app skill's guest path does. The migration is applied locally in this phase and to the remote database before the code that needs it is pushed, as the deploy skill's rule says.

## The Stripe client

`src/lib/payments/stripe.ts`: a `stripeFetch(path, { method, form, key?, idempotencyKey? })` over `fetch` with the key as a bearer header and `application/x-www-form-urlencoded` bodies (nested fields as `line_items[0][price]`), which throws an error carrying Stripe's `error.code`; no SDK, because the Workers bundle stays small and the REST shapes are what `stripe docs` prints. On top of it: `createCheckoutSession(order, options)`, `retrieveCheckoutSession(id)` with `expand[]=payment_intent.latest_charge` and `expand[]=total_details.breakdown`, `findPrice(lookupKey)` (`GET /v1/prices?lookup_keys[]=<key>&active=true`, cached for the request), `verifyWebhookSignature(rawBody, header, secret)` (HMAC-SHA256 over `<t>.<body>` with Web Crypto, five-minute tolerance, constant-time compare), and for subscriptions `getSubscription`, `cancelAtPeriodEnd`, `cancelNow`, `createPortalSession`. The key comes from `STRIPE_SECRET_KEY` and the mode from `STRIPE_MODE` (`sandbox` or `live`, a var of the deployment and a line of the local secrets file) through the project's environment module; `stripeConfigured()` is false when either is unset or when the key's prefix disagrees with the mode (`_live_` under `sandbox`, `_test_` under `live`), and then paid orders answer 503 "payments not ready" while free orders still work. `expectedLivemode()` is true under `live`; every settlement compares it with the object's `livemode`.

`createCheckoutSession` builds the form of checkout.md "Hosted Checkout": the price by lookup key, else `price_data` with the product's name in the buyer's language; `mode` by the product's kind; `success_url` and `cancel_url` with the locale parameter the project uses; the order id in `client_reference_id`, `metadata` and `payment_intent_data` (or `subscription_data` for a recurring product); `customer_email` for a member; `allow_promotion_codes=true`; `locale` from the buyer's locale when Stripe lists it; `managed_payments[enabled]` as the plan decided; `subscription_data[trial_period_days]` when the plan has a trial; `automatic_tax[enabled]=true` only when the plan says Stripe Tax is active. The metadata carries the order id, the site's tag (`site`, the `PROJECT` of the price table, in each place the order id goes) and nothing about the buyer. Where the plan says the account also takes payments for another site, the session carries the display name and, for a one-time product, the statement suffix of [access.md](/engineering/docs/stripe/access.md) "Several sites on one account", both set beside `PROJECT` and sent only when set; a recurring product's whole descriptor is set there too, for the sync script.

## The routes

- `POST /api/orders`: body `{ productId, subjectId?, locale? }`. Validates the product, finds the buyer (member session, else the guest cookie, set here when missing), fixes the currency from the market, runs the attribution providers (below) and stores their result in `attribution`, creates the order row as `pending` at the full price with the deployment's `livemode`, and creates the Checkout Session with the parameters of checkout.md's table (`adaptive_pricing[enabled]=false` among them) and answers `{ ok, orderId, url }`; the client navigates to `url`. Rate limit: no more than six pending orders per subject or device in ten minutes. A partner link's code, when the project has them, is passed to Stripe as checkout.md says of promotion codes; an order Stripe completes with no payment (a 100 percent code) is settled by the same confirmation and webhook path, never by the app alone.
- `POST /api/payments/confirm`: body `{ sessionId }` from the success page. Retrieves the session, finds the order by `metadata.order_id` or `client_reference_id`, and settles as checkout.md "Confirming a payment" says: the session's `livemode` equals the deployment's; the currency equals the order's; `amount_subtotal` equals the order's amount in minor units; `amount_total` is the subtotal minus the discount Stripe reports, which is written to `discount_amount` with the code from the breakdown; `payment_status` is `paid`, or `no_payment_required` with a total of 0 for a free code. Answers `{ ok }` to anyone with the session id and the order's product, grant and where to go next only when the caller's member session or guest cookie matches the order. An already paid order answers success without granting again; a refunded or disputed one answers 409, and the success page shows its own message for that case rather than "nothing was charged".
- `POST /api/webhooks/stripe`: raw body, signature check (503 when the secret is unset, 400 on a bad signature), an event whose `livemode` disagrees with the deployment's answered 200 ignored, then by event type as checkout.md "The webhook endpoint" lists; every handler first writes its `payment_events` row if it is absent (`INSERT ... ON CONFLICT(id) DO NOTHING`, with no `processed_at`), then reads the row's `processed_at`: set, the delivery answers 200 "duplicate event"; unset, the event is worked, now or again, and `processed_at` is set when the work is done; a handler that throws leaves the row and answers 500; otherwise 200 with a one-word result. A row deleted on failure does not hold: a Worker stopped between the insert and the delete (a limit, an eviction, a delete that fails) leaves it, and the retry is answered 200 with the payment unsettled. The row is no lock, so an event may be worked twice, after a stop or by two deliveries at once, and every change a handler makes is a conditional write or one set from the row's own facts ("Settlement and entitlements", below). Unknown types answer 200 ignored, and so does an object tagged for another site: the tag is read from the event's own object, and a dispute, which carries none, is this site's when its `payment_intent` is an order's payment key or, with no such order (one still `pending`), when the session found by that `payment_intent` carries this site's tag. The checkout handler applies the same amount rule as the confirmation; a refund or dispute handler that meets an order still `pending` settles it from its session first, as checkout.md says.
- Subscriptions: `POST /api/subscription/cancel` (period end), `POST /api/subscription/portal` (a portal session URL), both for the signed-in member.

## Settlement and entitlements

`src/lib/payments/settle.ts`: `settleOrder(order, session)` marks the row paid with the payment key, method, buyer's email, discount and code, inserts the entitlement row with `granted` and `amount` both what the product grants (or upserts the subscription from Stripe's object for a period grant), and calls the hooks. Every change is a conditional write, so that a second run, or a run beside it, changes nothing. A D1 `batch` is one transaction whose statements all run whatever the first one changed, so each statement carries its own condition. The order moves by `UPDATE orders SET status = 'paid', ... WHERE id = ? AND status = 'pending'`, batched with its grant, `INSERT INTO entitlements (...) SELECT 'ent_' || id, ... FROM orders WHERE id = ? AND status = 'paid' ON CONFLICT(id) DO NOTHING`, and only the caller whose update changed a row (its result's `meta.changes`) calls the hooks. A renewal's grant carries its `invoice_id`, under the id `ent_<invoice id>`, inserted with `ON CONFLICT DO NOTHING` and no conflict target, which covers the partial index and the primary key alike; a target would have to repeat the index's `WHERE` (`ON CONFLICT(invoice_id) WHERE invoice_id IS NOT NULL`).

A refund and a dispute follow one rule, so that their events, which come in any order and may be worked twice, end in the same grant. The rule covers a one-time order with one dispute: several disputes on one payment, a dispute won late after it was lost, and a subscription's charges are not handled yet. First the event records its fact on the order, and a fact only moves forward. `charge.refunded` raises `refunded_amount` to the event's `amount_refunded` in whole units (`fromMinorUnits`): `UPDATE orders SET refunded_amount = ?2 WHERE id = ?1 AND refunded_amount < ?2`. `charge.dispute.created` writes the dispute's status only where `dispute_status IS NULL`. `charge.dispute.closed` writes its final status (`won`, `lost`, `warning_closed`) wherever the row holds none of these yet: `... AND (dispute_status IS NULL OR dispute_status NOT IN ('won', 'lost', 'warning_closed'))`, where `IS NULL` is needed because `NOT IN` never passes a NULL. So a close that comes before its creation still counts, and a creation that comes after it changes nothing. Then, in the same batch, the event sets the order's status and its grant from the row as it now stands, by two statements that are the same for all three events and guarded only by the order id. `orderStateStatements(orderId, now)` returns them, the first bound to `(orderId)` and the second to `(orderId, now)`: D1 fails a batch whose statement is bound with more or fewer values than its parameters. A discount or a refund in whole units can carry decimals (5.60 off a price of 8), and float sums of them miss an exact comparison (8 - 5.6 is 2.4000000000000004), so the statements compare and divide in thousandths, rounded, which holds every currency's minor unit:

```sql
UPDATE orders SET status = CASE
    WHEN dispute_status IS NOT NULL AND dispute_status NOT IN ('won', 'warning_closed', 'prevented') THEN 'disputed'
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

A dispute still open (`needs_response`, `under_review`, or an inquiry's `warning_needs_response`, `warning_under_review`) or `lost` revokes the grant, and so does a full refund; `won`, `warning_closed` and `prevented` hold nothing back. Otherwise the grant is active and holds the share of `granted` that the unrefunded part of the payment leaves, worked out from `granted`, never from `amount`. Only the handler whose fact write changed the row (its `meta.changes`) calls `onRefunded` or `onDisputed`.

`src/lib/payments/entitlements.ts` is what pages ask: `isUnlocked(subjectId)`, `creditsOf(person)`, `hasActivePlan(memberId)` (status active or trialing, and the period end plus a 72-hour grace in the future).

`src/lib/payments/hooks.ts`: `onPaid`, `onRefunded`, `onDisputed` as arrays of async functions `(order, context)` that never throw into the caller (each wrapped, failures logged), and `attributionProviders` as functions `(request, draftOrder) => Record<string, string>` whose results are merged into the order's `attribution` JSON at creation, so that the webhook, which is not the buyer's request, finds there what the browser knew. Both settlement paths, the return confirmation and the webhook, call the same hooks, and only the path that moves the order to `paid` runs them: a path that finds the order already paid returns without them, so a hook that needs a retry retries itself; a hook that must run once per order guards itself with a row in `payment_events` (`notify:<order id>`, `capi:<order id>`) written, with `processed_at`, after its work succeeded. The hooks are where other integrations attach: the ads integration adds an attribution provider and a paid hook that sends the purchase event; a notification (an operator's chat message, a receipt email) is a guarded paid hook.

## The pages

- The buy surface where the plan put it: the product's name, price in the buyer's currency formatted by the project's money formatter, the list price struck through when there is one, a note on the payment page's provider, and the button that posts to `/api/orders` and navigates to the URL. Whether content is paid is decided by a configuration var, `PAYMENTS_ENABLED` (`false` while the user wants the content free before the live switch, `true` from the switch), never by whether a key is set: with the var on and the key or the mode missing, the paid part stays locked and the button says payments are unavailable (the orders route answers 503), so that a lost secret never gives paid content away.
- `/pay/success`: reads `session_id`, posts to confirm, shows what was bought and a link to it; `noindex`, out of the sitemap. `/pay/fail`: a plain message and the way back; `noindex`. Receipts are Stripe's emails, not a page of the site.
- The refund page per locale with the policy the user chose, linked from the buy surface and the footer; the terms page names the seller of record; the privacy page's payments paragraph says that Stripe processes the card and what the site keeps (an email, an amount, never a card number). A project without legal pages gets them here, in their smallest honest form, because the payment page links them.
- An account page section, when members exist: the orders, the subscription's status and period, the cancel and portal buttons.

## Secrets and configuration

The project's local secrets example file gains the names with comments: `STRIPE_SECRET_KEY` (the sandbox's key locally, the restricted runtime key on the Worker), `STRIPE_WEBHOOK_SECRET` (the CLI listener's locally, the endpoint's on the Worker), `STRIPE_MODE` (`sandbox` locally; on the Worker a var in the Wrangler configuration, `sandbox` until the live switch sets `live`). When the Wrangler configuration declares `secrets.required`, the two secret names are added there, since local development loads only the listed names. `DEPLOY.md`'s secrets section and `docs/payments.md` list them. No key goes into `wrangler.jsonc`'s `vars`.

## The sync script

`scripts/stripe/sync.mjs` imports `src/config/pricing.ts` directly (Node strips types on the current LTS; `--experimental-strip-types` on an older one) and syncs products and prices as [stripe-side.md](stripe-side.md) says, with the key in `STRIPE_API_KEY`.

## Tests

`tests/payments.test.ts`, run by the project's test script: the minor-unit conversion in both directions for a zero-decimal and a decimal currency; the lookup key format; the signature check accepts a correct signature and rejects a wrong one and an old timestamp; the amount rule accepts a session whose total is the subtotal minus a discount and refuses one whose subtotal differs from the order; a session or an event whose `livemode` disagrees with the mode variable settles nothing; a key of the other mode makes `stripeConfigured()` false; the webhook's idempotency (the same event twice settles once, an event whose row has no `processed_at` is worked again and settles once, and a renewal's invoice worked twice grants once) against an in-memory database; an event tagged for another site settles nothing; every order of a dispute's creation, its close as won or lost, a partial and a full refund, with redeliveries mixed in, ends in the same grant, the one the final facts call for, also on an order whose percent code left a discount with decimals; each statement of those batches is bound with exactly as many values as its highest parameter number, which D1 requires: the stack's in-memory D1 fails such a batch itself, and a test on a plain SQLite driver checks the count, since node:sqlite binds a missing one as NULL; the Checkout form for a one-time and a recurring product carries the order id and the site's tag in every place, the promotion code switch and the Managed Payments field, and no buyer data in metadata; the confirmation reveals the grant only to the matching cookie; the dictionary of product copy has every locale.

## `docs/payments.md` template

```markdown
# Payments

Stripe account <id, country, settlement currency>; API version <from the probe>. Mode: <sandbox only | sandbox and live>. Seller of record: <the business | Stripe (Managed Payments)>. Refund policy: <the policy>. Site tag: <tag>; account shared with: <no other site | the sites>.

## What is sold
| Product | Kind | Grants | Prices | Lookup keys |
|---|---|---|---|---|

## Stripe objects
Sandbox: products <ids>, prices <ids>, promotion code <code> (test, free); webhook: the CLI listener locally, endpoint <id> at <url> while the deployed site ran on the sandbox key.
Live: products <ids>, prices <ids>, webhook endpoint <id> at <url>. Keys: the runtime key on the Worker; the setup key rolled on <day>.
Sync: `node scripts/stripe/sync.mjs` with the mode's key in `STRIPE_API_KEY` (creates or updates by id and lookup key).

## Flow
Buy button on <page> -> POST /api/orders -> Stripe Checkout -> /pay/success -> POST /api/payments/confirm; backup and refunds through POST /api/webhooks/stripe (events: ...). The deployment's mode is STRIPE_MODE; nothing of the other mode settles.

## Money
Orders table: the funnel. Settled revenue: Stripe's balance transactions (see the ledger page of the pack); the operator panel syncs them. Zero-amount orders are excluded from the numbers. On a shared account the ledger is read by this site's tag.

## Operator panel (spec)
Orders list (search by email or id, status, amounts, discount, refund and dispute state, the PaymentIntent id linked to Stripe's dashboard page); a refund action that calls POST /v1/refunds with the order's payment key, confirmed and audited; revenue by day and market from the ledger; webhook health (last events, the endpoint's status); subscriptions with status and period. A key with Balance Transactions Read, Charges Read, PaymentIntents Read and Webhook Endpoints Read for the figures; a key with Refunds Write and PaymentIntents Read only where the panel refunds.

## Done by a person
<the dashboard checklist with the menu paths of the day, ticked as GET /v1/account shows them set>
```
