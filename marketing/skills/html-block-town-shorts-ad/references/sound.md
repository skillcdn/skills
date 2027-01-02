# Voices, captions, sound and the files

"The fields of `film.json`", "Captions" and "Effects and music" are read before phase 3, when the plan is written into `film.json`; the rest before phase 4, when the voices are made.
The voices are the film's clock: each is measured, and the cuts, the captions, the beats and the effects hang on them by anchors, so a replaced voice moves everything with it.

## The fields of `film.json`

`cut.py` stops at a field, an effect or a tune that is not in this table, and at a name used twice.
An anchor is where something is placed: the name of a line (its start), `name/2` (its second caption), `name.end`, the name of a shot (its start) or `film` (0), each with `+` or `-` seconds.

| Part | Fields |
|---|---|
| The film | `language` of the speech, `font` (a file), `accent` (a colour), `end` (the anchor where it stops) |
| `lines` | `id`, its name and its voice's file name; `say`, the words as they are spoken; `show`, its captions, `[]` for none; `kind`, `say` in white or `quote` in the accent colour for what a person in the story says; `gap`, the seconds of pause before it (0.12); `hold`, the seconds its last caption stays after it (0.4); `deep`, 0.85 for a giant; `bottom`, the row of its captions' lower edge (1240) |
| `shots` | `shot`, its name and its function in `scenes.js`; `from`, an anchor; `beats`, a name and an anchor each |
| `cards` | `kind`, `title` or `end`; `text`; `from` and `to`, anchors (without `to` it stands to the end); `bottom` |
| `sounds` | `[effect, anchor]`: `whoosh` (a move), `thud` (a landing), `pop` (a card), `rise` (something goes up), `ding` (an idea, a yes), `tick` (a clock, a key), `sting` (bad news), `rumble` (something large comes) |
| `music` | `[tune, anchor]`, each until the next: `dark`, `bright`, `silence` |

In a text a pair of `*` sets the accent colour, a pair of `~` the small size, for a label nobody says, and `\n` a break; the sizes stand in `WORDS` of `render.mjs`.

## Which voice

| Voice | For a paid ad | Notes |
|---|---|---|
| A text-to-speech model with open weights, run on the computer | Where its licence allows commercial use: read the licence file of the model and of the voice, and what it asks (some ask that the voice be said to be made by a machine) | No cost a line. A download of gigabytes, asked first |
| A voice service | On a plan whose terms cover commercial use; free plans are usually for personal use | A cost a line or a month: quoted and agreed before the first line |
| The person's own recordings, or their team's | Yes | A phone in a quiet room is enough |
| The computer's built-in voice | A draft only, until its licence has been read and says otherwise | There at once: the picture can be timed with it today |

Find the models and the services by search on the day, with the film's language named, and compare two or three on the same two lines of the film.
No voice imitates a real person, and none is cloned from a recording without that person's word.
The plan says which voice speaks, under which licence, and what it costs.

## Making the lines

- One file a line, `voice/<line id>.wav` or any other sound format, with no music under it.
- The narrator is one voice throughout; each person in the story has another, told apart in a word.
- Describe the speaker and leave the acting to the line.
  Lines made under heavy acting directions ("terrified, trembling") and lines sped up afterwards were understood by speech-to-text and sounded awkward to a native listener; a plain direction (age, calm, quick) is the start.
- With a model that designs a voice from a description, design one clip for each person: one or two sentences of the role, five to ten seconds, in the film's language, the speaker given by gender, age, pitch, pace and manner ("a news announcer in her thirties, clear, steady").
  Every line is then cloned from that clip, its exact words handed over with it; a description given anew at each line makes another person each time.
  A model's ready speakers sound right in their own native language: where none is a native of the film's, design.
- The person hears two lines in each voice before the rest is made: the rule, in two or three takes, and a line of the twist.
  Their pick of voice and take stands for the whole film; a transcript cannot make it, and a voice found odd in the finished film costs every line again.
- A giant's voice is an ordinary one lowered by about 15 percent, which slows it by as much (`"deep": 0.85`).

Before the film is published, a person who speaks the language natively listens to it once from start to end, with the sound on, and the delivery says so until someone has.

## Captions

- Words are set in one heavy display face under an open licence that covers the language, in white with a thick dark outline drawn behind the fill, one or two words in the accent colour.
  Black Han Sans (SIL Open Font License, Korean and Latin) is the trend's kind of face; the font and its licence, kept beside it, are in `ofl/blackhansans` of the `google/fonts` repository on GitHub.
- Two to five words at a time, one line, two at the most, at a size that reads when the frame is as wide as a thumb: 86 pixels of 1080.
- Each caption begins with its own words in the voice: at its share of the sentence's letters, moved to the quietest moment within a quarter of a second.
- The last one of a line stands a moment after it (`hold`), at the latest until the next shot, caption or card.
- Who speaks, where the picture does not show it (an app, somebody outside), stands over the words as a label: `~the app~\n“go to bed”`.
- What somebody says never stands on the screen before the cut to them, or it reads as said by the face before.
  The cut comes a little ahead of their line (`"from": "hero-0.3"`); a caption whose cut falls up to 0.35 seconds after it waits for that cut, and `plan` prints a line as "early" when no cut came with it and one follows.
- A caption covers no face and not the thing the joke hangs on, looked at on a frame from the middle of every caption.
  Where it does, the camera or the pose moves first, and the caption (`"bottom"`) second.
- Words that run past the sides, or that the browser broke by itself, are a fault: shorten them or break them on purpose.
- A break falls where the sense does, the words of a question's end kept together: no last line of one word alone, which `plan` points out.

## Effects and music

Both are made from tones and filtered noise by the cutter, so nobody's recording or song is in the film, and a licence question never comes.

- An effect marks what is seen: a whoosh into a move, a thud on a landing, a pop on a card.
  Six to ten in thirty seconds.
- An effect keeps off the first syllable of a word.
  A whoosh and a rising tone laid on "and you float" turned it into "a new float" in the transcript of the mix, while the voice alone read right; the whoosh moved to end at the word, the tone to begin after it, and the line read right again.
- Music changes once or twice, at a turn, and stops before the twist (`silence`), so that what happens there is heard alone; it comes back with the end card.
  It sinks by more than half under every voice, as the effects do.
- The platform's own music is added in its app by whoever posts, and its licence for an ad is theirs to check there.

## The check of the sound

Speech-to-text over the finished mix, not over the voices: a line is audible when the transcript has its words.

- `cut.py hear` prints each line beside what was heard, with a score.
- Under a line below 0.9 it prints what was heard in that voice alone.
  Wrong in the mix and right alone: an effect or the music lies on it; move the effect.
  Wrong in both: the voice says it badly, or the word sounds like another ("yawn" came back as "yon" from a built-in voice): another take, or another word.
- Spelling the ear does not hear is set aside, a number or a name written otherwise than it is said (4 for "four") included, however low it scores; the order in which a doubt is settled is in [decodes.md](/docs/higgsfield/decodes.md) "Reading the decodes".
- The model is a download of some hundreds of megabytes the first time; on a name it has not met it writes what it knows.

## The files

`out/film-9x16.mp4` and `out/film-4x5.mp4`, H.264 and AAC, the index at the front.
They are written by PyAV, the Python package `av`, which brings its own ffmpeg libraries with the H.264 encoder: a computer without an `ffmpeg` command needs nothing else (checked on macOS, 2027-01).
Where there is an `ffmpeg` command and no Python, the same is done by hand: the numbered frames as the input at 30 a second, each word image laid over them between its two times, the mixed sound beside them.
