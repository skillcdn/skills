# The pictures: which to draw, what a box says, the labels and the marks

Phases 1, 3 and 6 read this file: how a game's design is cut into pictures, what goes in a box, how boxes are labelled, what each of the four marks means and where its truth is, and how a correction changes a picture.
How a page is written and drawn is [pages.md](pages.md).

## A choice picture, before any set

The picture people answer most readily is not one of what exists but one that lets them choose: drawn for one question that is being decided now, at any time, and the only kind drawn while the game's core still changes.
Between cores it says which are built for the next look: how one plays is decided by playing them side by side.

- Two or three options, side by side, each in the same frame at the same size, shown on the same example at the same moment of play: the same three customers, the same hand, the same enemy.
- One thing differs between them, and only that is marked (pages.md "A choice picture"); what is the same in all of them is said once, in a line above them.
- An option is named in its heading by a short letter of the page's language (A, B, C) and a few words, and is a box marked proposed with a label of the picture's letter; what stands inside it is plain parts with no labels of their own.
- Its numbers come from the data where the build has them, and a number an option would change is typed, since it is the proposal.
- Where the choice is about how something looks at the size the game shows it, the options are also shown at that size, beside the enlarged ones.
  A look cannot be chosen from an empty frame: a picture the person or the art's maker supplied is shown, tagged as temporary, and the run makes none.
- The person's pick is the option as drawn and worded: a condition added afterwards makes a new option and a new picture.
  The picked option becomes a decided box with who and when; the others leave the page, their labels retired and named in a comment beside it, and the picture as it was shown stays as the record of what was chosen between.

## The set

Drawn once the core is settled (the person who decides it has played it and goes on), or on the person's word: before that, most of a set is out of date at the next change and is not drawn again.
Two kinds of picture, each answering one question, which is printed under its title.

**Flow pictures** show what happens in time, one for each scale the game has.

| Scale | Its question | Its boxes |
|---|---|---|
| Inside one session (a level, a round, a day of play) | What happens from the first input to the result, in order? | The steps, each with its length and what the player decides there; where it branches; how it ends |
| Between sessions | What does a result give, and what is chosen before the next session? | Rewards, choices, what opens and what is lost; the way back into a session |
| The player's whole way | What does the player meet, from the first launch to the end? | When each system first appears, what is taught when, the ends |

A scale gets a picture when the game or its design has it: the second where something carries from one session to the next, the third where the game has a beginning and an end beyond repeated sessions.
A scale the design names and nobody has worked out still gets its picture: its boxes are open, which is what the picture is there to show.
A design that speaks of one scale gets one flow picture.

**System pictures** show what exists.

- One for each kind of content the data holds (characters, places, items, enemies): every member in a box of the same shape, with its numbers and its art, so that two members are compared at a glance.
  The boxes are drawn by a loop over the data.
- One for each set of rules a player must understand to play (what is random and with what odds, the economy, how a contest is resolved): the rule as a small table or a worked example, read from the data.
- One for the premise and the principles: what the game is about in a line, what a choice is measured against, what the game refuses.
  Its boxes are decided, open or proposed; nothing there is built.

