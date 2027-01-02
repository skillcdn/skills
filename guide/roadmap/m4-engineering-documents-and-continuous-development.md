# M4: Engineering, documents and continuous development

One stage of the [roadmap](../roadmap.md): what each status means is said there.

Keeping a codebase one that an agent can keep working in: its documents true to the code, its agreement with agents written down, each session able to pick up where the last one ended.
How a team makes a game is in [M12](m12-games.md).

| Job | Skill | Area | Tool family | Status |
|---|---|---|---|---|
| "Set up a new repository for this project." | [`git-repo-setup`](../../engineering/skills/git-repo-setup/) | engineering | Git | done |
| "Set up a repository where we keep making our card news." | [`git-studio-setup`](../../engineering/skills/git-studio-setup/) | engineering | Git | done |
| "Set up my desk." | [`git-desk-setup`](../../engineering/skills/git-desk-setup/) | engineering | Git | done |
| "Set up a folder so we can keep working on this next time." | [`folder-ongoing-work-setup`](../../engineering/skills/folder-ongoing-work-setup/) | engineering | Folder | done |
| "Write the working agreement for this codebase." `CLAUDE.md` or `AGENTS.md` and `README.md`, written or refreshed from the code as it is: how to build, check and run it, what a change must update, the gotchas, so that a fresh agent works in it without being told. | | engineering | git and the codebase | candidate |
| "Keep the docs true after this change." The pages a change touches, found and updated under a documentation protocol like this repository's, in the same commit. | | engineering | git | candidate |
| "Hand over to the next session." What was decided and why, what is open, what the next session must know, recorded where the next agent looks first. | | engineering | git | candidate |
| "Keep the project building as its tools move." Dependency and toolchain updates with the checks that prove them, one at a time, nothing merged on a green badge alone. | | engineering | The git host and the package manager | candidate |
| "Build me an app for this and put it online." Its launch goes through `cloudflare-deploy` ([M5](m5-launch.md)). | [`cloudflare-new-app`](../../engineering/skills/cloudflare-new-app/) | engineering | Cloudflare | done |
| "A live page where anyone can ask and an AI answers in front of everyone." Its launch goes through `cloudflare-deploy` ([M5](m5-launch.md)). | [`cloudflare-live-room`](../../engineering/skills/cloudflare-live-room/) | engineering | Cloudflare | next |
| "Make these documents searchable for our agents." | [`skillcdn-document-pack`](../../engineering/skills/skillcdn-document-pack/) | engineering | SkillCDN | done |
| "What does the handbook say about this?" | [`skillcdn-document-answer`](../../engineering/skills/skillcdn-document-answer/) | engineering | SkillCDN | done |

## Coverage

What a fresh run reached and what no run has, a skill each, kept as [the roadmap](../roadmap.md) says.

- `git-repo-setup` (1.26): fresh runs (2026-11) set up an empty folder as a TypeScript command-line tool on an existing private console project, a repository in an existing project from the desk of a member who owns no project, a private remote with a collaborator at a stand-in for the git host, and at 1.13 a public repository that a teammate joined from a fresh clone.
  In 2026-12 a web app's setup ran through `cloudflare-new-app` to its working agreement, and at 1.23 a small existing Node.js repository reached a green check in a clean clone, where a second fresh agent kept `docs/decisions.md` through three changes.
  Run by `git-studio-setup`, it stalled an ad studio's fresh run at its plan with nobody in the chat (2026-11); the hand-back written for that (1.18), 1.21, 1.22 and what the 1.23 run folded in were not run.
  At 1.24 its keeper followed the checkout's files on an existing Node.js repository whose agreement was past its bound, with a folder's own rules, no console and no remote, to a green check in a clean clone;
  the size check the skill ships was tried at each of its bounds on a throwaway repository (2026-12), and at 1.26 with files that import others, nested and in code, by its author (2027-01).
  Untried: a fresh agent's run of 1.24 or later, and one on an agreement past its bound; continuous integration at a real git host; the Go size check; a caller that leaves the remote to it, and one that keeps it and is handed the collaborators; a member with no project that fits and no right to make one.
- `git-studio-setup` (1.6): three fresh runs at 1.2 (2026-11).
  One built a card news studio from the served skill and took its first post to `review`, its approval asked on the board; a cold session entered that studio on one sentence, stopped at the editor's pick and folded what it learned into the studio's pages; one built an ad studio of creatives and rounds and stalled at `git-repo-setup`'s plan with nobody in the chat.
  At 1.6 its keeper followed the checkout's files through a market watch studio with no console and no remote: a round went from the new command through the person's state to its day's folder, with both checks and the review screen (2026-12).
  No fresh agent ran 1.3 or later.
  Untried: a fresh run of 1.3 or later; a run that leaves the remote to `git-repo-setup`; a repository already in production; the studio served as a private pack, with `check --references` against it by a token in CI; an extension skill used over several runs, a market watch's round made by the pack skill it extends among them;
  the trial procedure; the row for episodes; an agent account on a studio's task from its desk; a session on a schedule.
- `git-desk-setup` (1.17): fresh runs up to 1.6 (2026-11), through a console's command on a trial console with a stand-in for the git host: a person's desk with and without its pages to the delivery with every check held, a desk from which a second session worked on the desk's own files alone, and a run that reached the skill from the start the console's Agents page gives a person.
  No fresh agent ran 1.8 or later: the setup cut to its least at 1.8, and an agent account's desk from 1.9 on, written from the console's source, changelog and help and dry-read once as an agent account (1.12).
  At 1.15 its keeper followed the checkout's files on a person's desk made from the command's own four files, with a local bare repository as its remote (2026-12): the checks before the first commit, git LFS with a picture pushed, the desk cloned as a second machine would, and the pages' shell written and built.
  What the skill says of an agent account's desk was held against one such desk as the command settled it, read and not changed.
  Untried: a fresh run of 1.8 or later; an agent account's desk, with its desk item from its onboarding; the pages served; the remote and git LFS at a real git host.
