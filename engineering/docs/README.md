# Engineering documents

Document sets that serve the engineering area: directories of Markdown with no `SKILL.md`, discovered by SkillCDN next to the area's manifest ([SKILLCDN.md](../SKILLCDN.md)), listed and searched with `browse_repo` and `search_repo` and served with `read_repo_file` through the repository or the area connection, and shipped with the area's Claude Code plugin.
A set that serves every area lives in the repository's [docs/](../../docs/README.md) instead.

| Document set | What it holds |
|---|---|
| [`skillcdn/`](skillcdn/) | A pack in the SkillCDN Format: from a push to what an agent is served, starting an agent with none of the session's context, where a session's record is kept, searching a pack. |
| [`git/`](git/) | What every repository the pack's skills set up shares: the layout, the working agreement, the console project, the README for people, the tests; a studio's structure and its know-how. |
| [`cloudflare/`](cloudflare/) | Cloudflare as the app skills use it: the API token and its permissions, the Workers platform, what the token automates and what a person does once, Access, reading a live D1 database and the Workers Logs, Durable Objects under a live page. |
| [`stripe/`](stripe/) | Payments with Stripe: sandboxes and keys, the hosted Checkout and its webhook, products and prices, subscriptions, refunds, settled revenue from the balance ledger. |
| [`meta-marketing-api/`](meta-marketing-api/) | Meta ads for a site: access and the system user's token, measurement, the campaign objects, monitoring. |

A set is one file per topic, and its own README says what each page holds and who reads it.
