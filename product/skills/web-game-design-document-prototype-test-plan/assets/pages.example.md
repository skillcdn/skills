# The three files of a run, with placeholders

`notes.md`, `one-page.md` and `prototype-tests.md`, in the order they are written. Angle brackets are placeholders and every value is one: none is a finding. A part with nothing to say is written "none", so that the next reader sees what was looked for. The files are in the person's language; the marks are translated once, in the legend, and the codes stay as they are.

## notes.md

```markdown
# Notes: <working title>
Written <YYYY-MM-DD>. The page: one-page.md. The test plan: prototype-tests.md.

## Frame
What the person has said, in their words:
- "<their sentence>" (<who: name or role>, <day>, <where: the request | a file | a link>)
- "<their sentence>" (<who>, <day>, <where>)
Working sentence: <what the player does, on what, and what happens because of it>.
Nobody has spoken to: <the scene | the loop's lengths | the rules | the scope | what it will not do>.
Decides what the game is: <who>. Plays each build: <who>.
Means: <n> weeks at <n> hours a week, built by <who>; outside the team: <n friends, n strangers, where from | none within reach>; rules run with no screen: <yes | no | not known>. Assumed, not said: <which of these>.
Store: <store>, <said by the person | assumed from the platform>.

## Nearest games
Searched <day>: <web search kept to the store: the words>; <the store's search by tags: the tags>; <the list or roundup read>.
| Game | Its own sentence | Released | Price | Languages | Sign of sales | First screenshots show | Shares | Ours shows, theirs does not | Address, day read |
|---|---|---|---|---|---|---|---|---|---|
| <name> | "<its short description's first sentence>" | <YYYY-MM-DD> | <full price, currency, country read from> | <languages> | <n> reviews | <what is on the screen | not seen: the reader shows no pictures> | <rule, rule> | <what is seen and heard in play> | <address>, <day> |
Twin: <name: the verb, the object and the twist it shares | none found>.
Named and not opened: <name: why | none>.
Opened and set aside: <name: why, in a few words | none>.

## Reasons of the proposals
- <code>: <why, in a line> <the alternative, where one was named>

## Tasks for people
- <who>: <play <game> or its demo and read its reviews | read the rating rules of <market> | find <n> people who have not seen the game>, by <when>

## Cut from the page
- <a line that did not fit, and why it is not on the page>

## Questions asked and answered
- <the question> → <the answer, who, day | no answer: the default taken>
```

## one-page.md

```markdown
# <Working title> on one page
<YYYY-MM-DD>. Marks: [decided: who, day] the person's own word; [proposed] the run's suggestion until they say; [open: who answers] not yet answered; [built: build] a build shows it. Correct a line by its code.

**H1 <The hook line: what the player does and what happens because of it.>** [<mark>]
H2 <A sharper line the run proposes, where H1 is the person's own.> [proposed]

| | | |
|---|---|---|
| F1 | Working title | <title> [<mark>] |
| F2 | Genre | <as the store's tags say it> [<mark>] |
| F3 | Store, platform, weakest machine | <store>, <platform>, <machine> [<mark>] |
| F4 | Price | <price band of the nearest games, <country>, <day>>; ours <price> [<mark>] |
| F5 | Languages on day one, markets | <languages>, <markets> [<mark>] |
| F6 | Tone and look | <a few words> [<mark>] |
| F7 | One session | <minutes> [<mark>] |
| F8 | Built by | <who>, <n> weeks at <n> hours to the prototype [<mark>] |

## The opening scene [<mark>]
- S1 <The input: what the player does first.>
- S2 <The response: what is seen and heard.>
- S3 <The consequence: what has changed, and what the player now wants.>
Picture of the play screen: <file | none yet>.

## The loop [<mark>]
<verb> → <verb> → <verb>
- L1 A moment, <n> seconds: the player decides <what>.
- L2 A session, <n> minutes [<its own mark, where it differs>]: <what builds up>; it ends when <the end rule and its cap>.
- L3 A run, <n> minutes: <what is chosen between sessions>.
- L4 Between runs: <what carries over | nothing>.

## Rules of the first session [<mark>]
- R1 <Rule.> The other option is right when <...>.
- R2 <Rule.>
- R3 <Rule.> [open: <who>] <the hole, as a question>
- Later: R4 <rule, back at stage <n>>; R5 <rule>.

## Scope [<mark>]
| | | Prototype | <Demo> | <Full game> |
|---|---|---|---|---|
| C1 | <kind of content> | <n> | <n> | <n> |
| C2 | Not in it | <list> | <list> | |
C3 Not counted above: <tutorial, settings, saving, controller: owner | not planned | open>; <a font and a native reader for each language>; <sound and music>; <store page with pictures and trailer, age rating, the store's review>.

## Will not do
- W1 <A temptation refused, in one line.> [<mark>]
- W2 <Where an age rating turns on the look: how far the game goes.> [<mark>]

## Nearest games
N1 <Name> (<what it shares>), N2 <name>, N3 <name>. Ours shows <what is seen and heard in play> and they do not. <A twin, first, where there is one.> <n> pages opened <day>; the rest is in notes.md.

## Risks [<mark>]
- K1 <A way the game fails, as a plain sentence.> → T1
- K2 <...> → T2
- K3 <...> → not tested in the prototype
- K4 It cannot be made in the time. → T3

## People
- P1 <Who> decides <what>. <Who> plays every build.
- P2 The plan needs <whose hours, how many a week> [<mark>].

Notes: notes.md. Test plan: prototype-tests.md.
```

