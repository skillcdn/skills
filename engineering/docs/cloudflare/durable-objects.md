# Durable Objects, WebSockets and KV under a live page

How long a Durable Object remembers, when it sleeps and what wakes it, what a deploy does to one that is running, how a class is declared in either configuration, which of its storage and KV a text belongs in, and which numbers to read before a launch.
For any Worker in which several browsers see the same thing at the same moment: a live page, a counter, a board, a lobby.
A page named below is under `developers.cloudflare.com`, its Markdown at its address with `index.md` appended.

## What an object remembers, and for how long

One object is one instance of a class, reached by its name from everywhere, and it runs one event at a time: what it numbers is in one order for everybody.

| Where | How long | Survives sleep | Survives a deploy | For |
|---|---|---|---|---|
| A field of the class | Until the object sleeps, resets or is moved | No | No | A piece of work in progress, a cache, short counters |
| The attachment of a socket (`serializeAttachment`, 16,384 bytes at most) | As long as that connection | Yes | Only while the connection does | Who this connection is, what it was told |
| The object's own storage (SQL, key-value, one alarm) | Until deleted, and restorable for 30 days after that | Yes | Yes | The truth: rows, order, states, what is due when |
| KV | Until deleted or its expiry | Yes | Yes | Text that must be gone when it is deleted; values read from many places |
| The visitor's browser (`localStorage`) | Until the visitor clears it | Yes | Yes | What only the visitor needs: their own number, what they sent and did not see answered |

- A SQLite-backed object can be restored to any point of the past 30 days, its SQL and its key-value data alike (`/durable-objects/api/sqlite-storage-api/`, checked 2027-01).
  A row that was deleted is therefore not gone that day: a page that promises "deleted" either says "within 30 days", or keeps the text in KV and only its key and its end time in the object.
- KV is eventually consistent and takes one write a second for a key (`/kv/platform/limits/`, checked 2027-01).
  An object that is the only writer keeps its own copy in memory and never reads back what it just wrote.
- `PRAGMA user_version` is refused by the object's SQL (checked 2027-01): the version of the tables is a row of a table of its own, read in the constructor.

## When it sleeps

An object with no event for about 10 seconds sleeps (hibernates) when nothing holds it awake: its fields are gone, its WebSockets stay open, and the next event runs the constructor again (`/durable-objects/concepts/durable-object-lifecycle/`, checked 2027-01).
Asleep it is not billed for duration.

What keeps it awake, and billed: a `setTimeout` or `setInterval` that is still due, a `fetch` or a call to another object still awaited, an outgoing connection, a WebSocket accepted with `ws.accept()` instead of `ctx.acceptWebSocket(ws)`, an event still running.

- A field that matters is lost to ten quiet seconds as surely as to a deploy.
  Keep a timer beside everything that lives in a field alone: the timer is its deadline, and while it is due the object does not sleep.
  Everything else is derived from storage, so that sleeping costs nothing.
- An interval that runs while anybody is connected keeps the object awake, and billed, all day.
  What must happen later is an alarm (`ctx.storage.setAlarm`): it wakes a sleeping object, outlives a deploy and is tried again when it throws.
  An object has one alarm, so it is set to the earliest thing due and set again each time it ran.
- Heartbeats go through `ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair("ping", "pong"))`, which answers without waking the object.
- After a sleep `ctx.getWebSockets()` returns the connections, each with its attachment; a list of sockets kept in a field is empty.

## When new code arrives

A deploy ends at once, and a running object may go on with the code it has: by default until it sleeps, for 300 seconds at most, after which it is reset (`/durable-objects/deployments/durable-objects-code-updates/`, checked 2027-01).
Meanwhile the new Worker and the new page talk to the old object.

- The wait is set with the deploy: `"durable_objects": { "code_update_strategy": { "mode": "deferred", "max_delay": 60 } }` in a Wrangler file, or `{ "mode": "immediate" }`; one strategy holds for every class of the Worker.
- A reset cuts the WebSockets and runs no farewell code, and an object can be reset at any time without a deploy.
  A page that cannot reconnect by itself is broken at every deploy.
