# M5: Launch

One stage of the [roadmap](../roadmap.md): what each status means is said there.

| Job | Skill | Area | Tool family | Status |
|---|---|---|---|---|
| "Put this project live on Cloudflare." | [`cloudflare-deploy`](../../engineering/skills/cloudflare-deploy/) | engineering | Cloudflare | done |
| "Take payments on the site." | [`stripe-payments`](../../engineering/skills/stripe-payments/) | engineering | Stripe | done |
| "Deploy the site elsewhere." Vercel, or the Higgsfield website builder's deploy. | | engineering | Vercel or the Higgsfield website builder | candidate |
| "Submit the app and write the listing." Metadata, screenshots, review notes, the listing's words and keywords. | | engineering, marketing | App Store Connect and Google Play Console | candidate |
| "Launch on Product Hunt." The page, the assets, the schedule, the first comment. | | marketing | Product Hunt | candidate |

## Coverage

What a fresh run reached and what no run has, a skill each, kept as [the roadmap](../roadmap.md) says.

- `cloudflare-deploy` (1.9): a fresh run put the app of the new-app skill's second run live (2026-10): the token, D1, the secrets, the first deploy, a hostname under an existing zone, the repository connection with a build on every push, analytics by host and `DEPLOY.md`, then sample data loaded into the live database and a secret changed.
  A second run put a typed-configuration app live through `cf` (2026-11): the database with its migrations and a seed set, the secrets with the first deploy, a later secret change, and `workers.dev` turned off.
  The last run was before 1.6: 1.8 and 1.9 were dry-read and not run on Cloudflare, the dev server's flags for 1.9 read on a scratch typed scaffold with no account (2026-12).
  Untried: a domain to buy, a zone to create, R2 and KV, the OpenNext path, Workers Builds on a typed project, a project the new-app skill did not make, that a fresh agent reads the tokens page before its first message when `.cf-token` is absent, and the launch gate itself.
- `stripe-payments` (1.9): a fresh run took a stand-in app through the sandbox end to end (2026-10): the ledger, the hosted Checkout, the webhook, a driven browser paying with the test cards, partial and full refunds, a free code, a dispute, a resent event, and the deployed site with the buy surface off.
  No version from 1.3 to 1.9 has had a fresh run, and nothing of them ran with Stripe: the dispute and renewal statements of 1.5 ran on an in-memory SQLite, and 1.6 was dry-read only (2026-12).
  At 1.7 its keeper built the ledger and the settlement from build.md on a typed scaffold with no Stripe account: the migration through `cf`, the statements on miniflare's D1 and, on the dev server, a webhook signed with a made-up secret, sent twice, at once, late and out of order, in won (2026-12).
  That run settled two orders for one subject and refused a trial's session, which 1.7 answers in the orders route and the confirmation; neither answer has run, with Stripe or without.
  Untried: the ended hooks of 1.9, on an expiry, a failed delayed payment and a session that could not be created; a secret set or deleted with Wrangler on a typed project, which 1.8 words from the Cloudflare pages and no run has followed.
  Untried too: the live switch with restricted keys, subscriptions and a trial's session, the repeated `Idempotency-Key` on a Checkout Session, Managed Payments, a second currency at Stripe, an account several sites share, the matching of a refund or a dispute through a subscription's invoice, the migration of a ledger built at 1.4, and all of 1.6.
