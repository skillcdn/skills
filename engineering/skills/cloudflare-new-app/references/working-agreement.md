# The web app's part of the working agreement

The repository's layout, its `AGENTS.md`, its README, its test structure and its console project are those every repository of this pack has, laid out by `git-repo-setup` as the area's set [`engineering/docs/git/`](/engineering/docs/git/README.md) says. This page says what a web app built by this skill puts into them, so that developers, planners and designers keep working in it, each with their own agent.

## Running the setup skill

Phase 5 runs `git-repo-setup` on the project folder, as the pack's rule on skills that chain says. It is handed what this run already has, so that it asks nothing the brief answers: what the app is and for whom (the brief's first paragraph), who works in it (the team facts of the plan), the stack and the check (`npm run check`, found in the scaffold), the README's language (the user's), what the agreement and the documents' map gain ("What `AGENTS.md` says for a web app", below, with its pages of `docs/agreement/`), so that the setup writes the agreement whole and its last read measures it, and that the remote is the deploy skill's (`cloudflare-deploy` creates the repository and connects it before the first push), so that the setup commits nothing and pushes nothing. Its own stop is the console project: the one the app's work belongs to, which other repositories may share, or a new one. It returns the files of the layout, the check's continuous integration job, the board with the setup task taken, and the setup task's number, on which this run's report and hand-in land.

Where the setup skill cannot be loaded, the files below are written as [layout.md](/engineering/docs/git/layout.md) and [agreement.md](/engineering/docs/git/agreement.md) say, read through the repository connection, and the delivery says that the console project was not made and how to make it (the setup skill's name and address).

## Files the app adds

| File | For | Holds |
|---|---|---|
| `docs/brand.md` | The designer, everyone who writes copy | The look and the tone, with the reason for each choice; what the copy never does |
| `.dev.vars.example` | Whoever runs the app locally | The names of the local secrets, with a comment each on where the value comes from; never a value |
| `DEPLOY.md` | Whoever deploys | Written by the deploy skill at the launch: what exists, how secrets are set, how deploys and rollbacks happen |

`docs/brief.md` is the brief of phase 1; `docs/decisions.md` starts with the plan's technical choices (the adapter, the routing scheme, the crawler policy, the AI model and its price where the app writes text), one dated line each.

## What `AGENTS.md` says for a web app

The sections are agreement.md's; a web app fills them so, and fits 8 KiB, bound to a console or not, with localization and three more parts written as pages of `docs/agreement/` at the setup, as the push steps are. Each page opens with the line [agreement-growth.md](/engineering/docs/git/agreement-growth.md) gives ("Part of the working agreement, `AGENTS.md` <linked as `../../AGENTS.md`>. Read before you <the row's words>."), and the last table gains its row:

- **Project.** Status in one line: not launched, or live at `<address>`.
- **Commands.** `npm run check` first; then dev, typecheck, lint, test, build, migrations local and remote, brand render, deploy.
- **Map.** A Stack table first (framework and adapter, styling, data, sign-in, email, analytics, deploy, each with the file where it is configured), then the folders and the single sources (`config/i18n.ts`, `config/site.ts`, `config/features.ts`, `lib/cf.ts`).
- **Rules**, each with its why: secrets never in the repository; a fact lives in its single source; every locale from the first commit (the dictionary test); the server never imports a client value; money and dates formatted with the locale; a schema change is applied live before the code that needs it is pushed; nothing invented in the pages. The two of localization stay here, since any page can break them.
- **Localization** is a page from the first commit, `docs/agreement/localization.md`, with its row in the last table ("add a language, or change what differs by market"): how a locale is added (localization.md "Adding a language later"), and what differs per market. It is read only for that work.
- **Documentation protocol**, rows beyond the shared ones: a page or a route: the sitemap and the dictionary; a locale: the formats and the share image; a secret: `.dev.vars.example`, its declaration in the configuration (`bindings.secret()` in `cloudflare.config.ts`, `secrets.required` on a Wrangler project) and, once it exists, `DEPLOY.md`; the look: `docs/brand.md`.
- **Workflow.** Three clauses join the fixed lines: the Start line gains "a look at the last build or deploy (`DEPLOY.md` says where, once it exists)" before the skill is loaded; the During line "a longer or risky change goes on a branch, which gets a preview address on push"; the Commits and pushes line "which deploys, so by whoever has the right to" after how the team pushes, once the deploy skill has connected the builds.
- **Working alongside others.** The roles: a planner writes in `docs/brief.md` and `docs/`; a designer changes the tokens in the stylesheet, `docs/brand.md` and `public/brand/`; a developer changes `src/`, `migrations/` and the tests. The shared files (`AGENTS.md`, `config/`, `migrations/`, the dictionaries' keys) are changed on purpose and named in the commit message; an agent that finds itself editing one for a side reason stops and asks.
- **Gotchas.** Left out while there are none, the documentation protocol's row naming `docs/agreement/gotchas.md`.
- **Pages from the setup**, always, so that a binding that comes later still fits: working alongside others with the roles (`sharing.md`, row "work beside others, or change a shared file"), the testing (`testing.md`, "write or change a test"), the documentation protocol (`docs.md`, which joins the push steps' row: "commit and push, or have a git command refused"). Measured on a bilingual app with seven rules, a ten-row command table and an eight-row Stack table (2026-12): 7,978 bytes bound to a console, 6,838 without one; the five pages of `docs/agreement/`, the push steps' among them, are another 4,368 bytes, read only for their work. Where it still passes 8 KiB, the Map's folder lines and the Commands' rows are made shorter, never the fixed wording.
- **Skills.** Two lines under the shared paragraph, each by the skill's path in the pack: `engineering/skills/cloudflare-deploy/SKILL.md`, for anything on Cloudflare (secrets, the domain, the database, builds, the deploy record); `engineering/skills/cloudflare-new-app/SKILL.md`, whose references are the conventions this code follows.

## What is open, and placeholders

What the app leaves open (a key the user will supply later, an owner's details, content marked as a placeholder, a check not run) is written where the repository tracks its work: a task on the console project for each, in the shape the setup skill writes tasks, or `docs/status.md` where the repository has no console.
