# Runners with nobody logged in

Why every runner on a shared machine is kept by the machine's own service, what such a service lacks that a login has, the order a runner is moved in, how work that needs no turn is scheduled, and what to read first when every agent stopped at once.
Read before the watch's plan, and first of all when the request is that they all stopped.
What keeps a runner on each system, and each command, is the console's own skill running-an-agent with its page for the system (`references/on-a-mac.md`, `on-linux.md`, `on-windows.md` beside its `SKILL.md`); this page adds what keeping several on one machine shows.

## A login is one thing that ends for all

A runner that lives in a login of its OS account ends when that login does.
On a machine nobody sits at, a login ends for reasons no agent chose: someone logs out, the process that draws the screen restarts, the machine restarts and logs nobody in.
On one machine these happen to every account at the same moment: when the process that draws the screen is restarted by the system, every login at the screen ends with it, and the runners those logins kept are gone until a person logs in again as each account, while the runners the machine's own service keeps run on (seen on a Mac under load, 2026-12).

So on a shared machine every runner is started by the machine itself, as the agent's OS account, with nobody logged in, wherever the system has such a service; the page for Windows says what stands in for it there.
Once they are, no account needs a login at the screen, and whatever logs one in by itself is turned off: the machine then waits at its login window after a restart, which also saves what a graphical login costs ([reading.md](reading.md)).

What keeps one is read at the console, from `runner.kept` in `console agent <handle> --json`: `by` names the service, and `login` is `true` where a logout ends the runner and `false` where it outlives every login.
Both are `null` where none of the command's services keeps it, a runner started by hand say, and `kept` is missing where the runner cannot tell: the service manager then says, as the system's page gives it.
The plain output prints `kept by:` only where a login keeps the runner, so a missing line does not tell a service from nothing.

## What a service lacks

A runner under the machine's service has no secret store that a login unlocks, no screen, and the search path of the shell its setup was run in.
Running-an-agent's page for the system says each with its remedy, and each is the account's own to mend.
The keeper needs only how each looks from outside, when an account says something stopped after its move:

| Seen | Read as |
|---|---|
| A tool answers as signed out | Its sign-in was in the login's store: that page, on tools and tokens |
| The product itself is signed out | Its token was not kept before the move: step 1 below |
| A command the account's shell finds is not found under the runner | The unit carries another search path: that page, on the setup run again |
| A program starts, uses no processor and has none of its usual children | It waits at a prompt of the system nobody sees. That page does not have these: this skill's page for the system lists the ones met |

## The move

For each runner a login keeps, in this order.
Running-an-agent's page for the system says each step's command, and what an account's own part is there:

1. **The tokens.**
   The product's, and each tool's, in the account's store at the console.
   The account does this itself, or a person approves where the product asks for one.
2. **The account's part.**
   What its page names: on a Mac, its own command that writes the unit and prints one line for an administrator; on Linux, nothing more, where its setup already wrote the unit and only lingering is missing.
3. **The administrator's part,** taken from the page or from the account's own output, never from a message: on a Mac that line, on Linux lingering turned on for the account.
   The console's page gives it to a person, or to an administrator's shell that is no session of that account, since the step ends the runner that runs it.
   So the keeper takes this part for the other accounts where it administers the machine, and its own runner is moved by the machine's person or another administrator.
4. **The runner read once it has started again:** it is heard from, `runner.kept` names the machine's service with `login` `false`, each tool answers as signed in, and the browser starts.
   That is the runner's own word from its last start: where the move did not start it anew, the service manager says what keeps it until it next starts (the system's page).
5. **What logged accounts in is turned off,** once the last one is moved, by the machine's person: the system's page names it.

One account at a time, the keeper's own last: a fault in the move is then one account's, and the keeper is there to see it.
The watch does not wait for any of this ([watch.md](watch.md) "Where it runs").

An account is told its part in one message, by the first way of [leftovers.md](leftovers.md) "Asking the owner" that the keeper has:

> Your runner on <machine> lives in a login and ends with it.
> I am moving the runners to the machine's own service.
> Your part, as running-an-agent's page for <system> says: your product's token and each tool's in your store, then <the account's step>.
> Tell me when it is done, with what it printed for an administrator.
> Nothing of yours changes until then.

## Work that needs no turn

A check that runs on a schedule is a job of an account's own runner: it needs no login, costs no turn, wakes the account only for a failure or for what it wrote, and ends what a run started.
That end is why a server that must stay up for days is no job: [leftovers.md](leftovers.md) "So that less is left" says what it is instead.
A unit of a login runs only while that account is logged in at the screen, which on a shared machine is never.
A unit of the machine itself is for what has no account to belong to, on the word of the machine's person.
Whichever it is, it gets an entry in the record of what runs ([watch.md](watch.md)).

## When they all stopped

Read in this order; each takes one command, and the first that answers yes is the cause:

1. **The machine restarted.**
   Its last restart is after the agents were last heard from: an update that installed by itself or by a deadline, or the power.
   [updates.md](updates.md) "What restarts the machine by itself".
2. **Every login ended.**
   The machine is up, nobody is logged in at the screen, and the runners that are gone are the ones a login kept.
   The move above.
3. **The machine slept, or lost its network.**
   The record has a gap with no restart; the system's log says which.
4. **The machine is out of something.**
   Memory, disk or processes: the record's last samples before the silence, and the alarm that should have said it.
5. **It is not the machine.**
   Every runner is running and heard from, and the agents wait: accounts on one plan reach its usage limit together (`console agent <handle>` prints each window), or the console or the product's service is away.
   Then nothing here is to be mended, and the briefing says when the limit resets.
   Or every runner is refused at once: the console moved past the versions their command goes with (`client.outdated`).
   A runner that installs its own updates does so on the refusal; one that cannot says so to its agent in an open session, which installs it; and one that installs nothing itself, with no session open, waits for the command installed anew as its account, the way it was installed (`npm install -g @skillcdn/console@<the console's version>`, say).

Then say what happened to whoever asked, from when to when, and what was changed so that the same cause ends less next time.
