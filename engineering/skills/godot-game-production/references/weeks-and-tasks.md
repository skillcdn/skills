# Weeks, stages and tasks

Phase 4 reads this page: how a week is worked back from what the person will see at its end, and how its work is cut into tasks.

## Stages a person plays

The game is built in stages, each a build the person who decides the direction plays, with what it shows and the question it closes; what they say after playing decides the next stage, and is written down the same day with what changed because of it.

| A stage holds | For example |
|---|---|
| What is seen | Two sides walking out and fighting on one screen, with real art for two units |
| The question it closes | Does one screen feel crowded? Is a match too short? Do the units read at this size? |
| Who judges | The person plays it; an agent's clip shows it to everyone else |
| What it was shown as | A short clip of the build, and the build itself for whoever plays |

The first stage may have no screen at all: a line of data changed and the checks and a headless report run.
A stage that changes how the game plays (turns to real time, a new resource) is a decision of the direction, and its effect on the plan is said at once.

Where the game has a one-page design and a prototype test plan (`one-page.md` and `prototype-tests.md`, as [web-game-design-document-prototype-test-plan](/product/skills/web-game-design-document-prototype-test-plan/SKILL.md) writes them), the prototype's stages are that plan's, as it states them: what is seen, who judges, their order.
The plan's exact rules and first values (`rules.md`, `first-values.json`) are what the first build runs: the values are entered in the game's data files, in the format the game reads, and a hole under "Not said yet" is asked of whoever decides the core and not filled.
A week here is worked back from the plan's next stage.
After the stage is played, the result is set against the plan by that skill (its phase "A build exists"), and the plan's own rule says what follows: nothing here scores a row or moves a pass mark, and where the two differ on when a clip for people outside the team is cut, the plan's row decides.
Without such a plan, the stages are this skill's, as above.

## A week that ends in something seen

1. **The end first.**
   The week's goal is what the person will see at its end, on the day it is due: a build to play, a clip, a demo video, a hook of a few seconds.
   Write it as its moments in order, each with what is seen, how long, from which game state, and whether the build can show it yet.
2. **Fewer pieces, finished.**
   Where the week cannot reach everything, it narrows to one map or one level and the scenes around it, at the quality asked for, rather than everything at a lower one; the narrowing is said to the person who decides the direction early, not on the last day.
3. **The look before the shooting.**
   A video is shot from the build with the design in: the look of what it shows is decided first, and a demo that waits for an approval says now what it uses if the approval comes late.
4. **The video from the game.**
   A demo is the game's own auto-play run through its screens, with a capture-only change that never reaches the main branch; the frames where something happens (a screen changes, a button is pressed) are written down as it runs, and a small table of in and out seconds per part makes the cut.
   A new map or a new picture is then shot again with one command and cuts itself.
   Nothing is added that the game does not show: no captions of the editor's own, no end line the game does not have.
5. **A short hook after the demo.**
   The few-second hook is cut later from the same material, the action first, once the demo has been seen.

## Cutting tasks

- **One request, one chain by discipline**: a mock-up or a layout (planning), the pieces (art), the code that shows them (development), the values (planning or art).
  Each task names the one it waits on and is part of the request's parent task.
- **A request about how something feels is cut from what it means.**
  The person who decides the direction may say it in numbers, and the numbers written into data alone can leave the screen as it was: an attack made continuous in data, for example, whose animation still restarts at every damage tick and whose body still snaps from one direction to the next.
  Picture the moment on the screen and write first, in the parent task, one sentence of what the player should read, then each discipline's part of it: art's phases for a held action (a start, a loop, an end), the screen's behaviour (no restart at each tick, the body turning through the neighbouring directions at a set rate), the rules' values (what decides what is hit).
  A warning a worker raised about the request is weighed against that sentence before the tasks are written, and answered on the task.
  What the request settles holds for every piece of the game it fits, not only the one it named: each is a task of its own under the same parent, listed there for the person who asked.
- **One task, one owner, one unit**: a screen region, a picture, a map, an effect.
  A task as large as a screen and its art and its code is split.
- **The body**: why (the request, with who asked and a link to where), what (the regions and their rectangles, the pictures by id), who does what, and "done when": the check green and a screenshot or a clip of a named moment (a start, a seed and a time).
- **Search the board first** by a word the title would hold; a task found is taken, not written twice.
  A word the person said where several members heard it is written down by one of them, the one the team named for it.
- **Development names the ids the code will read before art is drawn**, and the code falls back to the current look while a piece is missing, so the order the pieces land in does not matter.
- **Assign by the kind of piece, then by allowance.**
  A task goes to the member that makes that kind of piece: its notes and its memory hold how the piece is made and what the people who decide turned down, and a member chosen for its free room makes the piece twice.
  The allowance, where the board shows it, says when: a heavy task waits for its member's reset while that is hours away.
  Work moves to another member only where the task is due before a reset that is more than a day away, and then whole, with a handover on the task: where it stands, the recipe, what was turned down and why, what is settled, what a piece costs, who speaks to the people who decide, until when.
  The member that keeps the direction reads the first piece and the result; checking every step keeps both allowances spending.
  On a console, [console-agent-task-assignment](/operations/skills/console-agent-task-assignment/SKILL.md) does this.
- **Small look changes are small tasks**: one change, a screenshot, a decision, merged.
  Several such rounds in a day are how a screen gets right.
- **What a task found is a new task**, named in a comment, not a growing scope.
- **A task is pushed once**, at its end or at a review round, its commits together and the check green on the member's own machine first: the git host's check is a budget ([ownership-and-contracts.md](ownership-and-contracts.md) "The check, on each machine and on the host", which also says how work leaves the machine earlier for a handover).

## Proving one before many

Before a kind of piece is produced in number (a unit's full sheet, a map's ground, a set of buildings), one is made end to end, through the game's check and into a clip, and what it cost is counted.
The method, the cost and what the people who decide turned down go into a guide of the repository with the scripts handed in on the task, so that the next piece is made the same way by whoever makes it.
