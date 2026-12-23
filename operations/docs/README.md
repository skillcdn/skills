# Operations documents

Document sets that serve the operations area: directories of Markdown with no `SKILL.md`, discovered by SkillCDN next to the area's manifest ([SKILLCDN.md](../SKILLCDN.md)), listed and searched with `browse_repo` and `search_repo` and served with `read_repo_file` through the repository or the area connection, and shipped with the area's Claude Code plugin.
A set that serves every area lives in the repository's [docs/](../../docs/README.md) instead.

| Document set | What it is |
|---|---|
| [`agent-team/`](agent-team/) | What the skills that set up and run a team of agent accounts at a SkillCDN Console share: what an account is made of, the order for several at once and a person's part; the roles and who decides what; who takes which task, by lane and by allowance, and what a handover carries; a board planned for agents, their pace and their allowance; reviews given by agents with only decisions for people; the channels, the pages and how work is shown. One file per topic; each skill reads a page before the phase that needs it. |

Every document carries a front-matter `title` and `description`, or starts with a level-one heading followed by one summary paragraph, because that is what search shows, and headings that name its parts, because a search result names the sections that matched and `browse_repo` outlines a file by them.
Links stay within what an agent can reach through the mount: skills, manifests, document directories, and the README of a served folder.
