# Recall over time: cards, boxes, what is due today

What a course brings back and when: what gets a card, how a card moves between boxes, which rows a sitting takes and how many, the form a recall item takes at each box, what counts as recalled, the mistakes that come back, and the check at the end of a round. Read before a course's records are set up, and by a skill that adds its own forms of recall. The records' columns are in [`/docs/folder/layout.md`](/docs/folder/layout.md) "Starting values by kind"; the sitting around the recall is [sitting.md](sitting.md).

## What gets a card

Something the learner met in their own sittings and wants to keep, in the form it was met, with what stood around it. Never a list brought in from outside. The learner guesses its meaning first, and the card is written after the answer. A sitting adds five at most, and none while more is due than two sittings can take.

A new card is in box 1 and due the next day. `own_example` is the learner's own sentence: empty on the day the card is made, written the first time the card comes due.

## A card's life

A card recalled moves up a box and is due again after that box's days: 1, 3, 7, 16, 35. A card missed goes back to box 1 and is due tomorrow. A card recalled in box 5 is known: its `due` is emptied and it leaves the review. Missed later in use, the same row goes back to box 1 and is due the next day.

## What a sitting takes

The rows of `cards` and `errors` whose `due` is today or earlier, the oldest first, up to the cap in the plan: five for a sitting of ten minutes, eight for fifteen, ten for twenty, until the course knows the learner's own pace. The rest wait for the next sitting. Nothing is called late, and the cap does not grow after days missed.

## The form of an item, by its box

The learner produces the item; picking it from a list is for the lowest step only. The box sets the form, so that one recall mixes forms and none has to be remembered from the last sitting:

| Box | A card | A mistake |
|---|---|---|
| 1 | The meaning is given, the learner says the item; then a sentence of their own with it, which is `own_example` | A line that holds the mistake, to put right |
| 2 | A gap in a new sentence | A short line of their own language to put into the subject's |
| 3 | A short line of their own language to put into the subject's | A sentence of their own that needs the form |
| 4 | A sentence of their own in a situation the tutor names | |
| 5 | The meaning alone, cold | |

The whole recall is one numbered list, answered in one reply, and its result comes back as one table of short cells ([display.md](display.md)).

## Recalled or missed

Recalled: the right item came, in a form that fits. A slip of spelling is recalled, and the spelling is shown. Missed: no answer, another word, or the item in the wrong sense. A missed row gets the answer in the result, the learner writes it once in their next reply, and nothing more is said of it.

A sentence of their own is judged on the item alone: it counts when the item is used in the sense of the card. What else is wrong in it is put right under the result table, as a list of the sentences with the fewest changes, each in bold, with no remark and nothing to copy. The sentence of the first recall in which the card was recalled, so put right, is what `own_example` keeps; later ones are not kept, and a card that was missed keeps the field empty until it is recalled. A recall is not a writing task, and its sentences are neither marked nor counted as mistakes.

## Mistakes that come back

A mistake made twice is a pattern and gets a row of `errors`: a short slug, its kind, the learner's own wrong line and the right one, `count` 2, `box` 1, due in three days. Produced right when it came due, it moves up a box and is due after that box's days: 3, 7, 30. Right in box 3, it is settled and its `due` is emptied. Missed at a recall or met again in free work, its `count` goes up by one, however often it showed in that piece of work, and it is back in box 1 and due in three days. The item never names the mistake.

What was explained once is lost again in weeks, which is why a pattern comes back on a day and is not treated as done.

## The check at the end of a round

A mix of the round's cards and patterns with a question or two on what was read or made, in one list, kept easy enough that most are right: one item to a card, which never shows the item itself, a few to a pattern, ten at most, and fewer where the round met less, since two items on one card give each other away. A check that leaves most of the sitting free is followed by the next round's first task. It takes the place of that sitting's recall and task. Its score is set beside the last check's and nothing else, with the sittings done since then. The items of a check move no `box` and no `due`. Then the learner picks the thread of the next round from two offered. A check finds what to bring back; it is not an exam, and it is not called a test.
