# A team tool: an app only the people the user names may open

What changes when the app is for a set of people the user can name and nobody else is to open it (a duty rota three people share, one team's tracker, a family's list):
the question asked in place of the sign-in question, the plan's line, the sign-in and the gate every page stands behind, where the list of addresses lives, the pages left out, the checks and verdicts, and what the launch and the delivery say.
What this page does not name is built as for any app.
Read it before the questions, once the request shows such a tool.

## Recognizing one

The idea says it (intake.md question 1, who it is for): the user can name everyone who will use the app, and what it holds is theirs alone.
An app for the public, for customers or for whoever signs up is not one, however small.
Its people are not the team of intake.md's table, who work in the repository; one person may be both.
Where only question 1's answer shows it, question 3's answer is set aside and the question below asked in a short message before the plan.

## The question, and the plan's line

In place of intake.md question 3, ask: "Only <the people> will open it, so each signs in with Google and I let in the addresses you list, nobody else.
Which address does each person sign in to Google with?
If you send none, it opens with one password you pass on to them."

| Answer | Sign-in | Why, and what it lacks |
|---|---|---|
| Addresses (the default) | Google, admitted by the list alone | Each entry carries who made it, and one person is taken off with no change for the others. Its keys come at the launch, so until then the tool opens with the password below |
| None, or "some have no Google account" | One password for all, generated | Works with no key from the first deploy. It names no person, and nobody is taken off without changing it for everyone |

On a go-ahead the question is not asked: addresses the request named are the list, and with none the plan takes the password and its line asks for the addresses.

The plan's Sign-in label reads "only <n> people, each with Google at the address you gave; until the Google keys exist, with one password I save in a file for you; listed nowhere in search or AI", or "only whoever has the password, which I save in a file for you (send the addresses for a sign-in per person); listed nowhere in search or AI".
A user who answers that others may look gets "Anyone may look", at the end of this page.

The addresses stay in the agent's notes until the project exists, then in `.dev.vars`, and are written nowhere else: the brief, the plan kept in it, a console task and a commit message name the people by role and number ("the three of the night shift").

## The list of addresses

- `TEAM_EMAILS`, a secret of the Worker: the addresses separated by commas, declared like every secret (stack.md "Files at the root"), its local value in `.dev.vars`, its name with a comment in `.dev.vars.example`.
  A list in `config/site.ts` or in any module a client component imports is compiled into the client assets, which are served to anyone without passing the Worker (`/_next/static/*`), and is committed with the repository: a list inside the site object reached a client chunk as soon as a client component imported the site's name (vinext 1.4, seen 2026-12).
- One module reads it, `lib/auth/team.ts`, through `lib/cf.ts`.
  It begins with `import "server-only"`, so that a client module that imports it fails the build (`'server-only' cannot be imported in client build`, vinext 1.4, seen 2026-12; the framework's own guide marks its session module so).
- It is in no `config/` file, dictionary, `NEXT_PUBLIC_*` variable, seed, test or document, in no prop of a client component and in no answer of a route (`/api/me` gives the signed-in person their own address).
  The people see each other's names where the tool shows them; nobody is shown the list.
- The contact of question 1 is often one of the people, and an address on the list is no contact to publish: `config/site.ts`, the legal pages, the sign-in page and the brief name the operator and say to ask them, and carry a contact address only when it is not on the list (a shared mailbox).
  The site's configuration is committed and read by client components, so an address there fails the third check below.
- Addresses are compared trimmed and in lower case.
  The parsing and the rule of admission are a module without platform imports (`lib/auth/list.ts`) with a test: a verified address on the list passes; an unverified one, one not on it and any address against an empty list fail.
- A person is added or taken off by setting the secret again, whole, through the deploy skill's secrets path: no code, no commit.
  A Worker's secret cannot be read back and `.dev.vars` is on one machine, so the operator keeps the whole list (the delivery says so), and each change takes it whole from them, into `.dev.vars` too.

## Sign-in: no guest path

A guest path here would be the page anyone can edit, so auth.md's first section does not apply: nothing is read or saved without a member.
A member, on this page, is a session of an address on the list or, while the password is a way in, a valid password session: the gate and `requireMember()` let both through.

**Google for the list.** auth.md's implementation as it is, with two additions.
At the callback, a session is made only for an ID token whose `email_verified` is true and whose `email` is on the list; anyone else gets no session and no row in `members`, and lands on the sign-in page with one line that says this address is not on the list and to ask the operator, by name and with no address, never who is on it.
And on every request the session's address is looked up in the list again, so that an address taken off is out at once though its cookie lasts 30 days; the session carries the address for that, so that the interceptor needs no database read.

**The password.**
`TEAM_PASSWORD` is generated at phase 4, step 6, as the session secret is (32 random bytes in base64url, as the deploy skill writes them: one a person chose could be guessed, and its form would need a rate limit), written to `.dev.vars` and to a file in the folder above the project (`<slug>-team-password.txt`), marked as generated in `.dev.vars.example` and never shown in a message.
The sign-in page posts it to `/api/auth/password`, which compares keyed hashes of the two values (HMAC with `SESSION_SECRET`) in constant time and sets auth.md's session cookie with no member in it and a keyed hash of the password, checked on every request, so that a changed password signs everyone out.
The password is a way in only while Google's keys are unset (`!googleConfigured()` and a non-empty `TEAM_PASSWORD`): once they are set the form is gone and the password sessions end, so that taking an address off the list takes the person out, and the keys are set only once the list names every person (the launch, below).
Locally Google's keys therefore stay empty in `.dev.vars` until real ones exist: the placeholder values auth.md uses to show the button would close the password and open nothing, so they are set for a look at the button and emptied again.
A password session names no person: where an entry needs one, the person picks or types their name, the guest path's device id groups what one device entered, and the first Google sign-in on that device claims it (auth.md's `lib/db/claim.ts`).

