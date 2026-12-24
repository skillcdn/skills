# The report: what the owner decides from

Read before phase 6.
What is decided (parts 1 to 3) stands on the first screen; the rest may take a second page.
The reader is the owner, often no programmer: every line says what happens to a customer or to the business, in the owner's language, and names no file, function or table.
It is read from the top down, and whoever stops after any part has decided rightly so far.

## Its parts, in this order

1. **At a glance.**
   Whether anything must be stopped tonight, first: "nothing" is said as plainly as a hole.
   Then the count in one line: by severity as found and as it stands after refuting, how many fell, how many were known already.
2. **What already moves.**
   What was told at once during the review, who was asked what, where each stands.
3. **The order.**
   The fixes in bundles, so that permission is asked a few times and not once a finding: what goes together because it touches the same code or needs the same test.
   Each bundle with its days of work, said as an estimate and from what (the lines to change, the tests to write, who does it), a date it must meet where one is near (an end of a price, a year's turn, a campaign), and "this before that" where one fix opens another's path or leans on it.
4. **The full list.**
   One table a site: severity, what happens to a customer or the business, the direction of the fix, and whether it was known: new, known before, or "the rule was decided, this effect is new".
5. **What one look would settle.**
   Each finding left at CANNOT TELL, with the one setting or screen to look at and who can.
6. **Before it is switched on.**
   What is off in the live deployment and wrong from the day it is on, by the switch.
7. **Checked, and holds.**
   What was examined and found sound, in numbers: how many cases, dates, sizes or runs.
8. **Not looked at.**
   The areas, questions, routes and devices nobody reached, and why: an owner told what was skipped trusts the rest.

A line of the list reads like "Two people who book the last table in the same second both get a confirmation, and one finds it taken", never like the function that lets it happen.

## Before it is handed over

- Every finding of medium and above has its place in the order, or a line that says why it has none (off today, waits for a look, accepted by the owner).
  Go through the list one by one against the order: one review's reader found a medium that the order had lost.
- Every high and critical finding was checked by the coordinator's own hands, and says how.
- No line says a customer is not told unless the vendor's screens and mails were followed.
- Every number under "Checked, and holds" comes from a run that the review folder still holds.
- A count of who met a finding gives numbers and dates, never a name or an address.
- The page holds no way to reproduce an open finding.
  The findings with their steps stay in the review folder and go, each, to whoever fixes it.

## The fixes afterwards

The review changes no code.
On the owner's word each bundle becomes tasks where the team tracks work, titled by what is mended ("the last table is booked once") and never by how the fault is reached; the steps go to the task's worker alone.

Where the repository is public, a fix shows the hole the moment it is pushed, and customers stay open to it until the release is live.
So a fix of what an outsider can use is made in private: on GitHub in the temporary private fork of a draft security advisory, one advisory a bundle and one pull request to the main branch in it, since a second blocks the merge.
No checks run there, so run them locally.
Where the task tracker is public too, the draft advisory is the task until the release is live.
Merge, release and deploy follow each other in one go; the commit, the changelog, the test and the task are titled by what is mended.
Where others run the code too, the advisory is published with the release, so that they know to update.
