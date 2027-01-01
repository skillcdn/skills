# Release review: a service shipped a version

When SkillCDN, the console or another service the skills state facts about ships a version, the change under the skills is the service's own.
The review covers every skill and shared page that states how the service behaves; its findings are the sentences the release made stale, folded in by phase 5 in the shape the checkout's guide gives such a fact, the versions read recorded once where the checkout keeps them, and the fresh run goes to the skill the release changes most.
Steps 1 to 5 are phase 1's, step 6 is phase 2's, and step 7 is done in phase 5.

1. **Read the release**, the changelog entries between the two versions and the diff of the specifications and the author guides.
   For SkillCDN: the `CHANGELOG.md` at its repository's root, one list for its packages and the image, and `docs/specs/*.md` and `docs/guide/*.md` between the two tags, or the release notes on the git host.
   An entry that takes something away opens with `Breaking:` and one that announces it with `Deprecated:`, read first; what a release keeps is its `docs/specs/stability.md`, and an older release is tagged by package and listed in each package's changelog.
   For the console: its package's changelog, `docs/specs/` with its folders, the pages of its skills (`skills/*/SKILL.md` and `skills/*/references/`), and among them `skills/working-the-board/references/the-sentence.md`, which holds the sentence a bound checkout carries; its rules change with its version and are read with `console rules`.
2. **Run the released command over the checkout** where the service has one (`npx @skillcdn/cli@latest check`): a line, a note or a diagnostic it did not print before is the release as this pack meets it.
3. **Find the sentences.**
   Read every sentence that says what a tool answers, a check prints or a route returns, and search the whole checkout, the READMEs and the guide among it, for each thing the release names: a command, a field, a printed line, a number, a version.
   One fact is said on several pages, so a page that was brought up to date is no sign that its siblings were.
   Run every command a page shows against the released version where it only reads, the examples in a README first, since one that was never run stays wrong through every release.
4. **List each sentence** the release contradicts, dates or extends (a sentence that lists or counts what there is, which an addition makes wrong), with its file, its line and the version, a rule of the format that a skill restates in its own form among them.
   A sentence that only copies a number or a printed line the service may change again is cut to what an agent does with it, and the standard's page is linked.
5. **List apart what the pack does not say.**
   A sentence that stays true as written and does not mention what the release added, or no sentence at all for a command or a field that is new, is not stale and no finding of the fold-in.
   It is kept as a list of its own from here on, shown with the plan and given in phase 6's delivery after what no run reached, as what the pack does not say of the release.
   On a console each item is also left as a note on the skill it would belong to, or as a task; whoever keeps the pack decides whether a skill should say it.
6. **Have a fresh reader do steps 3 and 4** in phase 2's dry read, whose brief asks for stale statements first ([dry-read.md](dry-read.md) "The brief for a change"); where a reader's list and this session's differ, the checkout decides.
   Where the reading is large, one reader a service: each is given its service's changelog entries and specification diff and the pages that state a fact of that service, a page that states facts of two going to both.
   With the texts of two services and every page that states a fact of them, the reading came to some half a megabyte, more than one reader held, and a reader for each service fit (2026-12).
7. **Have the fold-in read against its source**, in phase 5, after the stale sentences are rewritten and before the checks.
   A fresh reader for each service is given what step 6's reader was given and the change, with the brief for a change and one more heading, sentences that say more than their source (dry-read.md has its wording).
   A sentence the reader lists is cut back to what its source says, or kept where this session's own run of the released command (step 2) is its source, named in the sentence.
   A reader asked for exactly that found five such sentences in one fold-in, which the other headings would not have asked for (2026-12).
