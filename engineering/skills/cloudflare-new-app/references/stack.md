# The reference stack and structure

A proposal, not a requirement: the stack the reference projects of this pack run on and the structure they converged on, with the reason for each choice, so that a new app starts from something proven and changes what the brief needs.
Versions are never written here: `npm view <package> version` and the framework guide of the day say what is current.

## The stack

| Piece | Choice | Why, and the alternative |
|---|---|---|
| Language, runtime | TypeScript, strict; Node.js current LTS (the typed Cloudflare configuration the scaffold writes loads on 22.18 or later; `npm view cf engines` names the minors, checked 2026-11); npm with its lockfile | Every reference project; Workers Builds detects the package manager from the lockfile. pnpm is fine when the team prefers it |
| Framework | Next.js (App Router) on the path Cloudflare's framework guide names today: `developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/` (platform.md) | Server rendering for search engines, one codebase for pages and API routes, the reference projects. Astro for a content site with little interactivity; React Router or TanStack Start when the team is Vite-native |
| Styling | Tailwind (current major) with the design tokens declared in the stylesheet's theme block; `clsx` and `tailwind-merge` for class composition | Tokens in one place, utilities everywhere; no component library by default, headless primitives (Base UI, Radix) only when forms and dialogs multiply. A designer's mockup that comes with its own stylesheet moves over as it is, as the global stylesheet with its class names, and Tailwind stays out: rewritten into utilities, it is no longer the look the designer approved (tool-notes.md has the linter rule it trips) |
| Data | D1 with plain SQL migrations under `migrations/` and a thin typed module per entity under `lib/db/`; the module that runs the statements sends a write that is safe to repeat once more on an error D1's list says to retry, since D1 retries reads alone ([d1.md](/engineering/docs/cloudflare/d1.md) "Writes are not retried for you" says which writes and which errors) | Zero dependency, the reference projects' shape; an ORM (Drizzle, whose nested layout is `migrations_pattern` in a Wrangler file and `--pattern "<dir>/*/migration.sql"` on `cf d1 migrations apply`) when the model grows past a dozen tables |
| Files | R2 through its binding, public files behind a custom domain | Only when the brief keeps files |
| Sign-in | Google OAuth implemented directly with `jose` for tokens and sessions (auth.md) | Small, no vendor; Better Auth with its Cloudflare integration when many providers, 2FA or organizations are needed |
| Email | Cloudflare Email Service when the plan is Paid and the beta suits; a REST sender otherwise | Workers cannot do SMTP (platform.md); the mails an order sends as [orders.md](orders.md) "Once payments exist" says |
| AI text | The Gemini API over `fetch` with the user's key (`GEMINI_API_KEY`, a secret, sent in the `x-goog-api-key` header and never in a URL) | The tier the reference projects run on, cheap and current, with the model discovered rather than remembered; Workers AI only when the user wants no key and accepts weaker output: it has no local simulation and its defaults cost a run a day (tool-notes.md "AI") |
| Lint and format | The scaffold's ESLint and Prettier when it brings them; Biome when it brings nothing; either leaves the agent files and `docs/agreement/` unformatted, as [testing.md](/engineering/docs/git/testing.md) gives the lines | One fast tool; keep what the framework's template configured |
| Tests | `node --test "tests/**/*.test.ts"` (Node.js strips types on a current LTS; `--experimental-strip-types` on an older one) | No framework to install; tests that hold a rule, not coverage |
| Analytics | Cloudflare Web Analytics (seo-geo.md) | Free, no cookies, no banner; a `track()` fan-out for pixels later |
| Design input | A design skill of the host when installed; otherwise "The look" below | A reviewed look beats a default one |

More on a row, by its first cell:

