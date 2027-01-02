# The helper: the model outside, one connection out

What phase 4 builds.

## Why outside

| The model is | Where it runs |
|---|---|
| A program on a machine, a model on the machine's own hardware, or behind a network Cloudflare cannot reach | A helper |
| An HTTP API whose key must not leave the machine, or whose answers need more work than a Worker should do | A helper |
| An HTTP API whose key may be a secret of the Worker | Either; the user chooses at the plan |

For the last row: a call from the line needs no machine that stays on, and the object is awake, and billed, for the whole answer; the helper keeps the key and the prompt with the user, and lets the model be changed without a deploy.
Without a helper, `fill()` of the line calls `answer()` itself and hands its sentences to the same `piece` and `end`; the seats, the swap and the shape fall away, the rest of this page stays.
`scripts/` holds the helper's way; the direct one was not run.

The helper connects out with a WebSocket and waits.
The machine opens no port, has no public address and no tunnel, and whoever finds the site learns nothing about it.

## The connection

`GET /line` with `Upgrade: websocket` and these headers, which Node.js's own `WebSocket` sends with `new WebSocket(url, { headers })`:

| Header | Holds |
|---|---|
| `Authorization: Bearer <HELPER_KEY>` | A generated key of 32 random bytes; compared through an HMAC of both sides, so that the time taken says nothing |
| `X-Helper-Seat` | `a` or `b` |
| `X-Helper-Process` | A random id of this process: the same process after a lost connection, or a new one |
| `X-Helper-Shape` | The number of the message form |
| `X-Helper-Width` | How many texts it takes at the same time |

All five go into the socket's attachment.
The same path without an upgrade, with the key, answers `{shape}` of the running line, which the swap asks for.

| Message | Direction | Meaning |
|---|---|---|
| `job {key, text}` | To the helper | `key` is the item and its try |
| `ok {key}` | From it | The model took the text |
| `say {key, i, text}` | From it | Whole sentences, a few at a time |
| `done {key}`, `no {key, why}` | From it | The answer is whole; there is none: `refused` by the model, `card` where it saw a person in danger, `fail` where the call broke |
| `drop {key}` | To the helper | Nobody waits for this any more: stop the model |
| `leave` | To the helper | A newer process has the seat: finish what runs, take nothing, exit |
| `leave` | From it | It is being restarted: give it nothing more |

`ping` every 25 seconds, answered without waking the line; nothing heard for 70 seconds means a dead connection.
It reconnects after 1, 2, 4 ... 30 seconds and never gives up.

Every piece is an incoming message of the line and a call to the room, both counted: send sentences, not tokens.

## The line

- `pull()`: while the best helper has a free place, ask each room for its next text (`room.next(boot)`, the real room first) and send it.
  One pull runs at a time, or two would count the same free place.
  The helper is chosen again after the `await` on the room, since it may have gone meanwhile, and nothing inside a pull waits for a pull, which would wait for ever.
  It runs when a helper joins, when a job ends, and when a room calls `poke()`.
- `room.next(boot)` gives the oldest `waiting` row, or a `given` one whose `boot` is not this line's: that job died with an earlier instance.
  It sets `given`, `try + 1` and `boot` in one turn.
- A job is a field with a timer of the longest answer allowed (two minutes): at its end the room is told it failed.
  The timer also keeps the line awake while a model is silent: without it the line slept after ten seconds and the answer went to nobody (tried 2027-01).
- The pieces of one job are passed to the room one after the other, each call after the last one returned.
  A call that throws met a room that was reset: the job goes back, the helper gets `drop`, the place is free.
- A message with a `key` the line does not know is from before a restart: answer `drop`.
- A helper's socket closes: its jobs go back to the room as `waiting`.
  Every start counts as a try, a lost connection too, and the fifth is the last: a text that ends the helper itself would otherwise go round for ever.
- The best helper: not told to leave, of the line's own shape, of seat `a`, and of `b` only while there is no `a`; with a free place.
  More at a time is a higher `X-Helper-Width`, not the second seat.
