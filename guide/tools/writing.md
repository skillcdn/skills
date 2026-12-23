# Writing skills

How the pack's rules for text are kept in one place, for authors.
What the skills share at run time is the document set [`docs/writing/`](../../docs/writing/README.md), which agents read; this page says what goes there and what stays in a skill, how a skill reads the set, where the skills disagree today, what the `writing/` area holds, and how the set is tested.

## What is shared and what stays in the skill

| In `docs/writing/` | In the skill |
|---|---|
| `readers.md`: the reader and what they do with the text, the language and the terms, the register and the voice | The form its medium gives each rule: the deck's slide strings and blocks, the minutes' sections and their terms, the card news build's counts per line from the spec, the ad's hook table |
| `sentences.md`: one idea a sentence, a lead and a plain sentence, titles and headings, what is cut, rewriting | Every limit of one medium (characters per line, words per cue, pages) and every layout rule |
| `facts.md`: nothing the inputs do not hold, a figure, what is to be confirmed, a hedge, a quote and a claim, dates and names | Its hard rules, in its own form |
| `outside-readers.md`: what stays inside the organization, how tools and products are named, another party's words | |
| `house-style.md`: the characters and heading forms an organization bans, the question, where the answer is kept, how it is checked | |

A sentence that is true of a text in any medium is in the set; a sentence true of one medium stays in its skill, and a rule only one medium has is named in the set with its medium.
A skill carries what it cannot work without, so it keeps the form its own medium gives each rule, and that sharper list wins there (the set's README, "Each medium's own list").
Text that reads as machine-written is `docs/variation/not-ai.md`, "Signals in words", which the set links and does not copy.

## How a skill reads the set

A skill that writes a text a person reads names the set's pages at the phase that writes, read before the first draft.
It links and does not include them: the pages together are larger than what most skills may add to a load, and the deck skill must stay in two pages.
A skill of the `writing/` area includes the pages its runs need where it stays within the size a command prints whole, which the format allows a skill of any area for a page of the root's `docs/`, and links them where it does not, as the news script does (`writing/SKILLCDN.md`).
A skill repeats no general sentence of the set and keeps what its medium adds.

## Where the skills disagree today

The set states each as it is, not smoothed over:

- **Where the house style's answer is kept.**
  The minutes and the quotation skills record the organization's answer for the next run; the deck skill keeps it in the deck file and asks again (`house-style.md`, "Where the answer is kept").
- **Naming tools.**
  The minutes name the organization's own tooling by a generic noun; a proposal deck names the tools the work stands on by their real names.
  Both are right for their document, and `outside-readers.md` gives each its row.
- **The hedge and the reading.**
  No skill is wrong: the rule was said from several sides, a news post printing no reading of the agent's own and a research report's readings being its findings.
  `facts.md` has one table with a row for each, under its own sentence, "A hedge belongs where the source is hedged".
- **The default language.**
  The minutes take the language of the notes, the research reports the user's language whatever the ads are in, the topic brief the language asked for or the market's.
  `readers.md` states the three as cases of one rule, the reader's language.

## The area and its skills

`writing/` holds the skills whose result is the text itself, read or heard as it is: a news script, an article, a report, a self-introduction, a briefing ([roadmap.md](../roadmap.md), "M9: Writing").
A skill whose text is a part of another area's job stays in that area (the launch posts in marketing, the opportunity brief in product) and reads the same set.
A writing skill states only what its kind of text adds: the parts of the text and their order, the questions it asks, its checkpoint with the text itself, and its review.

## Testing

The method is that of every family ([skillcdn.md](skillcdn.md#testing)); the set adds:

- The skills that link the set were read against it by a fresh agent and not run end to end: a run of each is owed, except where its coverage note names one.
- A change to a page of the set is dry-read against the skills that hold each medium's own list: a sentence that contradicts a skill's own rule is a finding, about the set or about the skill.
- It is a change under every skill that names the page, and it changes the served digest of a writing skill that includes it.
- A request for a text with no skill ("write a press release for this") is a case of the finding round ([finding-rounds.md](../finding-rounds.md), "The requests of the round"): the agent says no skill fits and names the set as what it would write by.
