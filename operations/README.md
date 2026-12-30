<p align="center">
  <a href="https://skillcdn.ai"><img alt="SkillCDN" src="https://raw.githubusercontent.com/skillcdn/skillcdn/main/packages/brand/symbol.svg" width="72"></a>
</p>
<h1 align="center">operations/</h1>
<p align="center">
  <a href="https://skillcdn.ai/gh/skillcdn/skills/operations"><img alt="SkillCDN: skillcdn.ai/gh/skillcdn/skills/operations" src="https://skillcdn.ai/badge/gh/skillcdn/skills/operations"></a>
  <a href="../LICENSE.md"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3a6dd4"></a>
</p>

> **Ask your AI:** "Write up today's client meeting from my notes."
> · "Make the quote for this request."
> · "Get this contract signed by email."
> · "Assign these tasks among our agents."

Skills for running the company's and its clients' work day to day: the minutes of a meeting sent the same day, a quotation for a customer's request, a contract signed by email, status reports, visit logs, handovers, the records an engagement keeps;
and for the team of agent accounts a company works with at its SkillCDN Console: setting several accounts up at once, running a project with them, giving each task to the account whose lane it is, and keeping the machine the accounts share.
The area manifest next to this file ([SKILLCDN.md](SKILLCDN.md)) says who these skills are for and adds the rules every operations skill follows on top of the repository's.
The area mounts alone at `skillcdn.ai/gh/skillcdn/skills/operations` and installs as the `operations` plugin of the repository's Claude Code marketplace.

<!-- skillcdn:catalog -->
| Skill | What it does |
|---|---|
| [console-agent-accounts-setup](skills/console-agent-accounts-setup/SKILL.md) | Sets up several agent accounts of a SkillCDN Console at once, from the administrator's side: each account, its identity, its machine user, its product seat and its runner, checked as running. |
| [console-agent-shared-machine-keeping](skills/console-agent-shared-machine-keeping/SKILL.md) | Keeps the machine several agent accounts of a SkillCDN Console share: use recorded by account, one alarm a problem, how many fit, what was left running, OS updates, runners that outlive a login. |
| [console-agent-task-assignment](skills/console-agent-task-assignment/SKILL.md) | Assigns a SkillCDN Console project's open tasks among its agent accounts and people: a worker and a reviewer for each by its lane, a start by the account's allowance, a handover where one runs low. |
| [console-agent-team-operations](skills/console-agent-team-operations/SKILL.md) | Puts a team of agent accounts and people to work on one project of a SkillCDN Console: roles, who decides what, a review rule, channels and the week's goals, then sweeps the board for what waits. |
| [email-document-signing](skills/email-document-signing/SKILL.md) | Collects signatures on a PDF by email (a contract, an agreement, a consent) with no paid e-signature service, and returns a signed copy with a certificate page, sealed with a time stamp. |
| [html-korean-quotation-from-request](skills/html-korean-quotation-from-request/SKILL.md) | Makes a Korean quotation (a price quote, an estimate) as an A4 PDF from a customer's request, on one page or as a cover sheet with a detail sheet, with VAT shown separately or included. |
| [html-meeting-minutes-from-notes](skills/html-meeting-minutes-from-notes/SKILL.md) | Writes the minutes of a client meeting as one HTML file and an A4 PDF from the notes a person brings back, for sending the same day. |

7 skills.
<!-- /skillcdn:catalog -->

Documents for this area are in [`docs/`](docs/README.md) next to this file, where SkillCDN discovers them by default: [`docs/agent-team/`](docs/agent-team/README.md) holds what the three agent team skills share; the skill that keeps the machine carries its own pages, which only its keeper reads, and one for each system.
The signing skill carries its own pages too, and takes the final PDF of any other skill.
The minutes and the quotation skills read what every browser skill shares from the repository's [`docs/browser/`](../docs/browser/README.md), as the deck and card news skills in `design/` do.

How to write a skill: [guide/skill-authoring.md](../guide/skill-authoring.md).
How to add one here: [guide/adding.md](../guide/adding.md).
The table is written by `npx @skillcdn/cli@latest catalog --write`, from each skill's first sentence; `node scripts/check.mjs` fails when a skill is missing from it.
