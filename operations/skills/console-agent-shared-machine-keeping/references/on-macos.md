# On macOS

The commands for each reading of the skill on a Mac that several agent accounts share, and what macOS does there that nobody would guess: the units that start a runner, the login keychain, the process that draws the screen, prompts nobody sees, and updates, forced or not.
Read only on a Mac.
Seen on macOS 27 on Apple silicon (2026-12); a fact carries that mark unless it says otherwise.
How one account's runner is kept is the console's own page `references/on-a-mac.md` of running-an-agent, which holds over this one.

## Reading the machine

An ordinary account reads all of these but the two marked.

| Reading | Command | How to read it |
|---|---|---|
| System, cores, memory | `sw_vers`; `sysctl -n hw.ncpu hw.memsize` | Memory in bytes |
| Up since, load | `uptime`; `last reboot` | `last reboot` lists each restart and shutdown with its time |
| Sleeps and wakes | `pmset -g log`, by the filter under this table | What tells a gap of the record from a restart |
| Memory the system can still hand out | `vm_stat` | Pages, with the page size in its first line. Free, speculative and file-backed pages together are what can be given without compressing or swapping. `memory_pressure -Q` prints a "free percentage" by another count, always higher, by up to twice (64% beside 30%, 87% beside 59%): keep to one |
| Pressure | `sysctl -n kern.memorystatus_vm_pressure_level` | 1 normal, 2 warning, 4 critical |
| Swap | `sysctl -n vm.swapusage` | `used`; a total of zero means none was needed since the restart |
| Disk | `df -h /` | `/` is the sealed system volume: its used share is small whatever the disk holds (11% beside 74% on the data volume, `/System/Volumes/Data`). Both show the same `Avail`, since they share one container: read free against size |
| Processes | `ps -A -o user=,pid=,ppid=,etime=,rss=,pcpu=,args=` | Every account's, with command lines. `etime` is `[[days-]hours:]minutes:seconds`, `rss` in KiB, `pcpu` a recent average of the process's share of one core, which is the share the record keeps here |
| Listening ports | `lsof -nP -iTCP -sTCP:LISTEN` | One's own. **An administrator** reads every account's with `sudo` |
| Schedules | `crontab -l` | One's own. **An administrator** reads another account's (`sudo crontab -l -u <account>`) |
| Sleep, restart after a power failure | `pmset -g` | `sleep 0` with what prevents it (each runner keeps a `caffeinate`), `autorestart 1` |
| Disk lock at a restart | `fdesetup status` | With FileVault on, a person unlocks the disk at the machine after every restart, before anything runs |
| Device management | `profiles status -type enrollment` | Whether the Mac is enrolled: a service that can then force an update ("Updates") |
| Who is at the screen | `who`; `stat -f %Su /dev/console` | A `console` line is a graphical login; `root` owns `/dev/console` when the Mac waits at its login window. Each account but `root` that owns a `loginwindow` process has a graphical login. That process decides who is there now: `who` still named a login that had ended two days before (2026-12) |
| Who was at the screen | `last console` | Each graphical login with its start and end. It can name one that was none: after an update's restart it showed a login of three days for an account that never had more than 156 processes, where a login made it 400 to 550. It can also end one that is still open, when the screen passes to another account. The record's process count decides |
| Automatic login | `defaults read /Library/Preferences/com.apple.loginwindow autoLoginUser` | The account's name where it is on; an error that the key is not found where it is off |

