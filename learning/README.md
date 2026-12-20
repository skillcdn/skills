<p align="center">
  <a href="https://skillcdn.ai"><img alt="SkillCDN" src="https://raw.githubusercontent.com/skillcdn/skillcdn/main/packages/brand/symbol.svg" width="72"></a>
</p>
<h1 align="center">learning/</h1>
<p align="center">
  <a href="https://skillcdn.ai/gh/skillcdn/skills/learning"><img alt="SkillCDN: skillcdn.ai/gh/skillcdn/skills/learning" src="https://skillcdn.ai/badge/gh/skillcdn/skills/learning"></a>
  <a href="../LICENSE.md"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3a6dd4"></a>
</p>

> **Ask your AI:** "Help me study English on my own, at my level."

Skills with which a person learns something themselves over weeks and months, in the AI app they already use: a language, and later an exam or a subject. The result is not a file but what the learner can do, so these skills give the task before the answer, keep a sitting short, and keep what the learner knows and misses in a working folder that the next session opens again. The area manifest next to this file ([SKILLCDN.md](SKILLCDN.md)) says who these skills are for and adds the rules every learning skill follows on top of the repository's. The area mounts alone at `skillcdn.ai/gh/skillcdn/skills/learning` and installs as the `learning` plugin of the repository's Claude Code marketplace.

<!-- skillcdn:catalog -->
| Skill | What it does |
|---|---|
| [folder-english-self-study](skills/folder-english-self-study/SKILL.md) | Runs a daily course of English self-study in the AI app a learner already uses, from a level check and a plan toward their goal to short sittings of reading, writing and vocabulary kept in a folder. |

1 skill.
<!-- /skillcdn:catalog -->

What every course shares, whatever its subject, is the area's document set [`docs/study/`](docs/study/README.md): the road from a goal to stages, the round of sittings and the level check, one sitting's frame and the tutor's manner, recall over time, and how a sitting is put on the screen. The folder a course lives in is the repository's set [`docs/folder/`](../docs/folder/README.md), which [`folder-ongoing-work-setup`](../engineering/skills/folder-ongoing-work-setup/SKILL.md) sets up for every skill here.

How to write a skill: [guide/skill-authoring.md](../guide/skill-authoring.md). How to add one here: [guide/adding.md](../guide/adding.md). Where the method came from and how a learning skill is tested: [guide/tools/study.md](../guide/tools/study.md). The table is written by `npx @skillcdn/cli@latest catalog --write`, from each skill's first sentence; `node scripts/check.mjs` fails when a skill is missing from it.
