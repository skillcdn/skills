# The web app's part of the working agreement

The repository's layout, its `AGENTS.md`, its README, its test structure and its console project are those every repository of this pack has, laid out by `git-repo-setup` as the area's set [`engineering/docs/git/`](/engineering/docs/git/README.md) says.
This page says what a web app built by this skill puts into them, so that developers, planners and designers keep working in it, each with their own agent.

## Where the project goes

Phase 1 places the project's folder before the first message where `console whoami` named a project for this folder (not the projects it lists after `no project named here`) or the current folder is a member's desk or inside a git repository (`git rev-parse --show-toplevel` prints one),
since the app needs a repository of its own (stack.md "Scaffold") and the setup at phase 5 puts it under a desk's `work/` and refuses one inside another bound checkout, and would stop there with the app built:

| Found | The project's folder |
|---|---|
| A member's desk: the folder `console desk` wrote, whose `AGENTS.md` says whose desk it is and names no project | `<desk>/work/<slug>`, once `git -C <desk> check-ignore -q work/` shows that a desk that is a repository keeps it out; where it does not, the user is asked: "Your desk's `work/` folder is tracked by git here. Where should the project's folder go?" |
| A project named by a `.skillcdn-console.json` in the current folder or a folder above | Outside that checkout, beside it unless the user names a place, said in a line of the questions' message; that project is the first offered at the setup's stop, since several repositories may share one |
| A project named by `CONSOLE_PROJECT` | As above; the same line says that the setup stops while the variable is set, since it binds every command to that project, the new repository's too, so that the person can unset it before phase 5 |
| Any other git repository: the current folder's, or one a place the user names is inside | Checked before anything is written, from the place's parent: `git -C <parent> check-ignore -q <slug>/`, with the trailing slash, so that a pattern for a folder matches one not made yet. Exit 0: the repository ignores the path, and the place stands, since it never sees the app's own repository; 128: the parent is in no repository, and the place stands too; 1: the repository would track it, so the folder goes beside the repository's, said in a line of the questions' message, since the repository is the user's and one nested in its tracked files shows there as an embedded repository |

More on a row, by its first cell:

- **Any other git repository: the current folder's, or one a place the user names is inside**: where the user wants it inside all the same, ask once: "Your repository <name> would track the app's folder, and the app needs a repository of its own.
  May I add `/<path>/` to your repository's `.gitignore`, so that yours leaves it alone?"
  On their word the line goes in, that file being theirs.

