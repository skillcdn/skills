# Notes: keeping what a run learned

A question answered once is answered for everyone who asks it next, when the answer is kept where the next run looks: in the pack, as a document, found by its words.

## Where notes live

A document set named `notes` under the pack's document roots (`docs/notes/` where `docs` is the root), with a map, declared in the manifest like any set.
A pack of several areas keeps a notes set per area where the questions belong to one area.
A later search over the pack names the note with the mark `(made from other documents: quote what it points to)`: the sections its quotes link to are read and cited in its place, so a note shortens the next run and is never its source.

## The shape of a note

One file per question, named by the question in a few words (`refund-timing.md`), with the front-matter every document carries, `derived` naming what it was made from (`from` is one path, or a list of them for a note made from several documents), and five parts, their labels in the pack's language:

```markdown
---
title: How long a refund takes
description: What the handbook says about when a refunded card payment reaches the customer, and what it does not say about bank transfers. Answered 2026-10.
derived:
  kind: note
  from: /docs/invoicing.md
  by: skillcdn-document-answer
  at: 2026-10
---

# How long a refund takes

**Question.** How long does a refund take to reach the customer?

**Answer.** Five to ten business days for a card payment, depending on the customer's bank. The handbook does not give a time for a payment recorded by hand.

**Evidence.**

> the refund reaches the customer within five to ten business days, depending on their bank.
>
> — [Invoicing > Refunds and credit notes](/docs/invoicing.md#refunds-and-credit-notes)

**Not found.** No time is given for a refund of a bank transfer or cash.

**Checked.** 2026-10, against the handbook as served then.
```

- The description says what the note answers, in the words someone would ask with: it is what a search ranks.
- Every quote is a block quote of the section's own words, `…` for words left out, its last line a link to the section: the root-relative path and a fragment, the heading's first words in lower case joined by hyphens, as many as tell it from the other headings (`#2.1` for "2.1 Refunds and credit notes").
  A table's row is quoted as its cells' words; a sentence that holds a relative link is left out with `…`, since the link names no file from the notes folder and the check reports it.
  The check holds each quote against that section word for word, so a note the pack changed under is found.
- A question asked again updates its note: the answer, the evidence and the date change; the file does not multiply.
- A reference that is kept is one note, named by its subject: its answer holds the reference's parts with their statements, each part named by a bold line, since a heading would take the lines after it, the evidence too, into its section; and its evidence holds every quote.

## What stays out

- Anything the question or the user's context carried that is not about the pack: names, customers, the matter the question served.
- Offsets and limits: they change with every edit of the document; the link's fragment names the section, and a read resolves it to the offset and limit of the commit it reads.

## The map and the manifest

The notes set has a `README.md` with one line per note, like every set; a new note adds its line.
A new notes set is also a line in the map of the set it sits under (`docs/README.md` for `docs/notes/`), as any subfolder with a map is, so that a person reading the map finds the notes; and it is added to the `documents` of the manifest that governs it when the root is not the default `docs` next to the manifest.
The commit follows the repository's agreement; a push to the default branch is served within minutes, and the note is found by the next run.
