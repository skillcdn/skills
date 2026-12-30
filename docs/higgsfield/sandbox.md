# The sandbox

`sandbox_exec` is a Linux box with ffmpeg, sox, ImageMagick, Pillow, faster-whisper, Playwright with headless Chromium, curl and two Latin caption fonts, where a Higgsfield skill reads frames, decodes speech, captures pages, cuts, burns text and uploads what it made.
This page is how it behaves and how every skill uses it; what each skill does in it (its analysis pass, its review, its assembly) is the skill's own.

## Lease and polls

The sandbox is discarded about ten seconds after a foreground call finishes.
A background job (`background: true`) holds it for a fifteen-minute lease that short poll calls do not shorten (tool description, checked 2026-10).
So:

- Long work runs as a background job: the call returns a pid, a log path and a status path, polled with later short calls (`sleep 20; cat <status path>; tail -n 60 <log path>`).
  A poll sleeps at most 25 seconds with `timeout_seconds` at most 45: longer polls time out at the transport well under the tool's own 120-second ceiling (a 60-second sleep with a timeout of 100 fails), and a long loop inside one foreground call comes back as "the connector's server isn't responding" while the job keeps running, so that a short command afterwards reads its output.
  An encode of a whole video plus its uploads exceeds a foreground call.
  An analysis pass with the speech model's download takes about a minute; the encode of a 30-second piece with its uploads about 50 seconds.
