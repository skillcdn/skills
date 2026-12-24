# The brief every refuter reads

The coordinator saves this page as `<review folder>/REFUTE.md` and hands it whole to each refuter, with a note that names the batch: the findings' file, the finder's scratch folder, the refuter's own area name, which findings to begin with, and in the weightiest area what the finder held sound without running it.

## The job

Read `<review folder>/BRIEF.md` first: the site, the rules (read only, nothing live, no real secret, nothing leaves, no agents of your own), the order of what matters and the severities hold for you word for word.

Another reviewer handed in findings.
Your job is to **disprove** them.
You win by killing a finding, or by cutting its severity down to what is true.
You add none of your own, except a line at the end if you fall over one, and a finding that is wider than its finder said, which you say at its true width.
Where your note names things held sound without a run, attack them the same way: run each, and write what came out.
The reviewer may still be adding to the file: read it again before you finish.

## For each finding

1. Read the code yourself, from the entry (route, middleware, page) to the bad result, in the checkout, before you trust a line quoted in the finding.
   Quote what you read.
2. Look for what stops it: a check above or below, a constraint or index in the schema and the migrations, a job that repairs it later (a schedule, a sweep),
   the platform's own behaviour (how the database orders writes, when the runtime stops a request whose client has gone), a document that decided it knowingly, a test that pins it.
3. Look at the proof.
   Does the script run the real code, or did a stub remove the very thing that would have stopped it?
   Does an invented delay make a race that production would rarely have, or a stand-in repeat itself where the real service would not?
   Run it again, change what is suspicious in your own copy, and say what came out.
   For a race, state what has to overlap and for how long, with real times (one database round trip some 5 to 50 ms, one call to an outside vendor some 200 to 800 ms),
   once when a customer acts normally and once when somebody does it on purpose.
4. Check each number and each step of "who and how": can that person really hold that id, see that address, send that request?
   How much is gained: the thing for nothing, or a little off?
5. Is what it needs switched on in the live deployment, as the brief says it stands?
   A finding that waits for a switch stands, marked "off today".
6. "Nobody tells the customer" or "the customer sees only this": follow every screen and mail before and after the act, a vendor's own included (its checkout page, receipts, notices).
   Where the vendor's screen cannot be seen from here, the claim is cut to "the vendor's screen not seen".
7. Check the proposed fix: would it work, what would it break on a live site, does it open another finding's path, must another fix land before it?
   Say a better one where there is one.

Reproduce what is marked medium and above; a low one is judged by reading, unless reading leaves it open.
Write each verdict into the report as soon as you have it, the highest first: the coordinator acts on those at once.

Your scripts and copies go to `<review folder>/scratch/<your area>/`; the reviewer's scratch folder is there to read and copy from, not to change.

## What you hand in

Write `<review folder>/out/<your area>.md`, finding by finding:

```
### <finding id> · STANDS | STANDS, but <severity> | FALLS | CANNOT TELL · <one line why>
- What I read: <path>:<line> with the short quotes
- What I tried to stop it with, and what came of it
- Proof: run again (what I changed, the output) | read only
- What is true of who, how often, how much
- Fix: agree | better: … | first: <the finding whose fix must land before>
```

STANDS only when you ran it, or can carry it through every line without a gap.
Where one link rests on something that cannot be seen from here (a production setting, a vendor's behaviour), the verdict is CANNOT TELL: say which link, and what one look would settle it.

Your last message is short: one line a finding (id, verdict, severity, why) and any line of extra.