- **AI text**: the model is a configuration value (`config/ai.ts`) chosen at build time from the models list (`GET https://generativelanguage.googleapis.com/v1beta/models`, filtered to text models that support `generateContent`):
  the newest generation's Flash for text people read, its Flash-Lite for short or background steps or when the user wants the cheapest, with the price per call from the pricing page of the day and a daily cap shown in the plan;
  a model that thinks by default gets its thinking set low or off for short answers and an output budget that leaves room for it; every answer passes a shape check and a fallback text stands in for a refused or malformed one;
  a script (`npm run ai:models`) prints the candidates again when the model is revisited.
  The key's tier matters: with billing off, the API's terms of the day may let Google use the inputs to improve its products, so billing goes on before real visitors' inputs are sent.

## Scaffold

First `node -v` against the floor of the Requirements: the scaffold's own type step (`npm run cf-typegen`) fails below it and C3 stops before `git init`, leaving a project without a commit (seen 2026-11 on Node.js 22.12).
Then `npm create cloudflare@latest -- <slug> --framework=next --platform=workers --lang=ts --git --no-deploy --no-open --no-agents --accept-defaults` in the parent folder: the flags that answered every prompt when checked (2026-11; `--help` lists today's).
`--no-agents` declines C3's own `AGENTS.md`, because `git-repo-setup` writes the agreement there at phase 5 (when the scaffold added its Cloudflare guidance anyway, move that text to `docs/guides/cloudflare.md` and link it from `AGENTS.md`).
With `--framework=next`, C3 hands the app to `create-vinext-app` (`--platform cloudflare`), then adds the compatibility date, the ignore list and the first commit (checked 2026-11).

What it made when checked (2026-11): a typed Cloudflare configuration, `cloudflare.config.ts` (platform.md "The configuration file":
`name` the slug, `entrypoint: "vinext/server/fetch-handler"`, today's `compatibilityDate`, `nodejs_compat`, `assets` with `runWorkerFirst`, `ASSETS` and `IMAGES` bindings), `cf` and `@cloudflare/vite-plugin` (both beta) as dev dependencies, `"type": "module"`, `app/` at the root with the alias `@/*` to `./*`, Tailwind 4, no ESLint, every dependency at `"latest"` except `vite`,
a `vite.config.ts` next to `next.config.ts`, scripts `dev` (`vite dev`, port 5173), `build` (`vite build`, to `.cloudflare/output/v0/`), `start` (`vite preview` of the built Worker, port 4173, on the same local state as `dev`), `preview` (build, then start), `deploy` (`vinext-cloudflare deploy`) and `cf-typegen` (`cf workers types`, to `.cloudflare/types`, which `tsconfig.json` includes);
`.gitignore` with `.cloudflare/`, `.vinext/`, `/dist/`, `.wrangler`, `.dev.vars*` and `.env*` (the two example files excepted); a README whose script lines say `pnpm` whatever package manager ran; where C3 made a repository (below), a commit on git's default branch (`init.defaultBranch`: `master` where nothing sets it, `main` with Apple's git, seen 2026-12).
The 2026-10 scaffold wrote a Wrangler configuration instead (`wrangler.jsonc`, the output under `dist/`); a project of that generation is a Wrangler project and stays one.

Before any git command, see that the app folder is a repository of its own: `git -C <app> rev-parse --show-toplevel` prints the folder's real path (`pwd -P` in it, since macOS's `/tmp` prints as `/private/tmp`).
C3 makes no repository in a folder inside another one, an ignored folder of it too (a desk's `work/`), and prints no line about it; it makes none where git has no author either, saying `Continuing without git` (tool-notes.md "Scaffolding").
A `git branch -M main` or a commit there acts on the outer repository: its branch is renamed and the app lands in its history.

| `--show-toplevel` prints | Then |
|---|---|
| The app folder | Keep the scaffold's commit |
| No repository, or one that ignores the folder (`git -C <outer> check-ignore -q <app>`) | `git init -b main` in the app folder and commit the scaffold as it stands, with C3's message (`Initialize web application via create-cloudflare CLI`): phase 1 put the folder there, and an outer repository that ignores it never sees the new one. Where `git config user.name` or `git config user.email` prints nothing (C3 needs both, and git would otherwise guess an address for the commits), ask the user the name and email their commits are to carry and set them in the app's repository alone (`git -C <app> config user.name "<name>"`, the same for `user.email`), since the commits are made in their name |
| A repository that would track the folder | Stop before any git command and ask the user where the app goes, offering the place working-agreement.md "Where the project goes" gives: that repository is theirs, and a repository inside its tracked files shows there as an embedded one |

Then, before anything else is written: move `app/` to `src/app/` and point the alias at `./src/*`; add Biome (lint and format) since the scaffold brought no linter; pin every dependency to the version the install resolved (`npm ls --depth=0`, written as `^x.y.z`), because `"latest"` makes every install a different app;
rename the branch (`git branch -M main`), because the deploy skill and Workers Builds take `main` as production; fix the README's script lines to the package manager in use; keep the scaffold's scripts as they are, since the deploy skill runs the project's `deploy` script when it is such a wrapper.
The scaffold's commit is kept; the skill's first commit goes on top.

## Files at the root

| File | Holds |
|---|---|
| `cloudflare.config.ts` | The typed configuration (platform.md "The configuration file"): the scaffold's entries, plus `observability: { enabled: true }`, `DB: bindings.d1({ name: "<slug>-db", id: "<placeholder>" })` with a placeholder that is a valid UUID made once (`node -e "console.log(crypto.randomUUID())"`; `cf` refuses the all-zero id, and the deploy skill replaces the placeholder with the real database's id), and `NAME: bindings.secret()` for every secret the code reads, an optional provider's keys included, because only declared names reach the dev server from `.dev.vars` (a deploy then needs a value for each, so the deploy skill sends an empty one for a key that is "later", and the code treats an empty value as unset) |
| `package.json` scripts | `dev`, `build`, `start`, `preview`, `deploy`, `cf-typegen` from the scaffold; add `typecheck`, `lint`, `test`, `check`, `db:migrate:local`, `db:migrate:remote`, `db:seed:local` when a seed exists, `brand`, each with its command below the table |
| `.gitignore` | `node_modules`, the framework's output (`.next`, `.open-next`, `.vinext`, `dist`, `.cloudflare`), `.wrangler`, `.dev.vars*` except `.dev.vars.example`, `.env*` except `.env.example`, `.cf-token`, `*.tsbuildinfo`, `.brand-tmp/` (the brand render's scratch folder) |
| `.gitattributes` | `* text=auto eol=lf`, so that a Windows checkout does not trip the formatter with CRLF |
| `.editorconfig`, `.node-version` | Two-space indent, LF, UTF-8; the Node.js version the build pins: the full version `node -v` printed when the major alone would admit a release below a tool's floor (22 admits 22.12, under `cf`'s 22.18), else the major; `engines.node` in `package.json` states the floor |
| `.dev.vars.example` | Every secret's name with a comment on where it comes from and whether it is generated; no values |
| `.env.example` | The public build variables: `NEXT_PUBLIC_SITE_URL` (the dev server's address in development, on the dev server's port, 5173 unless `vite.config.ts` sets one; the deploy skill sets the live one), `NEXT_PUBLIC_CF_BEACON_TOKEN` (empty until the deploy skill creates the analytics site); an example only, no local `.env` is written (Wrangler reads one as secrets next to `.dev.vars`; what the typed scaffold's dev server does with one was not seen, 2026-11), the values come from the shell or the build's variables |
| `AGENTS.md`, `CLAUDE.md`, `README.md`, `docs/`, `.github/workflows/check.yml` | `git-repo-setup` at phase 5, with the app's part of working-agreement.md |
| `.mcp.json`, `.cursor/mcp.json`, `.codex/config.toml` | Only where the user asked for the skills in their tools through a connection of the host's own: one file per tool, written by `git-repo-setup` at phase 5 ([agreement.md](/engineering/docs/git/agreement.md) "The skills section") |

More on a row, by its first cell:

- `cloudflare.config.ts`: `IMAGES` stays only while `next/image` is used (platform.md).
  A project on the 2026-10 Wrangler scaffold keeps `wrangler.jsonc` with the same facts in Wrangler's keys (`database_id` placeholder `00000000-0000-0000-0000-000000000000`, no `secrets.required` while a provider's keys are optional; platform.md says why).
