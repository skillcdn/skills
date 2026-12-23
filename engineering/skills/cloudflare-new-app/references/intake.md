# Intake: the questions and what they derive

A question half answered by the request is asked for its missing half only.
A request that is a link to a mockup or a reference site is read first: it answers what it shows (the idea, the audience, the name, the look, a sign-in its text names), the message says what was taken from it, and the questions it leaves are asked, plus one it raises: whether the sample content it shows goes in as marked sample data (stack.md's `db/seed.sql`) or the site opens empty.
When the user said to go ahead alone, questions 3 to 6 are not asked: their defaults go into the plan.

## The questions

1. **The idea.**
   "What should the app do, in a few sentences, and who is it for?
   Who runs it: you, or a company, where you are based, and a contact email for the site?
   If you have a name in mind, or an example site or a sketch, send it."
   Skipped where the request already says; the owner and contact may be "later", and the legal pages then carry a marked placeholder.
2. **Languages.**
   "Which languages should it speak?
   Name the main one first."
   Default when unanswered: the language the user wrote in, alone.
3. **Sign-in.**
   "Do people need an account?
   If yes, how should they sign in: with Google, with the sign-in most people in <the main market> use (<the provider auth.md's market table names for it>), with an email link (that one needs a sending service, set up at the launch), or a mix?"
   Default: Google when anything is kept per person, with the market's provider offered when the table names one; none when nothing is.
   In both cases the core action works for a guest first (auth.md "The guest path").
   A team tool gets [team-tool.md](team-tool.md)'s question in place of this one.
4. **Domain.**
   "Do you already have a web address (domain) for it, should I look for one to buy (I show the price first), or do we start on a free address and decide later?"
   Default: later.
5. **The look.**
   "How should it feel?
   A site you like, a few colors, a mood in two or three words, or I propose a look."
   Default: a proposal from the idea and the audience.
6. **Must-haves.**
   "Is there anything it must do from day one that I have not mentioned, such as taking payments, sending emails, or a page people already expect?"
   Default: none.

Then, in a second message, so that the questions stay short: "While I plan, you can create the Cloudflare key I will need to put it online: [the steps of tokens.md with its always rows, and its Images row while the app keeps the scaffold's images binding (stack.md "Files at the root"); add the Registrar row if you want me to buy a domain].
Save it in a file named `.cf-token` in `<the parent of the project's folder>` (I move it into the project when the project exists) and tell me; that keeps it out of this chat.
If you paste it here instead, I move it into that file and never repeat it.
If the app writes text with AI, also create a Gemini API key (Google AI Studio > Get API key, with billing turned on so that your visitors' inputs are not used to improve Google's products) and save it as one line in a file named `.gemini-key` there; it becomes the project's `GEMINI_API_KEY`."

## What the answers derive

| From | Derived | Shown as |
|---|---|---|
| The idea | The app's name (the one the user gave, else a short memorable word or two from the idea, offered as a proposal) and its slug (lowercase, hyphens: the folder, the Worker's name, the package name); the folder, `<current folder>/<slug>` unless the user names one or phase 1 placed it; the pages and their routes; the entities kept and their fields; what is out of the first version | "Called <name>, in the folder <slug>; pages: ..., keeping: ..." |
| The audience and devices | Mobile first always; a desktop layout when the audience works at a desk; touch targets, bottom navigation when there are more than three sections | "Built for phones first" |
| The owner and contact | The organization data, the about sentence, the legal pages' operator, `llms.txt`'s contact; a placeholder marked `[owner]` in each when "later" | "Run by <owner>" |
| Languages | The locale list with the default first; the script each uses, hence the fonts; the regions, hence currencies, time zones and date formats; the routing scheme (localization.md) | "Speaks <list>; <main> is the main one" |
| Sign-in | The provider(s), the session cookie, the members table, the guest path; the keys the user will need to create and where | "Google sign-in; the deploy skill asks for its two keys with the exact addresses" |
| Domain | The launch path of the deploy skill; the site URL read from a public build variable, localhost until the launch sets it | "Starts on a free workers.dev address" |
| The look | Palette, type per script, radius, motion, tone; the symbol for the favicon and share image | "Calm, warm, serif headings" |
| Must-haves | Payments: a later phase on the launched project, done by [stripe-payments](/engineering/skills/stripe-payments/SKILL.md), never in the first commit; ads: [meta-ads-setup](/engineering/skills/meta-ads-setup/SKILL.md) after the launch; an operator's screen beyond a password page: [cloudflare-admin-dashboard](/engineering/skills/cloudflare-admin-dashboard/SKILL.md); email: the sender and the plan it needs (platform.md); a page: added to the pages | Named in the plan, with the skill that does it later |
| The user's language | The language of the README, which people open first; everything agents read (the brief, the brand, the agreement, the decisions), code, identifiers and commit messages are in English ([layout.md](/engineering/docs/git/layout.md) "The languages") | "README in <language>; documents and code in English" |
| The idea, when the app writes text (readings, answers, summaries, descriptions) | Gemini as the provider, the model chosen as stack.md "AI text" says, with its price per call and a daily cap; the key the user creates, billing on; a free tier of the app's own when the plan has one | "Written by Google's Gemini (<model>), about <price> per <unit>, at most <n> a day; you create the key, I show where" |
| The team | Who will work in the repository (the user, developers, a planner, a designer), from the request; the user alone when nobody else is mentioned (others mentioned without names, "a team of three", count); it shapes the agreement's roles section, and who pushes to `main`, which deploys: everyone named unless the user names fewer, the rest a branch, which previews | "You, for now" |
| An action only the operator does (posting, approving, removing) | An operator screen (`/admin`) behind `ADMIN_PASSWORD`, generated locally and handed over as a file (SKILL.md phase 4, step 6); who the operator is comes from question 1 | "You manage the schedule at /admin" |

## Pages every app gets

Besides the pages of the idea: the home page with the one-sentence entity statement and a short FAQ; an about page (a section of the home page for a small app); terms and privacy pages per locale (a refund page only when money is taken); a not-found page; the sign-in and account pages when sign-in exists; `sitemap.xml`, `robots.txt`, `llms.txt`; the share image per locale and the favicon set.
"Small" is not a reason to drop any of these: they cost minutes and the delivery is judged on them.
The app's own screen, when it shows only the visitor's data, is a private page: it exists, but it is kept out of the sitemap and marked `noindex` (seo-geo.md).
A team tool gets the pages team-tool.md lists, none of them made to be found.
A fact the home page's entity sentence or the FAQ needs that the answers lack (where, since when, what it costs, how to join) is asked once in the plan message or left as a marked placeholder, listed with what is open.

## The plan message

Ten lines at most, one per label, no jargon beyond a name in parentheses:

> Here is the plan.
> **Name:** <name> (in `<folder>`).
> **Pages:** home, <...>.
> **Keeps:** <entities in plain words>.
> **Languages:** <list>, <main> first.
> **Sign-in:** <provider or none>; saving works before signing in, on this device.
> **Look:** <direction>, I will show it before building the rest.
> **Runs on:** Cloudflare's <free plan, or the paid plan because ...>; a web address <is yours already / comes later / I look one up and show its price before buying>; changes go live once <you / the team / <names>> put them on its main line (`main`).
> **Also:** icons and share image, analytics, tests, a private repository on GitHub (public if you ask), set up for the team <on a console project (one you have, or a new one where you may make one) / with its open items in a file, as there is no console here>; the README in <language>, the documents agents read in English.
> **Made with:** <framework> on the path Cloudflare recommends today, because <one reason>.
> **You will do:** create the Cloudflare key (now), the Google sign-in keys (at launch, I give the exact steps), <nameservers>.
> OK?
