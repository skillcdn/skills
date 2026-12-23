# Updates of the system: when, the checks before the restart, the checks after

What restarts a shared machine by itself, how the keeper chooses the hour for an update, what is checked before the machine goes down and once it is back, and whom to tell.
Read before the update's plan.
The commands, and what each system's installer does that nobody would guess, are on the page for the machine's system.

## What restarts the machine by itself

Three things can restart a machine without the keeper, and the plan says which are on:

| What | Where it is set | What to do about it |
|---|---|---|
| The system's own automatic install | On the machine | Off for installs that restart, where the keeper installs them itself; the small protective updates that install without a restart stay on |
| A deadline from device management, where the machine is enrolled | At the management service, by its administrator, a person: not on the machine, and the machine's own switch does not hold it off | Read whether one stands, where the system's page says how, and ask what it requires and by when: a deadline that falls in working hours restarts the machine and cuts every agent at once (seen 2026-12). Where the keeper installs within the days the organization allows, the person removes the forcing or sets it past those days; every other setting of that service is left alone, since the machine may reach its network by one of them |
| A fault: the power, the kernel, the process that draws the screen | Nowhere | The runners must come back by themselves ([runners.md](runners.md)); the record's gap says how long it took |

## Choosing when

- **Look once a week.**
  A keeper with a watch is brought back by its weekly look, whose frame reads whether something waits ([watch.md](watch.md) "Proving it" sets that wake, and each look sets it again).
  A keeper with no watch sets one of its own and sets it again after each (`console agent wake me "look for a system update" --on <YYYY-MM-DD> --at <HH:MM> --key os-update`).
  A wake kept for later goes by its key, and the next under the same key takes its place, so each wake here has its own.
  Whether something waits is one command, and a week with nothing ends there.
- **Install about once a month,** what was offered since the last time in one restart: a system can offer three updates in a month (seen 2026-12), and each restart ends what every agent has running.
  One comes at the next quiet hour, alone, where the maker's security notes for it name a fault being used against machines, or one these machines are open to and that cannot wait; the plan says which.
  An update that waits is a dated line of the notes, and not a message.
  "Should it be installed?" is answered by the plan itself: what waits, since when, whether anything in it is urgent, and the hour proposed.
- **The hour is the record's quietest,** before the accounts' day begins: the hours of the day with the lowest load over the week, which the example script's `report --dir <record>` prints, read beside each account's day (`console agent <handle>` prints its hours).
  As an illustration, on one machine the quiet ran from two to six in the morning at 0.7 of a core, and the day from nine to ten at night at twice that and more (2026-12).
  With no record yet, the early morning of the organization's time zone, asked once.
- **Not while a turn is under way that someone waits on.**
  Just before, read each account's state at the console and its processor share on the machine.
  The plan says, as the person's own choice, which it is for an account found at work: the install waits an hour, or goes on and the account's conversation takes up again after the restart.
- **One restart where the system allows it.**
  What needs a restart is installed together, and a restart that waits from an earlier install is taken in the same hour.
  Where the system's page says a first restart is needed to end the logins at the screen, both fall in that hour, the plan says two, and each has its own wake after it.

## Before the restart

Each is a line of the plan, with its result:

1. What waits, by its own name and version, how large, and that it restarts the machine.
2. Who installs.
   The keeper administers the machine and has what the installer asks for, each read as the system's page says: on a Mac, an administrator who owns the volume, and that password in the keeper's store under the name the notes say.
   `console secrets` lists the names kept there, each with the day it was set, and no value.
   Where one is missing, the install is the machine's person's at that hour, the keeper makes the checks before and after, and the plan says so.
3. Every runner is kept by the machine's own service.
   One that a login keeps does not come back; it is moved first, or named in the plan as not coming back until someone logs in.
4. The disk's lock.
   Where a person must unlock the disk after a restart, that person is there at that hour, or the system's page has a way to restart once without them.
5. Who is logged in at the screen.
   A graphical login ends with the restart, and on some systems it holds the install back: the system's page says.
   Whoever is logged in is told beforehand: "<machine> restarts for a system update on <day> at <hour>.
   Your login at its screen ends then, with what is open in it; log out before that if you can."
