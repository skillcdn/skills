# Reading the machine: now, over a week, and how many agents fit

How the numbers of a shared machine are read at one moment and over the record's days, what is worth saying of them, and how the room for one more agent is worked out. Read before the reading. The commands are on the page for the machine's system; the example script's `report --dir <record>` prints the week's table from the record. It reads the columns its own `sample` writes, and names them where it finds none: a record another sampler wrote is read with that sampler's report, or from a copy brought to those columns.

## What each number can and cannot say

| Number | Reads as | Its limit |
|---|---|---|
| Memory the system can still hand out, as a share | The room left. Near the alarm's line for minutes: the next heavy job swaps | Systems count it differently, and two tools on one system may differ by a factor of two: keep to one measure, the record's |
| Swap in use | Zero or small and steady: fine. Growing through a day: memory no longer fits | Swap that was written stays counted after the pressure is over, until its pages are read back or the machine restarts |
| The system's sign of pressure | The system's own verdict at that moment | A moment, not a history |
| Load against cores | Under the cores: nothing waits. A few times over for a minute or two: a build. Over for many minutes: a queue | Counts what waits on the disk too, on some systems |
| An account's resident memory, summed | Who holds the memory, and who to ask | Counts a shared page once for every process that has it, and leaves out what the kernel holds and what was compressed or swapped. So the accounts' sum is over what the machine has taken while there is room, and under it when memory is tight: on 24 GB, 2.6 to 3.6 GB over with 10 to 14 taken, 1 to 2.5 GB under with 18 to 22 (medians of one week, 2026-12). Compare accounts with each other; how much room there is, only the machine's own line says |
| An account's processor share | Who was busy in that minute | Rough, and each system measures it its own way (its page). Where the record's cells are empty, the load is the only reading of how busy the machine was |
| An account's process count | A count that only climbs is something left running | The system's helpers for a graphical login count too, by the hundred |

## Reading it now

A keeper with a watch first sets the wake for the next look, a week on (`--key machine-look`, as [watch.md](watch.md) "Proving it" has it): set at the start, it holds when a restart or a usage limit cuts this look. A look with no watch sets none.

1. The machine's line first: room, swap, pressure, load against cores, free disk of each volume.
2. Then the accounts, largest first. For the top one or two, what the memory is: the account's processes read as a tree, largest tree first (the system's page has the command), which says a browser, a build, a second session.
3. Then who is logged in at the screen. A graphical login nobody uses is the cheapest memory to get back; what one costs is on the system's page. An account opens one for a step that needs a window, and it may have stayed open since. Whether it is still needed is asked of the machine's person, as a line of the briefing: "<account> is logged in at the screen of <machine> since <when> and holds <size>. Log it out there if nothing needs it; I change nothing of it."
4. Then the rest row. One that has grown is a person at work on the machine, or processes of the system itself.
5. On an alarm: the line that was crossed, the minute it began (the record), and which account's row rose in that minute, with the program it names. Two accounts rising together is the usual cause, and neither did anything wrong.

Where every line holds and nothing more was asked, the reading is these few numbers, and the look goes on to the leftovers.

## With no record

A look at a machine nobody watches yet reads one moment, and says so in its first line:

- The machine's line and each account's share now, beside the console's own lines for the same (`console agent <handle>`). How long the machine is up and how much swap is counted since then: swap is the one trace of an earlier squeeze that a moment shows.
- "How many fit" is answered as a first reading: the room now, what each account holds now, and what kind of work each does, asked where it is not known. It says plainly that no peak is known, and that an account's heaviest job can be several times its weight at rest (the kinds under "How many agents fit" are an illustration). A heavy job that can be run once is weighed as that section's last paragraph says.
- The briefing offers the watch in one line, since a week of record is what answers the question, and sets up nothing that was not asked for. That holds for the machine folder too: a look with none writes no notes and no file of its own. Its tables are part of the answer, beside the message as a file where they are long, and what it asked of whom is said in the briefing.

## Reading a week

A week is the last seven whole days and today so far, which `report` takes where no day is named after it (`YYYY-MM-DD` each). From those days, by the report or any tool that reads the files:

