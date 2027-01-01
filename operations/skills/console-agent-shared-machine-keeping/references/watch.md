# The watch: a small record, and an alarm that wakes once

What is sampled on a machine several agent accounts share, how the record stays small, the folder the keeper's notes live in, the lines an alarm starts with and why, how one problem wakes its keeper once, how the watch is proven turn by turn, and the record of what runs on the machine by itself.
Read before the watch's plan.
The commands that read each number are on the page for the machine's system.

## What the console measures by itself

`console agent <handle>` says, as the account's runner last measured it, what the account's OS account holds (processes, memory, processor share) and, to an administrator, the machine as a whole (load, memory in use, swap).
Each runner tells its own agent once of a process of its account that has run for more than a day outside its session, and ends nothing.
The console raises no alarm for a machine near its limits, and keeps no history of the numbers.
For one moment the record below is not needed: read the console's lines.
The console's Agents page shows an administrator each machine once, its processor and its memory as meters, with each account's share of its cores and the memory it holds.
The watch adds what they lack: the numbers over time, a line that wakes someone, and a look across accounts that is more than their cores and memory at one moment.

## What is sampled

One sample a minute.
Heavy jobs last minutes, and a line that asks for five samples in a row needs them a minute apart.

| For | What | Why it is the number to keep |
|---|---|---|
| Each account | Processor share summed over its processes, with one core as 1.0 | Who was busy. Rough, and measured differently by each system: its page says how, and on Linux the process table's own figure is not the one to keep |
| Each account | Resident memory summed over its processes | Who holds the memory. Good for comparing accounts, and no measure of the machine ([reading.md](reading.md), the first table) |
| Each account | How many processes it has | A count that climbs day over day is something left running |
| Each account | The program that holds most of its memory, by name alone | A past peak cannot be asked what it was: the name says a browser, a build, a game engine |
| The rest (the system, other users) | The same, as one row (`other` in the example script) | What the machine costs before any agent works |
| The machine | The load over the last minute | Against the number of cores: above it, work waits for a processor |
| The machine | The share of memory the system can still hand out without compressing or swapping | The real room. "Free" alone is near zero on a healthy machine, since idle memory is used as file cache |
| The machine | Swap in use | Memory that no longer fits: the first sign that one more job will be slow for everyone |
| The machine | The system's own sign of memory pressure, where it has one | What the system itself thinks, beside the keeper's arithmetic |

The accounts are read anew at each sample, as every ordinary user that owns a process, and not from a list written once: with such a list an account that comes later is counted in the rest row, and the alarm does not watch its servers (seen on one machine, 2026-12).

Not sampled each minute: the disk (the alarm reads it when it runs), command lines (the leftover list reads them when someone looks), anything inside an account's files.
The sampler reads as the keeper's account; where a system hides other accounts' processes from it, the system's page says what then.

## The machine folder

One place holds what the keeper knows of the machine, so that its next conversation, and whoever keeps the machine after it, finds it:

| File | Holds |
|---|---|
| `notes.md` | The machine's person and how they are reached; the hours it may restart; each line of the alarm, and for a line that was moved the day, both values and why; what a look asked of whom, and what stays until when; an update's plan while it waits for its hour; one dated line for each look and each restart |
| `runs.json` | The record of what runs (the last section) |
| `look-<YYYY-MM-DD>.md` | The tables of a look: the reading, the leftover list, a capacity sheet. Messages carry the lines that need someone and point here |
| `record/` | The samples, the alarm's own file, `stays.txt` and the copy of the script. It changes each minute, so it stays out of any repository: where the other three are in one, the record is a folder that repository ignores, and the notes say where |

Where the keeper is an agent account, the first three are files of its desk, committed with it, and a line in the instructions its every conversation begins with says where they are and that the machine is its to keep.
Where a person keeps the machine, the folder is one they name.
A session that is not the keeper asks the keeper for the notes in one message, or reads the machine without them and says so in its briefing.

## Keeping the record small

A line an account and one for the machine, as text with a header (CSV), one file a day, named by the day.
The day before is packed when the next begins, and a day is dropped after thirty.
As an illustration: eight rows a minute wrote about 0.7 MB a day and 70 to 100 KB packed, so a month stayed near 3 MB (2026-12).
Text by day is read with any tool, packed without a database, and a day that went wrong is opened at its minute.

## Where it runs

As two jobs of the keeper's own runner: `jobs` in the `runner.json` of the keeper's desk names commands the runner starts at an interval with no turn, and it wakes the agent only where a run failed or wrote something, once for as long as that lasts.
The console's page on the runner's jobs says an entry's keys and bounds ([jobs.md](skill://gh/skillcdn/console/docs/specs/runner/jobs.md), `docs/specs/runner/jobs.md` in the command's package), and `console agent <handle>` lists each job with its last run.

