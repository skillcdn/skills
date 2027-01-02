# Counting, proving, launching, changing

What phases 2, 6, 7 and 8 use.

## The count

One line for each number of [durable-objects.md](/engineering/docs/cloudflare/durable-objects.md) "The numbers to read before a launch", for a day with V visits and T texts, answers of P pieces:

| Number | Count |
|---|---|
| Worker requests | V page loads + V sockets and reconnects + the health checks; files past the Worker are none |
| Object requests | V joins + T x (P calls with a piece + about 7 calls between the objects + 2 or 3 alarms) + incoming messages (the ask, P + 2 from the helper) at their ratio |
| Object duration | For the room and for the line, the seconds in which an answer runs, each times the memory size of the pricing page. The ten quiet seconds before a sleep are not billed (checked 2027-01) |
| Rows written | T x about 15 (the item's changes of state, each with its alarm; counted in the room this skill was tried on) |
| KV writes | T x 2, where the texts are in KV; deletes T x 2 (when the item leaves, and once more before its row goes) |
| The model | T calls of a prompt with its facts and a short answer, at the price of the day |

V, where only "at once" is known: visitors at once x hours open x 60 / the minutes one stays.

Then the same at ten times.

How long the last one waits: `WAITING` x seconds of one answer / answers at a time.
With 50 waiting, 10 seconds and 2 at a time that is over four minutes: raise the width as far as the model's own limits let it, and lower `WAITING` until the last one waits less than three.
The health check's limit for the oldest waiting text stands above that number, or a full evening wakes a person for nothing.

Three things decide the result: whether the object sleeps, whether pieces are sentences, whether files go past the Worker.
What a visitor sees when a number runs out is written beside it, and the page is built to say it ("the room rests until tomorrow"), since a refused socket says nothing.

## The proof

Against `npx wrangler dev`, with two clients that each keep what they received, and the stand-in helper as its own process.
[proof.example.mjs](../scripts/proof.example.mjs) runs all of it in about two and a half minutes, and with `ROOM_URL` the lines that stop nothing, in the test room of a room that runs.

| Do | Must hold |
|---|---|
| A asks; B watches | Both hold the same item and the same pieces in the same order; B had nothing before the first piece |
| C joins in the middle of an answer | C ends with the same text as B |
| A text with `slow`, one with `pause`: the model is silent for 15 seconds before its first sentence, and after it | Both answers arrive whole; their `try` is 1 |
| Nobody does anything for 15 seconds, then A asks | The object slept (its `boot` in the next `room` is another) and both are still connected and get the answer |
| The server is stopped in the middle of an answer and started on the same storage | The page reconnects by itself; the answer comes whole, as the next `try`; the item is on the wall once |
| The server is stopped right after `ask` | The browser sends it again; it is answered once |
| The helper is killed in the middle of an answer, seat `b` running | `b` answers it from the beginning |
| A new helper on the same seat in the middle of an answer | The running answer ends unbroken, the next text goes to the new one, the old one has exited |
| The helper gets `SIGTERM` in the middle of an answer | The answer ends unbroken, the next text waits for the restarted one, the exit code is 75 |
| A helper of another shape alone | It gets nothing; the writer waits; `/health` says so |
| The same `ask` sent twice at once | One item |
| 40 texts from one browser at once | One is taken, two get `one`, the rest `slow`, B sees nothing of it |
| The words of the card; a phone number | The card to A alone and no trace in the storage; the number hidden in A's `took` already |
| `take` by A; three reports, with `VENUE` at 1 since one machine has one address | `gone` at B; the text no longer in the storage or KV |

- Each text of the proof comes from a browser number of its own, or the flood guard answers some of them and the proof fails now and then.
- The server's storage is the folder `--persist-to` names: after the server has stopped, search it (`grep -ra`) for made-up words that were in the texts.
  Digits alone are found by chance in the ids of the server's own trace store.
- Every server and helper is started on a free port in a process group of its own, whose id is kept, and stopped by it, also when the proof itself is interrupted.

## The test room

`test` is a second name in the list of rooms, at `/?room=test`, with the same code and the same helper.

- It writes nothing outside its own object: its texts in a table of its own storage, no KV, no notice to anybody, nothing to a third party.
  A day of tests would otherwise use up the writes of the real room.
- It has a small day of its own (50 texts), since anybody who finds it uses the model.
- It carries `noindex` and says what it is on the page.
- The line serves the real room first.
- It is where the proof runs against the live site, with the stand-in connected, and where a new model or prompt is tried.

## Deploying

One command of the project (`npm run ship`), in this order, stopping at the first that fails:

1. The tree is clean and is what the main branch of the git host has; a deploy from a changed tree puts something live that nobody can look up.
2. The type check and every test, with `SHIP=1`, which also holds that the card names its helpline.
3. The deploy.
4. `/health` until every object says the new version.
5. When `SHAPE` rose: the helper's swap, now and not earlier.

## A change goes live

| The change | Takes |
|---|---|
| The page alone | A deploy; open pages reload by `ver` the next time they join |
| The room's code | A deploy; the object changes at its next sleep or at `max_delay`, and sockets may be cut: an answer that runs starts again |
| The rows | The constructor brings the tables forward by the number in `meta`; the last version must still be able to read them, since a rollback is a deploy too |
| The messages to the helper | `SHAPE` up, the Worker first, then the swap |
| The helper, the prompt, the model | The swap alone; no deploy |

Right after a deploy the line has no helper for a moment.
The page is told "not there" only after 40 seconds without one: a state that is not known yet is not a bad one.

## Health

`GET /health` answers 200 or 503 with the seats connected (`seats`, and `other` for those of another shape), the seconds without a helper (`away`), the seconds the oldest text waits (`oldest`), the texts missed in the last hour (`missed`), the day's count, `open`, and the version of each object.
No text, no id, no count of visitors.
It is 503 with no helper for two minutes, a text that waits longer than three, or three missed in an hour; the time without a helper runs from the moment its socket closed, or, after a reset, which tells nobody, from the first look that found none.
A closed room is healthy, and so is one whose day is used up.

Something outside asks it every five minutes and wakes the person named at the opening after two failures in a row: another machine of the user's, a scheduled workflow at the git host, or an uptime service, for which the user makes the account.
A check on the helper's own machine is silent in the one case that matters most, when that machine is off.

## RUN.md

In the project, a page: the address and the test room; where the helper runs, as which service, and where its key is; how to ship; how to swap; how to close the writing and remove an item, with the command; what the health check says and who is woken; the count and the number that runs out first; what is kept, where and how long; what was proved on which day.