`pmset -g log` prints tens of thousands of lines, nearly all of them assertions.
What happened stands in the fourth column, and this leaves the sleeps, the wakes and each start of the system (27.3, on a Mac that had not slept: the starts were seen, a sleep's line is taken from published logs):

```
pmset -g log | awk '$4 ~ /^(Sleep|Wake|DarkWake|Start)$/ && $5 != "Requests"'
```

The system's log is read with `/usr/bin/log`, by its whole path: in zsh, `log` alone is a command of the shell's own.

A process is ended by its id: `kill <pid>` asks it to end, `pgrep -P <pid>` lists what it started, and `kill -9 <pid>` is the signal that cannot be refused.
Another account's needs `sudo`.

## What a graphical login costs

An account logged in at the screen runs the system's helpers for a person: indexing, media analysis, the assistant, widgets, sync.
As an illustration, by the example script's `leftovers` on a Mac of 24 GB (resident sizes summed, 2026-12): one account's graphical login, half a day old, held 3.9 GB in some 460 helper processes, while each of five accounts with no graphical login held under 0.1 GB in 10 to 17.

A login at the screen nobody uses is therefore the first thing to give back on a Mac that is short of memory.
It ends by logging out at the screen, which a person does, or with a restart; it takes along whatever was started in it.
Once every runner is a daemon, no account needs one, and automatic login is turned off by the machine's person (System Settings, Users & Groups).

With nobody logged in at the screen, a Mac may be busy for nothing: on one Mac `audiomxd` and `configd` took a core between them on macOS 27.2 and 27.3, by its record in every stretch with no login and in no other (2026-12).
Others report the same in [Apple's forum](https://developer.apple.com/forums/thread/865453), with no answer from Apple when it was read (2026-12).
It shows as a rest row that never falls, and the process table names the two.
Restarting `audiomxd` or the Mac did not end it; a login at the screen did, for more memory than it was worth.
Where the load stays over the cores for it, an administrator, on the yes of the machine's person, moves `audiomxd` to the background class: `sudo taskpolicy -b -p <pid>`.
It then takes as much processor time as before, but at the lowest priority (4, from `ps -o pri`), so that it yields to the agents' work, until it starts anew.
Else it stays, with a dated line in the notes, and is looked at again after the next system update.

## What keeps a runner

- The machine's own units are in `/Library/LaunchDaemons`; a runner the console's setup wrote is `ai.skillcdn.console.runner.<OS account>` there.
  Whatever else is there, or in `/Library/LaunchAgents`, is read against the record of what runs.
  `launchctl print system` lists what is loaded, the units under `services`.
  A label does not say whose a unit is: some of the system's own do not begin `com.apple.` (`com.vix.cron`, `org.cups.cupsd`; `org.h5l.kdc` among the `endpoints`, which are no units).
  Its file does: `launchctl print system/<label>` gives the `path`, which is under `/Library/LaunchDaemons` for what someone added and under `/System/Library` or `/Library/Apple` for the system's own.
- `launchctl print system/<label>` reads one unit without an administrator: `state = running`, the `username` it runs as, the `program`, how many `runs`, the `last exit code`, and where its output goes.
- **The process that draws the screen.**
  The console's page says what a restart of `WindowServer` ends.
  For the keeper it is a matter of load: seen once, the system ended it after forty seconds without an answer, while the load stood near 19 on 12 cores and the system's policy services were at their limit of threads.
  The trace is under `/Library/Logs/DiagnosticReports` and, for the minutes around the gap in the record, in `/usr/bin/log show --start '<YYYY-MM-DD HH:MM:SS>' --end '<YYYY-MM-DD HH:MM:SS>' --predicate 'process == "WindowServer"'`.
- **A token git saved.**
  Apple's own git saves a pushed token into the login keychain by default (`credential.helper=osxkeychain` in the system's configuration), where a runner under a daemon does not find it: one more place a sign-in can be, beside those the console's page names.

## Prompts nobody sees

An account that never logged in at the screen has never answered the system's privacy prompts, and under a daemon nobody can.

- **A browser's first start.**
  Chrome hangs at start in an account with no graphical login, as one main process with no helpers and no processor use: the system's protection of app data waits for an approval at the screen before the browser can make its folder under the account's `Library/Application Support`, even with another profile folder named (Chrome 159).
  `/usr/bin/log show --last 5m --predicate 'processID == <pid>'` shows `AppProtection` lines, one each five seconds.
  Started with `CFFIXED_USER_HOME` set to another folder, the browser makes its folders there and starts at once; `HOME` alone does not do it.
  The console's runner sets it for its own browser tool, and a script that starts a browser itself sets it for that browser alone, since a whole session moved to another home loses its other sign-ins.
  Without it, a person logs in once as the account and opens the browser.
- **The Downloads folder.**
  Listing it hangs in such an account, under `sudo` as well, while `ls -ld` on it answers.
  What a browser downloads goes to a folder with no such guard, in the account's own work folder.
- **A browser that dies at launch.**
  A thing to try, not a rule: one account's browser profile crashed at every start under the daemon while the profile's `Local State` file held a device-management key (`management`, with `enterprise_mdm_mac`), and started with the key removed while no browser ran on that profile.
  The browser writes the key back, so it is removed before each start.
  Two other accounts with the same key started well, and the cause is not known.

## Updates

- **What waits:** `softwareupdate -l`, with no administrator: each update's `Label`, version and size, and `Action: restart` where it restarts the Mac.
- **What installs by itself:** `defaults read /Library/Preferences/com.apple.SoftwareUpdate`.
  `AutomaticallyInstallMacOSUpdates = 0` is system updates off; `CriticalUpdateInstall` and `ConfigDataInstall` are the protective updates and data files, which stay on.
  `FirstOfferDateDictionary` there holds the moment each update was first offered to this Mac, in UTC: how long each has waited.
- **Device management.**
  A software-update setting of the service can require a version by a day and an hour; the Mac then installs and restarts at that hour whatever its own switch says.
  As an illustration: one such setting required every minor update seven days after its release at five in the afternoon, and restarted a shared Mac in working hours.
  Whether one stands shows on the Mac, with no administrator: `grep 'DDM enforced install' /var/log/install.log | tail -n 1` holds the hour and the version (`EnforcedInstallDate`, `VersionString`), and a new line comes about every six hours for as long as it stands.
  A last line older than a day, or none, reads as nothing forced (27.3, one setting seen from its first line to its removal).
  The setting itself is read and changed at the service by its administrator, a person.
  Removing it there takes it off the Mac at once; the service's other profiles stay, the network's among them where the Mac reaches its network by one.
- **Who can install.**
  `dseditgroup -o checkmember -m <account> admin` answers `yes` for an administrator.
  On Apple silicon the download and the install both ask for the password of an administrator who owns the volume.
  `diskutil apfs listUsers /` lists the volume's owners by identifier, `dscl . -read /Users/<account> GeneratedUID` gives an account's, and `sysadminctl -secureTokenStatus <account>` says whether it holds a secure token.
- **The command.**
  The password is kept in the keeper's store under a name the notes say, and read by a helper: a two-line program of the keeper's own, readable by it alone, that prints what `console secret <name>` reads and nothing else, with its path in `SUDO_ASKPASS`.
  Then one line gives the password to `sudo` by the helper and to the installer on its standard input, and it stands in no command's text:

  ```
  "$SUDO_ASKPASS" | sudo -A softwareupdate -i --os-only -R --user <the owner> --stdinpass
  ```

  The line is right as it stands only where the keeper's own account is the owner named in `--user`: one password then serves both.
  Where another administrator owns the volume, `sudo -A` still reads the keeper's by the helper, and standard input carries the owner's, read from the store under its own name (`console secret <its name> | sudo -A softwareupdate ...`).

  The same line with `-d` in place of `-i` and no `-R` downloads and prepares without installing (`Downloaded: <update>`; `softwareupdate -l` goes on listing it).
  It is run in a turn before the hour.
  As an illustration, for an update of 1.6 GB, nobody at the screen (2026-12): the download took four minutes, the install restarted the Mac one minute after its command, and the Mac was up three minutes later; with no download beforehand a quarter of an hour passed before the restart.

  So that the install goes on when its command ends, the line is started in a session of its own, its output in a file.
  `nohup` does not do it in a runner kept by a daemon: it ends with `can't detach from console: No such process`, nothing is started, and sent to the background it says so only in the log.
  This did:

  ```
  python3 -c 'import subprocess,sys; subprocess.Popen(sys.argv[2:], start_new_session=True, stdin=subprocess.DEVNULL, stdout=open(sys.argv[1],"ab"), stderr=subprocess.STDOUT)' <folder>/record/os-install.log sh -c '<the line>'
  ```

  Then `pgrep -x softwareupdate` names a process, or nothing was started.
  The installer's state reads from `tail -n 20 /var/log/install.log`, from `pgrep -x softwareupdate` for whether it still runs (without `-x` it finds two of the system's own that always run), and from `softwareupdate -l` for whether the update still waits.

  Under `sudo`, naming the update by its label (`-i '<label>'`) answered `No such update` though `-l` listed it; `--os-only` installed it (27.3).
