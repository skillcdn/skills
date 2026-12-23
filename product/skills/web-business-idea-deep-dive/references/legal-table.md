# Law: the risk table, the design principles and the questions for a lawyer

How the law branch finds the laws and the platforms' terms an idea meets, cites each by its article, its case or its clause, weighs what it read, and writes the risk table, the design principles and the questions a lawyer is asked.
Read by the law branch and before the review's law section is written.
The section is research that prepares a consultation; it replaces none.

## The head

The law note and the review's law section both begin with one sentence, in the user's language: this is research into public sources for a lawyer to check, and not legal advice.
Nothing in the section is phrased as permission.

## What to look for

The law is the country's the idea is sold in, and where the material or the buyers are in another, that one's too; where the seller is based in a country other than its buyers', the seller's own country's as well.
The buyers' countries are the main ones the first checkpoint named, two at most; the others are listed as not researched.
Ask of the idea, in this order, and research what each answer names:

- **What it sells:** is the product or the service one that needs a licence, a registration or a qualified person to offer; is the claim it makes one that is regulated.
- **What it is made from:** who holds rights in each kind of material (copyright, a database's maker, a person in their data or their image), and what the terms of the service it comes from allow.
  Every kind of material the idea line names is asked this, and every route the supply note adds.
- **How it sells:** what the market's rules on selling to consumers ask (information before the sale, withdrawal and refunds, subscriptions, advertising claims).
- **Where it sells through:** where the idea sells through a store, a marketplace, a payment or an ad platform, what its terms and its documents for sellers require: who may sell there and what they must prove, its cut and how and when it pays out, what a listing must disclose (a rating, the use of generated material), what an account may and may not do (who signs in, automated use).
- **From where it sells:** where the seller and its buyers are in different countries, what the seller's own country asks of a sale abroad (a registration, receiving payment from abroad, the tax on that income) and what the buyers' country asks of a seller from outside (tax collected at the sale, a representative).
- **Whom it serves:** minors, patients, borrowers, members of a regulated profession, and what protects them.
- **What the product does by itself:** rules on automated output where the market has them (disclosure, liability for what is generated).

A question the idea does not raise is written as not raised, in a line.

## What counts as a basis

| Basis | What it is | How it is used |
|---|---|---|
| `statute` | The article's text at the official portal of the country's law | Quoted by article number with the address; the text is read, not a summary of it |
| `case` | A court's decision by its case number, at the court's or the official portal | Cited with what was decided and on which facts; a case on other facts is said to be one |
| `guideline` | A regulator's published guideline, ruling or answer | Cited with its date and the body that issued it |
| `terms` | A platform's terms, its agreement with sellers or its published policy, at its own address | Cited by section or clause, with its effective date or version. It binds as a contract with the platform, not as law, and a risk that rests on it says so |
| `commentary` | A law firm's article, a textbook's page, press, a blog | A pointer to the four above. A risk that rests on commentary alone is marked so and becomes a question |

The first three are graded `official` in the note; terms are graded `announced`, the platform's own word; commentary is graded `press`.
The day each page was read goes in the sources, since an article is amended and a case is overturned.

## The risk table

One row a risk:

| Column | Holds |
|---|---|
| Law | The statute and article, the case number, or the platform's terms and their clause, with its address |
| What meets it | The part of the idea, or the supply route, that the law bears on |
| How sure | `clear`, `disputed` (the sources disagree: both are written) or `unknown` (nothing firm was found) |
| Design that avoids it | What the product or the business does so that the risk does not arise, or "none found" |
| Basis | `statute`, `case`, `guideline`, `terms` or `commentary` |

A risk is never left out because it is uncertain: `unknown` is a row.
A table of more than ten rows is split by the questions above, each part under its own heading.

## Design principles

A short list drawn from the table's fourth column, each principle naming the rows it answers, in the imperative and about the product: what users may bring, what is never passed on, what is shown before a sale, who signs off.
The changed form of the idea is written from this list.

## Reading a statute

Read the article in force on the day, on the country's official portal, and cite its address.
A country's portal is found by a search in its language for its official legislation database; a commercial database or a law firm's copy of the text is a pointer to it, not the source.
Korea's portal (`law.go.kr`) gives a plain fetch only its frame: dump `https://www.law.go.kr/법령/<name>` headless to find its `lsiSeq`, then dump `/LSW/lsInfoP.do?lsiSeq=<n>` with time for its script to run (checked 2026-11; [headless.md](/docs/browser/headless.md) has the dump).

## Questions for a lawyer

Six to ten, in the order of what the verdict rests on; where more rows must become questions, rows that turn on the same facts share one, and the rows of routes the changed form does not use stay in the law note, said so:

- Every row that is `disputed` or `unknown`, and every row whose basis is commentary alone, is a question.
- Each names its row, states the facts of the idea it turns on, and can be answered: "May we <do this> with <this material> for <these buyers> under <article>?", not "Is it legal?".
- The last asks what the research did not think to ask.

## What the section never says

- That something is lawful, allowed or safe, without a row that carries it.
- A conclusion where the row says `disputed` or `unknown`.
- A penalty or a likelihood of enforcement that no source states.
