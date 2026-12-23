# What a sitting looks like: Markdown first, the app's own output where it helps

How a course puts its material on the screen, most often a phone's: the forms that work in any chat (a text to read, a list of items answered in one reply, a result table, marks on a text, the learner's own numbers side by side), what cannot be done in text, and what an app's richer output is used for where the session has it.
Read before a course's start page and notes are written.
The sitting these forms belong to is [sitting.md](sitting.md).

## What holds in every app

- **Markdown renders:** bold, lists, block quotes, short headings and small tables.
  Nothing else is assumed: no raw HTML, no colour, no folded section.
- **Nothing hides text.**
  An answer the learner should not see yet goes in the next message, never under the question.
- **The learner's typed reply is the one channel that always comes back.**
  What they tapped or flipped in a widget may never reach the session, so anything a record depends on is answered by typing.
- **A phone is the screen.**
  A table has three columns, four at most, with a few words a cell; anything longer is a list.
  A message that must be scrolled to find its question is too long.

## The forms

| What is shown | Form |
|---|---|
| A text to read | Its title in bold, the text as a block quote in short paragraphs, then one line that says what to do. Nothing else in that message |
| Several items of one kind (a recall, the items of a pattern, words to guess) | One numbered list in one message, each item saying in plain words what to write; the learner answers by number in one reply |
| The result of such a list | A table of three short columns: the item, what they wrote in a word or two, right or missed with the right form. A sentence of theirs that was put right follows under the table, in a list |
| Words met in a text | A table: the word in its phrase, their guess, the meaning |
| Marks on the learner's text | A numbered list, each mark quoting the place in bold and naming the kind of mistake. After their revision, what is still wrong as pairs in a list, their words and then the right ones with the change in bold. A sentence never goes into a table cell |
| A model version | A block quote, with what differs from theirs in bold |
| Their own numbers at a level check | A table: the measure, the earlier value with its day, today's |
| The close | One line, or two |

Bold marks the one thing to look at in a line: the item, the place, the changed phrase.
Headings are for a text's title and nothing else inside a sitting.

## Where the app can do more

Used when it saves the learner time or shows what text cannot, and recognized by what the session has, not by the app's name:

| The session has | Used for |
|---|---|
| A tool that asks a question with options to tap | The one small choice, a yes or a no, the "OK" on a plan. Never a recall: an item is produced, not picked |
| A document or a small app it can open beside the chat | A timed task as a page with a start and a done button that shows the seconds, which the learner types back; a long text to read beside the questions; the learner's numbers over several level checks as a chart |
| A draft the learner edits in place | The learner's writing and its revision |
| A button that reads a message aloud, or a voice | Listening and repeating, where the learner chose it; the button is theirs to press |
| The app's own flashcards or quizzes | Extra practice the learner asks for between sittings. The course's recall stays typed, since what was missed there does not come back to the records |

- **The plain form is always ready.**
  The first time a richer form is used, the message ends by asking whether it showed; a learner who says no gets the Markdown form at once, and the profile's standing answers note what does not show on their device.
- **Nothing is built for its own sake.**
  A page that takes longer to open than the task takes is not made.
- **What a widget kept is not the record.**
  The records are the folder's files, written from what the learner typed.

## What the apps did when last checked

These change without notice; what the session's own tools show wins.

- **Claude.**
  Artifacts, a document or a small app beside the chat, on every plan, viewable on the phone apps; an artifact has no documented way to send what the learner did back to the chat.
  Inline visuals are in beta on the web and the desktop app and do not render on the phone apps.
  Interactive inputs let the learner tap a choice, and the tap is their reply (What are artifacts; Visuals in Claude; Visual and interactive content, support.claude.com, checked 2026-11-29).
- **ChatGPT.**
  Buttons, forms and charts inside an answer on every plan, where the model decides; writing blocks the person edits in place, which the assistant then reads; flashcards on every plan, saved to the account with known and unknown marks;
  a "Read aloud" control under a response in the phone app (Intelligent UI in ChatGPT; Working with writing blocks and code blocks; Flashcards in ChatGPT, help.openai.com, checked 2026-11-29).
- **Gemini.**
  A quiz or flashcards from a plain prompt, opened in its side panel on a computer and a phone, with a summary of strengths after a quiz; a "Listen" control next to a response (Generate quizzes and flashcards; Listen to responses, support.google.com, checked 2026-11-29).
- **None of the three** documents which Markdown it renders, a way to fold or hide text, or how a wide table behaves on a phone (checked 2026-11-29).
