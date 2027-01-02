# Cloudflare: what its skills share

The skills that build for and deploy to Cloudflare (`cloudflare-…`) share how an agent gets access to an account, what the Workers platform means for an app and its configuration, what an agent can do with a token against what only a person can do in the dashboard, how a live D1 database and the Workers Logs are read, and how an object that many browsers share behaves.
That lives here once, one file per topic, kept current in one place; each skill includes or links the page from the phase that reads it and carries its own method (what it asks, where it stops, what it accepts, its rules) itself.

| Document | Holds | Read |
|---|---|---|
| [`tokens.md`](tokens.md) | Access: the two kinds of API token and which to choose, where each is created, the permissions a full setup needs and what each is for, how to verify a token and where to keep it, the sign-in fallback when there is no token. | Before the first call to the account; linked from the deploy skill, which reads it when there is no token yet or a permission is missing, and from the new-app skill's intake. |
| [`platform.md`](platform.md) | The platform: what the Workers runtime can and cannot do, the configuration an app needs in either of its two generations (the typed `cloudflare.config.ts` with the `cf` CLI, or the Wrangler file with Wrangler) and the rule that the file decides the CLI, bindings and secrets in code and in local development, the paths for Next.js and other frameworks, the plans and their included usage. | When an app is scaffolded or configured; included with the new-app skill, linked from the deploy skill. |
| [`automation.md`](automation.md) | Automation: what an agent does with the token (resources, secrets, deploys, domains, builds, analytics) and what a person does once in the dashboard, with the command or call for each. | When resources are created or a deploy is automated; included with the deploy skill, linked from the new-app skill's sign-in page for the provider's keys. |
| [`d1.md`](d1.md) | D1 under a live app: which queries D1 retries by itself and what a write must do for itself, the binding's lack of a timeout, how a panel, a report or an analysis reads a live database lightly, what stands in for `sqlite3` and `jq` in a shell without them and how a folder is kept private on Git for Windows, what to check before a pattern in stored rows is reported, and how its errors are told apart in the logs. | When an app's data layer is written and when anything queries a live database; linked from the new-app skill's stack page and the admin dashboard skill's tool notes. |
| [`logs.md`](logs.md) | Workers Logs through the API: what is kept and for how long, the telemetry query and the part of what matched that one call returns, how events are counted in short windows, and what is stripped from them before they are kept. | Before a figure is taken from the logs; linked from the admin dashboard skill's tool notes. |
| [`durable-objects.md`](durable-objects.md) | Durable Objects, WebSockets and KV under a live page: how long each kind of state lasts, when an object sleeps and what keeps it awake, what a deploy does to one that runs, how a class is declared in either configuration, files past the Worker, which numbers to read before a launch. | When something must be the same on several screens at once; read at the live room skill's plan. |
| [`access.md`](access.md) | Access: protecting an operator's Worker with Cloudflare Access, the one-time Zero Trust setup and the one-time PIN login, the per-Worker setting that covers every hostname against a self-hosted application on a path, how the Worker verifies the token and fails closed, service tokens, the token permissions. | When screens only the operator may open are built; read at the admin dashboard skill's deploy. |

## Who reads this

[`cloudflare-new-app`](../../skills/cloudflare-new-app/SKILL.md), [`cloudflare-deploy`](../../skills/cloudflare-deploy/SKILL.md), [`cloudflare-admin-dashboard`](../../skills/cloudflare-admin-dashboard/SKILL.md) and [`cloudflare-live-room`](../../skills/cloudflare-live-room/SKILL.md), all in this area.
Each of the first two declares the page every one of its runs reads in its `skillcdn.include` by its root-relative path, so that it arrives with the skill wherever SkillCDN serves it, and links the other pages from the phase that reads them, at `engineering/docs/cloudflare/<topic>.md`;
a copy, a plugin or a mount below the root that lacks a page reads it through the pack's connection or at the git host, as each skill's Requirements say.
What a skill cannot work without (its workflow, its checkpoints, its verdicts, its hard rules) stays in the skill.
A change to an included page changes the served digest of the skill that includes it, as a change to a manifest does: edit it deliberately.

## What every Cloudflare skill does the same way

- **The token is the user's.**
  The agent asks for it with the exact steps of the day, reads it only to put it in the environment, never prints it, never writes it into the repository, and uses it for everything it can do before asking the user to do anything by hand.
- **Money and live addresses are stops.**
  Buying a domain, moving to a paid plan, the first production deploy and every push are confirmed one at a time with what they cost and what they change; a go-ahead never covers them.
- **Discovery over memory.**
  The adapter the framework guide recommends, a permission's name, a plan's included usage, a command's flags: read from the documentation or the tool at run time, and written down with the month when they must stand.
- **Live before code.**
  A schema the code needs is applied to the remote database before the code is deployed, because a connected repository deploys on push.
- **The project carries its own deploy record.**
  What was created, under which names, where secrets live and how to roll back is written into the project (`DEPLOY.md`), never only in chat.

## How these pages are written

Each page is organized by topic and says what holds now.
A fact that can go stale (a dashboard path, a permission's name, a plan's included usage, a product's beta status, a command's flag) names its source and the month it was checked at the end of the sentence; a fact about how the platform works carries no date, and changes when a run finds it wrong.
There is no chronological log and no run narrative.

## Adding what a run taught

The platform, the dashboard or a command that behaved differently from a sentence here: that sentence changes, with the source and the month.
Something one skill's method learned: that skill's own `references/tool-notes.md`.
Examples name no account, no zone and no project: placeholders for ids, domains and names.
An agent running a skill without the repository at hand reports the finding in its delivery, for whoever maintains the skill.
