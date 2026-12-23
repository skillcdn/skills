# Document sets

The document sets that serve every area: how an agent finds the skill for a job, what the skills of one tool family share, whichever areas they are in, and what every text a skill writes shares.
Directories of Markdown with no `SKILL.md`: this directory is declared in the repository manifest (`SKILLCDN.md`, `documents: [docs]`), so SkillCDN lists and searches everything here with `browse_repo` and `search_repo` and serves it with `read_repo_file`, without any skill.
A document set that serves one area lives in that area's `docs/` instead, discovered by default next to the area's manifest.

| Document set | What it holds |
|---|---|
| [`pack/`](pack/) | How an agent finds the skill for a job, and the jobs index, a section a job in the words a user says. Searched first. |
| [`browser/`](browser/) | A browser the agent drives or runs headless: an agent account's own sign-in, reading a page in full, the ways around a wall, rendering HTML to PNG and PDF, clips. |
| [`writing/`](writing/) | What every text shares: the reader, sentences, facts and figures, what stays inside the organization, the house style. |
| [`variation/`](variation/) | Making variations: the effect brief, the axes, the signals of the AI feel, the comparison sheet, the handoff. |
| [`card-news/`](card-news/) | The format spec and the routes to one, the topic brief, and the record an account that keeps posting holds. |
| [`instagram/`](instagram/) | Reading Instagram signed out, and booking posts in a session signed in to the account. |
| [`meta-ad-library/`](meta-ad-library/) | What the public ad library is evidence of, its routes and parameters, counting by age, manners. |
| [`market-research/`](market-research/) | The grades of a number, the watch list a market is measured on again, the public sources by country. |
| [`higgsfield/`](higgsfield/) | The sandbox, models and credits, first frames, decoding a take, the sounds of each language. |
| [`folder/`](folder/) | A working folder for work that goes on across sessions: its layout, where it lives so that a later session opens it, a session's routine. |

A set is one file per topic, and its own README says what each page holds and who reads it.
