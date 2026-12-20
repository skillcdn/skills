<p align="center">
  <a href="https://skillcdn.ai"><img alt="SkillCDN" src="https://raw.githubusercontent.com/skillcdn/skillcdn/main/packages/brand/symbol.svg" width="72"></a>
</p>
<h1 align="center">support/</h1>
<p align="center">
  <a href="https://skillcdn.ai/gh/skillcdn/skills/support"><img alt="SkillCDN: skillcdn.ai/gh/skillcdn/skills/support" src="https://skillcdn.ai/badge/gh/skillcdn/skills/support"></a>
  <a href="../LICENSE.md"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3a6dd4"></a>
</p>

> **Ask your AI:** "Look this customer up and draft the reply."

Skills that answer a product's customers for the operator who speaks to them: today a customer looked up in a live app's own records and the reply drafted; replies to store reviews grouped by what they report, and support macros from the tickets that repeat, have no skill yet. The result is a message the operator sends to a customer, so these skills draft and never send, ask the operator what the reply concludes, in what tone and what it leaves unsaid before a word is written, and keep a customer's material to that customer's case, removed when it closes. The area manifest next to this file ([SKILLCDN.md](SKILLCDN.md)) says who these skills are for and adds the rules every support skill follows on top of the repository's. The area mounts alone at `skillcdn.ai/gh/skillcdn/skills/support` and installs as the `support` plugin of the repository's Claude Code marketplace.

<!-- skillcdn:catalog -->
| Skill | What it does |
|---|---|
| [sql-customer-lookup-reply](skills/sql-customer-lookup-reply/SKILL.md) | Looks a customer up in a live web app's own database from their email and drafts the reply for the operator to send, with what they bought, entered and got, and which ad brought them. |

1 skill.
<!-- /skillcdn:catalog -->

The area has no document set of its own yet. Its first skill reads an app's database and an ad platform, whose shared pages are the engineering area's ([`engineering/docs/cloudflare/`](../engineering/docs/cloudflare/README.md), [`engineering/docs/meta-marketing-api/`](../engineering/docs/meta-marketing-api/README.md), [`engineering/docs/stripe/`](../engineering/docs/stripe/README.md)); what a second support skill would repeat of the reply itself moves to `docs/<family>/` here, as [guide/adding.md](../guide/adding.md) says.

How to write a skill: [guide/skill-authoring.md](../guide/skill-authoring.md). How to add one here: [guide/adding.md](../guide/adding.md). The table is written by `npx @skillcdn/cli@latest catalog --write`, from each skill's first sentence; `node scripts/check.mjs` fails when a skill is missing from it.
