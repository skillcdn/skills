# The test plan: stages, rows, pass marks and the rule

Phases 4 and 6 read this file: what `prototype-tests.md` holds, how a stage and a row are written, which way of answering fits which risk, what makes a pass mark measure anything, the rule that is fixed beforehand, and what is done on the day a build is seen.
The shape is in [pages.example.md](../assets/pages.example.md).
Numbers on this page illustrate a shape; a run's pass marks come from its own page and means.

## A look and a measure

A row answers one of the page's risks, at one stage, in one of two ways.

- **A look**: someone plays or watches and answers one question, written beforehand in the words they will be asked, with the answers that count as a pass and as a miss ("Would you play this again tonight: yes, not yet, no", where "yes" passes).
  It has no number.
  Their answer is the result; what they say besides goes in the record.
  How the game feels is always a look, by a person: the one who decides plays every build.
- **A measure**: something counted against a pass mark fixed beforehand.
  It is used where playing cannot answer (the spread of a session's length over a thousand games, how much skill matters against luck, how fast the team really makes a piece) or where the answer must convince someone who was not in the room.

Begin with the stages and their looks.
Add a measure only where a look cannot answer and the means can count it.
A request for pass marks is met by the rows the means can carry, never by measures added to fill the plan: a row that rests on a simulator nobody will build or on players nobody has is not written, since a plan nobody can fill is dropped whole.

## Stages

A stage is a build someone plays, or a run of numbers, in the order they will be seen.

| A stage says | For example |
|---|---|
| What is seen | The first input and its response on one screen, in rough art |
| The question it closes | Does a stranger see what to do? Does the first level need words? Does a session end when it should? |
| Who judges, and how it is shown | The person plays it; a short clip shows it to everyone else |
| When | The week of the prototype, counted from its start; a date only where the person gave one |

- The first stage with a screen is the smallest playable form of the opening scene: the input and the response, nothing built on them yet.
  The hook is tested before anything rests on it: the clip that asks whether it is read is cut from this stage's build and shown that week to people outside the team whom no later row needs, since whoever has seen it is spent for a row about starting unaided; where there are too few for both, the clip waits until that row has been run.
- Where the rules run with no screen, a stage of numbers alone can come before it: rules kept apart from the screen can be played out by a program, which is worth deciding before the first line of the build is written.
- One or two questions a stage, the most dangerous risk first.
  A question left to the last stage is answered when nothing can change.
- People see every stage.
  A plan in which a person first plays in the last week has had no judge until then.
- The stages end before the prototype's time does: the last week holds the fix the rule allows, or the decision.
- A stage that changes what the game is (the core input changes) changes the page the same day, and the later stages' questions are derived again.
- A retest is no stage: it is a line under the stages table, with its row, its week and its people.
  A look asked at every stage (the feel) is one row whose stage reads "each".
  The direction is asked with it and written in the record; it is a row of its own only where the page lists it as a risk.

## Ways to answer, by risk

Each row below is a way to answer one kind of risk: the question, the cheapest way, and what it needs.
Take the rows the page's risks call for and the means allow.
A row names the risk it tests by its code.
The feel is tested for every game, and the hook being read and playing again wherever there are people outside the team to ask: their rows name the risk of the page they come nearest to, or say the risk in words where the page lists none.

### The person who decides

| Risk | Question | Way | Needs |
|---|---|---|---|
| The feel | Is the core action good to do, again and again? | A look: the person plays each build on the day it is ready and answers the row's question | The person's hour each stage |
| The direction | Is this still the game they want? | A look, at each stage: yes, or what they would change | The same |

Where two people on the team play every build, each answers, and the row says beforehand whose answer decides and what a split means.

### People outside the team

| Risk | Question | Way | Needs |
|---|---|---|---|
| The hook is not read | Does a stranger know what they would do? | A short clip of the opening scene from the build, with the game's own sound and nothing written or spoken over it; one question, "what do you do in this game?"; count who names the core action in their own words | The clip; people who have not seen the game |
| The start needs explaining | Does a first-timer start without help? | They play and the watcher says nothing: whether they reach the first core action and end the first session unaided, and afterwards "tell me the rules" | New people every round: someone who has seen the game is spent for this row |
| The screen is not read | Can they tell what is happening, and why? | Stills of the build's busiest moments, each shown briefly, with "what is going on here, and what would you do?"; the answers set against what the game's state was | A build that reaches those moments |
| Nobody plays again | Do they come back unasked? | The build sent to people who play alone, with a local log: how long the first sitting lasts, who starts another session unasked, who opens it again on a later day | A build that runs on a stranger's machine; the log; days of waiting |
| The other direction was better | Which do they return to? | The cheapest version of the direction not taken, played by the same people for as long; which one they go back to when left alone, and which they say they prefer | A few days to build the control |

A session someone watches does not count for "plays again": a watched player behaves as a guest.
Friends are people outside the team and are written as friends: they are kinder than strangers, and a row that strangers can carry goes to strangers.

With nobody outside the team within reach, these rows are not written.
Their risks go under "Not tested in this prototype", the checkpoint says that this is the largest thing the prototype cannot tell, and each names what would make it testable: five people who have not seen the game.

### A simulator

Only where the rules run with no screen.
Three players are written: one that plays at random, one that follows the simple strategy a person finds in a first session ("always take the nearest"), and one that searches ahead.
All play the same seeds.

| Risk | Question | Way |
|---|---|---|
| The choice is obvious | Does thinking beat the simple strategy? | The gap between the search and the simple strategy; the share of the search's choices that go to one option |
| The choice does not matter | Does the simple strategy beat chance? | The gap between the simple strategy and random |
| Luck decides | How much does skill move the result? | The gap between the search and random |
| A mechanic earns its place | Does it change the result, and do players use it? | A player that may use it against one that may not; in a build's log, how often players use it when it is offered |
| It drags, or runs away | Does a session end in time, and does a lead mean something? | The spread of session lengths against the page's range, and the share that ends by the cap; where there is a score, how early the result is settled: settled near the start, the rest is watching |

### The making

| Risk | Question | Way |
|---|---|---|
| It cannot be made in time | Is each stage ready in its week, and how fast is a piece really made? | The day each stage is seen, set against its week on the plan: a stage more than a week late is a miss, and its action narrows the scope. This row needs no people, so it has no floor and no luck to state; it is always written, stands outside the count in "How many rows", and must pass only where the person says so. One piece of each kind is also made to its end (designed, drawn, tuned, in the build) and the days are counted, a task under "What measuring needs"; where the person gave a time for the demo or the game, the remaining list times those days, with a margin, is set against it as a second row. The margin is the person's, else a quarter, said as the run's own judgment |
| It will not run | Does the heaviest scene hold its frame rate? | The heaviest scene the rules can actually produce, worked out from the rules, on the weakest machine the facts table names. A stress test far beyond what the rules can ever put on the screen proves nothing |

### The market, after the prototype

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

### A pass mark of k in n people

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

## A miss has its action first

Beside each row, before any result: what a miss leads to.
The actions are few: a rule is cut; a rule is changed and the row tested once more by a named week; the scope is narrowed; the direction changes; the game stops.
A row no result of which would change what is done is cut: it costs a week and decides nothing.
A retest with people needs new people, and the action says where they come from.

## How many rows

A stage closes one or two questions.
A prototype of a few weeks has three to five stages and four to seven rows in all.
Past that, rank the rows by the page's order of risks and cut from the bottom, a risk's second row before another risk's only row; what is cut is listed under "Not tested in this prototype" with why, so that nobody reads a silence as a pass.

## What measuring needs

Every way above costs something that must be built or arranged before its stage: a log in the build (which events, written to a local file), the simulator and its three players, a way to record a clip from the build, a build that runs on someone else's machine, people by a day.
Each is written on the plan as a task with its owner and the stage it must be ready for.
A row whose needs do not fit the weeks is cut or swapped for the cheaper look.
People are counted honestly: "a dozen players" with nobody named is an open question, not a means, and a group the person names and has not asked yet ("about thirty on a server") is a means as far as they say they will ask it.
Asking them is the person's act.

## The rule

Three outcomes, written before the first build is seen, in terms of the rows.
After each stage its rows are set and the rule is applied to every row set so far.
Short of the last stage, "go on" means on to the next stage; the prototype's outcome is said after the last one, or earlier where a must-pass row misses twice.

- **Go on**: every must-pass row set so far has passed, and at most a stated number of the others have missed over the whole prototype (one, unless the person says otherwise); each miss becomes a task.
- **Fix and test once more**: a must-pass row missed, or more than that number of the others.
  The row's action is done and the row tested once more, at the next stage where the fix fits the weeks; else in a fix of a stated length after the prototype, a third of its time at most.
- **Change direction or stop**: the same must-pass row missed again after its fix.
  Where a control was played and won, the change is toward it.

A must-pass row left unscored (too few people came, the way differed) is neither a pass nor a miss: it is run again as written where the people and the weeks allow, and the outcome waits for it.
Where they do not, it moves to "Not tested" with why, and the outcome says what going on without it rests on.

The rows that must pass are the ones without which this is not the game, among the rows the means can carry: the feel as the person judges it always, and the hook being read and the wish to play again where there are people to ask.
A must-pass question with no row is no pass: it is listed as not tested, and the rule says what going on without it rests on.
The rule is the person's.
The plan proposes it, and it is fixed at their OK.
Where they go on despite a miss, that is their decision and is recorded as one: the row still reads as missed.

## The record

One line a stage, written the day the build is seen: the day; what was shown (the build's name or commit, the clip); who said what, as points, never as copied chat; each row's result against its pass mark or its look's answers; what changes before the next stage.
A memory of what was said grows kinder within days.

## After a look

1. Write the record's line the same day, from what the person reports, and ask for what the stage's rows need and the report lacks: a look's question in its own words, a count's n. Until the answer comes the row reads "asked, not answered".
2. Set each of the stage's rows against its pass mark, or its look's answers, as written.
   A near miss is a miss, and the record says how near.
   A look's result is the answer its person gave to its question; "it felt great" answers the row only where the row asked that.
   A row whose people or whose way differed from what was written (fewer people, a caption on the clip) is recorded as seen and not scored, with what differed.
3. Where the plan's pass marks were not agreed before the build was seen, nothing is scored: the results are recorded as "seen before the pass marks were fixed", and the person is asked to fix them for the stages still to come.
4. A result the plan has no row for (people were shown the build though no row asked them) is recorded as seen and scored against nothing.
   Where it speaks to a risk listed as not tested, a row for the next stage is proposed, with new people, and waits for the person's OK like any other.
5. Apply the rule as written to the stage's rows, and say the outcome in one line to the person: what passed, what missed, what the miss's action is, and when the row is tested again.
6. Change the page the same day: a proposal the person accepted becomes decided, what was in the build becomes built, and what the look overturned is rewritten, as page-parts.md "When the game changes" says.
7. Derive the next stage's questions again from what was seen.
   A changed pass mark is a new row with its day and its reason; the old row stays, struck through.
8. Where the person changes how the game is judged, the plan follows them: the stages and their questions stay as its frame, and each row nobody will now fill moves to "Not tested" with the day and whose word it was.
