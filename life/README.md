<p align="center">
  <a href="https://skillcdn.ai"><img alt="SkillCDN" src="https://raw.githubusercontent.com/skillcdn/skillcdn/main/packages/brand/symbol.svg" width="72"></a>
</p>
<h1 align="center">life/</h1>
<p align="center">
  <a href="https://skillcdn.ai/gh/skillcdn/skills/life"><img alt="SkillCDN: skillcdn.ai/gh/skillcdn/skills/life" src="https://skillcdn.ai/badge/gh/skillcdn/skills/life"></a>
  <a href="../LICENSE.md"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3a6dd4"></a>
</p>

> **Ask your AI:** "Look at my skin and tell me what to do about it."

Skills for a person's own everyday matters, in the AI app they already use: beauty and skin first, then health habits, cooking, travel and the household.
The result is not a deliverable for work but advice that fits one person and what they do about it day by day, so these skills start from why the person came, ask only what changes the advice, say how well each piece of advice is supported, and look again later at how it went.
The area manifest next to this file ([SKILLCDN.md](SKILLCDN.md)) says who these skills are for and adds the rules every life skill follows on top of the repository's.
The area mounts alone at `skillcdn.ai/gh/skillcdn/skills/life` and installs as the `life` plugin of the repository's Claude Code marketplace once it has a skill.

<!-- skillcdn:catalog -->
| Skill | What it does |
|---|---|
| [web-beauty-skin-care-plan](skills/web-beauty-skin-care-plan/SKILL.md) | Makes a care plan for the face and skin from a person's concern and their own photos: what the photos show by area, a routine, and ingredients and procedures with their evidence. |

1 skill.
<!-- /skillcdn:catalog -->

The area has no document set yet: its first skill carries what it knows in its own `references/`, and what a second skill of the same family would repeat moves to `docs/<family>/` here, as [guide/adding.md](../guide/adding.md) says.

How to write a skill: [guide/skill-authoring.md](../guide/skill-authoring.md).
How to add one here: [guide/adding.md](../guide/adding.md).
The table is written by `npx @skillcdn/cli@latest catalog --write`, from each skill's first sentence; `node scripts/check.mjs` fails when a skill is missing from it.
