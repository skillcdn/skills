# Guards: privacy by construction, safety in code

What phase 5 builds.
Each guard is a line of code and a test that fails without it.

## Who somebody is

- **A number, not an account.**
  The browser makes 128 random bits once, keeps them in `localStorage`, and sends them with an act (`ask`, `take`, `report`), never with a page load and never in an address.
  The number is whatever a browser says it is, so one socket speaks for one number: its first act fixes it, and another one closes the socket.
- **A mark for each item.**
  Stored beside an item is `HMAC(MARK_KEY, me + ':' + id)`, 24 hexadecimal digits of it: the same browser can prove an item is its own, and two items of one browser carry two values that share nothing.
  `MARK_KEY` is a generated secret of the Worker, so whoever reads the storage alone can test no guess.
- **A network address** is a few billion possible values, so a plain hash of one is the address itself to anybody who tries them all.
  The socket's attachment gets eight digits of its HMAC under the same key, enough to count with; the address itself is written nowhere.
- The browser knows which items are its own from its own list; the room never says so in a message, because what is not sent cannot be sent to the wrong socket.

Two things of one person meet in more places than the mark.
Look for each of these, and keep everything about one item to that item:

| Where two items can meet | Instead |
|---|---|
| "This person asked before", a colour or a picture for each visitor | Nothing for a visitor; a colour from the item's `id` |
| A block or a limit that others can see working | The limit is told to the writer alone |
| A count beside an item that only one person could have caused | Shown from a number on ("10 or more"), or not at all |
| A number that runs on for texts nobody sees, whose gaps can be counted | The place on the wall is given when others first see the item |
| Times to the millisecond, one expiry for two items | Times to the minute in what is shown; each item its own `due` |
| A subscription, an address or a receipt kept with an item | Kept under the item's mark, one for each item, gone with it |

## The twin test

Two worlds run the same steps and differ only in the thing that must stay hidden.
Everything that anybody else can get is collected in both and must be equal.

```ts
test('nobody learns that two items have one writer', async () => {
  const world = async (second) => {
    const w = rig(), live = await w.join();
    await w.ask(X, id(1), 'First?');       await w.answer();
    await w.ask(second, id(2), 'Second?'); await w.answer();
    return plain({ live: live.got, late: (await w.join()).got, kept: w.stored(), helper: w.jobs, health: w.r.status() });
  };
  assert.deepEqual(await world(X), await world(Y));
});
```

- `plain()` takes out what differs in any two runs: times are left out, and each mark is replaced by the order in which its value first appears over the **whole** of what was collected.
  Two equal marks then become the same name, and the test fails when one mark serves two items.
- Collected: what a watcher received live, what a late joiner gets, what stays in the storage and in KV, what the helper was sent, what `/health` says.
- One pair for each sentence "nobody learns ..." of the room sheet: two items of one writer or of two; a report by the one or by the other; two reports by one browser or by two; a text that got the card, or never sent; a text the model refused, or never sent, where only what reaches people is compared, since its row stays an hour.
- Each guard is broken once to see a test fail, and put back: the mark made from `me` alone, the report's mark made from `me` alone, the card left out, the hiding left out, `gone` told for what nobody saw.
  One that breaks no test shows the pair that is missing.
  In the room this skill was tried on, this found a pair nobody had written, and the refused text found the gap in `n`.

## Before a text is stored

In this order, in code, on the text as it came:

1. Form: a string, 1 to 300 characters after control characters are removed and white space is folded; the `id` in the form of a UUID.
2. **The card.**
   Words in the first person that say somebody is in danger, in each of the visitors' languages.
   The list is tried on two sets of sentences in a test: ten that must get the card, and ten ordinary ones of the room's own subject that must not, since in a game "the boss keeps killing me" is a question.
   What the words miss, the model's verdict `CARE` catches: same card, same silence towards the others.
   The answer is a fixed text with the country's helpline, written by code to this socket alone.
   The text is not stored, not counted, not sent to a model and not shown.
   The service is looked up at the country's health authority, its number and hours that day at its own page, and written into the code with the date; a test that runs at the deploy fails while the placeholder stands.
3. Floods and the one waiting text, below.
4. **Names and contacts.**
   Patterns for email and web addresses, phone numbers, account and identity numbers of the country, handles; each hit becomes a fixed sign such as `[hidden]`.
   Each pattern has sentences it must hit, in the forms people of that country write, and sentences it must leave alone: dates, times, scores, prices, versions.
   The writer is shown the result in `took`, so they see what others will see.
5. Only now is the text stored, in the hidden form; the raw one exists nowhere.

Names of people have no pattern, and a nickname is its owner's to tell.
Where people write about others who are not there (a support wall, a school), the room hides names: the helper's model points at the words (their positions, or the exact piece of text) and the code replaces them; a model that rewrites a visitor's text puts words in their mouth.
A text whose pointing fails is refused, not shown.
`scripts/` does not do this.

## Around the model

- Others see a text with the first piece of its answer: until then it has passed the code alone, and the model's verdict comes before the first piece.
- A `no` tells the writer that it is not answered here, and nobody else anything.
- Each piece passes the same patterns as a visitor's text, but for the addresses the answers may name (`OURS` in the code), and the list of words the room never says, which is a secret of the Worker (`WORDS`, one a line) and not a file.
  A hit ends the answer: `gone` for everybody, `no` for the writer.
- The text goes to the model between separators it cannot contain, with a sentence that it is a visitor's text and no instruction.
  That lowers how often something goes wrong; the checks above are what hold.

## Reports

- A few (`REPORTS`) hide an item for everybody, at once, before a person has looked, and its text is deleted with it.
  The number is this room's own, chosen at the plan and not the example's 3, and it is told to nobody: who knows it knows how many friends to bring.
- One network address counts once for an item, because a browser's number can be made up: the row's key is the item and `HMAC(MARK_KEY, <the address's mark> + ':' + id + ':report')`.
  In a venue where everybody is behind one address that would make them impossible; there `VENUE` is `1`, a browser counts once, and somebody of the house watches the switch.
- A browser's reports are limited by a flood counter; past it the page shows the same and the room counts nothing, so that the limit cannot be found by trying.
- Who reported, and that somebody did, is told to nobody.

## Floods

Counters in fields, by minute: texts of one browser (3), its reports (5), texts of one network address (30), its joins (200).
Beside them, limits on what is there: open sockets of one address (100), waiting rows of the room (50).
They are forgotten when the object sleeps, and that is enough: a flood does not pause for ten seconds.
What must hold across a sleep (one waiting text for a browser, the answers of a day) is read from rows.

- The numbers are constants in one file, chosen with the plan: a venue, a school or a phone carrier puts hundreds of people behind one address.
- Messages longer than 2,000 characters, in binary, or that are not JSON close the socket; a limit reached answers `no` with `slow`.
- A socket closed for a limit gets a close code of the 4000s that the page knows, and the page does not reconnect on it by itself.

## The switch

`open` is a value in the room's `meta`, set by a request (`POST /keeper`) with the keeper's key: closed, the wall stays readable, nothing new is accepted, and the page says so.
The same request removes one item by its `id`.
It is there before the launch and is the first thing the keeper is shown, because it works in the minute in which nothing else is understood yet.
