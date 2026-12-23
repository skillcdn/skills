---
name: web-product-naming
description: "Names a product, an app or a game before it is made, with candidate names in each market's language screened for same and near names on the store it will sell in and on the web. Use when a user says \"come up with names for our game\", \"what should we call this app\", \"name candidates in English, Korean and Chinese\", \"is this name already taken on the store\" or \"check these names before we pick one\". Directions for the thing itself are web-concept-variations. Reads the names its kind carries on the store, writes a long list of several types, gives each short-listed name its form in every language with how it sounds and what else it means there, searches every form on the store in that language and on the web, grades what stood where, and shows one sheet for the user's pick. The trademark search comes after the pick, as a brief and, on request, a first look at a public register. Nothing is spent, registered or reserved."
license: MIT
compatibility: Needs a web search tool, a way to read a store's search (a shell with curl or a fetch tool, or a browser the agent drives) and a file tool. The first look at a trademark register, taken only on request, needs a browser the agent drives. Any agent with the first three can run it.
metadata:
  author: skillcdn
  version: "1.2"
  tools: web
skillcdn:
  translations:
    ko:
      title: 만들기 전에 짓는 제품, 앱, 게임 이름 (네이밍)
      description: 만들기 전에 제품, 앱, 게임의 이름을 짓습니다. 시장마다 그 언어로 이름 후보를 내고, 팔 상점과 웹에서 같은 이름과 비슷한 이름이 있는지 확인해 표 한 장으로 보여 드립니다. "우리 게임 이름 후보 뽑아줘", "이 앱 이름 뭐라고 할까", "영어, 한국어, 중국어로 이름 후보 줘", "이 이름 스토어에 이미 있는지 봐줘", "이름 정하기 전에 겹치는 게 있는지 확인해줘", "네이밍 해줘"라고 할 때 쓰세요. 만들 것 자체의 기획 방향은 web-concept-variations가 맡습니다. 상점에서 같은 종류의 제품이 쓰는 이름을 먼저 읽고, 여러 방식으로 긴 후보 목록을 쓰고, 추린 이름마다 언어별 표기를 정해 그 언어에서 어떻게 들리고 다른 뜻은 없는지 읽고, 모든 표기를 그 언어의 상점과 웹에서 검색해 어디에 무엇이 있었는지 등급을 매긴 뒤, 추천과 함께 보여 드리고 고르시게 합니다. 상표 검색은 이름을 고른 뒤의 일로, 검색에 쓸 요약을 쓰고 원하시면 공개 상표 데이터베이스를 한 번 살펴봅니다. 비용은 들지 않고, 아무것도 등록하거나 선점하지 않습니다.
---
# A name for a product before it is made

A product in two lines goes in, with the store it will sell in and the languages its buyers read; a sheet of up to eight names comes out, each with its form in every language, what a search of the store and of the web found for each form on the day, a recommendation and a runner-up, and, after the user's pick, a record of the name with a brief for the trademark search.
A name is screened where its buyers will meet it and in the form they will read: a spelling that is open in one language can be another product's name once it is written in the next.
The screen says what stood where; it never says that a name is free.

## How the user is involved

- **Questions:** in one message, only what the request leaves open: "What is it, in two lines: what it does and for whom?" when the product is a word alone and no page or document says more; "Where will it sell first (which store, or its own site), and in which languages must the name work?" when the request says neither.
  Names the user already has and words to keep or avoid are taken when given, never asked for.
  One more, only where a store asks scripts to keep off its search: the question of phase 1.
- **Checkpoints:** the sheet, once: the names with every form, what the screen found, the recommendation and the runner-up.
  The pick is the user's and the run waits.
  A store the host cannot read stops the run once, with the ways around it.
  The delivery after the pick offers the first look at a register where it was not asked for.
- **Go-ahead:** the sheet is still shown, the recommendation is taken as a working name, said so, and the first look is taken for it.
  Phase 1's question is asked all the same.
- **Changes mid-run:** a new bound ("shorter", "no English words") re-enters at the long list, for every candidate.
  A store or a language added re-enters at the forms and screens every sheet name there.
  A name the user adds at the sheet gets its forms and its screen before it is compared.
  A reading a native reader disputes changes that form, which is screened again.

## Requirements

| What | Used for |
|---|---|
| A web search tool | The web check of every form, what a form means, a store's search route and a register's address. Recognize it by its action: a query in, titles and links out. |
| A way to read a store's search: a shell with curl or a fetch tool, for a documented search API or a search page that answers a plain request; a browser the agent drives, for a page that renders by script or answers only a browser | The crowd and the store check. |
| A file tool | The run folder's files. |
| A browser the agent drives, for the first look only | A register's search is a form worked in a page. |

