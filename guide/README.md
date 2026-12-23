# The documents of this repository

The map of the documents: what each one is for and when it is read.
Which of them changes with what is in [`agreement/docs.md`](agreement/docs.md).

## Served: what an agent running a skill gets

| Document | Purpose |
|---|---|
| [`SKILLCDN.md`](../SKILLCDN.md) | The pack's manifest: the name and the description an agent is told on connect, and in its body the rules for every skill, handed over with each. |
| `<area>/SKILLCDN.md` | An area's manifest: its line among the pack's kinds of work, and the few rules its skills share. |
| `<area>/skills/<name>/` | A skill: `SKILL.md`, its `references/` and `assets/`, optional `scripts/`. |
| `docs/<family>/`, `<area>/docs/<family>/` | A document set: what the skills of one family share, a page a topic, searched and read without a skill. |
| [`docs/pack/`](../docs/pack/README.md) | How an agent finds the skill for a job, and the jobs index, a section a skill. |
| `README.md` at the root, in an area and in a `docs/` | For people: the overview, an area's table of skills, a folder's table of sets. An agent reads one on demand, with the pages it links. |

## On the git host: for whoever keeps the pack or a fork of it

Nothing under `guide/` is discoverable through SkillCDN: the manifests declare only `docs/` directories as documents, so no page here is listed or searched.
The root README links some of these pages, they link the rest, and the format follows links: each is still readable on demand, so no page here says what an agent running a skill should not see.

| Document | Purpose | Read |
|---|---|---|
| [`../AGENTS.md`](../AGENTS.md) | The working agreement, for agents and people: what every session needs. | By every session; held under 8 KiB. |
| [`agreement/docs.md`](agreement/docs.md) | Which document changes with what; one fact, one place; lines and tables. | Before any change. |
| [`agreement/gotchas.md`](agreement/gotchas.md) | The traps of serving, of writing files, of rules and reviews. | Before changing how the pack is served, and on a failure nobody expected. |
| [`agreement/sharing-main.md`](agreement/sharing-main.md) | Pull requests, and pushing beside another agent. | Before landing one or pushing beside one. |
| [`skill-authoring.md`](skill-authoring.md) | What this layout asks on top of the SkillCDN Format, the body skeleton of a `SKILL.md`, the style, knowledge pages. | Before writing or changing a skill or a page it reads. |
| [`adding.md`](adding.md) | The steps for a new skill, area, tool family or document set, with every place each touches. | When adding one. |
| [`finding.md`](finding.md) | How an agent finds the skill for a request, what bounds that as the pack grows, what a description says, which check is run when. | Before changing a description or the finding page. |
| [`finding-rounds.md`](finding-rounds.md) | The checks of finding: the fresh-agent round and its requests, the search examples, the latest results. | When running one of them. |
| [`keeping.md`](keeping.md) | What the pack keeps, public and private; who keeps it and what stays a person's; where a finding comes from; a fork and its parent. | When keeping the pack or folding in a report. |
| [`roadmap.md`](roadmap.md), `roadmap/` | The stages of a product's life, a page each: a row a job with its skill and status, then what a fresh run of each skill reached and what none has. | When recording a skill's status or choosing what is next. |
| `tools/<family>.md` | One page a family: what lives in its shared set and what stays in a skill, the seams between its skills, how it is tested. | Before writing, changing or testing a skill of the family. |
| [`listing/`](listing/README.md) | What the pack is listed with in the directories of AI apps: the plugin, its words and pictures, and the test that holds them to the directories' limits. | When a listed word or picture changes. |
| `../scripts/check.mjs` | The check; its head lists what it holds. | When it fails, and before changing a rule it holds. |

The family pages: [browser](tools/browser.md), [card-news](tools/card-news.md), [cloudflare](tools/cloudflare.md), [console](tools/console.md), [folder](tools/folder.md), [git](tools/git.md), [higgsfield](tools/higgsfield.md), [instagram](tools/instagram.md),
[market-research](tools/market-research.md), [meta-ad-library](tools/meta-ad-library.md), [meta-marketing-api](tools/meta-marketing-api.md), [skillcdn](tools/skillcdn.md), [stripe](tools/stripe.md), [study](tools/study.md), [variation](tools/variation.md), [writing](tools/writing.md).
`tools/skillcdn.md` is also where the testing every family shares is said: the dry read, the fresh run, the review after a release of SkillCDN.

The format itself is the [SkillCDN Format specification](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/skill-repo.md) in the SkillCDN repository; nothing here restates it.

## Principles

- **Write for a reader with no context.**
  The next session, a person's or an agent's, starts from the repository alone.
- **What an agent is handed stays short.**
  A page is read when its work begins, and a link to it says when.
- **One fact, one place, and what holds today.**
  [`agreement/docs.md`](agreement/docs.md) says both, with the bounds of a line and of a row.
