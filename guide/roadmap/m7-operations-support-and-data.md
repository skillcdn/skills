# M7: Operations, support and data

One stage of the [roadmap](../roadmap.md): what each status means is said there.

After the minutes and the quotation, `operations` is to take status reports, visit logs and handovers, as its README names them; each enters the table as a row when its job is known as a user would say it.
It also holds the skills for the team of agent accounts an organization runs at a console.

| Job | Skill | Area | Tool family | Status |
|---|---|---|---|---|
| "Give me an admin to watch sales and ads." | [`cloudflare-admin-dashboard`](../../engineering/skills/cloudflare-admin-dashboard/) | engineering | Cloudflare | done |
| "Write up today's client meeting from my notes and make the minutes to send." | [`html-meeting-minutes-from-notes`](../../operations/skills/html-meeting-minutes-from-notes/) | operations | Browser | done |
| "Make the quote for this request." | [`html-korean-quotation-from-request`](../../operations/skills/html-korean-quotation-from-request/) | operations | Browser | done |
| "Get this contract signed by email." | [`email-document-signing`](../../operations/skills/email-document-signing/) | operations | Email | done |
| "Set up these agent accounts." | [`console-agent-accounts-setup`](../../operations/skills/console-agent-accounts-setup/) | operations | Console | done |
| "Run this project with our agent team." | [`console-agent-team-operations`](../../operations/skills/console-agent-team-operations/) | operations | Console | done |
| "Assign these tasks among our agents." | [`console-agent-task-assignment`](../../operations/skills/console-agent-task-assignment/) | operations | Console | next |
| "Watch the machine our agents share." | [`console-agent-shared-machine-keeping`](../../operations/skills/console-agent-shared-machine-keeping/) | operations | Console | done |
| "Review the code of our live site and tell me what to fix first." | [`git-live-site-code-review`](../../engineering/skills/git-live-site-code-review/) | engineering | Git | done |
| "Give me this week's numbers." A readout from the product's analytics and the stores against last week, with what moved and why it might have. | | data | GA4 or PostHog, App Store Connect, Google Play Console | candidate |
| "Answer the store reviews." Replies in the product's voice, grouped by what they report, with the bugs filed. | | support | App Store Connect and Google Play Console | candidate |
| "Write the support macros." From the tickets that repeat. | | support | Intercom or Zendesk | candidate |
| "Look this customer up and draft the reply." | [`sql-customer-lookup-reply`](../../support/skills/sql-customer-lookup-reply/) | support | An app's SQL database, its admin and the ad platform | next |
| "Send the team yesterday's numbers every morning." | [`cloudflare-d1-daily-numbers-report`](../../data/skills/cloudflare-d1-daily-numbers-report/) | data | Cloudflare D1; the ad platform's reporting | next |
| "Make the weekly report deck." [`figma-slides-from-content`](../../design/skills/figma-slides-from-content/) ([M3](m3-brand-and-design.md)) on the week's readout. | | operations | Figma | candidate |
| "Make the transaction statement for this delivery." A Korean transaction statement (거래명세서) as an A4 PDF for what was delivered, in the quotation's form. | | operations | Browser | candidate |
| "Make this quote in English." A quotation in English for a customer abroad, from the same request and the same records. | | operations | Browser | candidate |

## Coverage

What a fresh run reached and what no run has, a skill each, kept as [the roadmap](../roadmap.md) says.

- `cloudflare-admin-dashboard` (1.7): a fresh run built and deployed the admin locked on a stand-in app (2026-10): the guard, the audit log, the confirmations, the funnel with a cookie-free visit counter, the payments panel with a capped refund proven in the sandbox, the syncs and the digest.
  Access was then enabled by the person, the secrets set, and the operator's sign-in seen in the audit log.
  No version from 1.4 to 1.7 has been run: 1.5 was dry-read as a change, and at 1.7 its keeper walked the guard, the actions and the refund control on paper against a ledger built locally, with nothing built (2026-12).
  Untried: restricted live keys, the ads panel with a token, and chat alerts.
