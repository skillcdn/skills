# Leftovers: what was started and forgotten, and getting it ended

What agents leave running on a machine they share, how each kind is found with its owner and its age, what is not a leftover, the words an owner is asked with, and how a thing is ended whole when the word comes.
Read before the leftover list.
The example script's `leftovers` prints the list; the system's page has the commands to read the same by hand, and to end a process.

## What gets left

| Kind | How it is left | What it holds |
|---|---|---|
| A development server | Started for one check and never ended; or ended at its top (a package script, a shell) while the server it started ran on | A port, a few hundred MB, and file watchers that wake on every save |
| A server's children | The tool that started them timed out and ended the parent only; the system gave the children to its first process, and nobody owns them any more | The same, with no session left that would ever end them |
| A browser | One a session's browser tool keeps for as long as the session lives; one a script launched without a window and did not close, with a helper process a tab | The most of any kind: a browser with its helpers held 0.5 to 1.8 GB per account while idle for a day or more (2026-12) |
| A second session | An agent's product started from a session's shell as a sub-agent, or by a job, that outlived its task | A session's own memory, and whatever it started in turn |
| A build, an export, a render | Hung on a prompt nobody sees, or waiting on a lock another one holds | A core or several, for as long as it hangs |
| A simulator, an emulator, a container, a virtual machine | Started by a test and not shut down | Often several GB, under names nobody connects with the test |

Nothing ends a leftover but its owner, a restart, or the keeper on a word: a forgotten development server and a forgotten browser each held their memory for days (seen 2026-12).
On Linux the end of an account's runner ends it too, under the service the console's setup writes: the system kills what the account's sessions left running once its runner is gone (running-an-agent's `references/on-linux.md`; read, not run).

## Finding them

Read the process table once, as a tree: every process with its owner, its parent, how long it has run, its resident memory and its command.
For each account:

1. Mark the runner and the session under it.
   They are the account at work, however long they have run.
   The script knows a runner by the words `console runner` in its command and a session by its program's name, `claude` or `codex`, as both stood on the machine it was written on (2026-12): `--runner` and `--sessions` name others.
