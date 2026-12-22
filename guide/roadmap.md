# Roadmap

What this repository plans to add, stage by stage of a consumer product's life, from finding what to build to running it. Each row is one job an agent will do with a real tool: the job as the user would say it, the area that owns it, the tool family it is likely to drive, and its status. A row enters as a job with candidate tools; the skill's name is fixed when it is built, because a skill here is written from the job done once with the tool ([skill-authoring.md](skill-authoring.md)). The order is the product's order; what is built next is the stage the real work is in.

Jobs and tools only. No product, no market and no plan of any business is named here: the repository is public, and a fork replaces this page with its own plan or deletes it.

| Status | Meaning |
|---|---|
| done | Shipped, and exercised at least once from a fresh session that followed the files alone. What that run did not cover is in the row, or in the skill's notes. |
| next | Being built, or the next to build. |
| candidate | The job is known. The tool is chosen when the job is first done with it. |

A row changes in the commit that ships, changes or retires its skill ([agreement/docs.md](agreement/docs.md)).

Each milestone has a page of its own under `roadmap/`, so that whoever changes one row reads one stage. Below, each stage in a line, with how many of its rows stand at each status.

## M0: Making skills

Skills about the skills: how work already done becomes a skill, and how a skill is verified and kept true. [The stage's rows](roadmap/m0-making-skills.md): 2 done.

## M1: Discovery

What to build: where demand is moving, what people complain about, what is worth a try. [The stage's rows](roadmap/m1-discovery.md): 2 done, 3 next, 3 candidate.

## M2: Definition and validation

Deciding what it is, and finding out cheaply whether anyone wants it. [The stage's rows](roadmap/m2-definition-and-validation.md): 1 done, 1 next, 3 candidate.

## M3: Brand and design

The `design` area was created with its first skill. [The stage's rows](roadmap/m3-brand-and-design.md): 4 done, 1 next, 2 candidate.

## M4: Engineering, documents and continuous development

Keeping a codebase one that an agent can keep working in: its documents true to the code, its agreement with agents written down, each session able to pick up where the last one ended. [The stage's rows](roadmap/m4-engineering-documents-and-continuous-development.md): 8 done, 4 candidate.

## M5: Launch

[The stage's rows](roadmap/m5-launch.md): 2 done, 3 candidate.

## M6: Promotion

[The stage's rows](roadmap/m6-promotion.md): 9 done, 3 candidate.

## M7: Operations, support and data

The `operations`, `data` and `support` areas were each created with their first skill. After the minutes and the quotation, `operations` is to take status reports, visit logs and handovers, as its README names them; each enters the table as a row when its job is known as a user would say it. It also holds the skills for the team of agent accounts an organization runs at a console. [The stage's rows](roadmap/m7-operations-support-and-data.md): 5 done, 4 next, 6 candidate.

## M8: Content

[The stage's rows](roadmap/m8-content.md): 1 done, 1 candidate.

## M9: Writing

Text that is the result itself, read as it is. The `writing` area was created before its first skill, with the document set [`docs/writing/`](../docs/writing/README.md): what every text of the pack shares, generalized from the skills that already write ([writing.md](writing.md)). Every row below starts from that set and adds what its kind of text needs. A text that is one part of another stage's job stays in that stage (the opportunity brief in M1, the launch posts in M6, the support macros in M7) and reads the same set. The skills that draft text link the set and read it before they draft. [The stage's rows](roadmap/m9-writing.md): 1 done, 7 candidate.

## M10: Learning

What a person learns themselves over weeks and months, a short sitting on most days, in the AI app they already use. The `learning` area was created with its first skill and the document set [`learning/docs/study/`](../learning/docs/study/README.md): what every course shares, whatever its subject ([tools/study.md](tools/study.md)). Every row below is a course in a working folder ([tools/folder.md](tools/folder.md)) and adds its subject's kinds of sitting, steps and measures. [The stage's rows](roadmap/m10-learning.md): 1 done, 3 candidate.

## M11: Life

A person's own everyday matters, in the AI app they already use: beauty and skin first, then health habits, cooking, travel and the household. The result is advice that fits one person, with how well it is supported, and what they do about it day by day. The `life` area was created before its first skill; a matter enters the table as a row when its job is known as a user would say it. [The stage's rows](roadmap/m11-life.md): 1 done.

## M12: Games

A small team's game, from its design on a page to its demo video and the words for its store page, the jobs in the order a team first meets them. A job that is a game's own has its row here; one that any product shares keeps its row in its stage and is named here in its place. The stage ends before the store page. [The stage's rows](roadmap/m12-games.md): 4 done, 2 next, 6 candidate, one of the done a skill whose own row is in M2 and one of the next a skill whose own row is in M7.
