# On Linux

The commands for each reading of the skill on a Linux machine that several agent accounts share, what keeps a runner there, and how its updates restart it.
Read only on Linux.
**None of this page was run:** it is written from each tool's own manual and from the console's page for Linux (`references/on-linux.md` of running-an-agent, which was run on one distribution and holds over this one).
Check a command against the machine's manual before a plan rests on it, and change the sentence it bears on when the machine says otherwise.
The example script's Linux paths were tried on made-up files alone.

## Reading the machine

An ordinary account reads these but where a line says an administrator.

| Reading | Where | How to read it |
|---|---|---|
| Cores, memory | `nproc`; `/proc/meminfo` | `MemTotal` and `MemAvailable`, in kB. `MemAvailable` is the kernel's own estimate of what can be handed out without swapping: the number the record keeps. `MemFree` alone is near zero on a healthy machine |
| Swap | `/proc/meminfo` (`SwapTotal` less `SwapFree`), or `swapon --show` | A machine with no swap at all ends a process when memory runs out (the kernel's out-of-memory killer) in place of slowing down: `journalctl -k` names what it ended. There the pressure line of the alarm is the one that speaks first |
| Pressure | `/proc/pressure/memory`, where the kernel has pressure stall information | `some avg60`: the percent of the last minute in which some task waited for memory. Near zero is well |
| Load | `/proc/loadavg`, `uptime` | Counts tasks waiting on the disk as well as on a processor |
| Up since, each start | `uptime -s`; `journalctl --list-boots`; `last -x reboot` | |
| Sleep | `systemctl status sleep.target`; `journalctl -t systemd-sleep` | Whether sleep is masked, and each suspend and resume: what tells a gap of the record from a restart. `IdleAction` in `logind.conf` says whether the machine suspends when idle |
| Disk | `df -h /` and the volume the accounts' homes are on | Both are named to the alarm where they differ (`--disk /,/home`) |
| Disk lock at a start | `lsblk -o NAME,TYPE,MOUNTPOINT`; `/etc/crypttab` | A `crypt` device under the root volume asks for a passphrase at every start, unless `crypttab` names a key or the machine's own chip for it: then a person is part of every restart |
| Processes | `ps -A -o uid=,pid=,ppid=,etime=,rss=,args=` | The account by its number, since a long name is cut short in the `user` column: `id -nu <uid>` names it. Where `/proc` is mounted with `hidepid`, an ordinary account sees its own processes alone: the sampler then counts nobody else, and the machine's person either lets the keeper's account read them (the mount's `gid`) or has the sampler run as a unit of the machine |
| An account's processor share | `/sys/fs/cgroup/user.slice/user-<uid>.slice/cpu.stat`, `usage_usec`, read twice | `ps` is not the reading here: its `pcpu` is a process's processor time over its whole life, which says nothing of the last minute. The account's control group counts the time all its processes used, the ended ones among them: the difference between two samples, over the seconds between, is the share. The machine's is the same difference of the first line of `/proc/stat`, less idle and waiting. The example script does both, and leaves a sample's cells empty where it has no earlier one |
| An account's memory, counted once | `memory.current` in the same folder, or `systemd-cgtop` | Each account's slice is charged for its pages once, file cache among them: a truer split than resident sizes summed, and worth sampling in their place |
| Listening ports | `ss -ltnp` | The owning process shows for one's own sockets; an administrator sees every account's (`sudo`) |
| Who is logged in | `loginctl list-sessions`; `loginctl show-session <id> -p Type -p Remote` | `Type` is `x11` or `wayland` for a graphical session, `tty` for a shell; `loginctl user-status <account>` prints an account's units and its process tree. Logins that are over: `journalctl -u systemd-logind`, a line for each session opened and removed |
| What runs on its own | `systemctl list-units --type=service --state=running`; `systemctl list-timers --all`; `/etc/crontab`, `/etc/cron.d`; `crontab -l` | The machine's units, timers and schedules, read against the record of what runs. `crontab -l` is one's own; an administrator reads another account's (`sudo crontab -l -u <account>`) and its own units (`sudo systemctl --user --machine=<account>@ list-units`) |

A process is ended by its id: `kill <pid>` asks it to end, `pgrep -P <pid>` lists what it started, and `kill -9 <pid>` is the signal that cannot be refused.
Another account's needs `sudo`.

## What keeps a runner

The console's setup writes a unit of the account's own service manager and asks for lingering, so that the account's manager starts with the machine and outlives its last session; its page says the rest.

- **Lingering, read for each account:** `loginctl show-user <account> -p Linger` answers `Linger=yes`.
  For an account with no session and no lingering it may answer an error in place of `no`; the file `/var/lib/systemd/linger/<account>` is there where lingering is on.
  What lingering decides, and the one command an administrator runs for it, is the console's page: the move of [runners.md](runners.md) is that step here.
- **The account's units and processes:** `systemctl status user@<uid>.service` shows the account's manager and everything under it.
  "Hangs under nothing" has two looks here.
  A parent of 1 is a process a session left behind, unless its control group (`/proc/<pid>/cgroup`) is a unit of the machine (`/system.slice/`), which runs on purpose as that account.
  A parent that is the account's manager is a unit's own first process, or one that something in the unit left behind: of the processes in one unit's control group, the oldest is the unit's own.
  The example script tells them so, tried on made-up files alone.
- **No keyring.**
  A desktop's keyring is unlocked by a graphical login, as a Mac's keychain is: under a lingering service a tool that kept its sign-in there answers as signed out, and gets its token from the account's store as a variable.
- **No screen.**
  A browser runs without a window.
  A step that needs one needs a graphical session or a virtual display; neither was tried.
  A machine with a desktop may log an account in by itself (its display manager's automatic login): that is what step 5 of the move turns off.
- **A limit an account.**
  The service manager can hold one account's slice to a share of the memory (`systemctl set-property user-<uid>.slice MemoryHigh=<size>`), so that one account's heavy job is slowed before the machine swaps.
  Whether to set one, and where, is for the machine's person: it changes what an agent's job may use.
  Not tried.

## The watch without a console

A timer unit of the keeper's own account (`OnCalendar=minutely` with a service unit that runs the sampler), with lingering on for that account, or a line of its crontab, which runs with nobody logged in.
Either goes into the record of what runs.

## Updates

- **What waits, and whether it restarts:** on Debian and Ubuntu, `apt list --upgradable`, which is as old as the package lists: `sudo apt update` reads them anew.
  After an install the file `/var/run/reboot-required` is there when a restart waits, with the packages that asked for it in `/var/run/reboot-required.pkgs`.
  On Fedora and its relatives, `dnf check-update`, and `needs-restarting -r` answers whether a restart is needed.
- **What installs by itself:** `unattended-upgrades` on Debian and Ubuntu, set in `/etc/apt/apt.conf.d/`: `Unattended-Upgrade::Automatic-Reboot` and `Automatic-Reboot-Time` say whether and when it restarts the machine by itself.
  `dnf-automatic` on Fedora, set in `/etc/dnf/automatic.conf`.
  Security fixes that install by themselves with no restart are worth keeping; the restart is the keeper's, in its hour.
  Whether a management service of the organization can force more has no one reading: the machine's person is asked.
- **Services that still run old code** after an install with no restart: `needrestart` lists them.
  A runner among them is restarted by its account, in its own quiet moment: what its sessions left running ends with its runner.
- **Who can install:** an administrator: `id -nG <account>` names the group `sudo` or `wheel`.
- **Restarting:** `sudo systemctl reboot`, which by its manual does not wait for open sessions when an administrator runs it.
  With lingering on, every runner comes back with nobody logged in; with a disk that asks for a passphrase at start, a person is there.
- **After:** `uname -r` and the distribution's version file, `uptime -s`, `loginctl show-user <account> -p State` for each account's manager, and each runner heard from at the console.