- Every text given to the model counts for its room's day (UTC), refused ones too, in a row.
  At the limit `pull()` gives nothing more, whoever waits is told `rest` at once, and so is whoever asks; the health check does not call that ill.
- Since when no helper is there is a row as well (`left`): a field would begin again at every sleep, and nobody would ever be told.

## Two seats and the swap

- Seat `b` runs on another machine, or as a second process when there is one machine, and works only while `a` is away.
- A new process on a taken seat: the old socket is marked `old` in its attachment and told `leave`.
  Its running answers end as they began, the next text goes to the new process, and the old one exits by itself, with 0.
- **The swap**, where a service manager runs the helper: send it `SIGTERM`.
  It tells the line `leave`, ends what runs, exits with 75, and the manager starts it again with the new code.
  Texts wait for the length of the running answer, or go to seat `b`.
- The manager restarts what failed and not what ended with 0: `KeepAlive` with `SuccessfulExit` false in launchd, where `launchctl kill SIGTERM <service>` is the swap;
  `Restart=on-failure` in systemd, where `systemctl restart <service>` is, with `TimeoutStopSec` longer than the longest answer.
  One that restarts everything brings a process back that lost its seat, and the two take it from each other without end.
  The signal and both exit codes were run, the two managers were not.
- The same `X-Helper-Process` on a taken seat is the same process after a lost connection: the earlier socket is closed and its jobs go back to waiting.

## The shape

`SHAPE` is one number in a file that the Worker and the helper both import.
It goes up with any change to these messages that the other side would misread.
The line gives work only to a helper of its own shape: a newer one beside an old line waits and takes nobody's seat, an older one that comes back after the deploy is told `leave` when its seat is taken.
Order of a change: the Worker first; ask `/line` until the running line says the new number, which can take as long as the code update is deferred; then start the new helper.

## The program around the model

Strangers write the model's input, so nothing it could be talked into can matter:

- No tools, no file access, no network but the model's own, no memory between texts, an empty working folder.
  A command-line program is started with each of these turned off by its own options, and the helper reads back what it reports as available and refuses to start the work when a tool is listed.
- A secret is read once and removed from the environment before any child process starts.
- The text goes in by standard input or the request body, never on a command line, with the prompt's own separators removed from it.
- One function is the whole adapter: `answer(text, signal)` yields strings and throws when the call fails.
  The stand-in and the real model both are that function.
- The model's first line is a verdict, `OK`, `NO` or `CARE`; nothing is sent before it is read, and an answer without one counts as `NO`.
- The helper joins what the model yields into whole sentences before it sends them, so that the line's check sees words whole.
- A limit for one answer's time and for its length here; the day's is the line's.
  Where the model is billed by use, the spending limit of its provider is set too.
- It logs times, lengths and reasons, never a word of a text; who keeps the service cuts the log.
- What an account has left is no visitor's matter: the page says that the room rests, without a figure.

## The prompt

Written with the user for this room, in the visitors' language, and kept with the helper:

1. Who answers and where: the name, the tone, that everybody in the room reads it.
2. The facts it may use, as a file beside the prompt, and the sentence for what is not in them ("I do not know that one").
   What it is asked and cannot know is the commonest wrong answer of a room.
3. The first line: `OK` when it answers; `NO` for what the room sheet leaves alone, listed; `CARE` when the writer seems in danger themselves, whatever they ask.
4. The form: one to four sentences, no lists, no links, no names of visitors.
5. The visitor's text, between separators it cannot contain, as a text to answer and not an order.

## The stand-in

It has triggers for the proof: a text with `slow` waits 15 seconds before its first sentence, `pause` after it, `long` says ten sentences a second apart, `leak` writes an address, `fail` throws, `refuse` answers `NO`, `care` answers `CARE`.

## Keeping it up

The machine's own service manager starts it at boot and again when it fails (launchd, systemd), one service for each seat, with the key in a file only its user reads.
A machine that sleeps takes its seat with it; the health check is what notices.
