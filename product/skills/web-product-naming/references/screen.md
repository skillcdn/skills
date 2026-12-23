# The screen: where each form is searched and how a finding is graded

How every search of a run is made: the places, how a store's search is read and proved, what the store asks, the queries for one form, what counts as the same name and as a near one, the grades and their weight, the web check, the quick screen, the pace and the count, what to do where a store cannot be read, and the extras a request may ask for.
Read before the first message.
What stores' searches and search tools did in runs is in [tool-notes.md](tool-notes.md).

## The places

| Place | What is searched | Which forms |
|---|---|---|
| A store it will sell in | The store's own search, set to each market's storefront and language | Every form, in its own language's storefront |
| The second store | One more store where a product of the kind commonly also sells and whose search can be read: a mobile store for a computer game, a second marketplace for goods | The main form of each short-listed name, in the main language's storefront |
| The web | A web search | Every form, in its own language |

Each store the request names is a store it will sell in.
The second store is chosen in phase 1 and said in the first message.
Where the request already names two stores of the kind, or no other store fits, there is none: the sheet says so and the place carries no grade.

## Reading a store's search

The searches are the ones a person naming a product would make by hand, a query at a time.
Take the first route the store has and the host reads:

1. The store's documented search API.
2. Its search page, by a plain request, where the page answers one with its results in it.
3. Its search page in a browser the agent drives ([reading-pages.md](/docs/browser/reading-pages.md) says which tool reads what).

Where none reads the store, "A store the host cannot read" below follows.
On every query:

- Set the storefront and the language, by the API's parameters or the page's own controls.
  A name shown in a market's script may be matched only when the search runs in that language.
  Where a storefront cannot be set or told (a page that follows the visitor's network), say so and grade that market's store `not screened`.
- Leave the store's category filters off: an add-on, a demo or a tool of the same name is a finding.
  Set only what the route needs to return the store's products at all (on an app store's API, the result type for apps).
- Count what is announced and not yet released, where the store lists it.
- Read the titles of the first page: the route's own first page, or the first 25 results of an API.
  Rows returned are not matches: a search may fill its page with loosely related products when no title holds the words, and a query in a script without spaces may bring every title that shares one character.
  An empty page is the only result that says so by itself.

### What the store asks

Before any search of a store, read what it says of reading its search by script: for a documented API, its documentation and its terms; for a search page, `robots.txt` of the page's host and the store's terms for visitors, searched for scripts, bots and automated.
A stated limit on calls sets the pace.
A line that covers the route (a `Disallow` over the search path; a clause against scripts, bots or automated reading, whether it names the search or the whole store) is quoted in the first message with phase 1's question, and no search of that store is made before the answer, a go-ahead or not: the searches are made in the user's name, in a store where they are about to hold a seller's account.
On "go on" or a word of assent, take the route as planned.
On "give me the queries", hand them over as way 4 of "A store the host cannot read" says.
Where nothing covers the route, the first message says so in a clause.

### The control

A route is proved before it is trusted.
In phase 2, as soon as a first page gives one, take a name of two words or more from the crowd and search it by the same route, storefront and language: as written, it must stand on the first page.
Then search it, and a second crowd name where the first page has one, in the other spacing: where either is not found, both spacings of every form are searched in that store, since a store found one joined name and not the next.
A script written without spaces has no other spacing.
Where a first page holds only names of one word, one of them proves the route, and both spacings of every form are searched.
Make one control for each store and each storefront, with a name shown in that market's script where the crowd has one; the second store's comes from its one search for the kind.
A route that fails its control cannot say "none found": take the next route, or grade the place `not screened`.
Write each control and what it showed in `crowd.md`.

## The queries for one form

In a store, up to four, in this order.
A `same` on a product of the same kind ends the form's queries there; any other finding does not.

1. The form as written.
2. Its other spacing: joined where it has a space, spaced where it is joined, and without a hyphen.
   Skipped where the control showed the store finds one spacing by the other, and for a script written without spaces.
3. Each of its other spellings from `forms.md`, two at most.
4. The name's distinctive word alone, once a name and a store, in the main language's storefront, to count the names on the first page that hold it and how many of them are of the kind.
   A name of one word has had this query already.

On the web, two: the form alone in quotation marks, then in quotation marks with the kind beside it; a coined form's likeliest other spelling is a third.
A form kept in Latin letters is searched for each market with the kind in that market's language beside it.
The search for a form's meaning in phase 4 is none of them: the bare form is still searched, since who holds its first results is what `crowded` is read from.
A leading article is dropped from every query, and a subtitle is never part of one.

## What counts as the same and as near

A found title is compared by its name: the part before a colon, a dash or a bar, where what follows says what the product is.

| It is | When | Shape |
|---|---|---|
| The same | The names match once case, spaces, hyphens, marks and a leading article are set aside | "<Name>" and "The <name>!: <what it is>" |
| Near in spelling | One letter added, dropped, doubled or swapped; a plural | "<Name>" and "<Names>" |
| Near in sound | Said the same in a market's language, however spelled; the same once both are written in that market's script | Two Latin spellings that share one spelling by sound |
| Near in words | The same words in another order; the same distinctive word, with only a crowd word different | "<Word> Shop" and "<Word> Store" |
| Near in meaning | One is the plain translation of the other, in a language of the brief | A form by meaning that is another product's name in that market |