6. Free disk: what the installer itself asks for where it says, else three times the update's size, as a first value.
7. What each account has running that a restart ends: turns, servers, renders.
   Each account's processes are read as a tree, by the system's page; the example script's `leftovers --min-hours 0` lists the sessions, browsers and servers of any age, and what was started detached.
   An account with long work under way is told: "<machine> restarts on <day> at <hour> for a system update and is away about <minutes>.
   What you have running then ends; your conversation takes up again after it."
8. The record of what runs, at hand: it is the list of what must be back.
9. How long the agents are away: from the notes of the last restart, else a quarter to half an hour as a first value (on one system, 2026-12: sixteen minutes with two restarts and no download beforehand; four with the download made beforehand and one restart).

## The plan, kept until its hour

On the yes the plan goes into `notes.md` as it was agreed, with its day and hour, and the keeper sets a wake for that hour (`console agent wake me "install <update> as planned in <folder>/notes.md" --on <YYYY-MM-DD> --at <HH:MM> --key os-install`).
The turn that wake begins reads the plan from the notes and nothing from memory.
"Not now" leaves the plan in the notes with no wake, for the next hour someone names.
A session with no runner has no wake: the person who asked opens a session at that hour, or names an agent account of the machine to do it.

## Installing

As the system's page says.
Three things hold everywhere:

- The administrator's password is read from the keeper's store at that moment, by the helper the command itself asks (an askpass program, or standard input), so that it stands in no command's text, no file that is kept and no transcript.
- The wake for after the restart is set before the command (`console agent wake me "<machine> is back: the checks of <folder>/notes.md" --in <twice the minutes away> --key machine-back`), since the restart cuts the keeper's turn like any other; and the command that restarts is the turn's last, with nothing after it that matters.
- An installer downloads and prepares before it restarts, which can take longer than one command is given, and longer than the wake allows for.
  The download is made beforehand where the system's page has a command for it, so that the hour's command only installs and restarts; and the install is started as the system's page says, so that it goes on when the command that started it ends.
  A wake that fires while the machine is still preparing begins a turn that reads the installer's state, changes nothing and sets the wake again.

## Once it is back

In the turn the keeper's wake begins:

1. The system's version is the new one, and nothing more waits.
2. When it went down and when it came up: the system's own log of restarts, beside the gap in the record.
   The minutes go into the notes, for the next plan.
3. Every runner: its service says it runs, and the console has heard from it since the restart (`console agent <handle>`).
   One that is not back is read at its service's log, and by running-an-agent's page for the system, whose last section is for a machine that is back.
4. Every entry of the record of what runs: there, and ran since.
5. The sampler writes again, and the alarm's job ended well.
   `stays.txt` loses its lines that are process ids, since every id is new: what an owner started again is asked about at the next look.
6. The keeper's own tools answer as signed in, and its browser starts.
   A tool that answers as signed out kept its sign-in where a login unlocks it (runners.md).
7. The machine stands as planned: nobody logged in at the screen where that was the plan, sleep and the restart after a power failure as they were.

Each account looks at its own turn that was cut and at what it had running; that is the account's, and running-an-agent says it.

## Whom to tell, and when

After a restart, or a problem: one line to the machine's person, with what was installed, from when to when the agents were away, and what did not come back.
To the accounts, where one of them lost work or will find something gone.
A week in which nothing waited is told to nobody, and neither is the plan of an install on a standing word: a routine report of nothing is one more message for a person to read.

## When it does not go as planned

| What happened | Then |
|---|---|
| The command ended and the machine did not restart | The system's page: an open login, a password not given, a download not finished. Remove the cause and try once more, in that hour or the next quiet one; then a person |
| The machine is back on the old version | The installer's own log; once more, in that hour or the next quiet one; then a person |
| The machine does not come back | A person at the machine. The keeper's wake never fires, so the plan tells the machine's person the hour beforehand wherever they asked to know, and they are who notices |
| A runner is not heard from | Its service's state and log; running-an-agent's page for the system. The others are delivered |
| The disk waits for its unlock | The person named in line 4 |
