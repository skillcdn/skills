# Distribution: who takes which task

How the tasks of one project are given out among agent accounts and people at a SkillCDN Console:
the lanes an account repeats, who writes a task and who assigns it, the order a worker is chosen in, what the allowance decides, waiting or handing over, what a handover carries, one worker a task, a person as a worker, how a lane's know-how grows, the lines for a project's rules, the signs of a wrong distribution.
Read before tasks are assigned and before work is moved from an account that runs low; a sweep reads its last table.
The examples are invented: a booking app.

## Lanes: what an account repeats

People divide work by craft, keep one person on a piece to its end and give the next piece of a kind to whoever made the last: skill is what repetition leaves.
For agent accounts the division holds for another reason.
Any account can load any skill; what one has and another lacks is what it gathered: its memory of how this project's pieces are made and what its people turned down, the conversation of the work in its hand, and the tools and sign-ins it holds.
A task given to the account that has these costs a run; given to another, it costs the run and the lessons again.

So a discipline ([`roles.md`](roles.md)) is cut into lanes.
A lane is a kind of task that comes again, with this named for it:

| Of a lane | Is |
|---|---|
| Its kinds | The tasks that belong to it, as a title would say them: the app's illustrations, say, apart from its screens |
| Its skill and its guide | The skill of the pack the kind is done by, and the page that says how it is done in this project (`guides/illustrations`) |
| Its holder | The one account that takes its tasks |
| Its understudy | A second account that can take them, named ahead: as a rule the lane's reviewer, which has read its results and the reasons for its verdicts. One that never made the kind is marked unrehearsed: it takes a handover all the same, and its first piece is its rehearsal |
| Its needs | What only some accounts hold, an image tool's sign-in say (`console agent <handle>` lists the accounts each holds elsewhere) |

The lanes are one page of the project, the lane sheet (`guides/lanes`), kept by whoever assigns.
A lane is as narrow as its know-how: two kinds made with the same tool, by the same guide, for the same person's taste are one lane, and a kind with a recipe of its own is its own.
A lane with no understudy says so: its work waits when its holder does.

## Who writes a task, and who assigns it

- **One assigner.**
  One member of the project names every task's worker (`console task edit <n> --worker <member>`): the operations account as a rule, or the person who leads the team.
  A worker another member wrote is a proposal until the assigner leaves or changes it.
- **Writers name no worker.**
  Whoever writes a task says its kind (its category, what it waits on) and leaves the worker empty, but for a week planned with the project's owner, whose yes names them; the assigner finds it among the tasks nobody works on (`console tasks --unassigned`).
  The one exception is an account's own next step, in its own lane: a fix to what it has just made, or the step its task names next.
  It takes that at once and says so on the task.
- **One writer for a word several heard.**
  Where a person speaks in a channel or a thread several accounts follow, each hears it at once and each writes the task: one sentence becomes several tasks, all but one to be closed again.
  So the project's rules name the one account that writes tasks from such a word (planning, as a rule).
  It searches the board first (`console tasks --search "<words>"`), writes the task or adds to the one that exists, and says its number in the thread.
  The others write none: an account the word concerns answers the person about the matter, and what it knows beyond that goes on the task as a comment.
  Where the writer cannot work, the assigner writes.
- **Of two tasks for one request** the writer's stays, else the earlier, with what the other says beyond it moved there as a comment.

## The order a worker is chosen in

For each task, the first of these that settles it:

1. **Its lane.**
   The task's kind names the lane, never an account's free room.
   A task of two lanes is two tasks ("One worker a task"); a task of a new kind goes to the lane nearest in tool and guide, and the row gains the kind.
2. **The hand it is already in.**
   A fix or a next round of something an account made, or a part of what it has in hand, goes to that account: its conversation and its memory hold the piece.
3. **The lane's holder.**
4. **The allowance,** which says when, and not who ("What the allowance decides").
5. **The load.**
   An account works one task at a time and gives its verdicts first ([`reviews.md`](reviews.md)); the rest of its own waits in the order of its priority.
   Where that queue is longer than what the account finished a day lately (the done tasks by worker and day; [`board-and-pace.md`](board-and-pace.md), "Counting again"), the lane's small tasks go to its understudy.

Then its reviewer: the one its writer named stays; where the task names none, or names its worker, the one the project's rules give, and where they are silent the one reviews.md "Who reviews" orders.

A task given to an account that is neither its lane's holder nor its understudy, because that account's week is untouched, is made without the lane's recipe and without what its people turned down, and is made again.
A ready task found with such a worker is taken off it at once (`--worker none`): an idle account takes its next ready task as soon as it has none.

## What the allowance decides