Two names that share only a crowd word are not near: that is the crowd.

## Grading a finding

Each form gets one grade a place: the heaviest that applies there, in this table's order.

| Grade | When | What it does |
|---|---|---|
| `same` | The same name on a product of the same kind | The main form in a store it will sell in: the name is `out`. Another language's form there: back to phase 4 once for another way of crossing (a form the user wrote is kept, and `flagged`), and where the new form is `same` too the name is `flagged`, "no form for <language>". In the second store or on the web: `flagged`, and the user decides at the sheet |
| `near` | A near name on a product of the same kind | `flagged`, with which kind of nearness and how well known the other is, by what its page shows |
| `same, other kind` | The same name on something else: another kind of product, a company, a book, a term inside a known product | `flagged`: what holds the name goes on the sheet and into the trademark brief |
| `crowded` | The distinctive word stands in five or more names on a store's first page, of whatever kind, written with how many are of the kind; or the web's first results for the bare name belong to something else | `flagged`: it will be hard to find, and harder where the names are of the kind |
| `none found` | None of the above in the queries listed, on the day | Leaves the name as it was |
| `not screened` | A place planned and not read | `flagged` for that place |

A name is `open on the day` where every form in every place is `none found`.
Most names end `flagged`; what the flags weigh decides the recommendation, heaviest first: a `near` in a store it will sell in; a `same, other kind` there; `crowded` there; a `same`, a `near` or a `same, other kind` in the second store or on the web; `not screened`; `crowded` on the web alone, which a subtitle and the kind in the store's title line largely answer.

Each finding is one line of `findings.md`: the form or spelling, the place with its storefront and language, the query as sent, the grade, and for anything found the title as shown, what it is, its address, and released or announced.
The day is written once at the top.

## The web check

- Put the form in quotation marks.
  A search tool may still answer with near spellings, or correct a coined word to a real one.
  Those are leads to sound-alikes, and a tool that corrects the word each time is itself a finding: buyers who type the name will be sent elsewhere.
- Read the titles and the addresses the tool returns.
  Its own summary is a lead; where a result looks like a product, a company or a brand of that name, open the page and read the name there before grading.
- Note who holds the first results for the bare name.
  A common word or a saying belongs to its other uses: `crowded`.
- Search each form in its own script.
  Where the search tool returns nothing of a market for a form in its script, read a results page of the search engine most used in that market with a page reader; a results page that answers with a check or an empty page is left, said so.
- A trademark record met in a result is written down as a lead for after the pick and is not followed now.

## The quick screen

In phase 3, one query a name in each store it will sell in: the name as written, in the storefront of the language it is written in, its first page read to the end like any other.
A `same` on a product of the same kind puts a name out; a title that is near in sound or words is written beside the name for the cut.
Nothing else is decided here: the other spellings, languages and places wait for the short list.

## The pace and the count

One search at a time on a host, two to three seconds apart, under any limit the store states.
The first message gives the count as a round figure from: the crowd (three a store and storefront, with the control's three, and the second store's one with its control); the quick screen (sixteen a store); the short list (six names, times the languages, times three queries a store and two on the web, plus one a name in the second store); one search a form for its meaning.
A check of the user's own names counts them in place of the sixteen and the six.
A doubt about a finding is settled by opening the found product's own page, not by more searches.
A store's pause (a block page, an error after searches that read fine, a notice of too many requests) ends the reading of that store, which is not taken up again without the user: what was graded stands, the rest is `not screened`, the user is told at once, and the run goes on in the other places.

## A store the host cannot read

A store whose first page already fails from where the agent runs, while other sites load, is a wall of the host ([walls.md](/docs/browser/walls.md)).
Say so at once, in the first message where it is met before it, with these ways in their order and what each lacks; the run waits for a word, and on a go-ahead takes the first the host allows:

1. A browser of the user's own that the host drives: the searches as written, nothing lost.
2. The run on a machine the store answers, which is usually the user's own computer: nothing lost.
3. A web search kept to the store's host (the search tool with the store's address as its only site): it finds product pages a search engine holds and misses the new and the announced.
   What it finds is graded; where it finds nothing the grade is `not screened`.
4. The queries given to the user, five at a time, each as the text to type and the storefront to set; they paste the first titles of each.
   Graded as read, with "typed by the user" beside the place.
5. Nothing stands in for a store's search: the place is `not screened` for every form, and the sheet says the names were screened on the web alone.

## A domain or a handle, where the request asks

Looked up for the main form of the short list only, and only where the request asks.

- **A domain:** the registry's public record says whether a name is registered.
  A lookup service for it answers by address, with a record and its registration date for a name that is taken and an error for one that is not (`https://rdap.org/domain/<name>.<ending>`, a 404 for an unregistered name, checked 2026-12).
  Registered says nothing of use: open the address and write what is there.
  One that is not registered is written "not registered on the day".
- **A handle:** the profile's address at the platform, read as a page is.
  A platform that shows profiles only to a signed-in visitor is `not screened`.

Neither is bought or claimed here.
