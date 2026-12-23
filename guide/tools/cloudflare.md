# Cloudflare skills

How the skills that build for, deploy to and operate on Cloudflare (`cloudflare-…`) are written and kept in step, for authors.
What they share at run time is the document set [`engineering/docs/cloudflare/`](../../engineering/docs/cloudflare/README.md), which agents read; this page says what goes there, what stays in a skill, and how the family is tested.

## The tool is the account, the CLI and the documentation

The skills drive a shell with the project's CLI through `npx` (Wrangler on a project with a Wrangler file, `cf` on one with the typed `cloudflare.config.ts`; the rule that the configuration file decides the CLI is `platform.md`'s, and every page gives both forms), the Cloudflare REST API through `curl`, the git host, and the user's browser for the few steps only a signed-in person can take.
They name Wrangler commands and API routes exactly, because those are the family's stable surface; `cf` commands they name with the month they were checked and with `cf cli search` as the way to find one that moved, because `cf` is in beta; and they name the dashboard's paths and permission labels with the month they were checked, because those move.
A framework adapter, a package version, a plan's numbers and a beta's status are never written as facts to rely on: the skill says where to read them today (the framework guide, the registry, the pricing pages) and gives a dated number only to show the shape.

## What is shared and what stays in the skill

| In `engineering/docs/cloudflare/` | In the skill |
|---|---|
| `tokens.md`: the two token kinds, the dashboard steps, the permission list with what each is for, verification, storage, the sign-in fallback | What the skill asks the user for at intake, and when |
| `platform.md`: the runtime's limits, the configuration keys, bindings and secrets in code, the framework paths, the plans | The structure a new app gets, the pieces the build adds, the agreement it writes |
| `automation.md`: what the token does with the command for each, what a person does once in the dashboard | The order of the phases, what each verifies, what fails and what to do (`references/resources.md`), and the stops |
| `d1.md`: which queries D1 retries and what a write does for itself, light reads on a live database, what its errors mean in the logs; `logs.md`: what the telemetry query returns and how events are counted | The data layer a new app gets (`references/stack.md`), the queries of the admin's panels and their tests |
| `access.md`: what Access is, the one-time setup, protecting a Worker, verifying the token at the origin, service tokens, the token permissions | The admin's security design (`references/security.md`), its panels and its code |

The test for a sentence: would it be true for the next skill of the family (a skill that moves a site to Cloudflare, one that adds a cron Worker, one that sets up email)?
Then it belongs in the set.
A sentence that holds for one skill's phase stays in that skill's reference; how a tool behaved in that phase goes in its `references/tool-notes.md`.

The set sits in the area's `docs/` because all three skills are engineering skills: it travels with the engineering mount and plugin; each skill's Requirements end with the one sentence on where a route that lacks a linked page reads it.
The deploy skill includes `automation.md` and reads `tokens.md` only when the token is missing or lacks a permission; the new-app skill includes `platform.md`; the admin skill reads `access.md` at its deploy; the rest is linked from the phase that reads it, and the indexer's check prints each skill's includes.
A change to an included page changes the served digest of the skill that includes it: edit deliberately.
`automation.md` is sections by topic (the account and its address, resources, secrets, deploy and logs, domains, deploys on push, analytics with email and forms), each table under the 4,096 bytes a page keeps whole: a skill names the section and the row, never "the first table".

## The seam between the two skills

The new-app skill hands over at its launch phase with the project path, the token, the domain answer, the secrets by name (generated or held by the user, with the steps for each) and the repository answer; the deploy skill stays general and takes any project with a Wrangler configuration or a framework the platform page names.
A change to what the deploy skill asks at intake is mirrored in the new-app skill's intake, so that the user is asked once; a change to the agreement's deploy section (`DEPLOY.md`) is made in the deploy skill, which writes it.

The new-app skill's path for a tool only named people open does not put Cloudflare Access before the whole Worker, the admin's way: a Worker closed until a person enables Access fails the deploy skill's first-deploy checks, and nothing opens it meanwhile, so that waits for a change to both skills.
What the path takes from the admin is its list: kept as a secret, checked on every request, and closed when unset.

## The daily report's seam

`data/skills/cloudflare-d1-daily-numbers-report` reads the tables the engineering skills leave and builds nothing: it links `d1.md`, `tokens.md`, `automation.md` and `platform.md` from the phases that read them (another area's pages are never included) and names the columns and indexes `stripe-payments` and `meta-ads-setup` write in its own `references/reads.md`.
A change to those tables (a column, an index, a status, how a time is written) is mirrored there in the same change, since the report's statements are proven against that shape; so is a change to how the CLIs send a statement (`automation.md` "A database"), which its `reads.md` "The live route" names.

## The support lookup's seam

`support/skills/sql-customer-lookup-reply` reads one customer's rows in the tables the engineering skills leave (`members` from the new-app skill, `orders` from `stripe-payments`, the ad columns `meta-ads-setup` adds to the usage row) and changes them only in a deletion the customer asked for.
It links `d1.md` and `tokens.md` from the phases that read them and names those tables, their indexes and the one that is missing (`orders.buyer_email`) in its own `references/lookups.md`.
A change to those tables (a column, an index, how an address is written) is mirrored there in the same change, since the lookup's statements are planned against that shape.

## The admin's seams

The admin skill reads the project, not the other skills: `docs/payments.md` (written by `stripe-payments`) and `docs/ads.md` (written by `meta-ads-setup`) tell it which panels apply and what each shows, and `docs/admin.md` (written by the admin skill) tells a later integration how to add its panel.
A change to what a panel shows is made in the skill that writes the spec; a change to the panel contract in the admin skill.
The admin's data pages of other families (`engineering/docs/stripe/ledger.md`, `engineering/docs/meta-marketing-api/monitoring.md`) are linked, not included, so that the admin's served digest does not change when those families' pages do.

## Facts are dated

A dashboard path, a permission label, a plan's included usage, a product's beta status, an adapter's name, a command's flag: each sentence that states one names its source and the month at the end, and changes when a run finds it wrong.
The permissions reference and the pricing pages are quoted by their path on `developers.cloudflare.com`; a page's Markdown is at its URL with `index.md` appended, which is how the pages were read when this family was written (2026-10).

## Examples name no one

Account ids, zone ids, domains, Worker names and resource names in the set and the skills are placeholders (`<account id>`, `<domain>`, `<name>-db`).
No run's product, person or customer; what the reference projects taught is written as behavior ("a CLI secret change once reverted the live code of a connected Worker"), never as their names.

## Testing

The new-app skill is exercised by a fresh agent building a stand-in app from one request, its intake answered in one line each, through the plan and the look to a passing check;
the deploy skill by a fresh agent putting a project live on a throwaway Worker in the user's account, with a token the user supplies at the checkpoint, and deleting the resources afterwards (`wrangler delete`, `d1 delete`, `r2 bucket delete`, or `cf workers delete <name>`,
`cf d1 delete <id>`, `cf r2 buckets delete <name>` on a typed project, each by the id or name the run created and after a list that shows nothing else carries it), so that nothing of a run stays in the account and nothing that was there before is touched.
A run that needs the account is a spend of the user's attention and possibly money (a domain, a plan) and is confirmed as such; a run to the token checkpoint costs nothing.
A change to either skill is dry-read before it is pushed; a run is read against the files as `skillcdn-skill-verification` says; what the platform or a tool did differently goes into the sentence of the set it bears on.
