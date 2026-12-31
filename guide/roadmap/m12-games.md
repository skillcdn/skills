# M12: Games

One stage of the [roadmap](../roadmap.md): what each status means is said there.

A small team's game, from its design on a page to the video and the words that show it.
The rows stand in the order a team first meets each job; from the production on, the art, the core, the pictures and the balance go round together, week by week.
A job that is a game's own has its row here.
A job that is the same for any product keeps its row in its stage and is named here in its place, with that row's status: the name in [M2](m2-definition-and-validation.md), the team and its tasks in [M7](m7-operations-support-and-data.md).
What comes before the first row, whether a kind of game sells and directions for the game itself, is [`web-store-release-count`](../../product/skills/web-store-release-count/) in [M1](m1-discovery.md) and [`web-concept-variations`](../../product/skills/web-concept-variations/) in [M6](m6-promotion.md), neither run on a game yet.
The stage ends with the demo video and the store description: the store page itself, the store's account for developers, the upload of builds and the checks of rating and law are no rows here.

| Job | Skill | Area | Tool family | Status |
|---|---|---|---|---|
| "Write a one-page game design document for our game idea." | [`web-game-design-document-prototype-test-plan`](../../product/skills/web-game-design-document-prototype-test-plan/) | product | Web | done |
| "Come up with names for our game." Covered by the naming skill, whose row is in [M2](m2-definition-and-validation.md). | [`web-product-naming`](../../product/skills/web-product-naming/) | product | Web | done |
| "Set up how our team makes this game." | [`godot-game-production`](../../engineering/skills/godot-game-production/) | engineering | Godot | done |
| "Divide the game's work among our agents." Covered, where the team works at a console, by the assignment skill on the team that the team skill set up, both with their rows in [M7](m7-operations-support-and-data.md). | [`console-agent-task-assignment`](../../operations/skills/console-agent-task-assignment/), [`console-agent-team-operations`](../../operations/skills/console-agent-team-operations/) | operations | Console | next |
| "Make the pixel art for our game." | [`pixellab-game-pixel-art`](../../design/skills/pixellab-game-pixel-art/) | design | PixelLab | done |
| "Make our title screen move." | [`pixellab-title-screen-loop`](../../design/skills/pixellab-title-screen-loop/) | design | PixelLab | done |
| "Make the core of the game playable this week and improve it by playing." The game's core as its smallest whole unit of play (one match or one level), made playable in the engine quickly and improved round by round by playing it and watching recordings of play, until it is fun with nothing added. | | engineering | The game engine; recordings of play | candidate |
| "Draw our game's design as pictures." | [`html-game-design-pictures`](../../product/skills/html-game-design-pictures/) | product | Browser | next |
| "Tune the game's balance from simulated matches." The numbers in a game's data moved toward targets its planner sets (how often each side wins at each strength of the AI that plays it, how long a match takes, a table for each unit of how long it lasts and what it brings down), measured by matches the game's own rules play headless, its AI on both sides, over a range of seeds: variants of the data compared, the change landed as data, and the person who judges the feel shown a clip before and after at one seed beside the numbers. | | engineering | The game's headless simulator (Godot) | candidate |
| "Write our game's story as scenes and lines." A game's story as scene scripts and lines of dialogue: every character in a voice of their own, the subtitles a scene shows, the papers and notices of its world, drafted for the person who decides the story to correct line by line, then entered in the game's text table in every language it ships in; a later pass over all of a game's strings is the localization row of [M2](m2-definition-and-validation.md). It starts from the writing set, as every text does ([M9](m9-writing.md)). In the one run this is known from, a scene was data (a cut with its text's key, its picture's id and its speaker), so that a corrected line changed no code. | | writing | The game's story data and text table | candidate |
| "Make the demo video of our game, and the stills." A video made to promote the game, as a store page leads with one, and stills of the same moments. | | marketing | Godot's Movie Maker and ffmpeg | candidate |
| "Write the store description for our game." The words of a game's store page, the short description and the long one, in the game's main language: from the one-page design's hook line and what the demo video shows, read beside the pages of the nearest games. Put into the page's other languages, it is the localization row of [M2](m2-definition-and-validation.md); the listing of an app on an app store is a row of [M5](m5-launch.md). No run yet. | | marketing | The store's pages, read with a browser (Steam) | candidate |
| "Take our game from an idea to its demo video and store description." The rows above as one run, the way [`cloudflare-new-app`](../../engineering/skills/cloudflare-new-app/) takes a web app from an idea to its launch: a few plain questions, a plan, and the steps other skills do handed to them at their own stops. | | engineering | Godot | candidate |

## Coverage

What a fresh run reached and what no run has, a skill each, kept as [the roadmap](../roadmap.md) says.

