<p align="center">
  <a href="https://skillcdn.ai"><img alt="SkillCDN" src="https://raw.githubusercontent.com/skillcdn/skillcdn/main/packages/brand/symbol.svg" width="72"></a>
</p>
<h1 align="center">product/</h1>
<p align="center">
  <a href="https://skillcdn.ai/gh/skillcdn/skills/product"><img alt="SkillCDN: skillcdn.ai/gh/skillcdn/skills/product" src="https://skillcdn.ai/badge/gh/skillcdn/skills/product"></a>
  <a href="../LICENSE.md"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3a6dd4"></a>
</p>

> **Ask your AI:** "Find a market we could enter."
> · "Look into this idea properly before we build it."
> · "What is taking off in this market?"
> · "Come up with names for this product."

Skills for product planning and research:
discovery (which market to enter and how the watched ones moved, what is taking off in a market, what a store released in a category, one business idea reviewed in depth, a company's figures read in its filings), research synthesis, a sourced brief of a story, concept directions and alternatives,
a name for a product screened on its store and on the web before it is made, a game's design on one page with what its prototype must show and, once it is being built, drawn as pictures from its data, requirements, specifications, roadmaps, prioritization.
The area manifest next to this file ([SKILLCDN.md](SKILLCDN.md)) says who these skills are for and adds the rules every product skill follows on top of the repository's.
The area mounts alone at `skillcdn.ai/gh/skillcdn/skills/product` and installs as the `product` plugin of the repository's Claude Code marketplace.

<!-- skillcdn:catalog -->
| Skill | What it does |
|---|---|
| [dart-company-figures](skills/dart-company-figures/SKILL.md) | Finds a Korean company's revenue and operating profit in its filings on DART, the Financial Supervisory Service's disclosure site, and checks what the company announced against them. |
| [html-game-design-pictures](skills/html-game-design-pictures/SKILL.md) | Draws a game's design as pictures a team corrects by pointing: flow and system pictures of labelled boxes, each marked built, decided, open or proposed, the built facts read from the game's own data. |
| [meta-ad-library-rising-products](skills/meta-ad-library-rising-products/SKILL.md) | Finds what is taking off in a market or a field of work, such as AI tools, by what its advertisers are putting new money behind, read from the public Meta Ad Library with a browser. |
| [web-business-idea-deep-dive](skills/web-business-idea-deep-dive/SKILL.md) | Reviews one business idea in depth before anything is built, in one document: who buys and pays, the market, who already sells it, supply, the legal risks, a verdict and a pilot plan. |
| [web-card-news-topic-brief](skills/web-card-news-topic-brief/SKILL.md) | Finds what is worth a card news post now in the categories an account covers, lets the user pick, and turns the pick into a sourced topic brief a post can be built from. |
| [web-concept-variations](skills/web-concept-variations/SKILL.md) | Shows four to six concept directions that get a reference's effect by other means, for a product, a post, a page, a deck or a campaign. |
| [web-game-design-document-prototype-test-plan](skills/web-game-design-document-prototype-test-plan/SKILL.md) | Writes a one-page game design document and a prototype test plan for an indie game before production: what the prototype must show, who judges each build, and when to go on, fix or change the core. |
| [web-market-entry-signals](skills/web-market-entry-signals/SKILL.md) | Finds which markets are worth entering now, from official statistics, filings, app stores and the ads running, and measures the watched markets again later. |
| [web-product-naming](skills/web-product-naming/SKILL.md) | Names a product, an app or a game before it is made, with candidate names in each market's language screened for same and near names on the store it will sell in and on the web. |
| [web-store-release-count](skills/web-store-release-count/SKILL.md) | Counts what one store has released in a category, by quarter or year, with price bands, the sign of sales each product shows and the products announced, into one data file graded measured. |

10 skills.
<!-- /skillcdn:catalog -->

Documents for this area go in `docs/` next to this file, where SkillCDN discovers them by default; there are none yet.
The concept skill reads what every variation skill shares from the repository's [`docs/variation/`](../docs/variation/README.md); the research skill reads the shape of the brief it writes from the repository's [`docs/card-news/`](../docs/card-news/README.md), shared with the card news build in `design/`, and how a page is read in full from [`docs/browser/`](../docs/browser/README.md);
the rising products skill reads what the two Meta Ad Library skills share from [`docs/meta-ad-library/`](../docs/meta-ad-library/README.md), the other being the creative research in `marketing/`.

How to write a skill: [guide/skill-authoring.md](../guide/skill-authoring.md).
How to add one here: [guide/adding.md](../guide/adding.md).
The table is written by `npx @skillcdn/cli@latest catalog --write`, from each skill's first sentence; `node scripts/check.mjs` fails when a skill is missing from it.