- Each account's mean and peak of memory and of processor share. The mean says what the account costs when it is idle or at light work; the peak, what its heaviest job needs.
- The machine's worst minutes: the lowest room and when, the highest swap and when, the highest load and when. Open that day's file at that minute and read which accounts were high together, and with which program.
- Logins at the screen that are over by now. An account's process count jumps when one opens or ends, on a Mac by hundreds (the report's peak of it says in whose rows to look), and its memory before and after the jump is what the login costs. The system's own log of logins dates them, and can name one that was none: the record settles it.
- How many samples were under the memory line and over the cores. A handful in a week is bursts; hours are a machine that is too small for what runs on it.
- The load by hour of the day, which says when the machine is quiet: the hours an update's restart is planned for. The report prints it, with the three quietest hours.
- Gaps: the report counts the minutes with no sample and names the longest stretches. A gap is the machine off, asleep or restarting, or the sampler stopped; each is matched to a restart the system's own log shows, or it is a finding.
- The record of what runs on its own, each entry against the system: still there, still needed, still the best way to run it.

The week came near a line when its lowest room was under one and a half times the memory line, its highest swap over two thirds of the swap line, its load over two thirds of the load line for five samples running, or the pressure sign at its line for as long. The report says which in a line of its own; a line the plan moved is given to it by the alarm's own word (`--swap-mb 4096`). That is when a capacity sheet is written without being asked for, and when an owner's silence about a leftover goes to a manager.

## What is worth saying

| What the reading shows | Said? |
|---|---|
| Every line held, nothing left running, nothing waits | Nothing, or one line to a person who asked |
| A line crossed for a burst and over by itself, once | Nothing. Twice or more in the week: the hours, and which jobs met |
| Memory near its line for hours, or swap growing day over day | Yes: who holds it, what could end, and the capacity sheet |
| A leftover | To its owner, as the leftover list has it; to a person only when it stays and the machine is short |
| An update that waits, a runner a login keeps, a login at the screen nobody uses, a disk under its line | Yes, each with who does what |
| A gap in the record nobody can explain | Yes |
| The same table as last week, with nothing to do | No. A weekly report that says all is well teaches its reader to stop reading |

Each line says what should be done and by whom, with the number that shows it. The tables themselves go into the machine folder as `look-<YYYY-MM-DD>.md`, and the message says where; with nobody in chat, the lines are one comment on the task the look was taken for, or one message to the machine's person where there is no task.

## How many agents fit

The answer is a sheet, not a number: it depends on what the agents do.

1. **Find what runs out first.** As an illustration (five accounts on 12 cores and 24 GB, a week of record, 2026-12): the processors averaged one to one and a half cores with bursts to all twelve for minutes, while memory peaked at four fifths of the machine with swap beginning. Memory ran out first, by far. A burst on the processors makes everyone slow for a minute; memory that does not fit makes everyone slow until something ends.
2. **Weigh each account from the record**, a week at least: its mean and its peak. A sheet from fewer days is delivered as a first reading, with the day it is read again. Sort them into kinds by what they do, not by who they are: the record names the program at each peak, and what the account was at is asked of it where that does not say, one message an account. In the same week: an account that plans, writes and reviews held 1 to 2.5 GB, with peaks of 4 to 5 on a day it built or drove a browser; one that drives a browser all day, builds, exports from a game engine, renders video, generates images or starts sub-agents held 6 to 10 GB at work and peaked near 14.
3. **Start from the machine's own worst minute, not from a sum of accounts,** which is off by gigabytes either way (the first table). It is the lowest room of the record since the accounts, and the logins at the screen, became what they are now; the system's cost and the peaks that did meet are in it. What it leaves above the alarm's memory line is what there is to give: a lowest room of 28% over a line of 10% leaves 18% of the machine, 4.3 GB of 24.
4. **Put the question into that minute.** One more account fits where what is left takes its mean, and with room to spare where it takes its peak too, since the heaviest jobs meet some day. For another mix, take out an account's size in that minute and put in the mean or the peak of the other kind. The further a mix is from the one measured, the rougher the answer, and the sheet says so.
5. **Write the sheet:** how many fit of this mix, how many if all were light, how many if all were heavy, and whether one more of a named kind fits. For that machine: the mix of two heavy and three light fit, with room for one more light account; all heavy, about three; all light, about eight.
6. **Say what the sheet cannot show:** a kind of job nobody ran that week is not in it; a model, a product or a browser version changes an account's weight overnight.

What moves the answer most, in the order it is cheapest to change: a graphical login left open; browsers kept open by sessions that are not using them (a browser with its helpers held 0.5 to 1.8 GB per account for a day or two while idle, 2026-12); leftovers; two heavy jobs that could have run one after the other; and only then more memory or another machine.

To weigh one heavy job without waiting a week: run it once as it is really run, with the sampler pointed at a scratch folder and started every few seconds for that while, and read its peak. Loading the machine on purpose to find its limit slows every agent that is working and shows nothing the record will not.
