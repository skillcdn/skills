# Tool notes: how the tools behaved in this skill's phases

By topic, in the order a run meets them.
A fact that can go stale names where it was seen and the month; a fact about how the tools work carries no date and changes when a run finds it wrong.
The platform-wide facts are in the shared pages; these are the edges this skill's own phases met.

## Shell and token

- A token saved to a file on Windows carries a carriage return; strip it before exporting (`tr -d '\r\n '`), or every call fails authentication with a value that looks right.
- Wrangler reads `CLOUDFLARE_API_TOKEN` from the environment and never from the configuration file, and the account from `CLOUDFLARE_ACCOUNT_ID` or the file's `account_id` (`cf`:
  the same variable, or `accountId` at the top level of the typed file); a shell that does not keep exported variables between commands (some agent harnesses) needs them read from the file on each command line, never typed as literals.
- `cf` reads `CLOUDFLARE_API_TOKEN` before any login it saved and never a Wrangler login; an account token (`cfat_`) passes `npx cf auth whoami`, while the user-level verify endpoint answers `Invalid API Token` for it (seen 2026-11).
- Every `cf` command run inside a typed project loads `cloudflare.config.ts` first and stops below Node.js 22.18 (`cloudflare.config.ts loading requires Node.js v22.18.0 or higher`), resource commands included; the same commands run from a directory without the file on an older Node.js (seen 2026-11 with 22.12).
- A token that may not edit the zone's Workers Routes makes `wrangler deploy` fail at the routes step, after the upload, when the configuration declares a custom domain, because Wrangler reads the zone's routes first; Workers Scripts and DNS Edit alone did not pass it.
  Such a token attaches the domain from the Worker's side: `PUT /accounts/<id>/workers/domains` with `{"hostname":"<domain>","service":"<the Worker's name>","zone_id":"<zone id>"}` (Workers Scripts Edit) made the same custom domain, and it stays across deploys as long as `routes` is left out of the configuration;
  the call that was seen also sent `environment`, which the API reference marks deprecated, and asks only for `hostname` and `service` (checked 2026-12).
  With Workers Routes and DNS on all zones the configuration's own way works (seen 2026-09 and 2026-12).

- Git Credential Manager hangs on a fetch or a push from a non-interactive shell; `git -c credential.helper= -c 'credential.https://github.com.helper=!gh auth git-credential' ...` lets the signed-in `gh` answer (seen 2026-10).

## D1

- `wrangler d1 execute --file` uploaded a large SQL file and failed with `fetch failed` on one Windows machine; the same statements sent with `--command` in a few batches went through (seen 2026-09); a 534 KB file of 60 multi-row inserts went through on another Windows machine (seen 2026-10), so the file goes first.
- A `LIKE` or `GLOB` pattern longer than 50 bytes fails the whole query on D1; a "contains" search uses `instr` (seen 2026-09 on a list page that answered 500 for long search terms).
- Applying migrations in a non-interactive shell skips the confirmation prompt and still takes the backup, so the remote apply runs unattended.
- `--update-config` appends a new entry to the configuration; on a binding that already has an entry (a placeholder id from the scaffold), create without it and write the id into the existing entry, or the Worker ends up with two bindings of one name.
- `cf d1 migrations apply` takes the database id only; a name or a binding name is refused (its help, 2026-11), and a scaffold's all-zero placeholder id was refused as a database id (seen 2026-10).
  It asks the same availability question as Wrangler and takes yes without a terminal (seen 2026-11).

## Secrets and versions

- `wrangler secret put` and `secret bulk` each create and deploy a new version, and fail on a Worker that has never been deployed; the first deploy carries the secrets with `--secrets-file` instead (Wrangler reference, checked 2026-10).
- `cf deploy --secrets-file` takes a JSON or `.env` file and sets the secrets with the version it uploads, on a first deploy or a later one; `cf workers secrets update` takes the value as a command-line option, so a single value goes through `npx wrangler secret put <NAME> --name <name>`, which reads standard input (help texts, 2026-11).
- `cf deploy --prebuilt` refuses a version while a `bindings.secret()` of the configuration has no value on the Worker, naming the names; the live version stays, and secrets set by an earlier deploy count (seen 2026-11).
  Its bindings table lists secrets as `Environment Variable (hidden)` while the settings API reports them as `secret_text`.
- `cf workers secrets bulk` made a new version and a deployment annotated `workers/triggered_by: secret` from the active code (seen 2026-11), so the check of hard rule 6 applies to it on a connected Worker.
  `cf workers deployments list --worker <name>` prints its paging line on standard error and a JSON object on standard output, newest deployment first; `cf workers versions list` takes the Worker's name as a positional argument (help, 2026-11).
- A background `wrangler tail` started without `CLOUDFLARE_API_TOKEN` in that command's own environment fails silently (seen 2026-11 in a shell that forgets exports).
- On a Worker that Workers Builds deploys, a sister project once found the live code reverted to an older version after a CLI secret change; the deploy status showed it and a rebuild fixed it (seen 2026-09).
  Check `wrangler deployments status` after every CLI secret change on a connected Worker.
- A secret change makes a version that `wrangler versions view <id>` labels `Source: Secret Change`, built from the code of the version active at that moment, not from the last build: when those differ, the Worker goes live on the older code, which is what the check above catches; the next push-triggered build became the active version again (seen 2026-10).

## Deploy and domains

- The first `wrangler deploy` of an account asks for a `workers.dev` subdomain in an interactive shell; the subdomain call of automation.md reads or registers it beforehand, so a non-interactive shell never meets the prompt.
- `vinext-cloudflare deploy` builds with Vite and deploys through `cf` on a typed project and through Wrangler on a Wrangler one; `--skip-build` deploys the existing output, `--dry-run` validates the setup, and it has no secrets flag (its help, 2026-11).
- `cf deploy --prebuilt --dry-run` validates an existing Build Output and lists its bindings without credentials; without `--prebuilt` the dry run rebuilds first (seen 2026-11).
- A custom domain's certificate appears a few minutes after the DNS record; `curl` answers a TLS error until then, which is not a failure.
- Both the apex and `www` attached as custom domains, with the app redirecting `www` to the apex, held in production for two sites (seen 2026-09); the redirect-rule path of the custom domains page is the alternative when a redirect in code is not wanted.
- A cron Worker that calls the app must call the custom domain, not a `workers.dev` address of the same account: the same-zone call fails with error 1042 (seen 2026-09).

## Workers Builds

- The build image's default Node.js moves with the LTS releases and is announced; pinning `NODE_VERSION` to the project's major keeps a build from changing under the project (build image page, checked 2026-10).
- `NEXT_PUBLIC_*` values missing from the build variables build fine and ship empty strings; the symptom is a wrong site URL in canonical links and share images, not a failed build.
