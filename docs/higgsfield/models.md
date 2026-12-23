# Models, tiers and credits

How a Higgsfield skill finds the models it needs in the catalog at run time, locks the lowest tier, quotes every credit before spending it, and handles what the server answers instead of a job.
A skill says what its models must do, how it sizes its reserve and how it recommends among candidates; this page is the mechanics every skill shares.
Nothing is pinned: a model is named here only as the one a fact was seen on, with the month it was checked.

## Finding models

`models_explore` is the catalog.
Read its actions and filters from its input schema each run, since they change (`list`, `search` and `get`, filtered by `type`, by `input` for models that take reference media, and by `unlim`, checked 2026-12), and use them together:

- `action: list` with `type` returns the shortlist first: the type's default model, then the models for particular tasks, each with a `purpose` that says when it is the one (a new photoreal person from text, a cartoon character, lower-cost video with native audio).
  The rest of the catalog follows, paged by `after` set to the `next_page_token` while `has_more`, when a skill must see every candidate.
  A skill's needs are matched against the `purpose` lines first, then against the descriptions and parameters of the rest.
- `action: search` with a family name (`kling`, `seedance`, `wan`) for every model of that family.
- `action: get` with a `model_id` for one model's parameters.

A model chosen from `list`, `search` or `get` goes into its quotes and jobs by its id, so that the estimate, each job and the record name the same model.
`model: auto`, which the server resolves to the type's default, is sent only where a skill chose none; the generation's `adjustments` then names the id it ran (tool description, checked 2026-12; not yet seen in an estimate's answer).
The default is the first entry of an unfiltered `list`: under `input` the first entry need not be it, and a skill that finds its models by family with `search` reads `list` only where it needs the default or a `purpose`.

Within a family keep the latest general model: the highest generation number, a text-to-video or image-to-video model, not a turbo, edit, extension or legacy variant and not a product wrapper around one.
Then read its parameters with `action: get`: `medias[].roles` (a start-frame role such as `start_image`, a reference role such as `image_references`), the audio parameter, `aspect_ratios`, the duration range or options, and how quality is selected.
`get` may return nothing beyond what `list` or `search` carried; read the roles from whichever answer has them, each run.

Roles seen so far (checked 2026-10): Seedance 2.5 takes `image_references`, up to eleven labeled in the prompt, and folds a `start_image` sent with them into that list as its first entry, while the take still opens on the frame's composition (read the echoed parameters of the first take, and number the portraits from 2 in every mapping when the frame is reference image 1);
a `medias` entry sent with the role `image` is coerced to the reference role.
Kling 3.0 exposes `start_image` and `end_image` only, no identity role.
Wan 3.0 lists `start_image` and `image_references` and refuses them together.
Kling 4.0 rendered a portrait sheet sent as `image_references` as the last scene of the take rather than as a reference, and adds ambient sound with no audio parameter to set (checked 2026-10).

**A role list is not proof that two roles combine in one call.**
The preflight accepts what the generation may refuse (the estimate tools' descriptions say so, checked 2026-12): a model has priced a preflight with a start frame and reference images and refused the generation with 422 ("start_image/end_image cannot be combined with reference media"), without charge.
The first real take is the test, and a skill names its fallback at the cost checkpoint.

## Lowest tier

| The model exposes | Lock |
|---|---|
| A `resolution` parameter | Its lowest option (`480p` where it exists). |
| A quality `mode` | Its lowest option (`std`). |
| A draft flag that makes a lower-resolution take finalizable later | The draft flag; the finalize price the preflight names goes to the delivery. |
| Several of these | All of them at their lowest. |
| None | The default; say so in the estimate. |

The lowest tier of one model can cost a sixth of another's (Kling 4.0 at 720p against Seedance 2.5 at 480p, 2026-10): compare the candidates' preflights, not the names of their tiers.
Never a higher tier for drafts, however small the difference looks; a higher resolution is a separate step after the delivery (below).
A 1k image is more than a video model needs.
Audio stays on for every take with a line or a sound tied to an action.
Turning it off is cheaper on some models and changes nothing on others (cheaper on Kling 3.0, a flat per-second price on Seedance 2.5, checked 2026-09), and a take generated with audio off has no audio stream at all, not a silent one ([`sandbox.md`](sandbox.md)).
Read the audio parameter with `get` before a shot is quoted without sound: a model that has none makes its takes with sound (Kling 3.0 Turbo, checked 2026-12; Kling 4.0, above), and a shot that is to carry only the edit's music then has the take's audio dropped in the edit.

## Preflight

Every spend is quoted first; a quote submits nothing and charges nothing.
How the server quotes is read from its tools each run, since it changes:

| The server has | The quote | The job is sent |
|---|---|---|
| A tool that estimates a generation's credits from its params (`estimate_video_cost`, `estimate_image_cost`, checked 2026-12) | That tool; it returns the credits and a `quote_ref` | On its own quote's `quote_ref` alone |
| No estimate tool, and a generation whose own description offers `get_cost` | The generation with `get_cost: true`: the number, no job | With its params typed again, without `get_cost` |
| An estimate tool that the generation's description names and the client's tool list lacks | None yet: the tool is off, and the user is asked to enable it, as for any tool that is off | Not before it is quoted |
| Neither | None: the skill stops | Never |

`get_cost` is never sent to a generation whose description does not offer it: the 2026-12 generation tools say "get_cost is not accepted here" and accept keys they do not name, so the flag would not stop a charged job.

```
estimate_video_cost  params: { model: <id>, prompt: <prompt>, medias: <media ids>, duration: <s>, aspect_ratio: "9:16", <tier parameters>, use_unlim: false }
```

**The estimate.**
The cost depends on the model, the duration, the tier and the audio flag, not on the prompt or on which media is attached (identical image preflights return identical numbers), so the estimate quotes once per distinct parameter set, with a draft prompt and placeholder media where the real ones do not exist yet, and reuses the number.
Present only numbers that came back in this run; the table at the end of this page only shows the shape.
A model whose reference mode needs an image input even to quote (seen with `get_cost`, 2026-10; not yet seen with an estimate tool, 2026-12) is quoted with any image media id the account holds; the number does not depend on which.
When none is at hand, or `show_medias` fails (it has answered with an output-schema error), a tiny grey PNG made in the sandbox with ImageMagick, uploaded with `media_upload` and confirmed, serves at no cost.
Images are quoted the same way, once per image model and setting; an image quote has not returned preset notices, and may round (`credits: 1` with `credits_exact: 0.12`): the estimate uses the rounded figure.

**A job's line** is its row in the accepted estimate: a take's is its seconds at the rate quoted for its model and setting, an image's is its kind's total divided by its count.
A retry, a pickup or a job after a switch to the fallback has no row of its own and is held to the accepted total alone, and the message of its step says so.

**Each job is quoted again on its own**, just before it is sent, with exactly the params it goes with: its prompt, its media, its duration and tier, `use_unlim`, a `declined_preset_id` that came back.
It is sent as the table says, and never on an earlier quote's ref, even with the real prompt and media beside it: the estimate's ref runs its draft prompt and placeholder media wherever a key beside it is left out.
Before it is sent, its quote stays within its line and the ledger plus its quote within the accepted total; either over waits for the user's word.
The ledger records each job's charge as `transactions` shows it, for video as for images.

Read `balance` before presenting an estimate.
A balance that falls during a preflight-only phase is another session's spending on the same account: check `transactions` before blaming a preflight, and say so to the user in one line.

## Presets

A generation, and a `get_cost` quote, may answer with a preset recommendation instead of a job or a number (not yet seen from an estimate tool, 2026-12).
Read the preset id from the answer: a quote is asked again with it in `declined_preset_id`, and a job answered so is quoted again with it and sent on that new quote's ref (under `get_cost`, with its params typed again).
Skills use no presets and do not put the notice to the user.
Words such as "night" or "dark", a color, water or the sea in the prompt trigger it; near-identical prompts do not all trigger it, and several different presets can come back in one run.
When the same id has come back on every call of a run so far, send it from the start on the next call (it is accepted without a notice) and read a new id from the answer when another comes.

## Free-trial unlimited generations

If the catalog reports that the account can spend free-trial unlimited generations on a model (the `unlim` block of a `list` answer, and the model's `supports_unlim`), say so in the estimate.
`use_unlim: true` only when the user explicitly asks for it; never add it to save credits on their behalf, and never drop it once they asked.
Set `use_unlim` explicitly on every quote and generation, `false` unless the user asked: left out, the server may withhold the job and return a question (`unlim_choice`) instead of a take.
If that happens anyway, put the question to the user once and call again with their answer.
A rejected unlimited request comes back as an error, never as a silent charge.

## One job per call

One generation per call, `count` 1, never the batch tools: the review of one take must be able to stop a fault before the next take repeats it.
Image jobs that nothing depends on reviewing one by one (the portraits, a set of first frames) may be sent together and collected in one round.

`jobs_wait` takes the job ids of `generate_image` or `generate_video`, one or several (the tool text's mention of batch ids is not a restriction), and is capped at about 15 seconds per wait.
It may report a take as in progress for minutes after its file and its charge exist, and list video jobs with type `image`; prepare the next step during the wait rather than polling faster.
A take is charged at submission; every charge has equalled its `get_cost` preflight (2026-10), and a charge against an estimate tool's quote is not yet seen (2026-12).

Write dialogue in the language's own script, directly: a line typed as Unicode escapes (`\u` in a job's params) lost a final consonant, and arrived as other syllables in several paid takes (a fork's report, 2026-12).
Where a tool takes its prompt by reference, write the prompt to a file in the sandbox, check it there, and pass `prompt: {"ref": "sandbox:<absolute path>"}` in place of the string, which kept every character; the job's quote carries the same form.
`generate_video` took it (Seedance 2.5 in its `omni_reference` mode), `estimate_video_cost` too (Seedance 2.5, Magi 2), and `estimate_image_cost` with a key into a JSON file, `sandbox:<path>.json#/<key>` (GPT Image 2.6); `generate_image` with it, and every other tool, is untried (a fork's report, 2026-12).

## Refused and failed jobs

A job the server refuses (moderation, an invalid parameter, two roles that do not combine) or that fails without a result is not a take and not a retry: fix what it names (a fight described by its sound and the reaction on a face rather than the blow; a parameter read again from the catalog; the fallback model named at the cost checkpoint) and submit again.
Check `transactions` when a charge is in doubt; a charge for a job that gave nothing is a ledger row with its reason and counts against the accepted estimate.
After two refusals of one shot, stop and show the user the shot with what was refused.
On a transport timeout the job may still have been submitted: read `show_generations` before submitting again.
A plan's daily generation limit refuses a job with a message that names the grace period ("You've reached the daily generation limit for your grace period") while the balance call still reports credits: it is the plan's day, not the balance.
Stop the production, say when the day resets where the message says, and offer to resume then; a retry before that gets the same refusal and spends nothing (2026-10).

## A higher resolution

Drafts are what the user pays for.
Two ways up, each a separate step after the delivery, started only on the user's word, neither in the estimate:

- **Finalize.**
  A model with a draft flag re-renders an accepted take at the resolution the catalog names, within a window after the draft; the draft's preflight names the price and the window (Seedance 2.5: 1080p at 12 credits per second of take, within seven days, checked 2026-10).
  The assembly is re-run with the finalized takes' URLs and nothing else changes.
  This is the route that can be quoted.
- **Upscale.**
  `upscale_video` enhances the assembled video with an upscaling model, not a re-render: provider `bytedance` (presets by content type, 1080p, 2K or 4K, 24, 30 or 60 fps, the source width and height required, fps above 30 doubling the cost) or `topaz` (1080p or 2160p, by aspect ratio) (tool description, checked 2026-10).
  It costs credits and the server quotes it neither way (no estimate tool, no `get_cost`; tool description, checked 2026-12), so it cannot be quoted: say so, quote the finalize route instead, and start an upscale only when the user accepts a spend the tool will not price first; the ledger then records what `transactions` shows.

## Prices and times seen

Illustrative: the preflight of the run is the number.
A take is priced by the second, so a pickup of one line costs its seconds, not the take's.

| Model and setting | Price | Render time | Checked |
|---|---|---|---|
| Seedance 2.5, 480p draft, audio on | 3 credits per second of take; the finalize at 1080p 12 per second, within seven days | A 10- or 12-second take in two to five minutes; a 4-second take in about three and a half | 2026-10 |
| Kling 3.0, std, sound on | 2 credits per second | | 2026-09 |
| Kling 4.0, 720p | 0.5 credits per second | A 5-second take in a few minutes | 2026-10 |
| The reference-capable image model (Nano Banana Pro) at its lowest setting, 9:16 or 3:4 | 0.25 per image, with or without a reference input | | 2026-09 |
| The reference-capable image model the catalog named a month later (GPT Image 2.5, low, 1k) | 0.25 per image; the 2026-09 model's 1k setting then priced at 2 | | 2026-10 |
| The identity portrait model (Soul Cast) | 0.12 per portrait, shown as a rounded 1 by the preflight | | 2026-09 |
