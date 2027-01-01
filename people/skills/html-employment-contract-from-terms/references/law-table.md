# The law table: finding the law of a place and writing down how it was read

How phase 3 looks up the law that governs the documents, what a row of `law.json` says, how sure each row is, and what to do for a place this skill has no page for.
A place's page ([korea.md](korea.md), [us-federal.md](us-federal.md) with [us-texas.md](us-texas.md) or [us-california.md](us-california.md)) lists what to look for and where; the answer is read again in every run.

## What a page of this skill is worth

A page names the topics, the provisions and the sources.
What it says a provision held was read on the day it gives, and laws, wages and thresholds change, most of them on 1 January.
So a row is never copied from a page: the provision is opened today, and the row says what was read today.
Where the source cannot be reached today, the page's sentence may stand in the row with `read` set to `unconfirmed` and the page's own day named in `why`.

## Which version

- The terms are held to the version in force on the day the work starts, not today's; a rule on how a paper is made (what is given at the signing, "contracts entered into from") to the day it is signed.
  A contract signed in December for January is read against January's text, and by December's rules on signing: look at the source's list of versions or its notes for an act already passed with a later start.
- A change that starts during the first year is a row of its own, with `applies` set to `if` and the date in `why`.

## How a source is read

In this order, stopping at the first that shows the provision's own text:

1. The government's own site for its laws, in a browser the agent drives where a plain page reader gets only a frame or a refusal.
   `read` is `original`.
2. Another site that carries the full text, with its version held against the official site's header (the date in force and the act's number, where the official page shows those alone).
   `read` is `copy`.
3. An account of it: an agency's guide, a press release, a search result.
   `read` is `summary`, and `source` is that account's own address.
   It says where a professional should look: no figure of a paper rests on it, and a wording only with the user's word, named to them as unconfirmed.
   An agency's own page is `original` for what that agency sets itself (a yearly rate, a form, its guideline), and a summary of an act it explains.
4. Nothing.
   `read` is `unconfirmed`, and `source` says where it was looked for.

A search result is a pointer and never `original`, however exact its words look.
A site that refused the browser as well, or the page reader where there is no browser, is not asked again in the run: take the next source.
Ask a site for one page at a time: several refused a batch.
A page reader that gives an account in place of the text is asked for the sentence itself, or given yours to compare word by word; a PDF it cannot read is saved and read with a PDF library.

## A row

`law.json` is one object: `place`, `lang` (the language of the person who decides, `ko` or `en`), `title`, `about` (the employer's size, the place, the start date), `asOf` (the day of the reading) and `rows`.
[law.example.json](../assets/law.example.json) shows the shape.

| Key | Says |
|---|---|
| `id` | A short name the clauses cite as their `basis`: `kr-lsa-17`, `us-dtsa`, `us-tx-payday` |
| `place` | Whose law it is: `KR`, `US`, `US-TX`, `US-CA`, `US-CA-LA`. The helper takes the table's own place and those above it |
| `topic` | The subject, in the words of the person who decides |
| `provision` | The act and the article or section |
| `inForce` | The day the text read took effect, or the version the page shows ("current through ...") ; "not shown" where it shows none |
| `applies` | `yes`, `no` or `if`, for this employer and this person |
| `why` | The fact that decides it: the number of employees, exempt or not, a term or none |
| `effect` | What it does to the documents: what must be written, given, left out or kept |
| `source` | The address the text was read at; for provisions on several pages each address, with a space between |
| `read` | `original`, `copy`, `summary` or `unconfirmed` |
| `checked` | The day it was read, or looked for, as `2027-02-20` |

- A rule that does not apply gets a row too, with `applies` set to `no`: the person sees that it was looked at, and the helper stops a clause that rests on it.
- One row for each thing that decides something in the papers, so that a clause can cite the one it stands on: an act that decides four things is four rows.
  What decides nothing here shares a row: the articles of one act that do not apply to this employer, the filings the employer makes on its own.
  Provisions that decide one thing together share one as well, an article with its decree or three sections on the last pay.
  A plain hire comes to some thirty to fifty rows: a table nobody reads to its end hides the rows that matter.
- Where there is no rule, `provision` says so with what was read ("none found in Labor Code chapters 52 and 62"), `applies` is `no`, and `read` says how that was read.
- A rule the paper only borrows, as a list of holidays for an employer it does not bind, is `yes`, and `why` says that the parties agreed to it.
- Where one row names an act and its decree, `inForce` gives both days.
- Where two versions of an act start on one day, compare the articles in both and name the act's number that was read.
- A rule that holds of itself and gets no clause, because the law does the work or nobody wants one, is `yes`, and `effect` says that nothing is written.
- A rule of another place has no row.
- `python render.py --law-table law.json --out <folder> --png` prints the table for the person; without the helper, write the same columns as a table in the message.

## What the person is told about it

At the checkpoint: how many rows were read in the original, in a copy, in a summary and not at all; the rows that decide something they asked for; and the rows below `copy`, one line each, as what a professional should confirm.

## A place with no page here

The method is the same, and the topics are these.
Look for each, at the government's own site for its laws and its labor agency's, and write a row even where the answer is that there is no rule:

1. What must be given in writing at hire, by when, in which language, on whose form.
2. The lowest pay, and overtime: who is outside it, by which test.
3. What turns on the number of employees.
4. Hours, breaks, weekly rest, public holidays, paid leave, sick leave.
5. How and when pay is paid, what may be taken from it, the statement that goes with it.
6. Trial periods and fixed terms: how long, what they change.
7. Ending: notice, reasons, final pay, anything owed at the end.
8. What a clause may not do: penalties, waivers, limits on working elsewhere, on leaving, on talking about pay or reporting a wrong.
9. Confidentiality, and what the agreement must say for its remedies to hold.
10. Who owns inventions and works, and what an assignment may not reach.
11. Personal data: what needs no consent, what needs a separate one, what may not be asked.
12. Electronic signature: whether it holds for this kind of document, what the parties must have agreed, how long it is kept.
13. Which papers an employer there usually gives, a contract, a letter or a set.

A country's federal or national rules are one table with its state's or its city's: the place code grows by a part (`DE`, `DE-BE`), and a row names whose rule it is.
Say at the checkpoint that this skill has no page for the place, and that a professional there reads the documents before they are signed.
