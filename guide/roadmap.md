# Roadmap

What this repository plans to add, stage by stage of a consumer product's life, from finding what to build to running it.
Each row is one job an agent will do with a real tool: the job as the user would say it, the skill once it is built, the area that owns it, the tool family it drives or is likely to, and its status.
A row enters as a job with candidate tools; the skill's name is fixed when it is built, because a skill here is written from the job done once with the tool ([skill-authoring.md](skill-authoring.md)).
The order is the product's order; what is built next is the stage the real work is in.

Jobs and tools only.
No product, no market and no plan of any business is named here: the repository is public, and a fork replaces this page with its own plan or deletes it.

| Status | Meaning |
|---|---|
| done | Shipped, and exercised at least once from a fresh session that followed the files alone. |
| next | Being built, built and not yet run by a fresh agent, or the next to build. |
| candidate | The job is known. The tool is chosen when the job is first done with it. |

## How a stage's page is kept

Each milestone has a page of its own under `roadmap/`, so that whoever changes one row reads one stage.

- **A row says no more than that.**
  What the skill makes, how it works and what it reads are the skill's own to say, in its description and in its section of [`docs/pack/jobs.md`](../docs/pack/jobs.md): a row with a skill does not say them again.
  A job with no skill yet keeps the sentence that says what is to come out, since no other page says it; where more is known of it, the rest stands in a section after the coverage notes, "Jobs with no skill yet", in a list keyed by the request.
  A job that another stage's skill does is a row that names the skill and the stage its own row is in, with that row's status.
- **Coverage notes stand under the table**, an entry a skill, keyed by the skill's name: what a fresh run reached and at which version, then after `Untried:` what no run has reached.
  The number after the name is the skill's version today; a run is said with the version it ran at, where that is known, and its month.
  An entry says what holds today, in one to five sentences: what any fresh run reached that no later version changed, and which versions no run has had.
- **An entry is rewritten where it stands** when a run or a version changes it, and never added to.
  What a version changed, what a run found and what was folded in are the commits' to say (`git log -- <the skill's folder>`).
- **No history.**
  No order of events, no account of each version, no sizes in bytes (`skillcdn check` prints what a skill weighs); a month only on what was seen and can go stale.
- **A row changes in the commit** that ships, changes or retires its skill ([agreement/docs.md](agreement/docs.md)).

Below, each stage with how many of its rows stand at each status, a count `node scripts/check.mjs` holds to the page's table.
What a stage takes in and leaves to another is said at the top of its page.

## M0: Making skills

Skills about the skills: how work already done becomes a skill, and how a skill is verified and kept true.
[The stage's rows](roadmap/m0-making-skills.md): 2 done.

## M1: Discovery

What to build: where demand is moving, what people complain about, what is worth a try.
[The stage's rows](roadmap/m1-discovery.md): 2 done, 3 next, 3 candidate.

## M2: Definition and validation

Deciding what it is, and finding out cheaply whether anyone wants it.
[The stage's rows](roadmap/m2-definition-and-validation.md): 1 done, 1 next, 3 candidate.

## M3: Brand and design

[The stage's rows](roadmap/m3-brand-and-design.md): 4 done, 1 next, 2 candidate.

## M4: Engineering, documents and continuous development

Keeping a codebase one that an agent can keep working in: its documents true to the code, its agreement with agents written down, each session able to pick up where the last one ended.
[The stage's rows](roadmap/m4-engineering-documents-and-continuous-development.md): 7 done, 1 next, 4 candidate.

## M5: Launch

[The stage's rows](roadmap/m5-launch.md): 2 done, 3 candidate.

## M6: Promotion

[The stage's rows](roadmap/m6-promotion.md): 10 done, 4 candidate.

## M7: Operations, support and data

Running what was launched: the admin, the documents an office sends, the team of agent accounts at a console, the numbers and the customers.
[The stage's rows](roadmap/m7-operations-support-and-data.md): 8 done, 3 next, 6 candidate.

## M8: Content

[The stage's rows](roadmap/m8-content.md): 1 done, 1 candidate.

## M9: Writing

Text that is the result itself, read as it is.
[The stage's rows](roadmap/m9-writing.md): 1 done, 7 candidate.

## M10: Learning

What a person learns themselves over weeks and months, a short sitting on most days, in the AI app they already use.
[The stage's rows](roadmap/m10-learning.md): 1 done, 3 candidate.

## M11: Life

A person's own everyday matters, in the AI app they already use: beauty and skin first, then health habits, cooking, travel and the household.
[The stage's rows](roadmap/m11-life.md): 1 done.

## M12: Games

A small team's game, from its design on a page to its demo video and the words for its store page, the jobs in the order a team first meets them.
[The stage's rows](roadmap/m12-games.md): 5 done, 2 next, 6 candidate, one of the done a skill whose own row is in M2 and one of the next a skill whose own row is in M7.

## M13: People

The papers and the steps between an organization and the people who work for it, by the law of the place.
[The stage's rows](roadmap/m13-people.md): 1 done.
