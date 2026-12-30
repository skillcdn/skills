<p align="center">
  <a href="https://skillcdn.ai"><img alt="SkillCDN" src="https://raw.githubusercontent.com/skillcdn/skillcdn/main/packages/brand/symbol.svg" width="72"></a>
</p>
<h1 align="center">people/</h1>
<p align="center">
  <a href="https://skillcdn.ai/gh/skillcdn/skills/people"><img alt="SkillCDN: skillcdn.ai/gh/skillcdn/skills/people" src="https://skillcdn.ai/badge/gh/skillcdn/skills/people"></a>
  <a href="../LICENSE.md"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3a6dd4"></a>
</p>

> **Ask your AI:** "Make the employment contract for our new hire."
> · "Draft an offer letter and confidentiality agreement for our new hire in Texas."

Skills for the papers and the steps between an organization and the people who work for it: the employment contract and what goes with it first, then hiring, joining, reviews and leaving.
Each works for one person at one place, by the law in force there on the day, and leaves to that person what only they can say.
The area manifest next to this file ([SKILLCDN.md](SKILLCDN.md)) says who these skills are for and adds the rules every people skill follows on top of the repository's.
The area mounts alone at `skillcdn.ai/gh/skillcdn/skills/people` and installs as the `people` plugin of the repository's Claude Code marketplace.

<!-- skillcdn:catalog -->
| Skill | What it does |
|---|---|
| [html-employment-contract-from-terms](skills/html-employment-contract-from-terms/SKILL.md) | Makes employment papers (a contract or an offer letter, a confidentiality agreement, consents, a personnel card) as PDFs from the terms, by the law in force where the person works: Korea, a US state. |

1 skill.
<!-- /skillcdn:catalog -->

The area has no document set yet: its first skill carries what it knows in its own `references/`, and what a second skill would repeat (how a law is found and read, how a clause is written) moves to `docs/<set>/` here, as [guide/adding.md](../guide/adding.md) says.

How to write a skill: [guide/skill-authoring.md](../guide/skill-authoring.md).
How to add one here: [guide/adding.md](../guide/adding.md).
The table is written by `npx @skillcdn/cli@latest catalog --write`, from each skill's first sentence; `node scripts/check.mjs` fails when a skill is missing from it.
