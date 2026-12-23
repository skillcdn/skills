# Tool notes: how the tools behaved in this skill's phases

By topic, in the order a run meets them.
A fact that can go stale names where it was seen and the month; a fact about how the tools work carries no date and changes when a run finds it wrong.
Platform-wide facts are in the shared pages.

## Scaffolding

- `npm create cloudflare@latest` is interactive; its prompts (a name, the framework, TypeScript, git, deploy now) are answered in the shell, and `--help` lists the flags that preset them for a non-interactive run.
  Answer "no" to deploying: the deploy skill does it with the user's word.
- The scaffold's `package.json` scripts are what Workers Builds and the deploy skill call; renaming them breaks the handover.
- The Next.js framework guide named vinext (beta) for a new app when checked (2026-10 and 2026-11); since 2026-11 C3's `--framework=next` hands the app to `create-vinext-app`, and the result is a typed Cloudflare configuration with `cf` where the 2026-10 scaffold had `wrangler.jsonc` (platform.md "The configuration file");
  its compatibility dashboard is the place to look when a feature misbehaves, and the OpenNext adapter is the proven fallback the reference projects ran on.
  A fresh run records which path it took in `docs/decisions.md`.
- C3 runs the scaffold's `cf-typegen` script before `git init`; below the typed configuration's Node.js floor it fails there (`cloudflare.config.ts loading requires Node.js v22.18.0 or higher`) and leaves the project without a commit, while the same command on Node.js 24 made the commit (seen 2026-11).
- C3 makes the repository and its first commit only in a folder outside every repository and with a git author set.
  In a folder inside another repository, an ignored one too, it skips both with no line, and the outer repository stays the one git finds from the app folder;
  with no `user.name` it says `Must configure user.name and user.email to use git. Continuing without git.` The line `Skipping git initialization.` is create-vinext-app's, which C3 starts with `--disable-git`, and shows in every run, the one that made the commit too (C3 2.76, create-vinext-app 1.4, seen 2026-12 on macOS, where the commit landed on `main`, Apple's git setting `init.defaultBranch`).
- The README that `create-vinext-app` writes names its scripts with `pnpm` whatever package manager ran it (seen 2026-11).
- Next.js 16 renamed the request interception file from `middleware` to `proxy` with a default export and removed `next lint` (release notes, checked 2026-10); the framework's own docs of the installed major say which file name and which lint setup apply.

## Local development

- The framework's dev server simulates the bindings through the adapter; a `.dev.vars` next to the configuration is loaded for secrets.
  A local D1 database lives under `.wrangler/` on a Wrangler project and under `.cloudflare/state/v3/` on a typed one, and is prepared with the migrations applied `--local`;
  on a typed project `cf` 1.1 writes there by default (checked 2026-12), while an older `cf` needed `--persist-to .cloudflare/state`, since its default was the user's configuration directory (`%APPDATA%\xdg.config\cloudflare\state` on Windows) and a migration applied there never reached the dev server (seen 2026-11).
  Wrangler accepts the all-zero placeholder `database_id`; `cf` refuses it (`Expected a D1 database ID`) and takes any other valid UUID (seen 2026-11).
- With `secrets.required` declared on the 2026-10 Wrangler scaffold, local development loaded only the listed names from `.dev.vars` and the optional Google keys did not reach the app; the file was dropped and the names kept in `.dev.vars.example` (seen 2026-10).
  On a typed project the dev server passes only the names declared with `bindings.secret()`, an undeclared name in `.dev.vars` arriving as `undefined`, so every secret the code reads is declared (seen 2026-11).
- A long file written through a shell heredoc on Windows arrives truncated past a few thousand characters, and a quoted heredoc decoded `\u200b`-style escapes into the characters themselves and collapsed doubled backslashes, which broke a regular expression and a JSON-LD escape until those parts were written without backslash literals;
  write files with the editor's file tools and keep heredocs for short text (seen 2026-10 and 2026-11).
- The vinext dev server listens on Vite's 5173 unless `server.port` is set in `vite.config.ts`; the example files and the callback URLs must name the port it really uses (seen 2026-10).
- A local server may listen on one loopback address only, and a request to the other is refused.
  On macOS the typed scaffold's `vite dev` and `vite preview` printed `http://localhost:<port>/` and listened on `[::1]` alone: `localhost` answered 200 to curl and to Node's `fetch`, and `127.0.0.1` was refused (curl exit 7, `ECONNREFUSED`; Vite 8, Node.js 26, seen 2026-12).
  A check there takes `localhost`, as printed.
  On Windows it went the other way: the 2026-10 scaffold's local Worker listened on `127.0.0.1` and Node's `fetch` to `localhost` went to `::1`, so a check there takes the numeric address (seen 2026-10).
- On the 2026-10 Wrangler scaffold, `npm run preview` (the built Worker under `dist/server/`) had its own local D1 under `dist/server/.wrangler` with no tables, so every page answered 500 until the migrations were applied there (`wrangler d1 migrations apply <database name> --local --config dist/server/wrangler.json`), and the vinext build copied `.dev.vars` into `dist/server/` (seen 2026-10).
  The typed scaffold's `start` (`vite preview`, port 4173) reads the same `.cloudflare/state` and the same `.dev.vars` as the dev server (seen 2026-11).
