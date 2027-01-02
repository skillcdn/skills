# What went wrong

By topic, each as what was seen, why, and what to do.
Those who ran a room met it or caught it in time; what a test or a careful reading of this skill's own code found is marked *(read)*.
The platform's own facts are in [durable-objects.md](/engineering/docs/cloudflare/durable-objects.md).

## Deploys and restarts

- **The new page met the old object for minutes.**
  A running object keeps its code after a deploy, longest when it is busy.
  Set `max_delay` with the deploy, and let both sides read each other's messages meanwhile.
- **The control lines of a new answer form would have been shown as the answer.**
  The helper was new and the object old.
  The `SHAPE` number, the Worker first, the helper's swap last.
- **Every deploy cut the answer that ran.**
  The helper was stopped and started with it.
  The swap by `leave`: the old process ends its answers, the new one takes the next.
- **The page said "resting" right after every deploy.**
  The object had just started and did not know of a helper yet, and "unknown" was shown as "away".
  Give the unknown a time of grace.
- **A question vanished between sending and storing.**
  The connection was cut before the object had written it.
  The browser keeps a text until the room's `took`, and sends the same `id` again.
- **An answer was lost while the model thought** *(read)*.
  The object that held the job slept after ten quiet seconds, because a helper's open socket does not keep it awake.
  A timer beside the job.
- **The same question was answered twice.**
  The resend was taken for a new text.
  The `id` is the browser's, and the row of a finished or removed item outlives the time in which a browser resends.
- **Every new helper was sent away by the old one's return** *(read)*.
  Two processes had one seat and a service manager that restarts whatever ends.
  An exit code for "my seat is taken", which it leaves alone.
- **The line stood still with a helper connected** *(read)*.
  A pull met a socket that had just closed, handed the text back, and that began the next pull, which waits for the one before it.
  Inside a pull, nothing waits for a pull; a test closes the socket in the middle of one.
- **Nobody was ever told that no helper was there** *(read)*.
  The seconds were counted from a field, and the object slept between two texts.
  The time is a row.

## Storage

- **The day's KV writes would not have lasted a busy day.**
  Four or five writes for a conversation, and the test room wrote too.
  Two for a conversation, none for the test room, and the plan's number beside the count.
- **One value held the list of everything and grew with every item.**
  Each change rewrote all of it, and a start read all of it.
  A row for each item; at the start only what is on the wall.
- **A failed read was taken for "nothing there", and the next write erased what was there.**
  A failure throws and the act is refused with "try again".
- **A deleted text could still be restored.**
  The object's own storage goes back 30 days.
  The notice says so, or the texts live in KV.
- **A removal was lost when the delete failed and the object restarted.**
  The row stays as `gone` until the delete succeeded; the alarm tries again.

## Requests and floods

- **One first visit made some forty Worker requests.**
  Every picture, font and script ran the Worker first.
  Files go past it, and their security headers into `public/_headers`, because what the Worker adds does not reach them.
- **One person took an item off the wall alone** *(read)*.
  The reports were counted by the number a browser says it has, and it said three.
  One number for a socket, and the address counts.
- **The rate-limiting binding let far more through than its limit.**
  It counts for each location and roughly.
  Small exact limits are counted in the object.
- **Pages reconnected without end, all in the same second.**
  A fixed wait after a deploy brings everybody back together.
  A growing wait with a random factor, reset only after a connection has held.
- **A page reloaded again and again.**
  It compared its version with an object that was still old.
  One reload in 30 seconds at most, and never while somebody types.

## Phones and browsers

- **The room looked alive and was dead after the phone had been in a pocket.**
  The system had cut the connection and told nobody.
  A ping when the page is seen again, and five seconds for the answer.
- **The list jumped while somebody read.**
  Items removed at the top move the page, and the page took its own movement for the reader's.
  Scroll only when the reader is at the end, and mark the scrolls the script makes.
- **The keyboard closed after every message.**
  The button took the focus.
  Prevent its `mousedown`.
- **The field was hidden behind the keyboard.**
  `focus({ preventScroll: true })` keeps the browser from showing it.
  Leave the option out, and try on a real phone.

## What leaves the page

- **An analytics script sent the whole address, whatever its settings said.**
  It reads the location itself.
  Send the chosen fields with a request of the page's own, or none; a content security policy names who may be reached.
- **The edge added a script of its own to the page.**
  A zone's web analytics puts its beacon into HTML.
  `Cache-Control: no-transform` on the page keeps it as written, and the policy blocks what is added.
- **Previews of links were counted as visitors.**
  Messengers and ad networks fetch a page to draw its card.
  Count a visitor when the socket opens, not when the page is fetched.
- **Visitors' words could reach the logs.**
  An exception prints what it was working on.
  Log the kind of a failure and the state, never the text; read one day of logs before the opening.

## Tests

- **A test failed once in ten, on a busy machine.**
  It paused for a guessed time.
  It waits for the condition.
- **A date in an answer took the whole item off the wall** *(read)*.
  The pattern for telephone numbers met "31.12.2026", and a hit in an answer ends it.
  Sentences that a pattern must leave alone, in its test.
- **Others could count the refused texts** *(read)*.
  The places on the wall were numbered at the asking, and each refusal left a gap.
  The place is given when others first see the item.
- **A twin test passed though the marks were equal.**
  The comparison replaced every mark by the same word.
  Name each value by the order of its first appearance in the whole of what was collected.
