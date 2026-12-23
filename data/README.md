<p align="center">
  <a href="https://skillcdn.ai"><img alt="SkillCDN" src="https://raw.githubusercontent.com/skillcdn/skillcdn/main/packages/brand/symbol.svg" width="72"></a>
</p>
<h1 align="center">data/</h1>
<p align="center">
  <a href="https://skillcdn.ai/gh/skillcdn/skills/data"><img alt="SkillCDN: skillcdn.ai/gh/skillcdn/skills/data" src="https://skillcdn.ai/badge/gh/skillcdn/skills/data"></a>
  <a href="../LICENSE.md"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3a6dd4"></a>
</p>

> **Ask your AI:** "Send the team yesterday's numbers every morning."

Skills that read what a product's own records say and put the numbers before the people who decide on them: a daily report from a live app's database first, then the week's readout from the product's analytics and the stores, a cohort or a funnel looked into, a question answered from the data with how it was counted.
The result is a figure someone acts on, so these skills leave the system they read undisturbed, say for every number what it counts, and check each count another way before it is shown.
The area manifest next to this file ([SKILLCDN.md](SKILLCDN.md)) says who these skills are for and adds the rules every data skill follows on top of the repository's.
The area mounts alone at `skillcdn.ai/gh/skillcdn/skills/data` and installs as the `data` plugin of the repository's Claude Code marketplace.

<!-- skillcdn:catalog -->
| Skill | What it does |
|---|---|
| [cloudflare-d1-daily-numbers-report](skills/cloudflare-d1-daily-numbers-report/SKILL.md) | Sends a team each morning yesterday's numbers from a live web app's own database, by ad source, campaign and ad, sessions, checkouts and paid orders against the same weekday a week earlier. |

1 skill.
<!-- /skillcdn:catalog -->

The area has no document set of its own yet.
Its first skill reads a Cloudflare D1 database and an ad platform's reports, whose shared pages are the engineering area's ([`engineering/docs/cloudflare/`](../engineering/docs/cloudflare/README.md), [`engineering/docs/meta-marketing-api/`](../engineering/docs/meta-marketing-api/README.md));
what a second data skill would repeat of the counting itself moves to `docs/<family>/` here, as [guide/adding.md](../guide/adding.md) says.

How to write a skill: [guide/skill-authoring.md](../guide/skill-authoring.md).
How to add one here: [guide/adding.md](../guide/adding.md).
The table is written by `npx @skillcdn/cli@latest catalog --write`, from each skill's first sentence; `node scripts/check.mjs` fails when a skill is missing from it.
