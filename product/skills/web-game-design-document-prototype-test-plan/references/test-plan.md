# The test plan: the rule, stages, looks and what is held back

Phases 4 and 6 read this file: what `prototype-tests.md` holds, the rule that is fixed beforehand, how a stage and a row are written, what is not made before the core passes, and what is done on the day a build is seen.
The shape is in [pages.example.md](../assets/pages.example.md).
The unit of a plan is a look: a build the person who decides plays.
Whoever builds, a person or agents in hours, the plan moves at the pace of those looks, so a stage is counted by its place in their order, and carries a date only where the person gave one.

## The rule

Three outcomes, written before the first build is seen, in terms of the rows.
After each stage its rows are set and the rule is applied to every row set so far.
Short of the last stage, "go on" means on to the next stage; the prototype's outcome is said after the last one, or earlier where a must-pass row misses twice.

- **Go on**: every must-pass row set so far has passed, and at most a stated number of the others have missed over the whole prototype (one, unless the person says otherwise); each miss becomes a task.
- **Fix and test once more**: a must-pass row missed, or more than that number of the others.
  The row's action is done and the row tested once more, at the next look.
- **Change direction or stop**: the same must-pass row missed again after its fix, for the same reason.
  The record counts it: each miss is written with its reason in a few words and which miss for that reason it is ("the second time the fight is watched, not played").
  A second miss for one reason is not answered by a third change of values or of the screen: the core changes ([before-the-core.md](before-the-core.md) "The day the core changes"), or the game stops.
  Where a control was played and won, the change is toward it.
  This is the rule a team most often has and does not use: it is said first at the plan's checkpoint and again each time a row misses.

A must-pass row left unscored (too few people came, the way differed) is neither a pass nor a miss: it is run again as written where the people and the looks left allow, and the outcome waits for it.
Where they do not, it moves to "Not tested" with why, and the outcome says what going on without it rests on.

The rows that must pass are the ones without which this is not the game, among the rows the means can carry: the feel as the person judges it always, with whether they want to play it again, and the hook being read where there are people outside the team to ask.
A must-pass question with no row is no pass: it is listed as not tested, and the rule says what going on without it rests on.
The rule is the person's.
The plan proposes it, and it is fixed at their OK.
Where they go on despite a miss, that is their decision and is recorded as one: the row still reads as missed.

## A look and a measure

A row answers one of the page's risks, at one stage, in one of two ways.

- **A look**: someone plays or watches and answers one question, written beforehand in the words they will be asked, with the answers that count as a pass and as a miss ("Would you play this again tonight: yes, not yet, no", where "yes" passes).
  It has no number.
  Their answer is the result; what they say besides goes in the record.
  How the game feels is always a look, by a person: the one who decides plays every build.