- Claude Code refuses its file tools on `.env*` files, `.env.example` included (seen 2026-10): write that file through the shell, and keep the public variables' names in `README.md` as well.
- vinext's route table at startup did not list the framework's `sitemap.ts` and `robots.ts` routes, yet it served `/sitemap.xml` and `/robots.txt`; check them with a request, not the table (vinext, seen 2026-10).
- Node.js 22.12 ran the 2026-10 scaffold, its dev server, the checks and the Worker preview, with `--experimental-strip-types` for the tests and the brand script (seen 2026-10); the typed scaffold needs 22.18 or later for every `cf` command, the scaffold's own type step included (seen 2026-11).
- On the typed scaffold `.dev.vars` is read when the dev server or `vite preview` starts and is not copied into the build: its output held no secret's value, and a changed value took effect on a restart without a rebuild (vinext 1.4, seen 2026-12).
- OpenNext path only: the adapter's dev initializer must run only in development, not during the build, or the local runtime's lock collides with the build (seen 2026-09).
- A Windows checkout saves new files with CRLF unless `.gitattributes` says `eol=lf`; the formatter then flags every line of a new file (seen 2026-09).

## Static files

- Files in `public/` keep their names in the build and were served with `cache-control: public, max-age=0, must-revalidate` and an ETag, as were the hashed files under `/_next/static/`, on the built Worker's local preview;
  a `_headers` file in `public/` with `/art/*` and `Cache-Control: public, max-age=31536000, immutable` was applied there, though the Worker runs first for those paths (vinext 1.4, seen 2026-12).
  Cloudflare's page on static assets' headers says a `_headers` rule is not applied to a response the Worker's code makes (checked 2026-12), so the live headers are read with `curl -I` after the deploy.

## Rendering the brand files

- An SVG renderer needs the font files for every script embedded at render time; system fonts on the rendering machine are not enough for CJK on another machine.
  Keep the fonts out of the commit and pass their folder to the script (seen 2026-09).
- resvg renders a variable font (Noto Sans KR's variable TTF) at its default weight only; a bold title needs the static bold file (seen 2026-10).
- A renderer cannot write `.ico`; a small packer takes the PNG tiles.
  Browsers accept an SVG favicon, but `favicon.ico` is still requested at the root by default.

## Checks

- `miniflare` 5.x, its `latest` tag since 2026-12, refuses the 4.x shape `new Miniflare({ modules: true, script, d1Databases: { DB: "<id>" } })` (`Unrecognized keys: "modules", "script", "d1Databases"`) and takes it wrapped in `convertV4MiniflareOptions(...)`, which gives a test an in-memory D1 (seen 2026-12 on Node.js 26; 4.x took the bare shape on Node.js 22 and 24, 2026-11).
  The major is pinned and the tag read from `npm view miniflare dist-tags`.
- `node --test` runs `.test.ts` files directly on a current Node.js LTS; an older one needs `--experimental-strip-types`, and a hook registered with `module.registerHooks` resolves `@/` path aliases in tests that import source modules (seen 2026-09); `module.register` warns as deprecated from Node.js 26 (DEP0205, checked 2026-12).
- A server module that imports a function or value from a `'use client'` module throws at call time in production and works in development; the boundary test walks the imports and fails early (seen 2026-10).
- A module that begins with `import "server-only"` (the `server-only` package, a dependency) fails the build when a client component imports it: `'server-only' cannot be imported in client build ('ssr' environment)` (vinext 1.4, seen 2026-12).
  Under `node --test` the same import throws (`This module cannot be imported from a Client Component module`), so a test that imports such a module, or a page, a route handler or an action that calls into one,
  dies at import until the tests' resolve hook answers `server-only` with an empty module (`data:text/javascript,`), as the package's `react-server` condition does (seen 2026-12 on Node.js 26).
- A value inside an object of a `config/` module reached a client chunk under `/_next/static/` as soon as a client component read another field of that object, while an unused export of its own was dropped from the bundle;
  a value that must stay on the server is a secret, and the build's output is searched for it (`grep -rilFf <patterns file>`), since a build that passes proves nothing (vinext 1.4, seen 2026-12).
- `npm run check` fails with `EBUSY` on `dist/client` while a local `wrangler dev` of the built output is still running; stop that server before the check (the 2026-10 scaffold, seen 2026-10; the typed scaffold builds to `.cloudflare/output` and previews with `vite preview`, where the same would hold).
  Stopping a backgrounded `npm run dev` or `npm run start` can leave child `node` and `workerd` processes holding the port and `dist/`; find them by port or name and end them by PID (seen 2026-10).
- Headless Chrome started with `--window-size=390,...` laid the page out wider than 390 px, so a layout verdict taken from it was wrong; puppeteer-core with `setViewport` measured the true width (seen 2026-11).
- Biome's `noDescendingSpecificity` rule flags a stylesheet ported from a mockup; turn the rule off for that file rather than reorder working CSS (seen 2026-10).
- On Windows, Git Bash rewrites an argument that starts with `/` into a Windows path (a `/path` label in a curl loop comes out mangled; `MSYS_NO_PATHCONV=1` or a leading `//` stops it; seen 2026-10).
  Which loopback address a check takes, there and on macOS, is "Local development".

## AI

- Workers AI has no local simulation: the dev server of a typed-configuration project (an early one of that generation) refused to start with an AI binding and no `CLOUDFLARE_API_TOKEN`, and a token without the Workers AI permission still deploys the binding but cannot run it locally, so no real answer was seen before the first deploy (seen 2026-10).
- A model that reasons by default (Gemma on Workers AI) spent its whole output budget thinking and answered nothing (`finish_reason` `length`) until thinking was turned off; every reading fell back to the stock text for a day before telemetry showed why (seen 2026-10).
- Gemini's models list names text and speech models alike, and a generation may have a Flash with no Flash-Lite for text; filter by the supported generation methods and read the names before choosing (seen 2026-10).
- A Flash-Lite model whose thinking cannot be turned off runs with the lowest thinking level and a larger output budget; the price per call stayed near a fifth of a cent for a reading (seen 2026-10).
- The pricing page lists a price change with its date for some models; the plan quotes the price of the day and the date it changes (seen 2026-10).
