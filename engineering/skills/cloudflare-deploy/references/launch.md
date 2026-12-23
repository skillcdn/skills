# The launch switch and the opening

For a site that goes up before the day it opens: the switch that keeps it closed, the operator's pass through it, the routes that pass, what the deploy verifies meanwhile, and the order in which it opens.
Read at the plan when the site stays closed until a later day, and again at the opening, which is a later run of this skill on the user's word.

## When the plan proposes it

The plan adds the switch when the user names a launch day or asks for the site to stay closed, when the handover or `docs/brief.md` says it opens later, and when the project takes payments with [stripe-payments](/engineering/skills/stripe-payments/SKILL.md) and nobody has paid yet,
since that skill's sandbox run on the production address is kept from strangers' test-card orders only by the switch (on an open site it keeps the run within one session).
Otherwise the site opens at the first deploy.
A project that already has the switch keeps it, and the plan says its state.

## The switch

`LAUNCH_STATE`, a variable in the Worker's configuration (`vars` in a Wrangler file, `bindings.text()` in a typed one), never a row of the database or a dashboard setting.
Its value belongs to the Worker's version: a change is a shown one-line edit, deployed (on a connected repository, by the push), and rolled back with the version, and the gate reads it on every request with no query that could fail.
A variable changed in the dashboard is overwritten by the next deploy from the configuration (Wrangler configuration page, checked 2026-12).

| Value | What a request meets |
|---|---|
| `closed` | The holding page: the site's name and, where the user gave one, the day it opens, with `X-Robots-Tag: noindex` so that nothing of it is indexed. A request with the operator's pass gets the whole site, which is how the end-to-end run on the production address is made, payments in the sandbox where the payments skill runs them; the routes of the list below answer as themselves |
| `open` | The site, for everyone |

The first deploy sets `closed`; a missing or unknown value counts as `closed`.
The dev server is open by the build's flags rather than by the variable, on a Vite build only when `import.meta.env.DEV` is true and `import.meta.env.MODE` is `development`, as under `vite dev`:
`DEV` alone follows `NODE_ENV`, which a shell, a build variable or a `.env` line can set to something else under `vite build`, while `MODE` stays `production` there unless `--mode` says otherwise (Vite's env and modes page, checked 2026-12; `DEV` was true under `vite dev` and false in the production build of the typed scaffold, seen 2026-12).
On the typed scaffold neither `.dev.vars` nor `.env` overrode a text binding (cf 1.3 with the Vite plugin 2.2, seen 2026-12), and a Wrangler project not built with Vite opens it with `LAUNCH_STATE=open` in `.dev.vars`, which overrides the `vars` entry (environment variables page, checked 2026-12).

## The operator's pass

`SITE_PREVIEW_KEY` is a secret generated in phase 4 like the signing keys and written to a file in the folder above the project, named in the delivery and never in a message.
A small form at a path on the list (`/preview` unless the project has one) takes the key by `POST`; when it matches `SITE_PREVIEW_KEY`, the gate sets the pass, an `HttpOnly`, `Secure`, `SameSite=Lax`, `Path=/` cookie whose value is an expiry thirty days ahead and an HMAC-SHA256 of that expiry keyed by `SITE_PREVIEW_KEY`, never a bare flag, which anyone could forge.
On each request the gate checks it with `crypto.subtle.verify("HMAC", key, signature, expiry)`, which compares in constant time whatever the signature's length, and refuses a value past its expiry; the posted key is checked the same way, a fixed text signed with it and verified under `SITE_PREVIEW_KEY`.
`crypto.subtle.timingSafeEqual` is Workers' own and throws on buffers of unequal length (Workers Web Crypto and timing-attack pages, checked 2026-12).
A key in a link would sit in the request logs, which is why the form posts it.
The agent gets the cookie by posting the key read from its file, never printed; a person types it into the form.

## The routes that pass

The gate stands in the request handler or the framework's proxy file, where the `www` redirect goes too, and denies by default: one list in it names the routes that answer while closed, and a route added later stays closed until someone puts it on the list, which is the choice each new route makes.
On the list goes what someone outside must reach before the opening: a payment provider's webhook, a scheduled job's or a health check's route, a search engine's verification file, the operator's admin where it lives on the site, the pass's form, and the holding page's own files.
By default a request that matches a static file is served before the Worker runs, so a page the build wrote as a file would pass the gate:
while the site is closed, the configuration's `assets.run_worker_first` (`runWorkerFirst` in a typed file) is `true`, or patterns that exclude the build's hashed files with `!` (Workers static assets pages, checked 2026-12), as the typed Next.js scaffold already sets it (seen 2026-12).

A team tool, the new-app skill's app that only the people the user names may open, keeps its own gate: the launch gate runs first, so a closed site answers its holding page before any sign-in and an open one hands each request to the team gate, and a route that must pass both is on both lists.

## While it is closed

The first deploy's confirmation says "Deploying puts `<address>` up behind its holding page; it opens when you say.
OK?"
Its checks and the domain's: without the pass, a public page and a page the build wrote as a file answer the holding page with its `noindex`, and each route of the list answers as itself; with the pass, the public pages answer 200 with the app's title.
Every check on the live address while it is closed carries the pass, this skill's after each push as much as another skill's (a team tool's live checks, the payments skill's sandbox run on the address).
`DEPLOY.md` records the state, the list, the form's path and the key's file.

## The opening

When the user says to open, in this order, each step reported:

1. With the pass: the checks of the first deploy and of the domain pass on the address the site opens on.
2. Where the project takes payments: the payments skill's live switch is done.
   Its live check, one real purchase and its refund, is skipped when `docs/payments.md` records it done or declined; otherwise it is offered as that skill's live phase offers it, with Stripe's fee on the price, on the user's yes, and the answer recorded there.
3. Test data leaves the remote database on the user's word, since the data is theirs: the payments skill's sandbox rows (its orders with `livemode` 0 and their events, disputes and grants, the subscriptions the sandbox lists, the spend rows of their buyers), test accounts, and what the handover marks as test data, each shown as its query with a count before and after.
   D1's Time Travel restores the database to any minute of the last 7 days on the Free plan and 30 on Paid (`npx wrangler d1 time-travel info <database name>`, or `npx cf d1 time-travel get-bookmark <database id>`, gives the bookmark to note before; Time Travel page, checked 2026-12).
4. Search engines: the user adds the site in Google Search Console.
   A Domain property, the one that covers every address of the domain, is verified only by a DNS TXT record, which the agent adds to the zone with the token from the value the user copies (automation.md's DNS row);
   a URL-prefix property's file goes on the list above, or its meta tag into the holding page as well as the site's pages, and either stays, since removing it loses the verification (Search Console help, checked 2026-12).
5. The switch to `open`, as a shown change, committed and pushed on the user's word (on a connected repository the push is the deploy), and `run_worker_first` back to what it was where it changed only for the gate.
   Then without the pass the public pages answer 200 with the app's title and no `noindex`, the sitemap and `robots.txt` answer, and `DEPLOY.md` says `open`.
6. The user submits the sitemap in Search Console.
   `SITE_PREVIEW_KEY` and the form stay for a later closing.

A team tool stays out of search: its opening skips steps 4 and 6 and step 5's checks of the sitemap and of `noindex`, which its own gate keeps.
