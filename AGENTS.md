# AGENTS.md

The working agreement for this repository, for AI agents and humans alike: Codex reads this file directly, Claude Code through `CLAUDE.md`. It holds what every session needs; the check fails it past 200 lines and notes it past 8 KiB; its last section says what else to read, and when. Fix a rule that turns out wrong or stale in the same change.

## Project

SkillCDN's own pack, served at `skillcdn.ai/gh/skillcdn/skills`: skills for an AI agent to do real company work one area at a time, each driving a real tool from request to finished result, and in `learning` and `life` a person's own study and everyday matters; one person runs them together as one AI team. It is the reference pack for the [SkillCDN Format](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/skill-repo.md), meant to be forked; it takes no outside pull requests. Every push to `main` is released. Its readers: a fresh agent running a skill, and a person learning to write skills and packs.

## Non-negotiables

1. **Everything committed is in English** (content, commit messages, pull request text), whatever language the conversation is in. Other languages appear only in `translations` fields.
2. **Public repository hygiene.** No secrets, tokens, account identifiers, private hostnames, customer material, real people's likeness or identity, or internal business reasoning. Fake-looking secrets trip the scanner too; use obvious placeholders like `<url>`.
3. **Content only.** No rendered media, screenshots, binaries or generated output; data files are small JSON or YAML an agent reads. The one rendered file is the pack's picture, `assets/banner.webp`, which the check allows alone and holds under 200 KiB.
4. **Skills declare; they never require executing repository code.** A skill's `scripts/` is optional help for agents that run locally, served as text; the skill works from `SKILL.md` and `references/` alone.
5. **Skills spend only with consent.** Any step that costs the user money or credits is estimated first and gated on their approval. This and the other rules for every skill are the body of `SKILLCDN.md`.
6. **No pinned versions of models, products or APIs.** A skill tells the agent how to discover the latest through the tool's own catalog and how to choose among candidates. A dated snapshot may illustrate a number, marked as illustrative.
7. **Every skill belongs to an area.** `<area>/skills/<name>/`, never at the root. The area's `SKILLCDN.md` says who its skills are for and adds only the rules every skill in it shares; a rule for every skill goes in the root manifest, a rule for one skill in that skill.
8. **Each skill carries what it cannot work without**, since it may be mounted alone, installed in its area's plugin or copied into another agent: its workflow, checkpoints, verdicts and hard rules live in its directory. From outside it links, by root-relative path, only a page of a document set (`docs/<family>/` at the root or in an area; what every run needs in `skillcdn.include`), another skill's `SKILL.md`, a script or asset of another skill run as it is, and another pack's file by its skill URI ([guide/skill-authoring.md](guide/skill-authoring.md)). It never restates the manifests' rules: SkillCDN hands them over with every skill.
9. **The format is SkillCDN's spec, not ours.** It is normative for layout, manifests, front-matter and what is served; `guide/` holds only the style and process this repository adds.
10. **Agents reach only what the format serves.** Discoverable: the skills, the manifests and the declared document directories. Readable on demand: a README at the root or in a served folder, and the pages it links. The rest stays on the git host: content for agents goes where it is discoverable, authoring material under `guide/`.
11. **Skills solve the problem; what is safe or permitted for the agent is not ours to rule on.** That is the agent's own judgment, under its host's rules and its person's word. The test is the reason a sentence gives: a ban or an allowance whose reason is that the act is unsafe or not permitted for the agent has no place in a skill or a page a skill reads; a sentence whose reason is the person's (their request, their secrets, accounts, machine and money, what is done in their name, the security of what they build) is part of the job ([guide/skill-authoring.md](guide/skill-authoring.md) "The agent's own judgment").

## Repository map

```
SKILLCDN.md  <area>/ (SKILLCDN.md, README.md, skills/<name>/, docs/)  docs/ (pack/, <family>/)  served
guide/ (authoring, adding, finding, keeping, roadmap/, tools/, agreement/)  scripts/check.mjs  git host
README.md  assets/banner.webp  .claude-plugin/ (a plugin per area)  .github/ (CI)
```

## Commands

- **Verify, before every commit:** `node scripts/check.mjs` (Node.js 24, no install).
- What an agent is told, what each skill weighs: `npx @skillcdn/cli@latest check`.
- The READMEs' skill tables, after a skill is added or its description's first sentence changes: `npx @skillcdn/cli@latest catalog --write README.md --write <area>/README.md`.

Name `@latest`: a bare `npx @skillcdn/cli` runs a cached copy by older rules. CI runs the first two and `catalog --check`. No package manager, build or framework: a rule one script cannot check belongs in SkillCDN's indexer.

## Workflow

**Bound to a console?** Before the first step, run `console whoami`: when it names a project, or `.skillcdn-console.json` is in this checkout, work the task through that SkillCDN console (its answer says how). The file is git-ignored and no file here names a project's key: in a fresh checkout ask the person for it (`console projects`) and run `console use <key>` once.

**Before and while.** Read the spec, `guide/skill-authoring.md`, [SKILLCDN.md](SKILLCDN.md), the manifest of the area and the skill closest to yours, and the tool's documentation as it is today; add a skill with `engineering/skills/skillcdn-skill-authoring/` and follow [guide/adding.md](guide/adding.md) to its end, a fresh session that follows only the files. One skill, area or set per change, nothing reformatted in passing. Check live values (model ids, costs) with the tool itself, and write how to discover them, not the values, and the question the agent asks where the user chooses.

**Done.** The check passes; what changes with the change changed too ([guide/agreement/docs.md](guide/agreement/docs.md)); a skill was run end to end with the real tool at least once and what was said in chat folded back; rules 1 to 11 hold.

**Commits.** [Conventional Commits](https://www.conventionalcommits.org/), `type(scope): summary`, imperative, 72 characters or fewer; types `feat fix docs chore ci`; scopes `repo docs guide`, an area or a skill; the body says why. After the check passes and `git pull --rebase`, push straight to `main`: no branches or pull requests unless asked, never a force-push or a rewrite. Keep the `Co-Authored-By` trailer your agent's product adds, and write none it does not.

**Kept by a keeper.** On a standing word the keeper changes one existing skill or page a round, dry-read by a fresh agent before the push. A new, retired, renamed or moved skill, a new area or set, a manifest's rules, this file, the check and any spend wait for a person each time.

## Read when the work calls for it

| Before you... | Read |
|---|---|
| change anything, for what changes with it | [guide/agreement/docs.md](guide/agreement/docs.md) |
| write, change or test a skill or a page it reads | [guide/skill-authoring.md](guide/skill-authoring.md), [guide/adding.md](guide/adding.md), `guide/tools/<family>.md` |
| change how the pack is served, or meet a failure you did not expect | [guide/agreement/gotchas.md](guide/agreement/gotchas.md); add what you learn |
| fold in what a skill's user or a run reported | [guide/keeping.md](guide/keeping.md) |
| change a description or the finding page | [guide/finding.md](guide/finding.md) |
| land a pull request, or push beside another agent | [guide/agreement/sharing-main.md](guide/agreement/sharing-main.md) |
| record a skill's status or what is next | its milestone's page, [guide/roadmap.md](guide/roadmap.md) |