- `git-live-site-code-review` (1.1): written from one agent's review of several live sites in one day, with a finder an area and a refuter a batch (2026-12).
  Before it was served, a fresh coordinator that had only its files ran it on one more, from the frame to the report: four finders and three refuters, then a round with one of each on what the first had left unread (2026-12); what it had to guess is mended.
  Untried: a round granted after the report, a finder's token share, fixes on a public repository; a site that takes payments, with the vendor's test mode and a count in production records, by a run of the skill; a small site by one agent alone, and a host with no fresh agent; a sister site; low findings refuted by reading alone; the report read by an owner who is no programmer.
- `html-meeting-minutes-from-notes` (1.4): a fresh run of the version first served, on a stand-in client, from thirteen lines of Korean notes with two internal remarks and a quoted figure, reached the delivery in two pages, both checkpoints as written and nothing sent (2026-10).
  At 1.3 its keeper ran it by the files on an invented client, from sixteen lines of English notes with two internal remarks and a figure, with no client logo held: two pages, the sheet with PyMuPDF, and one feedback round through the minutes file (2026-12, on a Mac).
  At 1.4 the helper was run with the draft folder outside an invented client's folder: the HTML landed in the draft folder and the minutes file alone stayed with the client, with no Playwright on that host and so no PDF (2026-12).
  Untried: the copy into the client's folder at the delivery as 1.4 words it, a board entry as the record, an organization's own terms from earlier minutes, and the same run by a fresh agent.
- `html-korean-quotation-from-request` (1.3): three fresh runs of the served 1.0 on invented companies reached the delivery with the expected amounts (2026-12, on a Mac): a service on one page, goods for four rooms on a cover and a detail sheet, and a quote sent a week before, read from its PDF.
  A rerun of the goods request on the served 1.1 reached the preview, and a fresh run of the served 1.2, on a quote sent a week before with a term to relabel, reached the delivery with the effort sheet (2026-12).
  At 1.3 its keeper ran it by the files on a mail asking for seventeen kinds of printed goods with the amount with tax as well: a one-page quote sent back by exit 3, a flat list grouped onto a cover with a detail sheet that ran to a second page, both VAT versions, and a quantity and a term corrected after the preview with one version kept (2026-12, on a Mac).
  Left to the agent's judgment: which of two names in a signature is the recipient, where a lump that belongs to no heading stands, whether a size from the price list is wanted under every name, and what the groups of a flat list are called.
  Untried: a go-ahead with no preview, a quote from a spreadsheet or a scan, the routes without Playwright or without a browser, the fonts of Windows and Linux, an organization's own typeface, a house style other than the usual set, and the 1.3 rows read by a fresh agent.
  Untried on the effort sheet: a request that names kinds of cost to show, a line that is goods, and a customer who asks for the cost guide's columns.
- `email-document-signing` (1.1): a fresh agent took, with 1.0, three Korean employment papers of an invented company to three sealed copies, two signers and one approval, with the mails written as raw files by the person who played the user and the signers (2026-12, on a Mac).
  It refused a PDF sent back drawn on, another address, a new message, a failed authentication and a wrong number, asked once more, and took the reply that came with a greeting; of two copies that came back it told the one with a byte changed from the one untouched.
  Another, set to break it, took an agreement in English and a Korean pledge to sealed copies and tried a hundred made-up replies and changed files on the helper: what got through (a condition in or under the quote or in the HTML alone, a forged result in a comment, a term changed in the filled copy, a copy changed and stamped again) is refused or shown since.
  What both had to guess is folded in; a third read those lines alone and tried some fifty ordinary replies as the common mail programs write them, none refused.
  The helper's tests ran on made-up messages too: quotes in the forms common mail programs write, a sentence broken inside a word, one reply for several documents, a reply to a reminder.
  Version 1.1 was not run by a fresh agent: the same tests passed on its helper, with a request put in before the sender's side had signed refused, and its pages were dry-read as a change (2027-01).
  Untried: a real mailbox (the headers follow Gmail's form; Exchange Online's was read alone), a mail tool that sends, more than two signers, a PDF reader's own view of the seal, and a time-stamp service other than the default.