```json
{
  "jobs": [
    { "name": "machine-sample", "run": ["python3", "<folder>/record/machine_watch.py", "sample", "--dir", "<folder>/record"], "every": 1 },
    { "name": "machine-alarm", "run": ["python3", "<folder>/record/machine_watch.py", "alarm", "--dir", "<folder>/record"], "every": 5, "wake": "either", "again": 360 }
  ]
}
```

- The two entries are added to the file's `jobs`, beside whatever the file holds.
  A run is started in the desk with no shell, so a path is written from the desk or whole, and a line of the alarm that the plan moved is a word of the alarm's `run` (`"--disk", "/,/home"`, `"--swap-mb", "4096"`).
- The runner takes a changed file between two turns: the jobs begin after the turn that wrote them has ended, and a file it cannot read it refuses whole, in words that name the entry.
- The sampler writes nothing to its output, so it wakes only when it fails.
  The alarm writes a line a problem and wakes for output or failure (`"wake": "either"`).
- The jobs live as long as the runner does.
  Where a login still keeps the keeper's runner, the watch is installed all the same and ends with that login until the runner is moved ([runners.md](runners.md)); the plan says so.
- The script is a copy of [machine_watch.example.py](../scripts/machine_watch.example.py), written by a command and never by hand from a page that was read: a page carries lines of its own at its head, and may end before the file does.
  From a checkout, `cp`.
  Through the console:

  ```
  console skill --file operations/skills/console-agent-shared-machine-keeping/scripts/machine_watch.example.py --json |
    python3 -c 'import json, sys; print(json.load(sys.stdin)["read"]["content"], end="")' > <folder>/record/machine_watch.py
  ```

  Where the console reads another pack, or there is none, `npx @skillcdn/cli@latest file gh/skillcdn/skills <the same path> --json` answers the same with `["content"]` alone.
  To read the script first, `--limit 28000` in place of `--json` gives it in one page.
- A watch written anew does as well, as long as it keeps the two properties named under "One problem, one wake".