2. Under and beside them, find each kind by its command: servers by the words their tools use (the script's list is a beginning: add the tools this team uses with `--servers`), a browser by its main process (its helpers are its tree; `--browsers` names the programs, and one a test tool brings under another name is added there), a session by the product's program name.
3. For each, add up the memory of its whole tree, and say where it hangs: under the live session (it ends when the session does, and may be in use), under a session of a session (a sub-agent), or under nothing (its parent is the system's first process, or the account's own service manager: nobody will end it).
4. Keep what has run for a day or more, to begin with (`--min-hours`), and what hangs under nothing from an hour on (`--orphan-min`, in minutes), once its tree holds memory worth a line (64 MB, to begin with: `--min-mb`).
   Younger, it is as likely work under way: an agent's product starts a long check detached, and that hangs under nothing from its first second (two such trees, seconds and minutes old, were test runs, 2026-12).
   One past the hour may be a long job still, which its owner knows.
5. On a Mac, an account with a graphical login open is read differently: everything that login started has the system's first process as its parent, so nothing of it can be told from what was left behind.
   The script knows such a login by the account's `loginwindow` process, says so in the account's line and lists none of it as under nothing.
   On Linux a desktop's programs keep a parent that lives, and the step is not needed (by its manuals; not seen).
   What such a login holds is one line of the briefing ([reading.md](reading.md)).
6. Read the script's rows by their last words:

| The row says | It is | Then |
|---|---|---|
| `the runner's` | The account's session, at work | Stays |
| `under a session` | A browser or a server in a live session's tree | Judged by its age and whether that account is at work |
| `a session under a session` | A sub-agent, or a product started from a session's shell | A row of the list once it is a day old |
| `outside a session`, `outside a runner` | A browser, a server or a session that something else started: a job, a shell from another machine, a person | A row of the list; a person's own session at a terminal reads so too, and is theirs |
| `no parent left` | Its parent ended and it ran on, or it was started detached | A row of the list from its first hour on |

7. Ports say what a name does not: which process listens where.
   Other accounts' listeners show only to an administrator; a keeper without those rights lists what it sees and says what it could not read.

A command line is never copied into a list or a message: someone may have passed a secret as an argument.
A row names the program, the word it was known by and its options' names, and no value or word after them, which is what the script prints.
Where a secret is seen in a command line, its owner is told to change that secret, and the list says only that.

What the console already does is not done again: each runner tells its own agent once of a process of its account outside its session that passed a day and 64 MiB.
The keeper's list begins where that ends: what hangs inside a session's tree, which the runner does not count; what an owner was told of and left; and the sum across accounts.

## What is not a leftover

- The runner, the session under it, and the helper the runner starts to keep the machine awake.
- The browser of a live session's tool, while that account is at work.
  Idle for days on a machine near its memory line, it is worth a word to its owner all the same: the tool starts another when it next needs one.
- The system's own helpers under an account.
  By the hundred, they mean a graphical login is open, which is a line of the briefing and not a row of this list.
- Whatever the record of what runs names: it runs on purpose.

## Asking the owner

One message an owner, with every row of theirs, by the first of these that the keeper has:

1. Where the keeper supervises the account (`console agent <handle>` ends by saying whether it does): `console agent tell <handle> "<words>" --waits`.
   An agent at rest is not woken by it, and reads it with whatever wakes it next.
2. Else one message to the account by name at the messenger the team talks at, sent as the keeper sends any message there.
   It wakes the account, which is why it carries all its rows at once.
3. Else, and for a person's own processes, a decision addressed to them.
   A decision is raised from a task, and its question is one line of 500 characters at the most, with the rows in its body: `console ask "<one line>" --body "<the words below>" --task <number> --to <login> --option "Ended" --option "It stays"`.
   A keeper with no task for the machine makes one first (`console task new "<title>" --take`), in a project the person is in: the one the look was asked from, else the one the keeper's work on the machine is kept in.

The words:

> On <machine> these of yours have run for long: <what, in a few words> since <day and hour>, holding <size> in <n> processes (top process <pid>); <the next row>.
> End what you no longer use, the whole tree from its top process, or tell me which stays and until when.

Nothing more: not how to end it, which the owner knows, and no deadline the machine does not need.
What was asked of whom, with the day, goes into `notes.md`, and the answer is read at the next look.
A thing that stays is noted with its day and not asked about again before it, and its top process id goes into `record/stays.txt` with that day, so that the alarm leaves it out ([watch.md](watch.md)).

## Ending one, on a word

The keeper ends its own leftovers without asking anyone, once it has seen that none is a job it still waits for, a sub-agent's among them.
Another account's it ends only on that account's word or its manager's, as an administrator, and then:

- By the process id at the top of the tree, read again just before: a name (`pkill`, `killall`, the task manager's "end all") matches every account's processes of that name when an administrator runs it, and a browser or a server of that name is running for someone else.
- The top first, asked to end (the system's ordinary end signal), then the tree read again after a few seconds: children that are still there are ended by their own ids.
  The signal that cannot be refused is for what ignored the ordinary one, since it leaves no chance to write a file out or free a lock.
- Then the reading again: the memory came back, the port is free, nothing of the tree is left.
  The owner is told what was ended and when, and the notes say it.

## So that less is left

What every account on a shared machine is told at its start is in [accounts.md](/operations/docs/agent-team/accounts.md) "Several agents on one machine".
For leftovers it comes to three habits, which the keeper asks for when the same account's rows come back: a server is started for the check that needs it and ended in the same turn; a long command gets a time limit of its own; and what must run for days is given a form that says so.
A runner's job is none: a run is given 600 seconds at the most, and what it started is ended with it.
A server that stays up is a unit of the machine, set up on the word of the machine's person, or an entry of its owner's own scheduler in the form that needs no login, where the system's page has one (on a Mac it is the machine unit), with an entry in the record of what runs (`"by": "machine-unit"` or `"schedule"`) and its line in `stays.txt` ([watch.md](watch.md)).
