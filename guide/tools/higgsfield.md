# Higgsfield skills

How the skills that drive Higgsfield (`higgsfield-…`) are written and kept in step, for authors.
What the skills share at run time is not here: it is the document set [`docs/higgsfield/`](../../docs/higgsfield/README.md), which agents read.
This page says what goes there, what stays in a skill, and how a run's findings travel.

## One server, named tools

Higgsfield is one MCP server, so the skills name its tools by their exact names (`models_explore`, `generate_video`, `sandbox_exec`, ...) and say what to do when one is missing.
The server changes its tools under the skills (by 2026-12 the credit quote had moved from a `get_cost` flag to estimate tools, and the catalog had lost its `recommend` action), so the way a step is done is read from the tool list each run:
the set's page says how, with today's tools as the dated example, and a skill's Requirements name today's tool with its fallback.
Models are never named as requirements: a skill says what a model must do (take references, make its own audio, output 9:16, offer a lowest tier), how to find the latest that does with `models_explore`, and how to choose when several qualify.
A model id appears only in a dated note.

## What every Higgsfield skill does the same way

The conventions are listed once, for agents, in the set's [README](../../docs/higgsfield/README.md), "What every Higgsfield skill does the same way".
Each skill states them in its hard rules in the form its workflow gives them (which call is preflighted, what its verdict table does with a wrong word), because a manifest's rules reach only the skills below it and the family spans areas, and because a copied or installed skill has only its hard rules.

## What is shared and what stays in the skill

| In `docs/higgsfield/` | In the skill |
|---|---|
| `models.md`: reading the catalog and the roles seen, the tier table, the preflight and its answers, presets, `use_unlim`, one job per call, a prompt passed by reference, refused jobs, a higher resolution, the prices and times seen | Which models qualify for this skill and why, the reserve, the estimate's shape, the recommendation order, the fallback |
| `cast.md`: the image models and how they behave, the style line, the portrait prompt, the approval loop, frame to take, a take that continues another and one closed by an extension, reuse by id | Who is cast (a site's own person, a voice with no face, one portrait per look, sets), what the skill's record keeps |
| `sandbox.md`: lease and polls, commands and scripts, uploads, files in, images, fonts, ffmpeg, verification | The skill's own passes (the analysis of a reference, an assembly's steps), its example scripts |
| `decodes.md`: the review pass and how its output is read, what the decodes cannot settle | The verdict table, the retry budget, how lines are written and retried |
| `pronunciation.md`: the sounds per language, by kind, with what fixed each | Nothing |
| | `references/tool-notes.md`: how the tools behave in this skill's own phases |

The test for a sentence: would it be true, word for word, in the next Higgsfield skill?
Then it belongs in the set.
Each skill includes only the pages its first message and its plan are written by, which are its own; every page of the set, `pronunciation.md` among them, is named under "Read first" at the phase that reads it and costs one `read_repo_file` call when it comes and no page of the skill's load.
Since no page of the set is included, an edit to the set changes no skill's served digest: it reaches a run when the phase that names the page reads it.
Every hard rule and every step of the workflow stays in the skill, which a plugin, a copy or a mount below the root runs without the set: the set holds knowledge, not rules.

The ad and drama skills keep their own forms of what the variation set, `docs/variation/`, generalizes (the ad skill's hook table, its "Choose" rule among researched ads, its plan checkpoint with a runner-up) until a run of them can be made again.
[variation.md](variation.md) says what changes then.

## Where a finding goes

What a run taught goes into the files the same day.
The shape is [skill-authoring.md](../skill-authoring.md) "Knowledge pages", and the homes are the set's README's, "Adding what a run taught".
A run without the repository at hand writes what a tool or a sound did differently in its own record (the ad's folder, the drama's production log), not in the delivery: the user's message holds what the user gets, and whoever maintains the pack folds the record into the pages.

## Testing

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); what this one adds follows.

A skill is exercised from a fresh session that gets only the user's request and reads the skill through SkillCDN at the repository root, with the real server.
First to the cost checkpoint (no credits), read against the skill's text; then one production with the checkpoints answered as the user would.
A change to a page of the set is read by every skill of the family: read each skill's links to that page before pushing.