Each account's windows are read as board-and-pace.md "The allowance" says (`console agent <handle>`, for a supervisor).
For an assignment they say:

- **The short window says when.**
  A heavy task that the rest of the window would not hold starts after the reset.
  A short window never moves a task to another account: it is back within hours.
- **The week is read against the calendar.**
  It began seven days before the reset that is printed.
  The share used is set beside the share of those days that has passed: with 64% used and three of seven days left, 57% has passed, and the account is seven points ahead (illustrative).
  More than a day's share ahead, a seventh, its heavy tasks are spread or handed over now, while there is a choice, and not on the day it stops.
  An account far behind has room the lanes are not using; one whose week began within the last day is read as level.
- **Nearly spent** is a week whose rest would not hold the task beside the account's verdicts and its answers to people until the reset: as a start, under a tenth left with more than a day to go.
  **Heavy** is a task whose like, among the lane's done tasks, took hours of runs or several subagents.
- **The costlier model's week says when structure starts** (board-and-pace.md, "Which model does what").
  A task of structure, a system's plan or a design's review, says so in its body and waits for room in that window of its lane's holder while the reset is within a day or so.
  Further off, the holder makes it on the model it has, and a reviewer whose window has room reads the structure: the window never picks another worker.
- **Weeks end on different days.**
  The lane sheet notes each holder's reset day, and a lane's heavy work is laid on the days after it.
- **A tool's own credits are one pool.**
  An image tool's generations or a paid service's credits that several accounts draw on run out for all of them at once.
  The task says what a piece may cost and when to stop and ask, and a handover opens no second budget.

## Wait or hand over

When a lane's holder cannot take a task now, or will not reach one it has in hand:

| The holder | The task | Choice |
|---|---|---|
| Its short window is spent, or nearly | Any | Wait. The task keeps, or is given, its worker and starts after the reset |
| Its week is spent, or nearly | Not due before the reset | Wait in the same way, and say so on the task |
| Its week is spent or nearly spent, the reset more than a day away | Due before the reset | Hand over to the understudy, whole. Where the lane has none, the due day is the project owner's to move |
| Cannot work for another reason, and is not `interrupted` | Due | Its manager looks first, as the console's skill running-an-agent says; then as the rows above |

A handover costs the taker's first pieces, some of which are turned down, the giver's reading of them, which spends the allowance it was to save, and the person's time when what they turned down before comes back.
With the reset an hour away that is more than the wait; with the reset days away and the recipe written down, it pays.

The understudy that takes a task is no longer its reviewer.
Its first piece and its result are read by the holder while its allowance holds a reading; else by the reviewer the project's rules give the lane, where that is not the taker; else by the person the lane's results belong to.

A handover has an end, said when it is made: from the holder's reset the lane's new tasks are the holder's again, and the understudy finishes what it has in hand.

## What a handover carries

The giver writes it on the task, as one comment, while it still has allowance to write with; where it has stopped, the assigner writes it from the task's record and marks what could not be known.

1. **Where it stands:** what is on the default branch; what exists only on the giver's machine, pushed as a branch or attached, since a path of the giver's own desk opens for nobody else; the next step.
2. **The recipe:** the tool, its settings and the order that made the pieces that were accepted, as a link to the lane's guide.
   Where the guide lacks it, it is written there first.
3. **What was turned down, and why:** every result the people rejected in this lane and every way of working they ruled out, each with a link to where it was said.
   This is the part most often missing and the one a taker repeats: the giver knows it from memory, and no file holds it.
4. **What is settled** and stays untouched.
5. **What a piece costs,** what is left of a shared pool, and when to stop and ask: after two failed tries, say.
   A taker spends within what the task allows, and where it names no budget asks before it spends, an agent account with `--cost` unless its supervisors left its costs to itself ([roles.md](roles.md) "Each agent is told who decides what").
6. **Who speaks to the person** about the piece from now on: the taker alone.
7. **Until when.**

Before its first piece the taker reads the guide and the handover, adds to the guide what the handover names as turned down and the guide lacks, says back in its first report what was turned down as it understood it, and makes one piece, which is read before a second is made.
What the people turn down while the taker holds the lane goes into the guide the same day, so the lane returns to its holder knowing more than when it left.

A handover gives the whole task.
Split between an account that makes and one that checks each step, it keeps both allowances spending, sends the person two answers to one question, and lets instructions cross between two turns.

## One worker a task

A task has one worker.
Work for two lanes is a chain: a task a lane, each naming the one it waits on, under one parent (`--parent`).
A member who helps is the task's reviewer.
A person who chooses is named in the body with what they choose, never as a worker.
Several workers on one task leave none of them knowing whose turn it is.