- `folder-ongoing-work-setup` (1.6): four fresh runs through the connection (2026-11).
  At 1.0 a stand-in learner's folder was set up in an empty folder on a computer, and a later session went on from the folder alone, with no skill and no pack; at 1.1 the same pair ran in a chat whose sandbox is wiped with the conversation, on a carried file packed, handed over and unpacked again.
  From 1.4 it was run only by `folder-english-self-study` ([M10](m10-learning.md)): seven first sessions on a folder of the person's computer, whose later sessions went on from the folder alone, and at 1.5 a stand-in for a phone app.
  At 1.6 its keeper followed the checkout's files for a search among candidates, in a folder on a computer that already held the person's notes, to the cold read (2026-12).
  Untried: a fresh agent's run of 1.3 or later by this skill alone, and one in a folder that is not empty; a folder in a cloud drive; the app's own files, and a document the app really keeps; a scheduled task; a review day; a folder kept for weeks; how long an app keeps a conversation's space; what an app's memory brings a new conversation.
- `cloudflare-new-app` (1.28): three fresh runs: a stand-in app to the launch handover and a Korean app from a mockup link through the launch to a live address (2026-10), then a bilingual stand-in on the typed `cloudflare.config.ts` scaffold with the `cf` CLI through the launch to a live address (2026-11).
  A fourth reached the working agreement, with phase 5 running `git-repo-setup` (2026-12).
  Nothing since was run end to end: the team tool (1.23) and the app's own repository (1.24) were tried by their author on local scaffolds with no account and no deploy, the page for an app that sells a buyer a result (1.25) was read by fresh agents, and the rest was dry-read at most.
  At 1.27 its keeper followed the files for a Korean app that sells a result, with no account: the scaffold by `create-vinext-app` after C3's retirement, the typed configuration with a database and declared secrets, local migrations through `cf`, the dev server, the build and `cf deploy --prebuilt --dry-run`;
  the look, the pages, localization, the brand files and the agreement were not built (2026-12).
  Untried: a fresh agent's run on the `create-vinext-app` scaffold; a run with a design skill; a run with the provider's real keys; the steps after the launch (1.22); for a team tool, a fresh agent's run of the branch, the Google round trip with real keys, the launch through the deploy skill and "Anyone may look"; an app that sells a buyer a result, end to end.
- `cloudflare-live-room` (1.0): no fresh agent has run it.
  Its author built a question wall for a meetup from its files, with a stand-in for the model, and took it through phases 3 to 6 on one machine with no account (2027-01): the tests in Node.js, each guard broken once, the proof against `wrangler dev` with sleep, restarts, a lost helper and a swap, and two browser windows.
  A fresh agent dry-read it; what it found in the text and the code was folded in and the proof run again, from the files of `scripts/` alone.
  Untried: a fresh agent's run; the plan's count against a live day's figures; a real model behind the helper; the launch through the deploy skill, and a deploy on Cloudflare itself in the middle of an answer; the typed configuration; a room without a model; an object that calls the model itself; the service managers' restart; the health check waking a person; real phones.
- `skillcdn-document-pack` (1.15): fresh runs reached the commit of a checked pack from six small sources as HTML, text, Markdown and CSV with a Korean folder (2026-10), and from a specification PDF with numbered sections and byte-layout tables, its originals kept and linked (2026-11).
  At 1.8 and 1.9 they reached it from three PDFs, one with a scanned page and one set in a fixed-width font, every page check at 100% (2026-12).
  At 1.12 the route for a model that takes no pictures was run by a model told that it takes none, to the commit on a synthetic PDF with two figures and a scanned page (2026-12); the scripts as 1.11 changed them were run by their author only.
  A fresh run of 1.13 in Korean reached the commit from a Word file with tracked changes and a chart, a deck with notes, a table of seventy rows and a page with a password, on a machine with no converter installed, then added a new edition and a new document to that pack (2026-12).
  1.14 and 1.15 were not run; the page for a deployment's own directory holds sentences no run has followed.
  Untried: a pack pushed and served, Git LFS, and the publish with its pack token, which needs a live installation; the manifest's `search` field chosen otherwise than by default; a personal item the user keeps in the text of a private repository.
  And on the route for a model that takes no pictures: one that takes none in fact, for which a fork's report stands; the later run that finishes such a pack; formats other than PDF.
- `skillcdn-document-answer` (2.0): a reader who had both versions open ran 2.0 with the `skillcdn` command on a made-up directory of six documents: a question, a claim, and a reference compiled in one search and kept as a note from the verified quotes, which the check passed and, with a quote falsified, refused (2026-12).
  At 1.7.1 a fresh run answered five questions asked in English on a made-up Korean pack of six documents that names a start page, read with the `skillcdn` command on a directory: a claim a table row settles, a value behind a figure with its original named, a link followed to its section, a question about the pack itself and one the pack does not cover (2026-12).
  At 1.4 a fresh run of the served skill answered three questions asked in Korean on a public pack of English documents, every cited section read twice and cited by its path, heading and offset (2026-11).
  Those two were run in an earlier wording, as a skill of their own: fresh runs compiled a reference across four documents, checked a claim two documents answer differently, kept each as a derived note whose quotes the check held, and answered a later question from a note (2026-10, 2026-12).
  Untried: 2.0 by a fresh agent; a note updated by its question asked again; a result made from other documents read in this skill's phase 4; a pack of many sets; a search by meaning; a claim the pack settles by implication alone; a search across the packs that finds no close match; a translation under a quote.
