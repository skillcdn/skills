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
- `stripe-payments` (1.6): a fresh run took a stand-in app through the sandbox end to end (2026-10): the ledger, the hosted Checkout, the webhook, a driven browser paying with the test cards, partial and full refunds, a free code, a dispute, a resent event, and the deployed site with the buy surface off.
  No version from 1.3 to 1.6 has had a fresh run, and nothing of them ran with Stripe: the dispute and renewal statements of 1.5 ran on an in-memory SQLite, and 1.6 was dry-read only (2026-12).
  Untried: the live switch with restricted keys, subscriptions, Managed Payments, a second currency, an event's row marked processed, an account several sites share, the matching of a refund or a dispute through a subscription's invoice, the paid hooks' mark, the migration of a ledger built at 1.4, and all of 1.6.