- What the Worker and the object say to each other, and what the object reads from its storage, is written by one version and read by another: fields are added, never given another meaning, and a change that cannot be read by both carries a number that both check.
- `"version_metadata": { "binding": "VERSION" }` gives the running version's `id` and `timestamp` (in local development a new id at each start of the server, seen 2027-01), which is how an object and a page say which version they are.

## Declaring the class

| | Wrangler file | Typed `cloudflare.config.ts` |
|---|---|---|
| The class | `"exports": { "Room": { "type": "durable-object", "storage": "sqlite" } }`, or on an older file the `migrations` list with `new_sqlite_classes`; one of the two, never both | `exports: { Room: exports.durableObject({ storage: "sqlite" }) }` under `worker` |
| The binding | `"durable_objects": { "bindings": [{ "name": "ROOM", "class_name": "Room" }] }` | `ROOM: bindings.durableObject({ worker: "<name>", exportName: "Room" })` in `worker.env` |

Both as `/durable-objects/reference/durable-objects-migrations/` and `/cf/projects/cloudflare-config/` gave them (checked 2027-01).
An object is made by asking for its name: a name taken from the address makes an object for every address somebody types, so names come from a list in the code.
Where the law asks where data lies, `env.ROOM.jurisdiction("eu").idFromName(...)` keeps an object and its storage in that region, from its first request on, since the same name elsewhere is another object (`/durable-objects/reference/data-location/`, checked 2027-01); KV cannot be held to a region (`/data-localization/compatibility/`, checked 2027-01), so there the texts stay in the object.

## Files past the Worker

A request for a static asset is free and not counted; a request that runs the Worker is counted (`/workers/static-assets/billing-and-limitations/`, checked 2027-01).

- `"run_worker_first": ["/*", "!/*.js", "!/*.css", "!/*.png"]` sends the page through the Worker and its files past it.
  When the day's free requests are used up, what runs the Worker first is refused and the files go on being served.
- `public/_headers` adds headers to files served past the Worker and to nothing the Worker answers: security headers are written in both places, and a test compares the two.
- A check in the Worker (a password, a country) does not cover the files that go past it.

## The numbers to read before a launch

Read on the day, at the page named; the plan decides which apply.

| Number | Page | What uses it |
|---|---|---|
| Worker requests a day or a month | `/workers/platform/pricing/` | Each page load, each WebSocket opened, each call to an API route |
| Object requests, and how many incoming WebSocket messages count as one | `/durable-objects/platform/pricing/` | Messages from browsers and from any program connected to the object, calls from Worker or object to object, alarms; outgoing messages are free |
| Object duration in GB-s | the same page | Seconds awake times the fixed memory size, whatever the object uses |
| Rows written and read, `setAlarm` included | the same page | The object's storage |
| KV writes, deletes and reads a day | `/kv/platform/limits/` | Each `put`, each `delete`, each `get`; on the free plan the writes run out first |
| Connections and request rate of one object | `/durable-objects/platform/limits/` | The size of one room |

One object awake all day used most of the free plan's daily duration, and two did not fit (checked 2027-01).
On the free plan a used-up number means errors until midnight UTC, not a bill.

## In local development

`wrangler dev` runs objects, alarms, KV and sleep on the machine with no account, and keeps their storage under `.wrangler/` (or the folder `--persist-to` names).
Stopping it and starting it again on the same folder is the nearest thing to a deploy: connections cut, fields gone, storage kept.

- An alarm may fail after a hot reload of the code: restart the server (`/durable-objects/platform/known-issues/`, checked 2027-01).
- The rate-limiting binding counts per location and approximately, by its own page (`/workers/runtime-apis/bindings/rate-limit/`, checked 2027-01): an exact small limit is counted inside the object.
- `wrangler tail` shows an upgraded request only when its socket closes (`/durable-objects/observability/troubleshooting/`, checked 2027-01).
