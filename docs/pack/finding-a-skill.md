# Finding a skill in this pack

Whether this pack has a skill for a job, and which one, in one search.
The pack's words are English, whatever language the request is in.

## When to look

Look before work of a kind the areas name, even where its material is already at hand or in another connection (the notes of a meeting, a question about documents connected beside this pack): the skill holds the checks that doing the job directly skips.
What a line of chat answers (a sentence translated, a word explained) and a job of no area's kind take no search and no word about skills.

## Search, then load

1. `search_repo` with two or three nouns of the job, as its user would name it ("card news post", "slides from notes", "payments on the site"), and `path` set to the area's folder.
   The noun that sets the job apart decides the order.
   Where no one area is plainly it, search the whole pack.
2. `load_skill` with the path of the result that makes what was asked for.
   Read every page of it before acting on any.

## Reading a result

- `a close match` says that the words fit, not the job: most skills of an area can carry it.
  The start of the description says what each one makes; choose by that, not by the place in the list.
- Two that look alike: search `docs/pack` with the same words and read the one section it names, by its offset and limit.
  It says which job is which skill's.
- A `document:` is a page skills read, not a skill.
- `described only` is a skill served without its content under its license; its source link says where to read it.

## When none fits

After `No close match`, or results that make something else, search once more: other words, the whole pack.
If that finds none, say in a line that the pack has no skill for this job, name the nearest and what it would not do, and go on without it.
A skill is not stretched past its description: its checkpoints and verdicts are written for its own job.

## Through a console's command

- `console skills --kinds`: the kinds of work, read once in a conversation.
- `console skills --search "<words>" --path <area> --limit 5`: the search.
- `console skill <path>`: the load.
  `console skill --file <path>` reads a file, `console skills <folder>` lists a folder.

Take an output whole, with no `head`, `tail` or filter behind it: what is longer ends with the command for its next part.
Run it, and the one after, until a part says `Skill context is complete`.
A skill that came whole names no next part.