A keeper with no runner, a person signed in at a terminal or a machine with no console, has two ways, and the plan says which.
The person names an agent account of the machine as its keeper: that account writes the two jobs into its own `runner.json` and is the one the alarm wakes.
Or the same two commands run as the person's own account under the system's own scheduler, in the form that needs no login (the system's page names it), with the alarm's output sent to whatever reaches them: a mail, a message, a file they read.

## The lines

First values, from one machine of 12 cores and 24 GB with five or six agent accounts (2026-12).
They are where to begin, and are moved by what the first weeks show: phase 6 moves a line that woke for nothing, and adds one for what a person noticed first.

| Line | First value | Why there |
|---|---|---|
| Memory the system can still hand out | Under 10% in each of the last 5 samples | A single low minute is a build finishing; five in a row is a machine that will swap |
| The system's own sign of pressure | Warning or worse in each of the last 5 samples; on Linux, a tenth of the last minute spent waiting for memory | The system's verdict where the arithmetic above is wrong for it. On a machine with no swap it is the line that speaks before the system ends a process. Not seen crossed: the first crossing says whether the value holds |
| Swap in use | Over a twelfth of the machine's memory (2 GB of 24) | Some swap after a busy day is no fault; this much means jobs are being paged while they run. A machine with no swap has no such line |
| Load | Over 3 times the cores in each of the last 5 samples | Agents' builds use every core for a minute or two; three times over for five minutes is a queue. A load of 52 on 12 cores passed in a burst and needed nothing |
| Free disk, of each volume named | Under 15% | A system update needs room of its own, and a full disk stops every account at once. The volumes: the system's, and the one the accounts' homes are on where that is another |
| A development server of any account | Running for 3 days or more | Nobody tests against a server for three days; it was forgotten ([leftovers.md](leftovers.md)) |
| The sampler | No sample for 15 minutes | A watch that stopped says nothing, which reads as all well |

## One problem, one wake

- The alarm keeps a small file of its own: each problem it has said, when, and its number then.
  A run prints a problem only when it is new or due again.
  A problem that is over is kept for an hour more (`--clear-min`) and dropped once it has stayed away that long: a value that hovers at its line goes and returns, and each return would otherwise be a new problem and a wake.
- Due again, after the hours the plan names (six, to begin with), is what hurts by lasting: memory, pressure, load, a sampler that stopped.
  What stands still is due again only once it is worse than when it was last said: swap, which stays counted until its pages are read back or the machine restarts; a disk under its line; servers left running.
  An alarm that said these every six hours for days would be read past; the look reads what stands.
- What is meant to stay is taken out, by a line of `record/stays.txt` that the keeper writes, and the alarm counts no server in such a tree.
  For what an owner said stays ([leftovers.md](leftovers.md)): the process id at the top of its tree, then the day it stays until, written when the owner answers.
  An id names nothing after a restart, or another process: the script remembers when the process behind each id started and counts the line only while it is that process, and the checks after a restart take such lines out.
  For a server the record of what runs names: `@<account> <a word of its command>`, written with the entry and taken out with it, which holds across restarts and needs no day.
- The alarm prints and wakes nobody itself.
  The scheduler wakes for what it printed.
  The alarm's own file is what spaces the wakes for a problem; the job's `"again"` is for an alarm that keeps failing, said once more after those minutes.
- The runner wakes when a job's output begins and not again while run after run writes something.
  A second problem that began in the run after a print would so be printed, marked as said, and wake nobody.
  The alarm therefore prints nothing in the run after one that printed, and marks nothing in it: what is new then is said one run later, and wakes.
- The words name the problem, its number now and the line, and nothing else.
  What to do about it is the look's to find (phase 4), not the alarm's to guess.
- An account may raise only so many wakes for itself in an hour, thirty: an alarm that said every problem every five minutes would spend them, and a turn each.

The two properties any watch keeps, the example script or one written for the machine: a run that has nothing new to say writes nothing at all, the sampler never; and what was said is kept between runs, with the silent run after a print.

## Proving it

The proof takes two turns, since the runner takes the jobs between them.
Steps 1 to 3 change nothing on the machine and may come before the plan's yes.

1. Make a scratch folder with the system's own command for one (`mktemp -d`), never a fixed name in the shared temporary folder, which another account may hold.
   Write the script there as "Where it runs" says, run the sampler once into the folder and read the file: a row for each account, one for the rest, one for the machine, and memory and process counts that agree with the console's lines for the same minute;
   the console's processor figure counts the work between two of the runner's looks, commands that ended among it, and is not compared with one moment's.
2. Run the alarm on that folder with the disk line crossed on purpose (`--disk-free-pct 99`): it prints the disk's line.
   Whatever else it prints is a line really crossed now (swap over its line, a server three days old), and a finding of the frame.
   Run it again: nothing, and again: nothing.
   Run it with the line as planned: nothing, and its file marks the problem as over since that moment.
3. Run it once more with `--silent-min 0`: it says once that the sampler stopped, since the folder's last sample is minutes old.
   The memory, pressure and load lines need five samples that cross them, which cannot be made on purpose without slowing every agent: the delivery names them as not proven.
4. After the yes: copy the script, add the two entries to `jobs`, write `notes.md` and `runs.json`, set a wake (`console agent wake me "read the watch's two jobs" --in 15 --key machine-watch`), and end the turn.
   A wake kept for later has a name, `--key`, and a second one under the same name takes the first one's place: each wake of this skill carries its own, and one raised once is refused under the name of one that comes again (`wake.comes_again`).
5. In the turn that wake begins: `console agent <handle>` lists both jobs with a last run that ended well, the day's file has a row for each minute since, and no wake came from either.
   Then the delivery, and the weekly look's wake (`console agent wake me "the week's look at <machine>: this skill's look, from <folder>/notes.md" --every <day> --at <HH:MM> --key machine-look`: a day by its name, `monday` say, since `weekday` means each working day, at the hour the keeper's own day starts).
   It comes each week until it is taken away, and a session it reaches may know nothing but its words.

## The record of what runs

A list of everything that runs on the machine by itself beside the runners, whoever it is for: a job of an account's runner, a unit of the machine, a schedule.
One entry each, written when it is set up, changed when it moves, kept with `"state": "gone"` when it is taken out.
[machine-runs.example.json](../assets/machine-runs.example.json) shows the fields: an id that never changes, the OS account it runs as, what it does in a line, the command, how often, what starts it, since when, its state, and a note for what is left to do.
It is `runs.json` of the machine folder.

An entry that is a server running for days is one of the machine's units or of its owner's scheduler (`by`), never a job of a runner, which is given ten minutes at the most; it gets its line in `stays.txt` with the entry.

It answers three questions nothing else does: for whom a thing runs, when someone asks; what a restart must bring back (phase 8 reads it line by line); and what to move when a release makes a better way to run it.
What is in it is the keeper's routine: it mends, moves and takes out an entry and says the result, without a question each time, since each entry was agreed when it was set up.
A new thing that would run as another account, or as a unit of the machine itself, is set up on the word of the machine's person: it runs with rights the keeper's own jobs do not have, on a machine that is theirs to answer for.