- `package.json` scripts: `typecheck` (`cf workers types && tsc --noEmit` on a typed project, because `.cloudflare/types` is ignored and absent from a fresh checkout; `tsc --noEmit` on a Wrangler project),
  `lint` (`biome check .`, which checks the format too; `eslint . && prettier --check .` where the scaffold brought them),
  `check` (the size check of the agent files, `node scripts/check-agent-files.mjs` as [testing.md](/engineering/docs/git/testing.md) "The check" gives it, then typecheck, lint, test, build in that order),
  `db:migrate:local` (`cf d1 migrations apply <the placeholder id> --local --dir migrations`, which writes where the dev server reads, `.cloudflare/state`, by default from cf 1.1, checked 2026-12;
  `--persist-to .cloudflare/state` before it, `cf d1 migrations apply --help` says which; the id in the script changes with the configuration's at the launch; `wrangler d1 migrations apply <name> --local` on a Wrangler project),
  `db:migrate:remote` (the deploy skill's command, once the real id exists),
  `db:seed:local` (`cf d1 migrations apply <the placeholder id> --local --dir db/seed --table d1_seed`, with `--persist-to` as for the migrations; `wrangler d1 execute <name> --local --file=db/seed.sql` on a Wrangler project),
  `brand` (renders the icon and share images).

## The structure

```
src/
  app/              routes, layouts, route handlers (the framework's convention)
  components/       ui/ primitives, then one folder per feature; a dictionary next to the component it serves
  config/           single sources: i18n.ts (locales, formats), site.ts (name, URL from NEXT_PUBLIC_SITE_URL, copy per locale, owner), features.ts (switches per locale), pricing.ts when money exists
  lib/              pure logic: db/ (one module per entity, a client.ts), auth/, i18n.ts (locale from the request, URLs per locale), seo.ts (metadata helpers), cf.ts (bindings and secrets behind one function), analytics.ts
  styles/           globals.css with the tokens
migrations/         0001_init.sql, numbered, never edited after they are applied live
db/seed/            only when the brief asks for sample content (a demo, a mockup's figures): `0001_seed.sql`, applied as a second migrations set with its own table (`--dir db/seed --table d1_seed`), locally by `db:seed:local` and once live by the deploy skill (a Wrangler project keeps a single `db/seed.sql` applied with `d1 execute`); idempotent (`INSERT OR IGNORE`, fixed ids), applied after the migrations; content with a daily cycle comes from a deterministic generator (`scripts/seed/generate.mjs`, a date range with past days so that streaks and histories exist); sample accounts (`provider = 'sample'`, ids outside the real sequence) never hold a session, and on a live site sample content is marked: a notice while it shows, a mark on each item, no link to a real third party
public/             favicon set, share images, brand/ (the SVG symbol and wordmark); the manifest is a route that reads config/site.ts, so the name is not retyped; art that changes in a numbered folder (art/v1/) named in one constant, since files here keep their names: one given a long cache (tool-notes.md "Static files") changes by a new folder, never in place
scripts/brand/      render.mjs: the SVG to every PNG the metadata names
tests/              *.test.ts: dictionaries, boundaries, the rules; register.mjs registers a resolve hook with `module.registerHooks` (`module.register` is deprecated at run time from Node.js 26, DEP0205; checked 2026-12) that maps `@/` to `src/` and adds the extension to relative imports (through `pathToFileURL`, which Windows paths need); a database module or a route handler is tested against an in-memory D1 from `miniflare` at its stable major (a dev dependency; `npm view miniflare dist-tags` says which major is `latest`: 5.x when checked, 2026-12, which takes the single-Worker options of 4.x through its `convertV4MiniflareOptions`: `new Miniflare(convertV4MiniflareOptions({ modules: true, script, d1Databases: { DB: "<any id>" } }))`, then `await mf.getD1Database("DB")` gives one), with stand-ins for `cloudflare:workers`, `server-only` and the framework's request helpers; a Wrangler project may use Wrangler's `getPlatformProxy` instead, which reads the bindings from its configuration
docs/               README.md, brief.md, architecture.md, decisions.md, brand.md (status.md only without a console)
DEPLOY.md           written by the deploy skill at the launch
```

Rules the structure keeps: a fact lives in one `config/` file and is imported, never retyped (the locale list, the site URL, a price); money and dates are formatted by a function that takes the locale; the platform is reached only through `lib/cf.ts`, so that the adapter can change (`cloudflare:workers` on vinext, the adapter's context on OpenNext);
a server module never imports a value from a client module; a page renders when an optional setting is missing (a key, an id, a market's price), read through a function that hides the feature or gives a fallback, so that a missing value never takes a page down.

The boundary test (`tests/boundaries.test.ts`): walk `src/`, find the modules whose first statement is `'use client'`, and fail when a module without that directive imports anything from one of them that is not a component (a PascalCase export) or a type; the reason is that such a value throws when called on the server in production and works in development.

The syntax test (`tests/syntax.test.ts`): name in `docs/decisions.md` the oldest browser the audience uses, checked on the day (the brief's market;
the analytics once visitors come), set `build.target` in `vite.config.ts` to it (on the OpenNext path, `browserslist` in `package.json`, which Next.js reads, checked 2026-12), and walk `src/` for what that browser cannot run and the build does not change.
Vite transforms syntax down to its target but adds no polyfill (its build guide, checked 2026-12), and Next.js adds only a few (`fetch`, `URL`, `Object.assign`; its page on supported browsers), and a regular expression's lookbehind (`(?<=`, `(?<!`) cannot be transformed at all;
`Object.groupBy` and the newer `Set` methods (`union`, `intersection` and their kin) were such built-ins for older mobile Safari when checked (MDN's compatibility tables, 2026-12).
A visitor on that browser otherwise gets a page whose script stops.

## Mobile first

- Layout at 360 px wide first, then widen; no horizontal scrolling at any width; type at 16 px or larger in inputs so that phones do not zoom.
- Touch targets 44 px or more; the primary action within thumb reach at the bottom on phones; a bottom bar when there are more than three sections.
- `viewport-fit=cover` with safe-area insets; the theme color set; images with width and height to avoid layout shift.
- One column by default; a second column only when the viewport allows it, never by hiding content.
- Without a browser the agent can drive, these are checked by the user on a phone-width window and reported as not run.

## The look

Without a design skill, derive the look from the brief and write it to `docs/brand.md`:

- **Palette:** one background, one surface, one ink, one accent; tinted neutrals, never pure black or gray; contrast of 4.5:1 for text; a dark mode only when the audience expects it.
- **Type:** a family with the glyphs of every script the locales use (localization.md "Fonts"); headings and body from the same family unless the mood asks for a serif; sizes on a small scale (five steps).
- **Shape and motion:** one radius for everything (or none, as a statement); motion that settles once, no loops; no gradients, no nested cards, no icon tiles above headings.
- **Tone:** two or three words (calm, direct, warm), and what the copy never does (exclamation marks, jargon, false urgency).
- **Symbol:** one simple shape in the accent on the background, drawn as SVG, legible at 16 px; it becomes the favicon and the share image's mark.

Record each decision in `docs/brand.md` with its reason, so that a designer can change it on purpose.