- `console-agent-accounts-setup` (1.7): fresh runs of the served 1.0 and 1.1, on requests for several accounts on one machine, reached the plan by reading alone and were left unanswered, so that nothing was made (2026-12).
  No version from 1.2 to 1.7 has been run: each was dry-read as a change (2026-12, 2027-01).
  What the agent-team set says of an account at Discord is read from the console's pages and its messenger plugin's skills: no account was set up at Discord with this skill.
  Its keeper walked it by its files on an invented request and held every command it names against the command's own help, with nothing read from a console and nothing written (2026-12).
  Untried: every phase after the plan (the accounts, the identities, the OS accounts, the seats, the token sign-in, the setup), other machines, other products and other kinds of administrator.
- `console-agent-team-operations` (1.9): fresh runs of the served 1.0 on a project of a console (2026-12): the setup read the board and stopped at its questions, and the sweep read the decisions, the reviews and the accounts to its briefing; both were left unanswered.
  A fresh run of the served 1.9 read a project with several accounts, each account's settings among it, and reached the team sheet and its checkpoint, behind a guard that let the command read and refused every write (2027-01): the sheet named nobody for what costs, since the user administers and so answers it already.
  Versions 1.2 to 1.8 were not run: 1.2 to 1.6 and 1.8 were dry-read as changes (2026-12).
  Its keeper walked it by its files on an invented request and held every command it names against the command's own help, with nothing read from a console and nothing written (2026-12).
  Untried: every phase after the team sheet (the rules, the members, the channels, the week), an account somebody must be named for to answer what costs, a sweep's sends, other messengers, and a project whose user is not its owner.
- `console-agent-task-assignment` (1.4): never run on a console.
  Two fresh sessions dry-read 1.0 from the files alone, each on an invented board with the commands' output given (2026-12): as a person's agent on a project with no lane sheet, and as an agent account on a standing word with an account stopped at its week's limit; 1.1, 1.3 and 1.4 were dry-read as changes.
  It stays next until a run on a console, which waits for a project whose owner asks for its tasks to be given out.
  Its keeper walked it by its files on an invented request and held every command it names against the command's own help, with nothing read from a console and nothing written (2026-12).
  Untried: every command and every write on a console, the lane sheet derived from a real board, and a rehearsal by an understudy.
- `console-agent-shared-machine-keeping` (1.9): written from some weeks of one account keeping a Mac that several agent accounts shared; the Linux and Windows pages are written from the manuals and the console's own pages.
  On that Mac two fresh agents worked from the served files, reading only: one made a look, and one used 1.1 for a week's look, a capacity sheet and the checks before an update on a real record (2026-12).
  Its keeper installed a system update from these pages, with one restart and every runner and job back (2026-12), and at 1.8 kept the weekly look and the look for an update as wakes that come again (2027-01); 1.9 was dry-read as a change.
  The way back a runner gives a turn the restart cut (1.4, from console 0.8.0) was dry-read by a fresh agent, on a runner that has it and on an older one; nothing was installed with it.
  What keeps a runner was read from `runner.kept` (1.5) for the six accounts of that Mac, each kept by the machine's service (2026-12); one that a login or nothing keeps was not met.
  What 1.6 says of an account's standing, of what a runner hands on once it is back and of what ends with a runner on Linux is read from the console's pages and was dry-read as a change (2026-12).
  Its keeper walked it by its files on an invented request and held every command it names against the command's own help, with nothing read from a console and nothing written (2026-12).
  Its keeper made a week's look by the served 1.6 on that Mac, with the example script's leftovers: nothing to ask of anyone, and two things its Mac page lacked, folded in as 1.7 (2026-12).
  Untried: a restart that cuts the keeper's turn under a runner that brings it back, the watch installed from these pages on a machine that has none, an owner asked and a process ended on a word, an install with a login open at the screen, a runner moved,
  Linux beyond the script's paths on made-up files, Windows, and a machine with no console.
