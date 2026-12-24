# Measures: people outside the team, a simulator, the making, the market, and pass marks

Read in phase 4 only before a row that is counted is written: where the means name people outside the team or a simulator someone will build, the person gave a date or the page lists a frame rate as a risk, or they ask for pass marks or for what the market must show; and in phase 6 before such a row is set.
A plan whose every row is a look by the person who decides needs none of this page.
Numbers here illustrate a shape; a run's pass marks come from its own page and means.

## People outside the team

| Risk | Question | Way | Needs |
|---|---|---|---|
| The hook is not read | Does a stranger know what they would do? | A short clip of the opening scene from the build, with the game's own sound and nothing written or spoken over it; one question, "what do you do in this game?"; count who names the core action in their own words | The clip; people who have not seen the game |
| The start needs explaining | Does a first-timer start without help? | They play and the watcher says nothing: whether they reach the first core action and end the first session unaided, and afterwards "tell me the rules" | New people every round: someone who has seen the game is spent for this row |
| The screen is not read | Can they tell what is happening, and why? | Stills of the build's busiest moments, each shown briefly, with "what is going on here, and what would you do?"; the answers set against what the game's state was | A build that reaches those moments |
| Nobody plays again | Do they come back unasked? | The build sent to people who play alone, with a local log: how long the first sitting lasts, who starts another session unasked, who opens it again on a later day | A build that runs on a stranger's machine; the log; days of waiting |
| The other direction was better | Which do they return to? | The cheapest version of the direction not taken, played by the same people for as long; which one they go back to when left alone, and which they say they prefer | A few days to build the control |

A session someone watches does not count for "plays again": a watched player behaves as a guest.
Friends are people outside the team and are written as friends: they are kinder than strangers, and a row that strangers can carry goes to strangers.

With nobody outside the team within reach, these rows are not written (test-plan.md "Ways to answer, by risk").
The hook is tested before anything rests on it: the clip that asks whether it is read is cut from the first stage's build and shown to those whom no later row needs, since whoever has seen it is spent for a row about starting unaided; where there are too few for both, the clip waits until that row has been run.
People are counted honestly: "a dozen players" with nobody named is an open question, not a means, and a group the person names and has not asked yet ("about thirty on a server") is a means as far as they say they will ask it.
Asking them is the person's act.
A retest with people needs new people, and the action says where they come from.

## A simulator

Only where the rules run with no screen.
Three players are written: one that plays at random, one that follows the simple strategy a person finds in a first session ("always take the nearest"), and one that searches ahead.
All play the same seeds.
Once a build is being tuned, a stand-in with one habit taken away tells more than these three (tuning.md "The stand-in").

| Risk | Question | Way |
|---|---|---|
| The choice is obvious | Does thinking beat the simple strategy? | The gap between the search and the simple strategy; the share of the search's choices that go to one option |
| The choice does not matter | Does the simple strategy beat chance? | The gap between the simple strategy and random |
| Luck decides | How much does skill move the result? | The gap between the search and random |
| A mechanic earns its place | Does it change the result, and do players use it? | A player that may use it against one that may not; in a build's log, how often players use it when it is offered |
| It drags, or runs away | Does a session end in time, and does a lead mean something? | The spread of session lengths against the page's range, and the share that ends by the cap; where there is a score, how early the result is settled: settled near the start, the rest is watching |

## The making

| Risk | Question | Way |
|---|---|---|
| It cannot be made in time | How fast is a piece really made, and how long does an answer take? | Only where the person gave a date for the prototype, the demo or the game; with no date there is no row. It is set at the first look after the core passes, since before that neither the list nor a finished piece is known: one piece of each kind is made to its end (designed, drawn, tuned, in the build) and its time counted, with the time each look waited for its answer, which is usually the longer; a task under "What a stage needs". The remaining list times those counts, with a margin, is set against the date, and a miss narrows the scope. |
| It will not run | Does the heaviest scene hold its frame rate? | The heaviest scene the rules can actually produce, worked out from the rules, on the weakest machine the facts table names. A stress test far beyond what the rules can ever put on the screen proves nothing |

The margin is the person's, else a quarter, said as the run's own judgment.
The row on time needs no people outside, stands outside the count in "How many rows", and must pass only where the person says so.

## The market, after the prototype

Written only where the person asks what the market must show; the plan otherwise says "none asked".
These rows are apart from the prototype's rule.
A store page's wishlists and a public demo's median playtime are read against public benchmarks at their source on the day of the run, each with the day of its own study.
For Steam, one public table gives wishlists at a page's launch, wishlists a week and a demo's median playtime by tiers of what games earned (`howtomarketagame.com/benchmarks`, checked 2026-12).
A pass mark taken from a tier names the tier and the address.
A line the run draws itself is marked as its own judgment.

## A pass mark that measures

Each measured row is held to these before it is shown.

1. **It can fail.**
   Say which result fails it.
   A build with the feature switched off must not pass: "a player who blocks loses less health than one who never does" is passed by any build.
   Where a build might pass without the feature (a goal reached by sight in a game steered by ear), the row is narrowed until it could not, and one play with the feature off is a task before its stage.
2. **It tests the page's own claim.**
   The session's length, the rules' count and the ranges come from the page.
   A pass mark that needs a number the page lacks puts that number on the page first, as proposed.
   The person's OK on the pass mark decides that number too, and a later change to it makes the row a new row.
3. **It is counted, not estimated by the makers.**
   The makers' own estimate of how long a piece takes is the thing the row is there to check.
4. **Its sample carries it** (below).
5. **It asks why.**
   A count says how many, not why: every row with people ends with one open question, and the answers go in the record.
6. **It names where its number is from**: the page, a benchmark with its address and day, or the run's own judgment, said as that.

## A pass mark of k in n people

1. n is the people within reach for the row, as the means name them, and no more.
   One pool is shared out among the rows that need new people, the must-pass rows first, and the plan says who is held back for a retest and which retest would have nobody left.
2. The floor is the rate that would not be good enough: the share of the row's people who would do the thing in a game not worth going on with.
   Take it from the page or a benchmark where one speaks to it; else propose a half, said as the run's own judgment.
   The person fixes it with the pass mark, so the checkpoint says each floor and where it is from.
3. k is the smallest count that a game at the floor reaches less than one time in five: the chance of k or more in n at the floor's rate.
   In a shell: `python3 -c "from math import comb; n,k,r=8,6,0.5; print(sum(comb(n,i)*r**i*(1-r)**(n-i) for i in range(k,n+1)))"`.
   At a floor of a half that is 4 of 5, 6 of 8, 7 of 10, 13 of 20.
   The plan writes the chance beside the pass mark.
4. Where no k does it, or k is everyone, the row is a look: what each person said is written, and nothing is scored.

A median or a time taken from fewer than ten people is a look as well: the times are written down and no pass mark is set on them.

