# Owners and contracts

Phase 2 reads this page: who decides and owns what in a small game team, and the files that let each discipline change the game without another's code.
Examples are invented; the game's own names replace them.

## Who decides what

| Kind of question | Who decides | Why |
|---|---|---|
| The direction: what the game is, the scope, what it costs, which week ends with what | The person who runs the project | One voice for what is made; a disagreement between members comes here |
| How it looks: a style, a reference picture, a character, a screen, a layout once it is approved | The person named for the look (a design lead) | Taste does not delegate; agents recommend, this person picks |
| The story's words and the rules' design | Planning, confirmed by one of the two above | Planning writes them; a person reads them before they are fixed |
| A technical choice: the engine's setting, a format, a test | Development, written in the repository's decisions | It is judged by what the code does |
| Keeping the style across pieces | The art director, a role an agent other than the art worker can hold; else the art's reviewer | It sees every piece before the design lead does, and stops what does not match |

A person's word given in chat is recorded on the board as a decision: who decided what, when, with a link to where it was said, never their words copied.

## Roles and folders

| Role | Owns and changes directly | Asks others for, as a task |
|---|---|---|
| Planning | The content data (units, levels, values, the text table), the screen layout file, the story's text, the game's pages of what is decided | A new field in a format, a new effect in code, a picture |
| Art direction | The style rules, the reference pictures | Pieces from art, a hook in code for a look |
| Art | The assets folder: sprites, tiles, backdrops, UI pieces; and the look file | A new format field, a new effect the code must play |
| Development | The rules, the screens, the tools, the checks, the formats and their pages | A value, a picture, a layout region |
| Operations (an agent that coordinates) | The board: who takes which task, by the kind of piece each member makes and then by what its allowance has left | Nothing of the game itself |

Roles move: in a game whose screens are still mostly pictures, art may hold the layout file until they settle, and planning then takes it.
When a role moves, the agreement's table changes in the same commit, and the old owner's open work is handed over.

A file one owner keeps that must change with another owner's code goes in the same commit as the code, as a patch on the task the owner has seen, or in two halves (the new key read with a fallback first, the value after), so the check stays green.

## Who reviews

Where the project's rules name no reviewer for a kind of task, a member of another discipline who can see the result: art's pieces by the art director, else development, in the game; development's work by planning, against what was asked, with the check and a clip; planning's data and layout by development, which reads them.
A reviewer is never the task's worker.

## Content is data

- Every kind of content (a unit, a building, a level, an item, a weather, a line of text) is an entry of a data file in the one format the game reads at start, found by an id of the form `group.name`, unique across kinds.
  No code names a content id; tests use invented ones.
  The races, the levels and the items stay open: planning adds one with no code.
- Every entry has its name in one text table (`<id>.name`), so that translation is one file.
- The data's check reports each fault as one line, `file: id: field: what is wrong`; an unknown field is an error, so a typo does not pass silently, and a field that begins with `_` is a note for people.
- What the format cannot say yet is a list in the data's guide, each asked of development as a task when it is needed.
- Balance is judged by a headless run of the rules: many matches per change, the numbers in the commit ("Balance is measured, by players of two strengths", below).
  A decided change of the rules that upsets the balance is kept, and the balance is fixed in data.

## Balance is measured, by players of two strengths

- Against the computer, an even win rate is not the aim, and one share of wins shows no curve.
  The headless runs play two simulated players of different strength, a careless one and a good one, each a script kept with the runs, and each difficulty is set by both: at normal the good player wins narrowly and the careless one often loses.
  The gap between the two is the measure that skill matters.
- What the person disliked in a clip becomes a number every run reports, with its target on the task: for example the units alive on each side at set times, the median length of a match, how long a match lasts once one side is through, the share of a match spent at a limit.
- A target met in the median and missed on the seed of the clip the person watched is reported with both.
- A simulated player is believed only once it uses the game's core choice, and after a go or two of the person's own play was set beside its results: one that could not use it left a game far too easy for people.
  A copy of it with one habit taken away (it never combines, never rerolls) shows where a player who has not learned that habit sticks.
  When the core of the game changes, its judgment is written again for the new rules before any value is tuned with it.

## What a build check needs

Four things the game gives, each a development task where it lacks one, so that a build is checked before the person who decides plays it.
How a design reads a build with them is the design skill's: [web-game-design-document-prototype-test-plan](/product/skills/web-game-design-document-prototype-test-plan/SKILL.md), its pages on a build's check and on tuning.

- **The clip command**: a start screen, a seed and a length in, a video and stills at named seconds out, the same frames every time (godot-notes.md "Clips and screenshots").
- **Two builds under one seed**: the same named moments recorded from the build before and from the new one, set side by side, each from a checkout of its own.
  Every difference is written down, and one nobody asked for is put back: what had been settled and changed without a word is what was sent back most.
- **A play at a person's pace**: a script that goes through the steps a player takes before the action (placing, buying, choosing) one input at a time with a person's pauses, and is recorded.
  A simulated player finishes those steps in an instant, so what a person would see on the way never reaches a frame.
  It is a tool of development, kept with the checks and out of the exported game.