- Files survive between back-to-back calls and within a job's lease; after that the box is new.
  A speech model loaded within the lease of the previous job is cached; one loaded later downloads again (about a minute, which the log shows, and still within the next take's render time).
  Start the first warm-up (the model download, the fonts) as a background job while the first take renders.
  The agent's own shell may lack the speech models; the sandbox runs every decode.
- The sandbox is recycled during a long wait (a take's render).
  A script that must run after one fetches everything it needs itself.

## Commands, URLs and scripts

A command is at most 16,000 characters (tool description, checked 2026-10), and a presigned URL is about 2 KB, so a set of URLs goes into a file in one call and the script that reads them in the next, back to back.
A script longer than a command is written into the sandbox by a heredoc in one call, uploaded from there with `media_upload` as a general file (a `.py` filename, `application/octet-stream`, `media_confirm` with type `file`), which gives it a permanent hosted URL, and fetched by that URL in later calls;
it is re-run with environment overrides (a replaced take, new line timings, finalized takes) rather than rewritten.
One self-contained script does a whole assembly: fetch takes, fonts and assets; cut, filter, mix, mux, probe; upload.

## Uploads

Outputs are reserved with `media_upload` (the filename and type) before the command that produces them; the result names the presigned URL and the `Content-Type` to send, because the URL is signed with it.
The script ends with `curl -f -X PUT -H "Content-Type: <type>" --upload-file <file> "<url>"`; `media_confirm` only after HTTP 200, and the confirmed id is what the library and the log carry.
A new reservation for every revision: a second PUT to a URL that already took a file comes back 412 (a re-upload before `media_confirm` has also gone through; count on neither), and a hosted URL is cached on its first fetch, so an overwrite after that stays invisible for about eight minutes and query strings do not bypass it, while an overwrite before the first fetch shows at once.
Presigned upload URLs expire in a day; hosted URLs of finished media stay valid across days, so an assembly fetches by URL rather than by media id.

What the upload backend takes: video, images, audio (a `.wav` request may come back as an `.mp3` slot), and general files by filename (`.zip`, `.py`, `.md`).
A subtitle file (`.srt`) is refused by the backend's whitelist: the cue text travels in the delivery instead.

## Files in

A hosted link is what the sandbox downloads (`curl -fsSL -o <file> '<url>'`).
The user's own files come in through `media_upload_widget` where the client has one, or as links; an agent with a shell and no widget uploads a local file itself (reserve with `media_upload`, PUT from the shell with the named `Content-Type`, `media_confirm`) and uses the hosted URL.
In an unattended agent with a tool allowlist that PUT may be refused, because the URL carries a credential: ask for a hosted link instead, uploaded beforehand by whoever can approve; the outputs are uploaded from the sandbox, which needs no local shell.
A YouTube link alone feeds no download.
A page's text comes from the sandbox's own curl, and a page's screens from Playwright at a phone's width, in the piece's language.

## Looking at images

A short foreground call with `image_paths` returns up to four PNG or JPEG files, 512 KiB in all, to the agent as images (tool description, checked 2026-10).
Contact sheets and single frames are looked at this way, within the lease of the job that made them, or after they are made again from the take; a picture verdict is never guessed from text.
Where the client cannot show images from the sandbox, a zipped `frames` directory uploaded as a general file can be downloaded and viewed on the client. ffmpeg's `tile` needs both dimensions (`6x0` is rejected, and in a chain of `&&` everything after it is skipped); compute the rows from the duration.

## Fonts

The preinstalled caption fonts (Metropolis, Montserrat) cover Latin only.
For Korean, Japanese, Chinese, Cyrillic, Arabic, Thai, Devanagari and every other script, fetch a font under the SIL Open Font License from the google/fonts repository on GitHub (the `ofl/<family>` directory, for example `ofl/notosanskr`;
Noto Sans or Noto Serif for the script) or from the Noto releases into a `fonts` directory, pass `fontsdir=fonts` to the `subtitles` filter, and name the family in the style or in `force_style='FontName=<family>'`.
`FontName` is the family's English name; the first name record of a Korean font may be its Korean name.
A variable font's filename carries brackets, which are URL-encoded in the download address.
Check that the download is a font (a few megabytes, not an error page) before using it: a missing font shows as empty or boxed subtitles, not as an error.
Before a burn, check every character of every caption against the font's character map (fontTools' `TTFont(<file>).getBestCmap()`; the box does not list fontTools, so `pip install fonttools` in the job that checks, untried in the sandbox): a character the family lacks is drawn from another font, in another style, with no error.
A family that lacks a punctuation mark or a symbol the captions use (the ellipsis, U+2026, in some display fonts) is changed for the whole caption set, not patched character by character (a fork's report, 2026-12); a rare hanja comes from a fallback font of the same classification (Noto Serif KR supplied two that Nanum Myeongjo lacked).
Fetch fonts while a take renders.

## ffmpeg and audio

- Encode every segment with the same video and audio settings so the concat demuxer copies streams; a dip to white is two fades around a cut, which it accepts.
- `loudnorm` on a joined file stops with "Cannot select channel layout" until the layout is stated on both sides of it: `aformat=channel_layouts=stereo` before the filter and `-ac 2` on the output.
  Program loudness: -16 LUFS integrated, -1.5 dB true peak.
  The takes' audio comes at 32 kHz; resample to 48 kHz.
- `loudnorm` in one pass is for the joined program, not for a single spoken clip of a few seconds, which it lands off the target by another amount each clip:
  clips of 3.6 seconds holding one word came out 1 to 2.3 dB above -16 LUFS and a line of 4.8 seconds 0.4 below (ffmpeg 7.1 on macOS, checked 2026-12), and short words came 4 to 5 dB quiet in clips of three to six seconds (ffmpeg 6.1, a fork's report, 2026-12).
  A single clip is levelled by its own measure and one static gain to the program's target, at the rate and the layout it is joined in:
  `ffmpeg -hide_banner -nostats -i clip.wav -af "aresample=48000,aformat=channel_layouts=stereo,ebur128=peak=true" -f null -` prints `I:` under "Integrated loudness" and `Peak:` under "True peak",
  and `ffmpeg -i clip.wav -af "aresample=48000,aformat=channel_layouts=stereo,volume=<-16 less I>dB" -c:a pcm_s16le clip.level.wav` writes the clip, which landed six spoken clips on -16.0 LUFS.
  Where `Peak:` plus the gain passes -1.5 dB the gain alone clips: a clip with one loud transient (-24.1 LUFS, peak -4.3) took +8.1 dB to a true peak of 0.1 dB and -16.8 LUFS.
  There a limiter follows the gain, `ffmpeg -i clip.wav -af "aresample=48000,aformat=channel_layouts=stereo,volume=<gain>dB,alimiter=limit=-1.5dB:level=false" -c:a pcm_s16le clip.level.wav`,
  and the clip is measured again and the gain raised by what is short: -17.9 LUFS at first, then -16.4 and -16.1, the true peak at -1.5 each time.
  The measure follows the stereo step because the ways to stereo differ: ffmpeg's own upmix of a mono clip kept its -17.5 LUFS, each side 3 dB down (true peak -3.1, then -6.1), and the same channel copied to both sides (`pan=stereo|c0=c0|c1=c0`) read -14.5.
  Under 0.4 seconds `ebur128` prints -70.0 LUFS, which is no reading: such a clip is measured looped (`-stream_loop 3` before `-i`), where clips of 0.30 and 0.39 seconds read -18.5 and -18.3 LUFS and the same word cut at 0.41 seconds, read as it is, -18.4.
  The joined program is measured by the same line, and one that reads on the target with its true peak under -1.5 dB is left as it is:
  six clips levelled so read -16.2 LUFS joined with gaps, and one pass of `loudnorm` over them moved the whole by 0.1 LU and the clips against each other, most by up to 0.7 dB and one of 0.3 seconds by 2.9.
  `loudnorm` stays for a program that is off the target (every figure of this point ffmpeg 7.1 on macOS, checked 2026-12, unseen in the sandbox).
- `loudnorm` hands on about the last three seconds of its input, and the whole of a shorter clip, as one audio frame, and a filter timed with `enable` after it then does nothing over that stretch, with no error:
  a `volume=0` timed inside a 2.9-second clip left it at full level, and muted it once `asetnsamples=1024` stood between the two (ffmpeg 7.1 on macOS, checked 2026-12; a fork's report on 6.1; unseen in the sandbox, like the levels above).
- A take generated with audio off (`generate_audio: false`) has no audio stream at all.
  Give it room tone or silence (`anullsrc`, or sox noise low-passed) before concatenation, or the concat drops audio.
- Text is drawn from files with `drawtext` and `expansion=none`, which avoids escaping punctuation in non-Latin text; multi-line layouts are composed as PNG with Pillow and overlaid; a logo is rasterized from its SVG with `rsvg-convert`.
  ASS styles through the `subtitles` filter render positioned events (name cards, role lines, term cards) without a separate `drawtext` pass.
  ASS colours are `&HAABBGGRR`, blue first.
- Pillow's `stroke_width` loses the outline where a font draws a glyph as overlapping strokes: with a handwritten CJK font, parts of several glyphs came as plain fill with no edge.
  Outlined text is drawn without it: the text rendered once as a mask, the mask dilated by the stroke's width for the outline, then the outline and the fill composited (a fork's report, 2026-12).
  Look at the captions on a close-up frame before a cut is shown.
- A layer cut from its source (`-ss`, or `atrim` with a start above 0) and then delayed with `adelay` played from 0 s once `apad,atrim=end=<s>` followed the delay;
  `aresample=async=1:first_pts=0` right after `adelay`, or `adelay` fed straight into `amix`, kept the delay (ffmpeg 9.1, a fork's report, 2026-12; unseen in the sandbox, where the usual reset of timestamps after a cut, `asetpts=PTS-STARTPTS`, is untried for it too).
  Compare the first seconds of an assembled mix with a dialogue-only mix.
- Clip audio cut where its wave is not at zero clicks at the join: every audio cut fades in or out over 20 to 60 ms with `afade`, and a clip cut right at a word is cut that far before its onset and faded out after its last word (a fork's report, 2026-12); a take's head keeps its half second of lead ([`cast.md`](cast.md) "From frame to take").
- `amix` with `normalize=0` keeps the levels that were set.
  Sound effects are synthesized with sox (a sine ding, a filtered-noise whoosh) or supplied by the user; keep synthetic accents clear of the first word of a line, because a caption step that finds speech onsets in the loudness curve reads an effect on an onset as speech.
- Work at the takes' native resolution; do not upscale drafts.
  Output 9:16 H.264 with AAC audio.

The server's bundled `subtitles` workflow spreads cues across pauses, ships no Korean font, burns only white, caps or paper looks, forbids a hand-rolled burn and asks the user about the look; the skills burn with ffmpeg directly, and its rule against a hand-rolled burn does not apply to them.

## Verification beyond ffprobe

The agent cannot play video.
A master passes when its duration matches the plan within a second, it has one video and one audio stream at the intended size and rate, per-second loudness (`asetnsamples=16000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=loudness.txt`) shows speech only in the planned windows,
a contact sheet shows every shot in order, and frames sampled at every text moment show the text whole, inside safe zones and over no face.
Regions the edit changed (a flash, a replaced take) are decoded again ([`decodes.md`](decodes.md)).

Three faults pass a contact sheet, and are looked for in each take before a cut is shown (the lines on ffmpeg 7.1 on macOS, checked 2026-12, after a fork's report; unseen in the sandbox):

- A jump inside a take: `ffmpeg -hide_banner -nostats -i take.mp4 -an -vf "select='gte(scene,0)',metadata=print:file=scene.txt" -f null -` writes a scene score for every frame.
  Each score is read against the frames beside it, not against a cut's threshold: on a moving test pattern a jump of 0.6 seconds scored 0.08 among frames at 0.001 to 0.008, and a cut 0.49 (in the fork's, 0.025 among 0.001 to 0.003, and a cut about 0.5).
- A picture that stops moving: `ffmpeg -hide_banner -nostats -i take.mp4 -an -vf "fps=10,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=motion.txt" -f null -` writes the mean difference from each tenth of a second to the next.
  A test clip read 4.8 to 6 while it moved and under 0.01 once it held (3.2 to 3.9, then 0, in the fork's).
- A take that darkens over its last fraction of a second, a word still spoken: `ffmpeg -hide_banner -nostats -i take.mp4 -an -vf "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=luma.txt" -f null -` writes the mean brightness of every frame.
  Each is read against the frames before it: a test clip read 123 to 126 throughout, and one dimmed over its last 7 frames fell by about 5 a frame, to 87.
  A fall nobody asked for is trimmed off, or the take made again, before the cut is shown (a fork saw it in one take).
