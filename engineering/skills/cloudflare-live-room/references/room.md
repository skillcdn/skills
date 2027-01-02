# The room: parts, rows, messages, order, page

What phase 3 builds.
The names are this page's; a project may use its own, as long as each has one meaning.

`scripts/` holds the code of a room built by this skill, whose every test and proof held on one machine (a question wall for a meetup, 2027-01); the first line of each file says where it goes.
Start from it, or write from this page alone.

| File | Goes to |
|---|---|
| [wrangler](../scripts/wrangler.example.jsonc), [worker](../scripts/worker.example.ts), [room](../scripts/room.example.ts), [line](../scripts/line.example.ts), [texts](../scripts/texts.example.ts), [guards](../scripts/guards.example.ts), [limits](../scripts/limits.example.ts) | The configuration and `src/` |
| [package](../scripts/package.example.json), [tsconfig](../scripts/tsconfig.example.json) | `package.json`, `tsconfig.json` |
| [client](../scripts/client.example.js) | `public/`: what the page knows and how it stays connected, with no DOM in it, so that the page and the tests run the same file |
| [index](../scripts/index.example.html), [app](../scripts/app.example.js), [style](../scripts/app.example.css), [headers](../scripts/headers.example.txt) | `public/`: a plain page to see the room work, replaced by the project's own look and words; `_headers` stays |
| [helper](../scripts/helper.example.mjs), [stand-in](../scripts/stand-in.example.mjs) | `helper/` |
| [rig](../scripts/rig.example.ts), tests of the [room](../scripts/room-test.example.ts), the [line](../scripts/line-test.example.ts), the [guards](../scripts/guards-test.example.ts), the [twins](../scripts/twins-test.example.ts) and the [headers](../scripts/headers-test.example.ts), [proof](../scripts/proof.example.mjs) | `test/` and `proof/` |