- `web-game-design-document-prototype-test-plan` (1.3): a fresh run of 1.0 through the `skillcdn` command took a three-line idea for a game to the delivery, a one-page design with its nearest games read from store pages and a test plan of stages (2026-12).
  A fresh run of the served 1.2 took a browser game with two ideas for its core and one person deciding, nobody outside and no date, to the page, the plan and a rule agreed before the build, its nearest games read on a store of free games;
  told that the person had played both cores and called the core wrong, it offered three new ones and wrote, for the two picked, the new page, the plan in the same file, the exact rules and their first values (2026-12).
  That run opened no build: each look was reported to it.
  1.3 folds in what that run had to guess (what holds from the word that the core is wrong to the pick, what a new design keeps, the rules and first values of several cores before their build, when a core chosen side by side has passed, a store that is not Steam).
  A reader who had the files alone then ran it for three friends with a game to sell, a festival's date and twenty people to test with, through the page, the plan, the rules, a first look and the day the core was called wrong, no build opened (2026-12).
  What that run guessed (a date that is not the prototype's, people who saw a build outside the plan, who decides the look) was written in after it and not run.
  Untried: phase 6 with a build the run can open, the build check and the tuning against a game, the measures page with real players, a go-ahead run, a run with no search tool, an earlier design page or a repository as the input, rows for the market, and the hand-off to `godot-game-production`.
- `godot-game-production` (1.7): a fresh run of 1.0 through the `skillcdn` command set up a young game repository with no board and no Godot on the machine (2026-12).
  It wrote the production sheet, committed the agreement and four format pages on the word, and worked a week of tasks back from a thirty-second clip, written as a plan file since nothing tracked it.
  1.2 and 1.3 were read as changes and not run.
  At 1.4 its keeper walked a review and a handover (phase 5) from the checkout's files, on a scratch repository with no board and no Godot, as far as a red check sent the piece back (2026-12).
  1.5 adds what a build check needs (two builds under one seed, a play at a person's pace, a thing on and off) and what makes a simulated player worth believing, from a report of one game's making, and was not run; 1.6 takes the test plan's exact rules and first values as what the first build runs, not run either.
  1.7 says what leaves an agreement that its sections would take past its size, and was read as a change.
  Untried: a board on a console, with the hand-off to `console-agent-team-operations` and, for its tasks, to `console-agent-task-assignment`; a review on the game's screen, and a handover a next member took up; a clip recorded with Godot.
  What 1.3 says of the git host's workflow (the group a cancel is keyed by, what a path filter skips) is from the host's documentation, not from a run.
- `pixellab-game-pixel-art` (2.3): the evidence for 2.0 is one agent's use of 1.x for one game over a month, one person deciding its look, not a fresh run of the new version.
  From that use came what 2.0 takes out (a returned picture reduced to blocks as the composition of a redraw, the share of edge pixels as a target, a face mended alone in a scene) and what it puts in (the six rules at its head, the three measures against the accepted pictures' own range, a walk set by skeleton poses, the caption box from the first draft, what the words of a call drew).
  Its tastes are one person's and are written as questions; no other game has confirmed them.
  That agent then read the draft of 2.0 beside 1.11 and corrected some fifteen sentences against its record, the walk's stride and how drafts go into a call among them; `acting.md` it did not judge.
  2.0 was walked on paper by its keeper and by a fresh agent, from a request for three scenes and a unit in eight directions to the plan and the checks, with no call made; `scripts/picture_measures.py` was run on made-up pictures (true pixels, softly reduced, doubled, with transparency), with and without `--accepted` and `--box`.
  The parameters of `create_image_pro`, `rotate_image`, `estimate_skeleton` and `animate_with_skeleton_v3` are from PixelLab's tool descriptions (2026-12), read and not run.
  A fresh run of 1.0 through the `skillcdn` command turned a game's picked hero to eight directions and walked it in four, priced by the free calls, and delivered sheets and specs in the game's format (2026-12).
  2.0.1 writes in three things that use had settled by then: a thing pushed or handed over cut out with the hand on it and moved by whole pixels, a scene redrawn whole from a new draft, and a busy hand in the motion's plan from the start.
  2.1 folds in four notes two agents left from the same game (2026-12): how a fire's flames were cut out by colour and connection, a leaked thing taken out of the picked result, what gave a new picture where the old layout had not, and heads drawn whole with a crop of the person; no other game has tried them.
  2.2 folds in one note more of that game (2026-12): a draft's wrong figure covered with the game's own sprite, a small piece taking the silhouette and size of its style image, or of a rough of its own, and a relation of sizes given by a joined guide; dry-read, not run.
  2.3 folds in a note of one city map drawn on a plan (2026-12), read against the record of its five calls: the plan alone as the reference, what a picture of the same place does to it, and what a patched draft hands on. The person took none of the results, and no call was made for the change.
  Untried by a fresh run: every route of 2.0 as it now stands; `acting.md` was not judged by the evidence, whose agent hardly used it, and stands as at 1.11; what takes letters off a settled picture is untried by any run.
- `pixellab-title-screen-loop` (1.2): two fresh runs, each by an agent that read only the skill and what it links, took a painting from the brief to the exports under the approved sum, an agent answering the checkpoints in the person's place (2026-12).
  At 1.0 a hand tossed a coin at the viewer, and a person who watched the loop play found two faults; at 1.1 a hand tossed a die up and caught it, and a person watched the loop play and approved it.
  1.2 was dry-read by a fresh agent and not run.
  Untried: the heel over the cuff in a throw toward the viewer, the one a person had faulted; a picture widened first; runs of in-betweens by this skill's words; another action than a throw; the REST API; a loop played in a game's engine.
- `html-game-design-pictures` (1.3): no fresh run through the service yet, which is why its row is not done.
  At 1.0 the author ran the helper on an invented game repository, two pictures drawn and looked at, and a fresh agent compared the skill twice with its source and dry-read it once (2026-12).
  At 1.1 its keeper followed the files from a request in Korean on another invented repository with a marked design page: the tool set up, a flow and a system picture with a loop, an empty frame, a `wanted` line and marked lines drawn and looked at at both sizes, then a member added and one removed, a label retired and a `holds` broken (2026-12).
  The pictures' last rows came out cut or doubled, which the look caught and no finding did; 1.2 shoots a taller window and cuts the picture back, drawn three times over and looked at.
  1.3 puts a choice picture before any set, from a report of one game's design in which the set went stale at each change of the core and the pictures answered were choices: its keeper drew one of three options with a marked difference and a temporary picture on the same repository, and looked at it at both sizes.
  Untried: the three checkpoints with a person, a game with no build, art cut from a sheet or exported from an engine, `reader.py` and `helpers.py`, a picture past twenty-five boxes, the README and the step in a repository's check.
  Untried too: a correction by label from someone who does not decide, a host with no browser, WebKit's draw, whose Swift program was never run, a builder in another language, a choice about a look at the game's own size, a pick that turns an option decided and retires the others, and the whole by an agent that has only the files.

## Jobs with no skill yet

What is known of a job beyond its row, keyed by its request.

- "Make the core of the game playable this week and improve it by playing."
  The skills above stop short of it: the one-page design skill plans the prototype's stages, sets a played build against its pass marks and rewrites the page where the play overturned it.
  The production skill plans each stage's week (a short clip and a build that the person who decides plays, what they say written down the same day) and writes none of the game's code.
  This job is the game between two stages: the core built, the rules changed in the build as the page now has them, a remark about the feel turned into a target that can be counted, and a change of the rules shown as a mock-up or as two or three options before it is built.
  What it settles goes to the pictures skill.
  A run that put every feature on its list into one build before its core was fun made its plan again after playing that build and went back to the core alone: the rules are settled before features are added to them.
- "Tune the game's balance from simulated matches."
  One run of the job showed four things that a skill has to hold.
  The same seed gives the same match, so two variants with identical numbers mean the change did not land, most often stale data in a scratch checkout, which is reset to the branch's head before a variant is laid on it.
  A win rate over 30 matches moved eight or nine points by the seeds alone, so the run decided on 60 and checked a surprising shift on a fresh range of 150 seeds.
  A scratch checkout for each variant lets them run at once.
  Every duration in the data had to be a whole number of the rules' ticks, which that game's data check enforced.
  The skills above stop short of it: the one-page design skill's test plan asks a simulator whether the rules hold (three players on the same seeds), and the production skill names the headless runs as what a balance change is measured by.
- "Make the demo video of our game, and the stills."
  The production skill already holds how a demo video is shot from the build for the person who decides: a week worked back from the video's moments, the game's own auto-play run with the frames where something happens written down, and a small table of in and out seconds that makes the cut.
  It holds too a changed map or picture shot again by one command, nothing added that the game does not show, and a hook of a few seconds cut later from the same material.
  The week that skill was written from made such a video, of some two minutes.
  This job is what a video for strangers adds: its plan (the length, the first five seconds, the order of the cuts), whether it carries words of its own, which the production skill's video does not, the edit and its sound, and the stills picked.
  Its list of cuts would be the moments the production skill writes for a week that ends in a demo video.
  Untested, what such a video is expected to hold: each screen a player passes through, and the play, in a few key cuts; what is seen before what is complete; the rules it shows settled before anything is shot; and the weeks before it narrowed to what it shows.
  No run has finished one.
- "Take our game from an idea to its demo video and store description."
  It is written once one game has been through every row above, since a skill here is written from the job done once with the tool ([roadmap](../roadmap.md)), and no run has gone that far.
  Five of the rows have no skill to hand to, and the hand-offs between the skills that exist are untried, as the coverage notes say.
  Until then the hand-offs are the ones those skills hold themselves.
  The one-page design skill's delivery names the production and the pictures skills.
  The production skill runs the team skill, names the assignment and the art skills and sends a played stage back to the one-page design skill.
  The team skill names the assignment skill.
  The naming, art and pictures skills name no next step.