Read [screen.md](references/screen.md) and [tool-notes.md](references/tool-notes.md) before the first message: every search of the run is made by them.
Then check that the search tool answers, find how each store's search is read and what the store asks (screen.md "Reading a store's search"), and, where nothing it asks covers the route, make one search for the kind to see that the host reads the store.
With no search tool, a search engine's results page in a browser the agent drives stands in, a check that the visitor is a person carried through ([walls.md](/docs/browser/walls.md)); with neither, stop and say what to add, since half the screen is the web.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rules take this form here: a finding is what stood on a page on the day, with the place, the query as sent and the address; a risk, a recommendation and a reading of how a form sounds are the agent's and are marked so;
the sheet lists what the run assumed (the kind, the feeling, the order of the tasks, the markets) and what stays open (the places not screened, the registers, a native reader's ear).

## Inputs

| Input | Source |
|---|---|
| The product | The request, or a page or a document it points to (a concept handoff, a one-page design, a draft of the store page): what it is and for whom. What it should feel like is derived from those and written as assumed. Asked when the request gives a word alone. |
| The store | Where it will sell first, from the request; asked when open. Several stores named are each screened as the store: the crowd, the control, the quick screen and every form's queries are made in each. A product sold only on its own site has no store: the web check carries the kind in every query, and the sheet says so. |
| The languages | The markets' languages and scripts, from the request; else the request's language and English, said in the first message. Chinese is written in the script of the market named, Simplified for the mainland. |
| Names and words the user brings | Names the user already has join the long list as they are and are screened like the rest. A request only to check the user's own names makes them the sheet's names: no long list is written, and one is offered at the sheet where fewer than three are left ("shall I write more names of my own and screen them the same way?"). Words to keep or avoid, a length, a family of names it must sit in bind every candidate. |
| Everything else | Derived and shown in the first message: the kind, the storefront of each market, the second store or that there is none, how each store's search is read, about how many searches (screen.md "The pace and the count"), and the run folder: the folder the user names, else `names/<the product in a few words>/` under the working folder, its path said. The run's files are committed to no repository unless the user asks. |

## Workflow

Read [name-run.example.md](assets/name-run.example.md) before phase 1: each phase writes a named file in the run folder, in the shape that page gives it, and ends with a line to the user.

### Phase 1: The naming brief

Produces **the brief** (`brief.md`): the product in two lines; the kind, in each language; where the name will be read (the store's title line, its icon or cover, a search box, said aloud, typed from hearing); the tasks of the name, three at most, in the order they matter, which with nothing said is:
told apart from the crowd, said and typed in every language, carries the feeling, with the kind left to a subtitle; the languages and scripts; each store with its storefronts and its rules for a title, read on its help pages for sellers on the day or written "not read"; the bounds; what is assumed.

First message: the brief in a few lines, the places to be searched and about how many searches, how each store's search is read, the run folder, "say so if any of it is wrong".
It is not waited on, unless it asks one of the questions above or this one, for a store that asks scripts to keep off its search (screen.md "What the store asks"): "<store> asks scripts to keep off its search: '<the line>' (<address>, read <day>).
The searches would be made in your name, signed out, about <n>, one at a time, the ones you would make by hand.
I would go on that way; say 'queries' and I give them to you to type instead."
No search of that store is made before the answer.
Since a question ends the turn, what does not wait on it (another store's crowd and its control) is done before the message is sent.

### Phase 2: The crowd

Produces **the crowd** (`crowd.md`).
Two to four searches of each store it will sell in for the kind, in each language's storefront; the second store gets one, for its control alone.
Record the names of the kind on each first page, released and announced alike; the crowd words; the shapes names take (one word, two, a name with a subtitle); whether each market shows names in its own script or leaves them in Latin letters; and the control for each store and storefront (screen.md "The control"), made as soon as a first page gives a name for it.

### Phase 3: The long list

Read [candidates.md](references/candidates.md) before this phase.
Produces **the long list** (`long-list.md`): twelve to twenty names of at least four types, most in the main language, each with its type and the task of the brief it carries, the user's own names among them.
Then the quick screen (screen.md "The quick screen"), and **the short list**: five to eight names that survived, of at least three types, chosen by the brief's tasks.
Where fewer than five survive, write more names once, of the types least hit, and screen them the same way; then go on with what there is.
The line to the user names the short list and what fell, with what stood in its way.
A request only to check the user's own names skips this phase: they are the short list as written, and no `long-list.md` is made.

### Phase 4: The forms

Produces **the forms** (`forms.md`), by candidates.md "A name's form in another language": for each short-listed name its form in every language, the way it was made, its other spellings, how it is said, what the spelling reads back as and what else it means there.
A form that fails its reading is changed here, as often as its reading asks, before it is screened, and each form given up is written with what it read as; one the user wrote themselves is kept, with the reading on the sheet.

### Phase 5: The screen

Produces **the findings** (`findings.md`): every form in its places (each store in that language's storefront, the second store, the web in that language), each finding graded, each name with a status.
A form other than the main form that is graded `same` goes back to phase 4 once, for another way of crossing.
A short list left with fewer than three names not `out` goes back to phase 3 once; the user's own names go on to the sheet instead, with the offer of more.

### Phase 6: The sheet

Produces **the sheet** (`sheet.md`): a row for each name not `out`, and for each of the user's own names whatever its status, with its forms, the heaviest grade in each place, the nearest name found and where, the task it carries, its risk, and a subtitle in each language where the name does not say the kind;
the recommendation, argued by the brief's tasks and by the weight of the flags (screen.md "Grading a finding"); the runner-up and what it would give instead; the names that fell, a line each; what was assumed and what stays open.

Checkpoint, in plain words: the names as a numbered list, each with its forms, what was found in a clause, and its risk; the recommendation and why; the runner-up; what was not screened; the path of `sheet.md`;
"pick a number, ask for more like one of them, add a name of your own, or change a form; after the pick I write the record and the brief for the trademark search, and take a first look at a public register if you say so".
"OK" takes the recommendation, without the first look.

### Phase 7: After the pick

Read [after-the-pick.md](references/after-the-pick.md) before this phase.
Produces **the record** (`record.md`): the pick's forms and where each is used, the findings to carry, the trademark brief, and the first look where the user asked for one or gave a go-ahead.
A first look that finds the same mark in the product's class returns to the sheet with the finding and the runner-up.
The delivery: the run folder's path, the pick with its forms, what the screen found and did not reach, the brief's next step, and that nothing was registered, bought or reserved.

## Verdicts

| Result | Verdict |
|---|---|
| A long list of fewer than four types, or a name whose distinctive word is a crowd word | Redo: the types missing; the crowd word left to the subtitle. A name the user brought is kept and `flagged` |
| The main form the same as the name of a product of the same kind, in a store it will sell in | Out; kept in the fallen names with what stood there |
| A form written by sound that reads as another word or another name in that language | Changed: translated or made anew, then screened |
| "None found" with no list of its queries, from a page of rows not read, or from a search tool's summary | Redo: the titles read on the page |
| A place planned and not read | `not screened`, with the ways tried; never "none found" |
| A form screened only in another language's storefront | Redo: in its own |
| Fewer than three names not `out` after the second pass | The sheet as it is, saying how thin it is and which bound costs most |
| A recommendation argued by taste | Redo: by the tasks and the weight of the flags |

## Hard rules

1. No name is called available, free, clear or safe to use, and none is said to be used by nobody: the most a search gives is "none found" in the queries listed, on the day.
   Whether a name can be used or registered is the trademark search's and a lawyer's, and the user will put money behind the name on what this sheet says.
2. Every form is screened where it will be read: each language's form in that language's storefront and on the web in that language.
   A result is never carried from one language's form to another's, since one spelling by sound can be a known name in the next script.
3. A finding is a title read on a page, with its address and the day.
   Rows returned are not matches, and a search tool's summary is a lead until the page is read.
4. The pick is the user's; the skill recommends.
   A go-ahead takes the recommendation as a working name and says so.
5. Nothing is registered, bought or reserved: no domain, no handle, no store page, no trademark filing.
   Each is done in the user's name and with their money, on their word, outside this skill.
6. Another product's name is read and cited, never the start of a candidate: no name is made by changing a letter or a word of one met in the crowd or the screen.

## Terminology

| Term | Meaning |
|---|---|
| Kind | What the product is in the two or three words a buyer would search for it with, in each language (a habit app for plant care, a cozy puzzle game). Two products are of the same kind when a buyer looking for one could take the other for it. A store's category is wider and is not the kind. |
| Crowd, crowd word | The names the kind already carries on the store; a word, or its translation, that stands in three or more of them, the kind's own words among them. |
| Type | What a name is made of (candidates.md "The types"). |
| Main language, main form | The language of the market that leads (candidates.md "The main language"); a name as written in it. A name the user wrote is its own main form. |
| Form, spelling | A name as written for one language: kept, by sound, by meaning or made anew. Its other spellings are the ways buyers may type that same form. |
| Place | Where a form is searched: a store it will sell in, the second store, the web. |
| Storefront | A store as one market sees it: its country and its language. |
| Route | How a store's search is read: its API, its page by a plain request, its page in a browser. |
| Control | A search for a name known to be in the store, made the same way, that must find it. |
| Same, near | The same name once case, spaces, hyphens, marks, a leading article and a subtitle are set aside; a name a buyer could take for it (screen.md "What counts as the same and as near"). |
| Status | `out`, `flagged` or `open on the day`: what the findings leave of a name. |
| First look | A search of a public trademark register for the pick, read as leads; not a clearance. |