To start: the files in their places, `npm install`, a `.dev.vars` outside git with `HELPER_KEY`, `MARK_KEY` and `KEEPER_KEY` (32 random bytes each, `openssl rand -hex 32`), an `icon.svg` in `public/`, `npm run types`.
`npm run check` is the type check and the tests, `npm run proof` the proof, `npm run dev` the server; the helper is `node helper/helper.mjs` with `HELPER_KEY`, `ROOM_URL`, `SEAT` and `ADAPTER` (the file with the real model's `answer`) in its environment.

## The parts

| Part | Does | Keeps |
|---|---|---|
| Worker | Serves the page, checks where a request came from, hands the WebSocket to a room or to the line, answers `/health` | Nothing |
| Room, one object for each name in a list in the code (`main`, `test`) | The rows, the order, the sockets of visitors, everything anybody is shown | Rows and one alarm in its storage; the running answer in a field |
| Line, one object | The helper's socket; gives a free helper the next text and passes its pieces to the room | The running jobs in a field, each with a timer; the count of the day in its storage |
| Helper | Runs the model | Nothing |
| Page | One HTML file, one script, one stylesheet | The visitor's number and their own unanswered texts |

The line is its own object because one helper serves every room, the test room too, and because its traffic stays out of the room.
The queue is not in the line: it is the room's rows, oldest first, and a free helper **pulls** from them.
One truth survives every restart; a queue kept in two places is given twice or lost.

A page shown in a frame of another site names that site in `frame-ancestors`, in the Worker and in `_headers`; without it the frame stays empty.
Every kind of file the page uses is named in `run_worker_first` as one that goes past the Worker.

The Worker, before it hands a socket on: `Upgrade: websocket`, or 426; the `Origin` header's host equal to the address asked for, or 403, also for the `null` a sandboxed frame sends; a room name from the list, or 404; then the request goes to the object.
It adds the visitor's network address (`CF-Connecting-IP`) for the flood counters, over whatever the request said of it, and nothing else about them.

## The rows

```sql
CREATE TABLE IF NOT EXISTS item (id TEXT PRIMARY KEY, n INTEGER, at INTEGER, state TEXT,
  mark TEXT, try INTEGER DEFAULT 0, boot TEXT DEFAULT '', due INTEGER);
CREATE TABLE IF NOT EXISTS report (id TEXT, mark TEXT, PRIMARY KEY (id, mark));
CREATE TABLE IF NOT EXISTS meta (k TEXT PRIMARY KEY, v TEXT);
```

| State | Seen by | Leaves it when | `due`, if nothing else happens |
|---|---|---|---|
| `waiting` | Its writer | A helper pulls it: `given` | 10 minutes: `missed` |
| `given` | Its writer; everybody from the first piece on | The answer ends: `done`; the helper fails: `waiting`, or `missed` after five tries | A little past the line's own limit: `waiting` |
| `done` | Everybody | Its writer takes it back, or reports reach their number: `gone` | The end of its time: `gone` |
| `missed` | Its writer, told once, without its text | | An hour: the row goes |
| `gone` | Nobody | | An hour: the row goes |

`n`, the place on the wall, stays empty until the first piece of the answer, when others first see the item.
Given at the asking, it would leave a gap for every text that was refused, and anybody could count them.

`due` is the one column behind the one alarm: after every change, `setAlarm(min(due))`; the alarm handles every row whose `due` has passed and sets itself again.
A `gone` row stays for an hour without its text, longer than a browser resends, so that a late resend is recognised and not taken for a new text.

The texts are behind three functions, `put(id, {q, a})`, `get(id)` and `drop(id)`, so that the plan's choice (a table of the object, or KV with `expirationTtl`) is one file.
With KV a text is written twice, when it is accepted and when its answer is whole, never for each piece.
KV takes one write a second for a key, and an answer can be quicker than that: the second write is tried again after a second, three times, before the answer counts as failed.
A `get` that fails is not an empty answer: it throws, and nothing is written over a text that could not be read.

## The messages

Browser to room, JSON of 2,000 characters at most:

| Message | Meaning |
|---|---|
| `ask {id, text, me}` | A new text, or the same one again after a reconnect. The browser makes `id` (`crypto.randomUUID()`) |
| `take {id, me}` | The writer takes their own text back |
| `report {id, me}` | Somebody reports an item |
| `ping` | The heartbeat, answered without waking the object |

Room to browser:

| Message | To | Meaning |
|---|---|---|
| `room {boot, ver, now, open, items, live}` | The one who joined, first of all | The wall, and every running answer with the pieces said so far |
| `begin {id, n, at, q, try}` | Everybody | A text and its answer start; with an `id` already shown, its answer starts again from nothing |
| `say {id, try, i, text}` | Everybody | Piece `i` |
| `done {id}`, `gone {id}` | Everybody | The answer is whole; the item leaves the page |
| `open {open}` | Everybody | Writing was closed or opened |
| `took {id, state, q}` | The writer | Accepted, as it will be shown; a resend gets the state it has now |
| `away {id}` | The writer | It waits, and no helper has been there for 40 seconds |
| `no {id, why}`, `card {id, text}` | The writer | Not accepted or not answered, and why in a word the page turns into a sentence; the card of a person in danger |

Reading needs no number: `me` comes with an act and never with the connection, so the room does not know who only reads.
`took`, `no` and `card` go to the socket the `ask` came on.
Its attachment keeps the last few ids asked on it, which is how a later `no` finds its writer after a sleep; a resend on a new socket is how a writer finds out after a reconnect.

## Order and the gapless join

- `n` is given by the object, one higher each time, so the wall has one order; a clock has not.
- Everybody is told in the same turn in which the rows or the fields change: change, then send to every socket, with no `await` between the two.
  During an `await` on KV or on another object, other events run.
- A join loads what it lacks first, and then, with no `await` left: accept the socket, build the snapshot, send it.
  Every later change then reaches that socket, and nothing falls between.
- A running answer is a field: `live.set(id, {q, try, said: [], timer})`.
  The timer is its deadline, and it keeps the object awake so that silence between two pieces does not lose what was said.
- The page keeps the next `i` it expects for each `try`: a lower one is ignored, a higher one means something was missed, and it reconnects for a new snapshot.
- An answer that lost its helper or its object starts again with the next `try`.
  Going on from the middle would join two different answers.
- The room alone can be reset while the line goes on: a piece with `i` above 0 for an answer the room does not hold is refused, and the text goes back to `waiting` at once.
- The whole answer is written first, and only then are the row set to `done` and everybody told: the other way round, an answer on every screen could be missing after the next sleep.

## Accepting a text

```ts
async ask(ws, { id, text, me }) {
  const row = this.row(id), mark = await this.mark(me, id);
  if (row) return tell(ws, row.mark === mark ? { t: 'took', id, state: row.state } : { t: 'no', id, why: 'id' });
  // the checks of guards.md: nothing is stored before they pass
  if (this.taking.get(me) === id) return;       // the same ask twice at once: the first one answers
  if (this.taking.has(me)) return no('one');
  this.taking.set(me, id);                      // no await since the check
  try {
    if (await this.hasWaiting(me)) return no('one');
    try { await this.texts.put(id, { q }); } catch { return no('busy'); } // the browser sends it again in some seconds
    this.sql.exec('INSERT INTO item ...');
    tell(ws, { t: 'took', id, state: 'waiting', q });
  } finally { this.taking.delete(me); }
  await this.plan();                            // the alarm
  const { up, rest } = await this.line.poke();  // rest: the day is used up, and the writer is told now
}
```

One browser has one waiting text at a time: the marks of the waiting rows are compared with this browser's, and nobody else is told.
`taking` closes the gap between that check and the row: two texts sent together would both pass it, since the write between them is an `await`.
A resend for a text that still waits pokes the line again, because the first ask may have ended before its own poke.

## A room without a model

The line, the helper and the states `given` and `missed` fall away: where `ask` has passed every check, the text gets its `n`, is `done` at once, and everybody gets it in one message.
No verdict stands between a text and the wall then, so somebody of the house has the switch at hand while the room is open.
`scripts/` holds the way with a model; this one was not run.

## Showing older items again

A quiet room may bring an old item forward, the same one for everybody at the same moment, without waking the object: the page computes it from the time and the list it has, `done[floor((Date.now() + skew) / period) % done.length]`, with `skew` from the `now` of the snapshot.
An item in replay is the page's matter; the object neither sends nor stores it.

## The page

- Text goes in with `textContent`, never as HTML.
- On every connection it sends `ask` again for each of its own texts that is unanswered and younger than 30 minutes, kept in `localStorage`; it drops one when `took` says `done`, `missed` or `gone`.
- Reconnect after 1, 2, 4 ... 30 seconds, each times a random factor of 0.5 to 1.5; the wait starts small again only after a connection has held for 10 seconds.
- Phones keep a dead connection that looks open: on `visibilitychange` to visible and on `online` it sends `ping`, and with no `pong` in 5 seconds it drops the socket and joins again.
  The same ping goes every 30 seconds.
- `ver` other than the first one it saw: it reloads, not while somebody is typing and not twice within 30 seconds.
- A text that was refused for the moment (`slow`, `one`, `full`, `closed`) goes back into the field, so that nobody types it twice; for `busy` the client sends the same `id` again in some seconds.
- Two pages of one browser share the number and the list of their own texts, and both send the unanswered ones again: the room takes them for one.
- The icon is a file past the Worker, named in the page; without it every first visit asks the Worker for `/favicon.ico`.
- The send button does not take the focus (`mousedown` prevented), so the keyboard of a phone stays up; the list scrolls only when the reader was already at its end.
- The line under the field says what is true now: sending, waiting, that no helper is there, that the day is used up.

## Testing without a server

The real class runs in Node.js with the runtime replaced: no build, no port, a few milliseconds a test.

```ts
import { registerHooks } from 'node:module';
import { DatabaseSync } from 'node:sqlite';
registerHooks({ resolve: (s, c, next) => s === 'cloudflare:workers'
  ? { url: 'data:text/javascript,export class DurableObject{constructor(c,e){this.ctx=c;this.env=e}}', shortCircuit: true }
  : next(s, c) });
const { Room } = await import('../src/room.ts');
```

- The rig gives it a storage over an in-memory `DatabaseSync` (`sql.exec(...).toArray()`, `getAlarm`, `setAlarm`), a `Map` for KV that can be told to fail, sockets that collect what they are sent, and a line that is played by hand.
- The store answers after a few milliseconds and not at once: a race between an `await` and the next message shows only then.
- The line has a rig of its own, over rooms whose calls the test plays: a room that throws, a helper that goes while the line waits for a room.
- The same storage with a new instance of the class is a deploy and a sleep at once.
  Every test of recovery is that one line.
- After the tests it stops the timers that are left, or Node.js waits for the deadline of every answer a test left open (two minutes, seen 2027-01).
- A test waits for a condition with a limit of 10 seconds, never for a guessed pause.
- Node.js strips the types of a `.ts` file by itself; parameter properties and enums are not stripped, so the classes do without them.