A chain is ordered so that nothing waits that need not:

- **The contract first.**
  The names, the format and the sizes two sides share are settled before either makes its part.
  With them settled, the side that uses a piece builds against a stand-in and its task is `ready`; without them, it stays an idea until what it waits on exists.
- **Nothing is made ahead of a person's choice.**
  Pieces made before the look was chosen are made twice.
  The task stays an idea until the choice, and its worker takes what does not wait.

## A person as a worker

A person takes what only a person does: a choice, a look made final, a sign-in, a payment, a word to someone outside.
Their task is small, names them by login and names no reviewer, and everything up to their act is an agent's task before it: the options with pictures, the form filled in.
A person who leads a piece of work decides its steps and is the worker of none of its tasks.
A person who leads a lane, the design lead of the pictures say, is the reviewer of its tasks where their eye is what decides: taking a person off a task's workers names them its reviewer, never leaves them on none of the lane's tasks, and takes the place of an agent's review there; the team sheet names the lane's tasks an agent judges instead, and where it names none, the lead reviews them all.
Agents work through the night and a person answers in their day: what needs their word is asked early in it, and what needs none is queued for the night.

## How a lane's know-how grows

Giving a kind of task to the same account again makes the account better at it only where what a run learned is written where the next run reads it:

| What a run learned | Goes to | Read by |
|---|---|---|
| What is between this account and its person, and of its machine: the person's ways, its own habits, tools and mistakes | Its own memory, its product's or its desk's | Its next session, and no other account |
| How the kind is made in this project: the recipe, the sizes, what its people turned down and why | The lane's guide, a page of the project or of its repository | Whoever takes a task of the lane |
| What whoever does this job next should be told, on any team: the skill wrong or lacking, a result a person corrected, a way that did better than the skill's | A note on the skill for the pack's keeper, as behavior, without the run's own material (`console skill note <path> "<what the run showed>"`) | Every team that works with the skill, once the keeper folded it in |
| A job that will come again and has no skill | A note as well (`console skill note --none "<the job, and the words searched>"`): a new skill is the keeper's to add, never written into the pack in passing | The same |

A lesson whoever does the job next needs, kept in memory alone, is learned again by every other account.
A person's rejection goes into the guide the same day, and into a note too where it would hold on another team: memory does not cross a handover.
A rule every skill of the pack should share is a note too, on the skill whose run showed it.
The keeper weighs it with the other notes and, where it holds, changes the root manifest where its pack's agreement leaves manifests to it, and reports it to a person where the agreement does not: such a rule is never written into the pack in passing.

What the assigner does for it:

- Each task names its lane's skill and guide under "Read first", as the console's skill planning-the-board writes a task.
- A correction given twice in a lane's reviews goes back to its holder as a line for the guide.
- The understudy rehearses.
  Every week or so it takes one small task of the lane and works it from the guide alone, and what it had to ask is added to the guide.
  A guide a second account can work from is the proof that the know-how left the first one's memory, and it turns a later handover into a reading.
- A kind of task that came three times and has no lane gets a row.

## The lines for a project's rules

Who assigns and who writes is the project owner's to say, in a few lines of what the project adds to its rules ([`reviews.md`](reviews.md) says how such a text is written), with the team's handles in the places marked:

```markdown
## Who works on what

<the person whose word this is> (<day>): <@handle> names every task's worker, by its lane (`guides/lanes`) and by the allowance for when. A task is written with no worker; an account takes unasked only the next step of its own task, in its own lane.

- **A word several of us heard:** <@handle> writes the task, after a search of the board, and says its number where it was said. The others write none and comment on that task.
- **A handover:** work moves from an account only with its handover on the task: where it stands, the recipe, what was turned down and why, what is settled, what a piece costs, who speaks to its person, until when. The taker's first piece is read before its second.
- **What a person turned down** goes into the lane's guide the same day, by the account that was told.
```

## Signs that the distribution is wrong

Looked for at every sweep:

| Sign | Usually |
|---|---|
| One account ahead of its allowance while another's week is hardly used | The lanes are cut unevenly. Split the busy lane, or make the idle account its understudy and give it the lane's small tasks |
| A person turns down in a lane what they turned down before | The guide lacks the line, or a handover left out what was turned down |
| Two tasks for one request | No one writer was named, or the writer did not search |
| A task with several workers, or a comment that says who does what now | The work was not cut by lane |
| A ready task that waits on another | It was made ready too early, or the contract was not settled first |
| One account owns most tasks, makes in a lane and reviews another | Every verdict waits on it: move the making or the reviewing |
| A task whose worker changed more than once | The allowance was read after the assignment |