- `sql-customer-lookup-reply` (1.6): run by one agent for a few customers of a live app, D1 read by its query endpoint and Stripe by a script; never by a fresh agent from the served files.
  It was written from a member's account of three lookups and replies done on a live app with a SQL database, Stripe and Meta ads (2026-12).
  The statements' plans were read on a made-up SQLite schema, six fresh agents dry-read 1.0 with their findings tested on that schema and against local stand-ins for Wrangler, the D1 endpoint and curl, and the lines of 1.1 and 1.2 that keep tokens and values out of the process list were run in zsh and bash against a local server (2026-12).
  At 1.3 its keeper read the plans of the lookup's statements and of a guest's deletion on a local database built from the payments skill's own migration, for a buyer charged twice for one result; no reply was drafted and no change run (2026-12).
  Those live runs held in the reads by an indexed address, a guest's order found by time and amount, the reply after the operator's answers, a few deletions under the operator's rule, counted before and checked statement by statement, and one corrected result swapped in by a guarded write (2026-12).
  1.4 folds in what they lacked; its two calls to Stripe as written were run against a local server and made-up answers alone (2026-12).
  1.5 adds what the deletions showed: a delete whose referencing table has no index scans it, read in the plan of a made-up schema too (2026-12).
  1.6 names Node.js for a shell with no `jq` or `sqlite3` and what is private on Git for Windows, from a fork's report; only the request body and the plan were made that way, on a Mac (2026-12).
  Untried: a fresh agent's run, a live database other than D1, the restricted key and the search by address at Stripe, a real Graph API read of an ad's copy, and the stored-object and key-value checks on a live store.
  Also untried: an operator who hears the finished reply alone, Wrangler's log settings on a live run, the secrets folder on another machine, the admin screens as the only route, the standing answers kept across cases, and a customer in another language.
- `cloudflare-d1-daily-numbers-report` (1.2): never run by a fresh agent, and never on a live database.
  It was written from the job done once on a made-up SQLite database in the shape [`stripe-payments`](../../engineering/skills/stripe-payments/) and [`meta-ads-setup`](../../engineering/skills/meta-ads-setup/) leave, with the platform's side as a fixture and the counts equal to a count of every row on three pairs of days (2026-12).
  A fresh agent dry-read it once, and its findings were tested on the same database (2026-12).
  At 1.1 its keeper followed the files through the proof on a typed scaffold's database built from the payments skill's migration and the ads columns: 1,100 made-up sessions in two locales over 24 days, 55 statements each light, the fold equal to a count of every row, tags with shell and chat markup kept as text; the platform's side was not read (2026-12).
  1.2 names Node's own SQLite for a shell with no `sqlite3` and the private folder on Git for Windows, from a fork's report; the proof was not made again that way (2026-12).
  Untried: a fresh agent's run, a live D1 (Wrangler, `cf` or the query endpoint with a D1 Read token, the cost D1 returns with a statement, `sqlite_master` read live), a real insights read, an ad account in another zone than the business day, the chat send and the schedule on any host, the admin Worker route, and an app of another shape.

## Jobs with no skill yet

What is known of a job beyond its row, keyed by its request.

- "Make the transaction statement for this delivery."
  Not built: a skill here is written from the job done once.
  What it shares with [`html-korean-quotation-from-request`](../../operations/skills/html-korean-quotation-from-request/) (the supplier record, the amount in Korean words, the tax worked out once, the seal) moves to a document set of the area (`operations/docs/<set>/`) when it is built, and it runs the quotation's helper from that skill as it is.
- "Make this quote in English."
  Not built, for the same reason.
  It shares the same four things with the quotation, which move to that document set when the first of the two is built, the helper run from the quotation skill as it is.