**Closed until set up.**
With neither Google's keys nor a password, the sign-in page says the tool is not set up and nothing opens; with the keys and an empty list nobody is admitted.
Neither value has a fallback in the source, and outside the dev server a missing `SESSION_SECRET` closes the tool as well.

## The gate

- The request interceptor (localization.md "Routing and detection" names its file) denies by default, before it routes the locale.
  A short open list is written in it: the sign-in page in each locale, `/api/auth/*`, `robots.txt`, the manifest and the brand files of `public/`.
  Every other path needs a member: without one a page request is redirected (307) to the sign-in page with the path to return to (a path of the tool, never a full address), and an `/api/` request answers 401.
  `/_next/static/*` never reaches the Worker (the scaffold's `runWorkerFirst`), which is why nothing of the people may be in a client module.
- Every page, route handler and server action behind the gate also calls `requireMember()` of `lib/auth/team.ts` itself and stops without a member: a page redirects to the sign-in page, a route answers 401.
  A layout is no place for the call.
  The framework's guide says the interceptor is not to be the only check, and that a layout's check neither runs on every navigation nor stops the page below it (Next.js authentication guide, checked 2026-12).
- `tests/gate.test.ts` walks `src/app/` and fails on a `page.tsx`, a `route.ts` or a `'use server'` module outside the open list that does not call it, so that a page added later cannot open by oversight.
- An operator's screen (the operator's row of intake.md's table) keeps its own password and stands behind the gate like every page.

## Pages: none made to be found

| Left out, with no route written | Kept |
|---|---|
| The entity sentence, the FAQ and the about page (the home page is the tool's first screen); `sitemap.xml`; `llms.txt` and `llms-full.txt`; every JSON-LD block | The tool's own pages; the sign-in page, and the account page with Google; terms and privacy per locale, behind the gate; the not-found page; the favicon set, the manifest and the share image, which carry the name and the symbol alone; analytics |

- `robots.txt` turns every crawler away, the AI crawlers seo-geo.md allows by default among them: `User-agent: *`, `Disallow: /`, no sitemap line.
- Every response carries `X-Robots-Tag: noindex, nofollow`, set in the interceptor.
  It is for a crawler that comes anyway: one that obeys `robots.txt` never reads it, so an address linked from a public page can still be listed bare, without a word of the page (Google's page on blocking indexing with `noindex`, checked 2026-12), and the delivery says to keep the address out of public pages.
- The sign-in page shows the tool's name, the way in and the line for a refused address: no description, no names of the people, no number of them.

## Checks and verdicts

Run at phase 4, step 9, against the local address, in place of seo-geo.md's check, of which the share image's address and the favicon files are still checked; the first two run again on the live address (the launch, below).

1. Without a session: every page of the tool, in every locale, answers a redirect to the sign-in page; an `/api/` route outside `/api/auth/` answers 401; the sign-in page answers 200 in every locale; `/robots.txt` shows `Disallow: /`; `/sitemap.xml` and `/llms.txt` serve no file (a redirect without a session, 404 with one); the responses carry the `X-Robots-Tag` header.
2. With the password, posted from a file made from `.dev.vars` and never typed on a command line, which the machine's other accounts and the shell's history can read (`curl -c <jar> --data-urlencode password@<file>`, the file holding the bare value with no newline, then `-b <jar>`;
   the form's file and the jar outside the project, deleted afterwards): the pages answer 200, and a wrong password sets no cookie.
3. After `npm run build`: write the list's addresses, one a line, to a patterns file outside the project (from `.dev.vars`, by a script, so that no address is on a command line); `grep -rilFf <patterns file>` over the build's output and `git grep --untracked -ilFf <patterns file>` in the project both print nothing; delete the file.
   The output is `.cloudflare/output` on a typed project, `.open-next` on the OpenNext path, and `dist` on the 2026-10 Wrangler scaffold, searched there with `--exclude='.dev.vars*'`, since that build copies the local secrets file into it (tool-notes.md).
   Make the patterns file again and run the `git grep` once more just before the commit of phase 5, since the setup writes the README, the agreement and its pages after this step.
   It searches files, not commits, which carry each author's address from git's settings: where the repository will be public, the plan says that the user's may be on the list.

| Result | Verdict |
|---|---|
| `npm run check` passes with the gate test and the list's test; the three checks hold | Accepted; SKILL.md's lines on public pages and the sitemap are met by these |
| Google's keys are "later" and the tool opens with the password | Accepted, the gap named in the delivery and listed with what is open |
| A page or a route answers without a member; an address in the build's output or in a file git would commit; a sitemap, an `llms.txt` or an FAQ served | Redone before the commit of phase 5: the gate, the list's place, the routes |

## The launch and the delivery

The handover of phase 6 adds, in the deploy skill's terms: `TEAM_EMAILS` is a value the user holds, already saved in `.dev.vars` (empty on the password route), so it is neither asked again nor shown;
`TEAM_PASSWORD` is a generated value the user must know, so the deploy skill generates it afresh and writes it, as it does an admin password, to `<slug>-team-password.production.txt` above the project, beside the local one;
Google's keys are asked as for any app, and may be "later", only where the list names every person: otherwise they are not asked and stay unset, with the reason in `DEPLOY.md`, since setting them ends the password for everyone the list leaves out.
The comments of `.dev.vars.example` say the same beside each name, for a later run of the deploy skill alone: the operator's whole list, never empty once the keys are set; generated, with its file's name; the keys only once the list names everyone, as below.
The deploy skill's check that the public pages answer 200 with the app's title is met by the sign-in page, which every other page redirects to.

After the deploy, before the delivery, checks 1 and 2 run against the live address, the second, while the password is a way in, with a form file made from the live password's file, which itself stays, being the user's only copy; a page or a route that answers there without a member is fixed and deployed again before the delivery.
Before Google's keys reach the live Worker, at the launch or later, the consent screen is in production ([automation.md](/engineering/docs/cloudflare/automation.md)'s Google row) or lists every address as a test user, since one person's sign-in proves the client, not who it admits.
Then one listed person (the user, when on the list) signs in on the live address at once: until that works the password is not said to have stopped.
When it fails (a redirect URI that names another address), the keys are put back to "later" as the deploy skill's secrets path does it, which opens the password again: empty values through `cf workers secrets bulk` on a typed project, `npx wrangler secret delete` for each on a Wrangler one, with the names out of `secrets.required`; they are set once more after the OAuth client is fixed.

The delivery adds: how the people get in today (Google with the listed addresses, or the live password's file by its path, the one the deploy skill wrote and not the local one, which the user passes on themself); that the password stops working once Google's keys are set, which waits until the list names every person;
that the operator keeps the whole list, since the live one cannot be read back, and a person is added or taken off by sending it whole, nothing committed; what the live checks showed; that the tool is listed nowhere and its address is best kept out of public pages.

## Anyone may look

Where the user says that others may look and only the named people change things, the app is public and found as any app is: intake.md's pages and seo-geo.md hold whole.
The list, both sign-ins, "Closed until set up", the third check and the verdict on an address hold as above.
The gate is turned around: every request that is not a `GET` or a `HEAD`, outside `/api/auth/*`, needs a member, each such route handler and server action calls `requireMember()`, the gate test walks those, and the first two checks are made on one of them: 401 without a member, done with one.
The plan's line says "anyone may look; only <n> people change it", the agreement's rule (working-agreement.md) names the routes and actions that change something in place of every page, and its row for a page or a route keeps the sitemap.