- **An open graphical login holds the restart back.**
  With one open, `-i -R` prints `Restarting...` and does not restart: `/var/log/install.log` shows the update queued for a "post-logout install".
  So the plan reads who is at the screen and whether automatic login is on, and takes one of two ways.
  Either the login is ended beforehand, by its person logging out at the screen, and the install is the hour's one restart.
  Or the hour has two: `sudo shutdown -r now` first, which ends every login and, with automatic login off, leaves nobody logged in, then the install in the keeper's turn after it.
  With automatic login on, the first restart logs the same account in again: it is turned off first, by the machine's person.
  The manual names a third, `--restart --force`, for a restart that is always forced.
  It was not tried: whether it carries the install past an open login is not known, and a forced restart ends what is open in that login unsaved, which is for its person to accept.
- **A locked disk.**
  With FileVault on, the person who unlocks it is part of the plan, once for each restart.
  `sudo fdesetup authrestart` restarts once without the unlock; it was not run here, and whether the installer's own restart can use it was not seen.
- **After:** `sw_vers` for the version, `last reboot` for the times, `launchctl print system/<label>` for each runner, `softwareupdate -l` for nothing left, no `loginwindow` process but `root`'s for nobody at the screen.

## The watch without a console

A unit in `/Library/LaunchDaemons` with `UserName` set to the keeper's account and `StartInterval` in seconds runs a command with nobody logged in; an administrator loads it (`sudo launchctl bootstrap system <path>`).
It goes into the record of what runs, with its label.
A server that must stay up for days has the same form on a Mac, with `UserName` its owner's account and `KeepAlive` in place of the interval: an account's own scheduler has no form here that needs no login and was tried, since a launch agent lives in its login and a crontab's `@reboot` line was not run.