A small game takes a handful of pictures and a larger one a dozen.
A picture holds what a person reads in a minute, about twenty-five labelled boxes at most; a system with more members is split along a line the game itself draws (what the player owns and what the world holds, the tutorial's part and the rest), never at box twenty-six.

The list comes from the game, not from this page: read how the build loads its data, and each file or table that holds a kind of thing is a candidate system; follow one session from its first input, and each time the kind of decision changes is a step of the flow.
With no build, the design's own headings are the candidates.

## A box

A box is one thing: a step, a member, a rule, a question.
It says its name, its numbers and at most one or two short lines, in the team's own names for things.
The reason for a choice, its history and the alternatives stay in the design documents: a box that needs a paragraph is a document, and people stop reading the picture.

- A member's box shows the same facts in the same order as its neighbours, as a small table.
- A step's box says what the player does or decides, and how long it lasts.
- An open box is written as its question ("Does a storm shorten the day?"), a proposed one as the suggestion, so that "yes" is an answer to it.
- A box may hold boxes: the outer one carries its own label and mark, and its members theirs.
  Around members drawn by a loop, the outer box takes a letter of its own (pages.md "Loops").

## Labels

A label is a letter or two for its picture and a number: `D1`, `D2` for the day's flow, `K11` for a creature.
It is unique over the whole set and drawn in the corner of its box, so that a correction can name it.
People mostly answer in their own words, or by an option's letter: the run matches what they said to its label and says in its reply which box it took it for, and nobody is asked to answer by label.
What a label is for is the weeks after: a box that keeps its label can be found again from an old message, a task or a commit.

- Numbers follow the reading order when a picture is first drawn.
  A box added later takes the next free number of its letter, wherever it sits; the ledger (`labels.tsv`) shows what is taken.
- A box drawn from the data by a loop gets its label from the ledger by its key in the data (pages.md "Loops"): the same member keeps the same label at every draw, and a new member takes the next number.
- A label means one box for good.
  A box taken out retires its label in the ledger, and a retired label never goes to another box.
  Nothing is renumbered to close a gap.
- A box that moves to another picture keeps its label.
  A box that is split keeps its label on the part that still means what the label meant; the other part takes a new one.

## The four marks

Every box carries one mark, drawn as a word and a border, and the legend counts them.

| Mark | The box is | Its truth is | Written |
|---|---|---|---|
| built | In the game today | The data and the art the build reads, at the commit the picture names | By an expression over the data; a claim in words inside `holds` |
| decided | Agreed, and not in the build | A record of the word of the person who decides: a design page's line marked decided, a decision on a task board, their message | In the box's words, with who, when and where in a comment beside it in the page |
| open | Not decided | Nowhere yet | As the question, with who answers it where that is known |
| proposed | A suggestion | A document's statement nobody has confirmed, the run's own idea, or anyone's that the person has not answered | As the suggestion; it stays proposed until the person says yes or no |

Which mark a thing gets, in this order:

1. The build reads it from its data or shows it as art today: built.
2. A record shows the person who decides saying it: decided.
   A design page that carries marks of its own is followed line by line: its decided, proposed and open are these.
3. A document states it, without a mark and without such a record: proposed, in the document's words.
   A whole document is the decider's word only where they say so, which is one of phase 1's questions.
4. It is a question, or nobody states an answer anywhere: open.

- Built says what the build holds, not that anyone wants it so.
  Where the build and a recorded decision differ, the box shows the build's value, marked built, with a `wanted` line for the decided one (pages.md "Numbers from the data").
  The delivery names the label; which of the two is right is the person's to say.
- A document that says a thing "is" in the game is not the build: the data is.
- Silence is not a yes: a proposal shown at a checkpoint and not answered stays proposed.
- A line marked inside a box (a `wanted` value, a suggestion beside a built fact) has no label of its own: it is pointed at by its box's, and the draw counts such lines apart from the boxes.
- A fact the build holds outside its data files (a constant in a script, a value in a scene) is read by the tool's own reader where a pattern finds it (pages.md "The game's own reader").
  Where none can, the box is written by hand, marked built, and the README lists it under what a draw does not refresh, with the file it was read in and the day.

## Corrections

A correction names a label and says what should be there: "D4: three, not four", "T2, yes", "drop K11".

| The box is | The correction | What changes |
|---|---|---|
| open or proposed | A yes, or an answer, from the person who decides | The words become the answer and the mark becomes decided, with who and when in the comment |
| proposed | A no | The box goes and its label is retired; or it becomes open again where the question stands |
| decided | Other words | The words change, the mark stays, the comment gains the new day |
| built | Another value | The picture cannot say it by hand. The box keeps the build's value and gains `wanted(<the entry>, <the value>)`, which draws a line marked decided with the new value for as long as the data says otherwise. The change to the game is a task for whoever makes it, named in the reply; once the data agrees, the draw prints a note and the line is taken out of the page |
| any | "Drop it" | The box goes and its label is retired |
| none | A thing the pictures lack | A new box with the next number, marked by where its truth is |

A correction from someone who does not decide is a proposal: the box gains a line marked proposed with their words and their name, and the person who decides is asked.

After each round the pictures that changed are drawn again and looked at, and the reply shows them with one line a label: what it said, what it says now.

## When the game moves

- A number or a piece of art changed: draw.
  No page is edited.
- A member was added to the data: its box appears at the next draw where its picture loops over the data, with a new label, which the draw writes into the ledger.
  A member that left: the draw stops on its label, which is retired in the ledger.
- A draw that stops, or that prints a finding (a new member that no longer fits its row), is fixed in the page it names: the sentence that no longer holds is written again, the row is given another line.
- A decided thing was built: its box takes the expression over the data and the mark built, and the comment keeps when it was decided.
- A new kind of content or a new scale appeared: it enters the list, as its own picture or as boxes of one that has room.
