# Higgsfield: what its skills share

The skills that drive Higgsfield (`higgsfield-…`, in any area) share how the tools behave, how credits are quoted, how models and images are found, how a take is decoded, and what the video models do with the sounds of each language.
That knowledge lives here once, one file per topic, and is kept current in one place; each skill links the file from the phase that reads it and carries its own workflow, checkpoints, verdicts and rules itself.

| Document | Holds | Read |
|---|---|---|
| [`models.md`](models.md) | Finding the latest models in the catalog and the roles seen so far, the lowest tier, the credit preflight, presets, free-trial unlimited generations, one job per call, a prompt passed by reference, refused and failed jobs, a higher resolution later, the prices and times seen. | Before the cost checkpoint, and when a job is refused. |
| [`cast.md`](cast.md) | The image models for portraits and first frames and how they behave, the style line, the portrait prompt, the approval loop, frame to take, a take that continues another and one closed by an extension, reuse by id. | Before portraits and first frames. |
| [`sandbox.md`](sandbox.md) | The sandbox's lease and polls, commands and scripts, uploads, files in, looking at images, fonts, ffmpeg and audio, verification. | Before the first sandbox call. |
| [`decodes.md`](decodes.md) | The review pass that settles what a take says: two plain speech-to-text decodes, the tiebreak, what supports a reading and never decides, what the decodes cannot settle. | Before the first take. |
| [`pronunciation.md`](pronunciation.md) | What the video models do with the sounds of each language run so far, by kind of sound, with what fixed each. | When names and lines are written, and before a retry: "In any language" and the section of the dialogue language. |

## Who reads this

The skills of the repository that drive Higgsfield: [`higgsfield-shorts-ad`](../../marketing/skills/higgsfield-shorts-ad/SKILL.md) in marketing and [`higgsfield-shorts-drama`](../../media/skills/higgsfield-shorts-drama/SKILL.md) in media.
Each includes only the pages its plan is written by, which are its own, and names a page of this set at the phase that reads it, under "Read first": the page is then read through the pack's connection, at `docs/higgsfield/<file>`, when that phase begins.
A mount below the root, the area's plugin and a copy have none of these pages; each skill's Requirements say where they are read then.
What a skill cannot work without (its workflow, its checkpoints, its verdict table, its hard rules) stays in the skill.

## What every Higgsfield skill does the same way

- **Spend only after a preflight.**
  The server's credit quote, read from its tool list each run: once per distinct parameter set for the estimate, whose sum with a reserve goes to the user before any job, images included; then each job again on its own, just before it is sent and never sent on an earlier quote's ref, and a job quoted above its line, or past the accepted total with the ledger, waits for the user.
- **`use_unlim` explicit on every call**, `false` unless the user asked for free-trial unlimited generations.
- **Lowest tier, one job per call, `count` 1, never a batch tool**, so the review of one take can stop a fault before the next take repeats it.
- **A role list is not proof that two roles combine in one call.**
  The first real take is the test, and the cost checkpoint names the fallback.
- **The model speaks.**
  Every spoken word is the video model's native audio; no text-to-speech, dubbing or voice tools.
- **Overlays are code.**
  Captions, text, cards, logos, inserts, end cards: ffmpeg and Pillow in the sandbox, never the video model.
- **Two plain decodes decide what was said.**
  A decode prompted with the intended line supports a reading and never overrules two plain ones; a word that is really wrong is never handed to the user as unsettled.
- **Captions and subtitles show the intended words;** speech-to-text supplies the clock.
- **A higher resolution is a separate step**, offered at the delivery and started only on the user's word.
- **Generated people are delivered as generated.**
  The delivery says so; the platform's label for AI-made content is the user's to set.

Each skill states these in the form its own workflow gives them, in its hard rules or in the phase they belong to, so that they hold where these pages do not travel.

## How these pages are written

Each page is organized by topic and says what holds now, so that an agent finds a fact where it would look for it, not where it was learned.
A fact that can go stale (a price, a model's roles or quirks, a limit read from a tool's description) names the model or the source it was seen on and the month it was checked, at the end of the sentence; a fact about how a tool works carries no date, and changes when a run finds it wrong.
The evidence that makes a fact credible (a number, an error text, what the decoders wrote) sits in the sentence it supports.
There is no chronological log and no run narrative.

## Adding what a run taught

A run changes no page: it writes what it saw in its own record (the ad's run folder under the ledger, the drama's production log), and whoever maintains the pack folds it in from there.
A tool that behaved differently from what a sentence says: trust the tool, and change that sentence, with the model and the month where the fact can go stale.
A sound outcome goes to [`pronunciation.md`](pronunciation.md), into the list it belongs to, with the word as a sound example and what settled it.
A note that holds for one skill only (its own phase, its own artifact) goes to that skill's `references/tool-notes.md`, in the same shape.
Notes record behavior, a final consonant lost before a particle or a job refused with its error, never a run's product, persona, lines or story.