## prototype-tests.md

```markdown
# <Working title>: what the prototype must show
<YYYY-MM-DD>. From one-page.md of <day>. Pass marks and rule: <not agreed yet | fixed by <who> on <day>, before the first build was seen>.
Means: <n> weeks at <n> hours, built by <who>, played by <who>, outside the team <who, how many | none>, simulator <yes | no>. Assumed: <which>.

## Stages
| Stage | Week | What is seen | The question it closes | Who judges, how it is shown |
|---|---|---|---|---|
| 1 | <n> | <the smallest playable form of the opening scene> | <question> | <who> plays; a short clip for <whom> |
| 2 | <n> | <what is added> | <question> | <who> |

Retests: <row, week, its new people | none planned>.

## Rows
| Row | Stage | Risk | Look or measure | Way | Passes when | Luck passes it | A miss leads to |
|---|---|---|---|---|---|---|---|
| T1 | <1 | each> | K1 | Look | <who> plays and is asked "<the question>: <answer | answer | answer>" | <who> answers "<answer>" | | <the action> |
| T2 | 1 | K2 | Measure | <the way, with n people, who they are>; then asked "<the open question>" | <k of n>, floor <rate>, from <the page | a benchmark, address, day | the run's own judgment> | <one time in n> | <the action, the week of the one more test, and its new people> |
| T3 | each | K4 | Measure | The day each stage is seen, set against its week | No stage more than a week late | | The scope is narrowed: <what goes first> |

Must pass: <rows>.
Changed rows: <~~T2~~ → T5, <day>, <the reason> | none>.

## Not tested in this prototype
- <K3>: <why: no means | cut by rank | after the prototype>; testable with <what>

## What measuring needs
| Needed | For row | Owner | Ready by stage |
|---|---|---|---|
| <a local log of these events: ...> | <row> | <who> | <n> |
| <n people who have not seen the game> | <row> | <who asks them | open> | <n> |

## The rule
Applied after each stage to its rows.
- Go on: <the must-pass rows passed, and at most <n> of the others missed>.
- Fix and test once more: <which result>; the fix is <the row's action>, tested again at <stage | a fix of <n> weeks after the prototype>.
- Change direction or stop: <the same must-pass row missed again after its fix>; <toward what, where a control was played>.

## After the prototype: the market
<none asked>
| Row | Way | Pass mark | From |
|---|---|---|---|
| <M1> | <the store page's wishlists after <n> weeks> | <number> | <benchmark tier, address, day | own judgment> |

## Record
| Stage | Day | Shown | Said (who: the point) | Rows: result against pass mark or answer | Outcome by the rule | Changes before the next stage |
|---|---|---|---|---|---|---|
| | | | | | | |
```