- **A measure**: something counted against a pass mark fixed beforehand.
  It is used where playing cannot answer (the spread of a session's length over a thousand games, how much skill matters against luck, how fast the team really makes a piece) or where the answer must convince someone who was not in the room.

A plan is its stages and their looks.
A measure is added only where a look cannot answer and the means can count it, by [measures.md](measures.md), which is read only then: people outside the team, a simulator, the market, and what makes a pass mark measure anything.
A request for pass marks is met by the rows the means can carry, never by measures added to fill the plan: a row that rests on a simulator nobody will build or on players nobody has is not written, since a plan nobody can fill is dropped whole.

## Stages

A stage is a build someone plays, or a run of numbers, in the order they will be seen.

| A stage says | For example |
|---|---|
| What is seen | The first input and its response on one screen, in rough art |
| The question it closes | Does a stranger see what to do? Does the first level need words? Does a session end when it should? |
| Who judges, and how it is shown | The person plays it; a short clip shows it to everyone else |
| When | Its place in the order of looks; a date only where the person gave one |

- The first stage with a screen is the smallest playable form of the opening scene: the input and the response, nothing built on them yet.
  The hook is tested before anything rests on it: the clip that asks whether it is read is cut from this stage's build and shown, where there are people outside the team, to those whom no later row needs, since whoever has seen it is spent for a row about starting unaided; where there are too few for both, the clip waits until that row has been run.
- Where the rules run with no screen, a stage of numbers alone can come before it: rules kept apart from the screen can be played out by a program, which is worth deciding before the first line of the build is written.
- One or two questions a stage, the most dangerous risk first.
  A question left to the last stage is answered when nothing can change.
- Where the idea leaves two or three cores possible, the first stage is a rough build of each, played on the same day and set side by side: one core mended look after look hides the others, and a rough build costs less than a mended one.
  The look's question is then which one they go back to, and whether they want another go at it; the one set aside leaves the build and is kept apart, as the control the rule may turn to.
- Each stage asks the person one thing and gives the rest a first value: the elements are settled one at a time in the order the game is built on them (the core action, then what it costs, then where it happens, then what opposes it, then what grows), and a build goes out with the run's first values for everything not yet asked.
- People see every stage.
  A plan in which the person who decides the core first plays at the end has had no judge until then.
- Where the person gave a date, the stages end before it: the last look holds the fix the rule allows, or the decision.
- A stage that changes what the game is (the core input changes) changes the page the same day, and the later stages' questions are derived again.
- A retest is no stage: it is a line under the stages table, with its row, its look and its people.
  A look asked at every stage (the feel) is one row whose stage reads "each".
  The direction is asked with it and written in the record; it is a row of its own only where the page lists it as a risk.

## Ways to answer, by risk

Each row below is a way to answer one kind of risk: the question, the cheapest way, and what it needs.
Take the rows the page's risks call for and the means allow.
A row names the risk it tests by its code.
The feel is tested for every game; the rows for people outside the team and for a simulator are in measures.md.
With nobody outside the team within reach, the risks only they can answer (the hook is not read, the start needs explaining, nobody comes back unasked) go under "Not tested in this prototype", each with what would make it testable: five people who have not seen the game.
The checkpoint says that this is the largest thing the prototype cannot tell.

### The person who decides

| Risk | Question | Way | Needs |
|---|---|---|---|
| The feel | Is the core action good to do, again and again, and do they want another go? | A look: the person plays each build on the day it is ready and answers the row's question | The person's time at each look |
| The direction | Is this still the game they want? | A look, at each stage: yes, or what they would change | The same |

Where two people on the team play every build, each answers, and the row says beforehand whose answer decides and what a split means.

### The making

| Risk | Question | Way |
|---|---|---|
| It cannot be made in time | How fast is a piece really made, and how long does an answer take? | Only where the person gave a date for the prototype, the demo or the game; with no date there is no row. It is set at the first look after the core passes, since before that neither the list nor a finished piece is known: one piece of each kind is made to its end (designed, drawn, tuned, in the build) and its time counted, with the time each look waited for its answer, which is usually the longer; a task under "What a stage needs". The remaining list times those counts, with a margin, is set against the date, and a miss narrows the scope. |
| It will not run | Does the heaviest scene hold its frame rate? | The heaviest scene the rules can actually produce, worked out from the rules, on the weakest machine the facts table names. A stress test far beyond what the rules can ever put on the screen proves nothing |

The margin is the person's, else a quarter, said as the run's own judgment.
The row on time needs no people outside, stands outside the count in "How many rows", and must pass only where the person says so.

## A miss has its action first

Beside each row, before any result: what a miss leads to.
The actions are few: a rule is cut; a rule is changed and the row tested once more at the next look; the scope is narrowed; the core changes; the game stops.
A row no result of which would change what is done is cut: it costs a look and decides nothing.
A retest with people needs new people, and the action says where they come from.

## How many rows

A stage closes one or two questions.
A prototype has three to five stages and four to seven rows in all.
Past that, rank the rows by the page's order of risks and cut from the bottom, a risk's second row before another risk's only row; what is cut is listed under "Not tested in this prototype" with why, so that nobody reads a silence as a pass.

## Not made before the core passes

The core has passed when the person who decides it has played it and wants another go, by the feel's row.
Until then the plan holds back whatever a change of the core would throw away, and says so in its own section, so that nobody makes it in the meantime ([before-the-core.md](before-the-core.md) has the table and the reasons).

## What a stage needs

Every way above costs something that must be built or arranged before its stage: a command that records a clip or a still of a named moment from the build, the same start played again from one seed, the values in data, and for a measure a log in the build, the simulator and its players, a build that runs on someone else's machine, people by a day.
Each is written on the plan as a task with its owner and the stage it must be ready for.
A row whose needs do not fit the stages is cut or swapped for the cheaper look.
People are counted honestly: "a dozen players" with nobody named is an open question, not a means, and a group the person names and has not asked yet ("about thirty on a server") is a means as far as they say they will ask it.
Asking them is the person's act.

## The record

One line a stage, written the day the build is seen: the day; what was shown (the build's name or commit, the clip); who said what, as points, never as copied chat; each row's result against its pass mark or its look's answers; what changes before the next stage.
A memory of what was said grows kinder within days.

## After a look

0. Where the build is the run's to look at before the person does, check it first by [build-check.md](build-check.md), and tune its values only by [tuning.md](tuning.md), after its bugs are fixed; both are read only now that a build exists.
1. Write the record's line the same day, from what the person reports, and ask for what the stage's rows need and the report lacks: a look's question in its own words, a count's n. Until the answer comes the row reads "asked, not answered".
2. Set each of the stage's rows against its pass mark, or its look's answers, as written.
   A near miss is a miss, and the record says how near.
   A look's result is the answer its person gave to its question; "it felt great" answers the row only where the row asked that.
   A row whose people or whose way differed from what was written (fewer people, a caption on the clip) is recorded as seen and not scored, with what differed.
3. Where the rule was not agreed before the build was seen, nothing is scored: the results are recorded as "seen before the rule was fixed", and the person is asked to agree it for the stages still to come.
4. A result the plan has no row for (people were shown the build though no row asked them) is recorded as seen and scored against nothing.
   Where it speaks to a risk listed as not tested, a row for the next stage is proposed, with new people, and waits for the person's OK like any other.
5. Apply the rule as written to the stage's rows, and say the outcome in one line to the person: what passed, what missed and for which reason the how-manieth time, what the miss's action is, and when the row is tested again.
6. Change the page the same day: a proposal the person accepted becomes decided, what was in the build becomes built, and what the look overturned is rewritten, as page-parts.md "When the game changes" says; the rules as the build has them go to `rules.md` (page-parts.md "The rules as they stand").
7. Derive the next stage's questions again from what was seen.
   A changed pass mark is a new row with its day and its reason; the old row stays, struck through.
8. Where the person changes how the game is judged, the plan follows them: the stages and their questions stay as its frame, and each row nobody will now fill moves to "Not tested" with the day and whose word it was.