- **A thing on and off**: any ability, effect or rule can be switched off by a data value or an argument, so that the same seed is run with it and without it; the difference is what its text claims, and a thing that runs and changes nothing shows only so.

A build is also started a second time in one session, and after a loss, before it is called ready: the second start is where state left over from the first shows.

## Art reaches the game by its id

- A picture is found by its id and a spec file beside it (its cells, its anchor, its frames, its grid, its status, its source); no code names a picture file.
  A missing picture is drawn as a placeholder, so code and data do not wait for art.
- The format page says the sheet's layout (rows of directions in a fixed order, columns of frames), the cell and anchor sizes, and the picture check (alpha, palette, rim, cell edges, the engine's largest texture).
  The check runs on every commit, on the member's own machine ("The check, on each machine and on the host", below); a status of `draft`, `cleaned` and `approved` tells everyone what a picture still lacks.
- Variants by colour (a faction, a state, a level's light) are tables in data applied by the game, not new pictures.
- Each picture names its own grid, so the game can move from one grid to another piece by piece.
- Effects that leave a figure's cell are played by the game as particles from points the spec names, not baked into frames.

## The screen layout is one file

- Every region of every screen is an entry of one layout file the game reads: `screens.<screen>.regions.<region>` with its rectangle, its anchor (the edge it holds to when its parent grows), its parent, the states it shows in, a repeat (count and step) for a row of slots, its text key and a note.
  Numbers are in the screen's pixels, on the art's grid.
- The owner moves a region by changing a number, with no code; a region added or renamed is a task for development, or comes with the small code it needs in the same commit.
- The page that explains the layout explains the numbers and copies none: its tables and pictures are made from the file and change with it.
- Through a migration, the old regions stay, marked with until when, so the check stays green; a region is hidden by an empty list of states rather than deleted while code still reads it.
- The regions the HUD lays over the playfield are declared in the file, and the map's check keeps the action out of them.

## The look values are one file

- The look of the play screen that is not a picture (a shake and how long, a pause on a heavy hit, a flash, a vignette, the tone of a level, the particles each moment throws, how high a shot arcs) is a file of sections: a default, and each level's own laid over it key by key.
- A section the file gives is on; a missing file, section or key means the effect is off and the game looks as it did.
  A key that begins with `_` is a note.
  A section the game does not read yet is passed over, and the check notes it, so the look's owner may write it before the code reads it.
- Development proposes starting values, with its guesses in the notes, and commits the file apart from its code; art tunes it from clips, and the person who decides the look judges the clips.
- A threshold is tuned against measured values, not guessed: a pause on hits above a damage no attack reaches never plays, and smoke on every hit plays a hundred times in a clip.
- Effects of the look never touch the rules: they run on the screen's clock, and a match replays the same.

## The check, on each machine and on the host

- One command runs the whole check, and a member runs it before every push: the git host's continuous integration runs that command and nothing a member cannot run.
- On a private repository the host's check is a budget.
  A team of agents that pushed after every commit, each run taking about fifteen minutes, used most of a month's included minutes within days (GitHub Actions, 2026-12; illustrative, the minutes go by the plan).
  What triggers the check today and how long a run takes are read from the workflow file and the run list (`gh run list`).
- So the agreement's section on the commands says, from the start and not after the bill:
  - The host's check runs on the main branch and on pull requests only.
  - A newer push to the same branch cancels the run it replaces (in GitHub Actions, a `concurrency` group keyed by the branch, with `cancel-in-progress`; one group for the whole workflow would let one member's push cancel another's run).
    The run of the newest commit stands for the commits before it.
  - A change to documents or pictures alone is skipped there (`paths-ignore`), the pictures still held by the check each member runs.
    A run is skipped only when every changed file matches, so the patterns cover what comes with a picture (its `.import` and spec files); and a check a protected branch requires stays pending when it is skipped this way, so a required check is not filtered by path.
  - A member pushes a task's commits together, once, at the task's end or at a review round, with the check green on its own machine first, by the route the agreement already has (straight to the main branch, or a branch and a pull request).
    Work that must leave the machine earlier (a handover, a member that must stop) is pushed as a branch with no pull request, which runs nothing under the first line.
- Where the host's workflow does not say this yet, changing it is a task for the owner of the checks (development), first among the contract tasks; until it lands, the push rule alone holds the budget.
- A review's green is the host's run on the commit the verdict names or, where the host skipped or cancelled that run, the reviewer's own run of the command on that commit.

## What goes where

| What | Its one place | Elsewhere |
|---|---|---|
| What the game is and why, what is decided and what is open | The team's pages (the console's documents, or a `docs/` page) | The repository's brief holds the summary the code needs |
| Content values, the text | The data files | Pages give roles and reasons, and link the file |
| Formats: data, sprites, layout, look | The repository's format pages | Guides point to them |
| The commands: check, clip, build | The repository's agreement and guides | |
| Schedule, who does what | The board | Pages name a goal or a task, never a date |
| A decision of a person | The board's decision, then one line in the team's decisions page | The repository's decisions file only where code relies on it, in the form that file gives |

One fact, one place; where two differ, the one this table names is right, and whoever saw it fixes the other.
