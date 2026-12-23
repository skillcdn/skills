# On Windows

The readings of the skill on a Windows machine that several agent accounts share, what keeps a runner there, and how Windows restarts for its updates.
Read only on Windows.
**None of this page was run:** it is written from the system's own documentation and from the console's page for Windows (`references/on-windows.md` of running-an-agent, which holds over this one).
Check a command on the machine before a plan rests on it, and change the sentence it bears on when the machine says otherwise.
The example script does not run on Windows: the keeper writes its sampler and alarm in PowerShell from [watch.md](watch.md), with the readings below.

## What is different here

- **A runner lives in a logon,** as the console's page says: no service of its command outlives one on Windows (console 0.7.4, checked 2026-12).
  Each agent account is therefore logged on for as long as it works: a session at the screen, or one reached from another machine and left disconnected, which runs on.
  The move of [runners.md](runners.md) has no counterpart, and "kept by the machine's own service" in the skill's checks reads here as "its account is logged on".
- **A restart logs everyone off,** and Windows logs on one account by itself at the most.
  After every restart someone logs each other account on again, so a restart costs a person, or a way to log accounts on that the machine's person sets up and answers for.
  This is the main reason to give each agent a machine of its own on Windows ([one-machine-each.md](one-machine-each.md)), or to keep agents on a system whose services need no logon.
- **Every logged-on account carries a desktop.**
  What that costs in memory is read per session, as below, before the capacity sheet is written; it was not measured.
- **The watch lives in a logon too,** as a job of the keeper's runner or a task of its account: it ends when the keeper is logged off, and the plan says so.

## Reading the machine

| Reading | Command | How to read it |
|---|---|---|
| Memory, up since | `Get-CimInstance Win32_OperatingSystem` | `TotalVisibleMemorySize` and `FreePhysicalMemory` in KB, `LastBootUpTime` |
| Memory the system can still hand out | `Get-Counter '\Memory\Available MBytes'` | The number the record keeps |
| The paging file | `Get-Counter '\Paging File(_Total)\% Usage'` | Windows' swap |
| Processors | `Get-Counter '\Processor(_Total)\% Processor Time'`; `Get-Counter '\System\Processor Queue Length'` | Windows keeps no load average: the queue length, against the cores, is the nearest thing |
| Processes with their owners | `Get-Process -IncludeUserName`, from an elevated shell | `WorkingSet64` for memory, `StartTime` for age. Without the elevated shell an account reads its own alone |
| Parents and command lines | `Get-CimInstance Win32_Process` | `ProcessId`, `ParentProcessId`, `CreationDate`, `CommandLine` |
| Who is logged on | `quser` | Each session with its state: active, or disconnected and still running. Those that are over: the log `Microsoft-Windows-TerminalServices-LocalSessionManager/Operational`, event 21 a logon, 23 a logoff, 24 a session left disconnected |
| Disk, and its lock | `Get-Volume`; `manage-bde -status`, elevated | A volume BitLocker protects with the machine's own chip unlocks by itself at a start; one that asks for a PIN needs a person |
| Sleep | `powercfg /a`; `powercfg /requests` | The sleep states the machine has, and what holds it awake now |
| Management | `dsregcmd /status` | Whether the machine is joined to an organization's directory, which can then set when updates install: Settings, Windows Update, Advanced options, Configured update policies lists what is set, and by whom |
| What runs on its own | `Get-ScheduledTask`, `Get-ScheduledTaskInfo <name>`; `Get-Service` | A runner's task is named for its account by the console's setup; the info says its last run and result |
| A scratch folder | `New-Item -ItemType Directory (Join-Path $env:TEMP (New-Guid))` | |

A process is ended by its id: `taskkill /PID <id> /T` asks it and all it started to end, which a program with no window often refuses; `/F` added, or `Stop-Process -Id <id>` for one process, ends it without asking.
Another account's needs an elevated shell.

## The watch without a console

A scheduled task of the keeper's account, repeated each minute.
Like the runner's own task it runs while that account is logged on.
It goes into the record of what runs.

## Updates

- **Windows restarts by itself** for an update, outside the hours set as active (Settings, Windows Update, Advanced options, Active hours).
  Active hours cover part of a day, not all of it, so the setting alone does not keep the restart for the keeper's hour: a policy does (Group Policy, Windows Update: when updates are installed, and no automatic restart while users are logged on), set by whoever administers the machine or the organization's management service.
- **Who can install:** an administrator: `Get-LocalGroupMember Administrators` lists them.
- **Whether a restart waits:** the registry key `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired` is there when one does.
- **Why it restarted:** the System event log.
  Event 1074 names who or what asked for a restart and why; event 41 is a restart nobody asked for.
- **Before and after:** the skill's checks, with one more after: each account is logged on again and its runner's task ran.
  `console agent <handle>` says when each was last heard from.
- **Sleep:** the runner asks the system to stay awake; where the machine sleeps all the same, the console's page names the setting.