Every file this skill or the deploy skill writes beside the project rather than in it goes to the parent of the project's folder, never the project's folder itself, which the scaffold makes there (stack.md "Scaffold"):
the key files the intake's second message names, `.cf-token` and `.gemini-key` (`<desk>/work/` in a desk, the folder beside a bound checkout or another repository), a generated password's file (an admin password, a team tool's), and the deploy skill's files of live passwords and of the launch's preview key.
Where that parent lies inside a repository that does not ignore it (`git -C <parent> check-ignore -q .` exits 1, as when the app sits inside the user's repository on their word), all of them go instead to the folder that holds that repository, named in the questions' message, so that no such file is in a tracked tree, the desk's, a bound checkout's or the user's own.

## Running the setup skill

Phase 5 runs `git-repo-setup` on the project folder, as the pack's rule on skills that chain says.
It is handed what this run already has, so that it asks nothing the brief answers:
what the app is and for whom (the brief's first paragraph), who works in it and who pushes to `main` (the team facts of the plan), the stack and the check (`npm run check`, found in the scaffold), the README's language (the user's), what the agreement and the documents' map gain ("What `AGENTS.md` says for a web app", below, with its pages of `docs/agreement/`),
so that the setup writes the agreement whole and its last read measures it, the remote's visibility, private unless the user asked for a public one, so that a public one's `.gitignore` lists `.skillcdn-console.json` from the first commit,
and that the remote is the deploy skill's (`cloudflare-deploy` creates the repository and connects it before the first push), so that the setup commits nothing and pushes nothing.
Its own stop is the console project: the one the app's work belongs to, which other repositories may share, or a new one.
Where the user names a public repository only at the deploy skill's question, this run adds `.skillcdn-console.json` to `.gitignore` and amends the commit of phase 5 without it (`git rm --cached`) before the deploy skill commits or pushes, so that no pushed commit carries it.
It returns the files of the layout, the check's continuous integration job, the board with the setup task taken, the collaborators its plan approved, and the setup task's number, which this run's report, hand-in and finish carry as `--task <number>` ("After the launch").

Where the setup skill cannot be loaded, the files below are written as [layout.md](/engineering/docs/git/layout.md) and [agreement.md](/engineering/docs/git/agreement.md) say, read through the repository connection, and the delivery says that the console project was not made and how to make it (the setup skill's name and address).

## Files the app adds

| File | For | Holds |
|---|---|---|
| `docs/brand.md` | The designer, everyone who writes copy | The look and the tone, with the reason for each choice; what the copy never does |
| `.dev.vars.example` | Whoever runs the app locally | The names of the local secrets, with a comment each on where the value comes from; never a value |
| `DEPLOY.md` | Whoever deploys | Written by the deploy skill at the launch: what exists, how secrets are set, how deploys and rollbacks happen |

`docs/brief.md` is the brief of phase 1; `docs/decisions.md` starts with the plan's technical choices (the adapter, the routing scheme, the crawler policy, the AI model and its price where the app writes text), an entry each.

## What `AGENTS.md` says for a web app

The sections are agreement.md's; a web app fills them so, and fits 8 KiB, bound to a console or not, with localization and three more parts written as pages of `docs/agreement/` at the setup, as the push steps are.
Each page opens with the line [agreement-growth.md](/engineering/docs/git/agreement-growth.md) gives ("Part of the working agreement, `AGENTS.md` <linked as `../../AGENTS.md`>.
Read before you <the row's words>."), and the last table gains its row:

- **Project.**
  Status in one line: not launched, or live at `<address>`.
- **Commands.**
  `npm run check` first; then dev, typecheck, lint, test, build, migrations local and remote, brand render, deploy.
- **Map.**
  A Stack table first (framework and adapter, styling, data, sign-in, email, analytics, deploy, each with the file where it is configured), then the folders and the single sources (`config/i18n.ts`, `config/site.ts`, `config/features.ts`, `lib/cf.ts`).
- **Rules**, each with its why: secrets never in the repository; a fact lives in its single source; every locale from the first commit (the dictionary test); the server never imports a client value; money and dates formatted with the locale; a schema change is applied live before the code that needs it is pushed; nothing invented in the pages.
  The two of localization stay here, since any page can break them.
- **A team tool** (team-tool.md) adds one rule, with its why: every page, route handler and server action asks for the member, which the gate test holds, and the people's addresses live in their secret alone, since the client assets and every clone are read by more people than the tool is; a change sets the list whole, asked of the operator, who keeps it, since a secret cannot be read back.
  Its documentation protocol's row for a page or a route names the gate test and the dictionary, there being no sitemap.
- **Localization** is a page from the first commit, `docs/agreement/localization.md`, with its row in the last table ("add a language, or change what differs by market"): how a locale is added (localization.md "Adding a language later"), and what differs per market.
  It is read only for that work.
- **Documentation protocol**, rows beyond the shared ones: a page or a route: the sitemap and the dictionary; a locale: the formats and the share image; a secret: `.dev.vars.example`, its declaration in the configuration (`bindings.secret()` in `cloudflare.config.ts`, `secrets.required` on a Wrangler project) and, once it exists, `DEPLOY.md`; the look: `docs/brand.md`.
- **Workflow.**
  Three clauses join the fixed lines: the Start line gains "a look at the last build or deploy (`DEPLOY.md` says where, once it exists)" before the skill is loaded; the During line "a longer or risky change goes on a branch, which gets a preview address on push";
  the Commits and pushes line "which deploys, so by <who the plan named>; anyone else pushes a branch for one of them to merge" after how the team pushes, once the deploy skill has connected the builds.
  The git host holds that line only where an organization owns the repository and restricts who pushes to `main` (GitHub's branch restriction: in an organization's public repositories on its free plan, in all of them on Team or Enterprise Cloud; checked 2026-12); elsewhere every collaborator can push to `main`, and the agreement is what holds it.
  The plan says so where the user names fewer than the team; where they want it enforced, the organization's owner sets the restriction in the repository's branch settings, which is not a step of this skill.
- **Working alongside others.**
  The roles: a planner writes in `docs/brief.md` and `docs/`; a designer changes the tokens in the stylesheet, `docs/brand.md` and `public/brand/`; a developer changes `src/`, `migrations/` and the tests.
  The shared files (`AGENTS.md`, `config/`, `migrations/`, the dictionaries' keys) are changed on purpose and named in the commit message; an agent that finds itself editing one for a side reason stops and asks.
- **Gotchas.**
  Left out while there are none, the documentation protocol's row naming `docs/agreement/gotchas.md`.
- **Pages from the setup**, always, so that a binding that comes later still fits: working alongside others with the roles (`sharing.md`, row "work beside others, or change a shared file"), the testing (`testing.md`, "write or change a test"), the documentation protocol (`docs.md`, which joins the push steps' row: "commit and push, or have a git command refused").
  Measured on a bilingual app with seven rules, a ten-row command table and an eight-row Stack table (2026-12): 7,978 bytes bound to a console, 6,838 without one; the five pages of `docs/agreement/`, the push steps' among them, are another 4,368 bytes, read only for their work.
  Where it still passes 8 KiB, the Map's folder lines and the Commands' rows are made shorter, never the fixed wording.
- **Skills.**
  Two lines under the shared paragraph, each by the skill's path in the pack: `engineering/skills/cloudflare-deploy/SKILL.md`, for anything on Cloudflare (secrets, the domain, the database, builds, the deploy record); `engineering/skills/cloudflare-new-app/SKILL.md`, whose references are the conventions this code follows.

## What is open, and placeholders

What the app leaves open (a key the user will supply later, an owner's details, content marked as a placeholder, a check not run) is written where the repository tracks its work: a task on the console project for each, in the shape the setup skill writes tasks, or `docs/status.md` where the repository has no console.

## After the launch

The setup left two things to this run, which keeps the remote; phase 7 does them before its message:

1. **The teammates' access.**
   Once the deploy skill has created or connected the repository, each collaborator the setup's plan approved is added: `gh api -X PUT repos/<owner>/<name>/collaborators/<login> -f permission=push`, which sends an invitation (the permission counts only where an organization owns the repository);
   without the git host's command, the user invites them on the repository's settings page, and the first run of continuous integration is named as not watched.
   The delivery tells each to accept the invitation.
2. **The setup task**, where there is a console.
   On the board, with `--task <the setup task's number>` where another run of the person's is open: the commit of phase 5 handed in by its address on the remote (`console hand-in <commit url> --label "<words>"`), a last report with the check, the first run of continuous integration (`gh run watch <id> --exit-status`;
   a red run is fixed before the delivery, the fix pushed once the user confirms it, since a push deploys) and the live address, then `console finish --summary "<what was done, what is left>"`.
   The delivery names the setup task's page and whose verdict it waits for, as `console finish` said, and what waits for the project's owner or an administrator (letting a teammate into the workspace, the owner's task the setup wrote).

Where nothing was pushed (the launch waits on the user), nothing is handed in: what waits (the launch, an invitation with no repository yet) is listed with what is open, the last report names the local commit by its hash and continuous integration as not run, and the setup task is finished all the same.
Without a console there is no setup task to hand in or finish, and `docs/status.md` says what was done, what is next and what is open.
