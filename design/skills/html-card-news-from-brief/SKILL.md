---
name: html-card-news-from-brief
description: Builds an Instagram card news carousel from a sourced topic brief in a format spec's format, as HTML rendered to PNG, with an mp4 for a slide whose picture is a clip of the brief's. Use when a user says "make the card news and show it here", "make a card news post about this", "build the finished post from this", "put the video on the cover", or has a format spec and a brief and wants the slides. The brief comes from web-card-news-topic-brief, the spec from instagram-card-news-format-study or html-design-variations; html-card-news-batch makes several posts at once and instagram-post-scheduling books the result. With no spec or brief, it asks for the reference, offers the routes to a format, the reference varied first, and runs the research. Every slide is one of the spec's slide types; the skill has no layouts of its own. Writes one thread from the published angle at the format's density and register, reviews every slide at phone size, and delivers the slides, the caption and the credits. Nothing is spent.
license: MIT
compatibility: Needs a shell with Node.js and a Chromium-family browser that playwright-core can launch (an installed Chrome, Edge or Chromium, or playwright-core's own), a network for web fonts, and a way to show a local page to the user (the host's browser or preview pane) or to attach images; ffmpeg, optional, for video slides. Works in any agent that can run a shell and attach files.
metadata:
  author: skillcdn
  version: "1.19"
  tools: browser
skillcdn:
  include:
    - references/script.md
    - references/layouts.md
    - assets/slide-plan.example.json
  translations:
    ko:
      title: 브리프로 만드는 카드뉴스 (HTML 조판, PNG와 영상 장 내보내기)
      description: 출처가 붙은 소재 브리프를 포맷 스펙대로(레퍼런스에서 잰 것, 또는 사용자가 고른 룩으로 그것을 바꾼 것) 인스타그램 카드뉴스로 만듭니다. HTML과 CSS로 조판하고 헤드리스 브라우저로 PNG를 뽑으며, 브리프에 영상 클립이 있으면 그 장은 클립 위에 글을 얹은 mp4로도 냅니다. 모든 슬라이드는 포맷 스펙의 슬라이드 유형 중 하나로만 만듭니다. 장마다 담는 내용으로 유형을 고르고 스펙의 구성 순서를 따르며, 이 스킬 자체의 레이아웃은 없습니다. 보도된 각도 하나로 한 줄기의 스크립트를 포맷의 밀도와 어투로 쓰고, 브리프의 이미지와 클립을 출처와 함께 넣고, 호스트의 프리뷰에 띄우고, 장마다 내보낸 뒤 PNG를 휴대폰 크기로, 영상 장은 1초 간격 프레임 시트로 하나씩 검토해 PNG, mp4, 캡션, 크레딧과 게시 전 체크리스트로 냅니다. "카드뉴스 만들어서 여기 띄워줘", "이걸로 완성본 만들어", "표지에 영상 넣어줘"라고 할 때 쓰세요. 브리프는 web-card-news-topic-brief가, 포맷은 instagram-card-news-format-study가 재거나 html-design-variations가 그것을 바꿔 만듭니다. 여러 건을 한 번에 만들 때는 html-card-news-batch를, 만든 것을 예약할 때는 instagram-post-scheduling을 씁니다. 스펙이 없으면 레퍼런스를 먼저 묻고, 스펙을 만드는 경로를 순서대로(레퍼런스를 변형, 레퍼런스 그대로, 레퍼런스가 없으면 후보를 찾아 고르기) 제안합니다. 비용은 들지 않습니다.
---
# Card news from a brief, in a reference format, rendered from code

A format spec and a topic brief go in; a carousel of PNG slides comes out, with its caption and its credits, and an mp4 for each slide whose picture is a clip the brief carries.
Every slide is one of the format spec's slide types, measured on a reference account or designed from one at the user's pick: its anatomy, how it treats its photo (cropped full-bleed, or a captured frame kept whole with its marks), which text is the account's own and which belongs to the material it shows.
The script is one thread from the brief's published angle, written at the format's counted density and in its register, on only the slides whose type carries text of the account's.
The page is HTML the agent can show and re-export in a minute, and every PNG is looked at at phone size before it is delivered.

## How the user is involved

- **Questions:** only where the inputs are: the spec folder and the brief folder, when the request does not point at them and they are not beside the run, and, with no spec, the reference where the request names none ("Which account or post should ours look like?
  Its link, or say you have none") and which route to one (Inputs).
  Nothing else is asked; the build, the slide count, the fonts and each slide's type are derived from the spec and shown.
- **Checkpoints:** the slide plan, and the render review (every PNG attached, with what the review changed).
  Each is one short message; "OK" continues.
- **Go-ahead:** when the user says to go ahead alone, both checkpoints are skipped, and with no spec the recommended route to one runs (Inputs, "With no format spec"); the delivery still attaches every PNG.
- **Changes mid-run:** "too much text", "the tone is off", "this is not the account's format" re-enter at the plan and apply to every slide, not the one named, within the spec's ranges (fewer sentences, the rest to the caption);
  where the user wants less than the spec's floor, the format is the matter, and the plan says so and offers the design variations on the density, or the spec's counts changed at the user's word; the last one means the spec was not followed, so the plan is held against the spec's types and build again, slide by slide, before anything is rendered.
  "This cannot be seen" re-enters at the plan's image step for every slide.
  A photo swap re-enters at the build; "video first" and "photos only" at the plan's image step.
  "Not punchy", "no hook", "nobody will read this" re-enter at the plan with the thread, the concept variations run first on the user's word (Inputs, "Concept"); a draft that came back as "too much text" and then as "the first was better" was asking for a hook, not for fewer lines.
  "More aggressive", "neutral", "take our side" re-enter at the plan with the stance and the tone changed in the brief.

## Requirements

| What | Used for |
|---|---|
| A shell with Node.js | The static server, the export script, the review script, image sizes. |
| A Chromium-family browser playwright-core can launch | Rendering each slide at its native size to PNG. `playwright-core` is borrowed from a neighbouring project through `PLAYWRIGHT_FROM`, else installed once into the tools folder (`card-news/tools/` beside the brief folders, never `post/`, which is handed over); a browser download is asked first ([page-and-export.md](references/page-and-export.md) "Export"). |
| A way to show the page: the host's browser or preview pane pointed at a local server, or the PNGs attached to a message; where the host does neither, the `out/` path, said so | The review checkpoint. A page opened as a file shows a static snapshot without its images in some hosts; serve it ([rendering-html.md](/docs/browser/rendering-html.md) "Serving the page"). |
| A network | Web fonts from a CDN, the spec's or the closest free ones it names. |
| ffmpeg, optional | The mp4 and the frame sheet of a slide whose picture is a clip ([video.md](references/video.md)). Without it a clip's first frame stands as a photograph, said in a line. |

Before the first message, check Node.js, the network (one request to the font path the spec names, or to a fonts CDN while there is no spec yet) and a Chromium-family browser by a launch, as [headless.md](/docs/browser/headless.md) "The check before the first message" says; where the brief holds a `video-clip`, ffmpeg too (`ffmpeg -version`, the variable `FFMPEG` before the path).
Without Node.js or a browser, stop and say what to install.
`playwright-core` is borrowed or installed into the tools folder before phase 4 launches it, said in a line, and a launch that still fails stops there with the install line.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rule to match what exists takes this form here: the format spec is what exists, and every slide takes its type, its anatomy, its density and its register from it; the facts and the images are the brief's, each image with the credit the brief records.

## Inputs

| Input | Source |
|---|---|
| Format spec | `format-spec.json` and `style-notes.md`, measured on a reference by [instagram-card-news-format-study](/design/skills/instagram-card-news-format-study/SKILL.md), with its `slide-log.md` where that is beside them or beside the start spec a designed one names, or designed from a measured spec at the user's pick by [html-design-variations](/design/skills/html-design-variations/SKILL.md). Named in the request, or found beside the run. The JSON is what the build reads; the notes qualify it (the register's wrong-sounding counterparts, what was tentative, the look a designed spec must keep), the log answers a measurement the JSON lacks, and the JSON wins where they differ. With none, "With no format spec" below. |
| Topic brief | `topic-brief.json` and `img/` from [web-card-news-topic-brief](/product/skills/web-card-news-topic-brief/SKILL.md), the research of the story, with `credits.md` where the research wrote one; without it, the credit line is built from `images[].credit`. With none: say that the slides are written only from a brief and offer to run the research on the user's topic. A topic and a handful of links are not a brief. A post about the user's own thing takes the brief the paragraph under this table gives. |
| Concept | Optional: a pick from [web-concept-variations](/product/skills/web-concept-variations/SKILL.md), run on this post or on the brief, whose handoff names the angle among the brief's published readings, the order of the beats and the device that carries the thread; taken at the plan as the thesis and the thread, within the spec's build, density and register, the detail it drops going to the caption. Run first, on the user's word, when the request or a change says the post is not punchy, has no hook or will not be read: that is a matter of the thread, not of the count. |
| Stance and tone | The brief's `stance` and `tone`; a request that names them to the build ("make it aggressive", "keep it neutral") goes into the brief and re-enters at the plan. The stance orders the thread (for a side's case, that side's strongest published criticism and the most unfavourable facts first; for a report, the shared reading first) and places the other side's reply (a slide for a report, the caption's end for a side's case, never dropped); the tone sets how far the headline and the subs go within the brief's facts and attributed quotes, in the spec's register. Neither puts an unverified item or an unattributed claim on a slide. |
| An account's folder | A working folder that holds `docs/policy.md` or `topics/covered.md` is an account's: read [account.md](/docs/card-news/account.md) first. The spec is `formats/<name>/format-spec.json`, `<name>` being the `format` of the post's `post.json`, and the plan's `spec` is its path from the post folder. The post folder is the brief's own, `posts/<slug>/`: `img/` is used where it is, and the tools folder is the scratch folder that page names, never one beside the posts. The policy's Voice and Pictures lines stand as the person's answers and are said at the plan checkpoint. Where the repository's `AGENTS.md` names commands of its own for the render or for a post's record, they take the place of this skill's example scripts and of a record written by hand. |

A post about the user's own thing (their shop, a product, a class, a notice) has nothing published to research: the build writes the brief itself from the user's words and files, by topic-brief.md "A brief of the user's own subject".
It asks once for what an announcement needs and the request leaves out: "What, when, where, how much, and how does someone order or come? And photos of it, if you have any."

Everything else is derived, and said at the plan checkpoint:

| Derived | From |
|---|---|
| Build | By layouts.md "Choosing a type for a beat", step 1, and said at the plan checkpoint with the spec's `typical_order` for it. |
| Slide count | The spec's `canvas.slides_per_post.typical` where it lies in the build's `slides` range, else the middle of that range; fewer when the brief carries fewer beats, or fewer legible images than the build's slides need (a type that stacks two frames takes two; a frame left over goes on a one-frame type the spec has, else into the caption's sources); below the build's range, the plan goes to the checkpoint with the count it has and proposes extending the brief. |
| Series label | Only where the spec's cover carries a label: the user's own label when the request names one, else a word for the post's category in the label's measured style, said at the plan checkpoint. The reference account's label is its name and is never used. A cover the spec shows without a label gets none. |
| Fonts and colors | The spec's `fonts` and `colors`, loaded from the paths the spec names (a CDN stylesheet, or an `@font-face` for a file the spec points at); a family the spec names with no path is loaded from its distributor's documented CDN path, found by searching the family's name with "CDN", said at the checkpoint. |
| Where the post goes | The folder the user names, else `post/` inside the brief folder, with the page, `img/` copied from the brief, and `out/` for the PNGs. The plan's `spec` is the spec file's path relative to the plan file (`../../<handle>/format-spec.json`), by which layouts.md "Variation" finds the account's earlier posts. Said in the first message, as `post/` inside the brief folder where the brief is still to be made. |

### With no format spec

Say so in the first message, ask for the reference where the request names none, and offer the routes of [format-spec.md](/docs/card-news/format-spec.md) "Where a spec comes from", read first, in its order with the first recommended:
the reference varied by the design variations; the reference as it is, for a user who says so or whose own account it is; and, where the user has no reference, the study's candidates for a pick that becomes the reference, rather than a format of the user's own.
On the user's word the route runs before phase 1, each skill stopping at its own checkpoints: the study; then the research where there is no brief, so that it reads the spec's categories, canvas and frames; then, on a designed route, the design variations.
The first message offers the route and the research on the request's story together, and the user's answer on the route takes the research with it.
Where the study cannot reach the reference's site from this host, the routes change as that section says, offered in its order, each with what its spec will lack.
A go-ahead takes the recommended route, the study's recommended candidate standing as the reference where none was named, said so; a way that fails on this host gives way to the next in that order, never straight to the stand-in while a way above it is open; and the plan checkpoint and the delivery say which way the format came.
The stand-in in [no-spec.md](references/no-spec.md) is the last offer, for a user who wants slides before any format, said to be one at every checkpoint.

## Workflow

Each phase produces a named artifact in the post folder.

### Phase 1: Plan

Produces the **slide plan** (`slide-plan.json`, `caption.txt` and `credits.md`, by [script.md](references/script.md) and [layouts.md](references/layouts.md); shape in [slide-plan.example.json](assets/slide-plan.example.json)) and the first checkpoint.
Before the first line of a slide or of the caption is drafted, read [readers.md](/docs/writing/readers.md) (the register and the voice), [sentences.md](/docs/writing/sentences.md) (what is cut, rewriting) and [facts.md](/docs/writing/facts.md) (figures, hedges, quotes and claims, dates) of the pack's writing set; script.md is this medium's sharper form of them and wins where they differ.
What a field holds, where the JSON leaves it open, is in format-spec.md "Fields" for the spec and in [topic-brief.md](/docs/card-news/topic-brief.md) "Fields" for the brief.
A brief whose `images` hold a `video-clip` entry: read [video.md](references/video.md) before step 5.

1. The build and the thesis: the build in the spec's `kinds` that fits the post, its `typical_order` as the starting sequence; the thesis by script.md "The thesis", and the headline from it in the spec's cover headline style.
2. The thread: the brief's `beats` as the starting order, reshaped by script.md "The thread", one beat per slide, in the build's count; a beat the account's build carries as material alone (a captured frame whose own caption states it, a photo with nothing to add) is a beat too, with no text of the account's.
   Beats that outnumber the slides are merged where one slide's material or sentences state two, and the rest go to the caption, said at the checkpoint; a slide of a type that holds two frames carries the beats its two captions state.
3. Each slide's type by layouts.md "Choosing a type for a beat", and the sequence by its "Variation".
   The spec's `never` limits every slide (a call to action on a story post, a number as an overlay); a type the spec maps to a content wins over a `never` for that content only.
4. The text of every slide whose type carries text of the account's, by script.md "Density" and "Register": the sub, the sentences, each naming the fact ids it rests on; an element's lines, each naming the image caption or the quoted source sentence it comes from.
   An element's lines are text of the account's, and an element rides only on the types the spec's `rides_on` names.
   A sentence that no fact carries is not written: the beat is dropped or kept as material, and the plan goes on to the checkpoint, where the offer to extend the brief with the research skill is made;
   the run does not stop before it, and the skill does not add the fact itself, except a sentence of an article the brief lists as read in full, quoted into the brief as a new fact with its source sentence and said at the checkpoint.
   A type that carries no text of the account's gets none, whatever the beat; the material's own text (a frame's caption) is recorded in the plan as what the slide says, with the fact ids it states, and a frame whose caption states no fact of the brief goes on no slide that reads from it.
5. The image per slide from the brief's entries, placed as the spec's type treats its photo (layouts.md "Photo treatment"), the entry's `watermark` and `notes` read before a crop is chosen, and a clip where video.md puts one.
   Match each image to its slide by the entry's `shows` and `caption`: a slide about a person carries that person, a slide whose beat is a frame's caption carries that frame.
   A slide that has to be read is one whose beat the reader takes from the image (a frame whose caption is the beat, a photo whose subject is the beat): it takes only an image the brief marks `clear`; a slide whose text of the account's carries the beat may take a `soft` one, said so at the checkpoint; an `unreadable` one is not placed.
   An image of other people, another production or another year goes on a slide only with a line that says what it shows, where the type allows one.
   A slide whose type carries no photo (a flat type, a type of text alone) needs no image, and its beat stays.
   A page capture is placed whole, as a frame kept whole is, on a type that keeps frames whole, else at the full width of the type's photo box, said so at the checkpoint.
   Where the brief has no legible image of what the beat names and the type carries one, the beat moves to the caption and the checkpoint proposes extending the brief; the plan goes on without it until the user says.
6. The caption by script.md "The caption"; and `credits.md` in the post folder, one line per image placed on a slide, rewritten from the brief's `credits.md` (or built from `images[].credit`) in the spec's pattern, which the caption's credit line merges.

Checkpoint, in plain words: the spec it builds in (measured from the reference, or designed: the route and the look picked); the build and the thesis with the headline;
the slides in a numbered list, each with its type from the spec, its own text or "material only" with the material's caption, its image with its treatment and legibility, and its fact ids; the caption; what was derived (the build, the count, the fonts, any nearest-type substitution); any beat dropped or moved for lack of a fact or of a legible image.
"OK" builds.

### Phase 2: Build the page

Read [page-and-export.md](references/page-and-export.md), [rendering-html.md](/docs/browser/rendering-html.md) and [tool-notes.md](references/tool-notes.md) when this phase comes.
Produces the **page** (`index.html` with `img/`) by page-and-export.md "The page", its classes by layouts.md "From the spec to classes".
Copy into `img/` only the images the plan uses, and the scripts into the post folder.

### Phase 3: Preview

Produces the **preview**: the page served by the static server ([server.example.mjs](scripts/server.example.mjs)) from the post folder and shown in the host's browser or preview pane, with the host's launch configuration where it has one (page-and-export.md "Preview").
Say in a line where it is and go on.

### Phase 4: Export

Produces the **PNGs** in `out/`, one per slide at the canvas size, by the export script ([export.example.mjs](scripts/export.example.mjs)) run from the post folder with its environment set (page-and-export.md "Export"); and, for a video slide where ffmpeg is there, its mp4 and its frame sheet (video.md "Export").
In an account's folder `post.json` goes to `draft`, with its `slides` count, and the ledger row's state with it.

### Phase 5: Review

Produces the **review notes** (`review.md`, one line per slide per pass) and the second checkpoint.
Run the review script ([review.example.mjs](scripts/review.example.mjs)) from the post folder, which counts the lines the browser set against the plan, measures every placed block's edges and writes a phone-size copy of every PNG (page-and-export.md "The review");
then open every PNG at its native size and its phone-size copy, which is how a phone shows it, and every frame of a video slide's sheet, and judge by the verdicts below; fix in the page and export again, all slides, until nothing fails.
A color the spec marks as an estimate may be adjusted where the render shows text unreadable, and the checkpoint says by how much.
Attach every PNG to the checkpoint message with one line each on what changed; where the host gives no way to attach files, give the `out/` path and the preview instead.
In an account's folder `post.json` and the ledger row go to `review` once nothing fails, and a slide or a caption changed after that is rendered again and passes this phase again.

### Phase 6: Deliver

One message: the post folder with `out/`, `index.html`, `slide-plan.json`, `caption.txt`, `credits.md` and `review.md`; the PNGs attached, and each video slide's mp4, or their paths where the host attaches no files; the caption as text; the credits as text; what was derived; what the review changed; and the pre-publish checklist:
the brief's unverified items, the single-source facts the slides use, and the images that upscaled and by how much (the larger of the placed box's width over the image's `px` width and its height over its `px` height, `px` being the size the brief recorded, which for a frame is the served resolution and never the capture file's size;
the box is the canvas for a full-bleed crop and the frame's box for a frame kept whole, times any crop scale).
Publishing is the user's act; booking the post on Instagram at their word is [instagram-post-scheduling](/marketing/skills/instagram-post-scheduling/SKILL.md).

## Verdicts

Read before every export.
A video slide is judged by the rows of video.md "Review" as well.

### The format and the text

| Result | Verdict |
|---|---|
| A slide of a type the spec does not have, or a type's anatomy changed beyond the spec's estimates (a text block added to a type that carries none, a frame cropped where the account keeps it whole, a gradient the type lacks) | Redo: the spec's type as measured. A nearest-type substitution, with a block left empty where the beat has no text of the account's, is said at the checkpoint and stands |
| A slide that does what the spec's `never` states for its kind of post | Redo: the sentence or the element removed, unless the spec maps a type to that content |
| A sequence the account's build does not show: where the build's `order` is `fixed`, any order other than its `typical_order`; where it `varies`, a type outside the build's set, or a stack of frames broken up | Redo: the sequence of the spec's build |
| The same sequence as a previous post of the account built by this skill, where the build's `order` varies between the account's own posts | Redo: at least two slots change type, counted as layouts.md "Variation" counts them |
| A line the renderer broke on its own (a wrap the plan did not place) | Redo: shorten, or place the break by hand at a clause end within the spec's characters per line; never a smaller type |
| A sub wraps, or a headline line exceeds the spec's characters per line | Redo: rephrase |
| More lines or sentences on a slide than the spec's range for its type or element | Redo: the surplus goes to the caption or to another beat |
| A note or an element shorter than the spec's range because its source holds no more | Accept: never padded beyond its source |
| A sentence that names no fact id, or an element's line that names no caption or source sentence | Redo: traced or removed |

### Images and placement

| Result | Verdict |
|---|---|
| An image that cannot be made out at phone size: a frame that is mosaic or blur alone, a scene too dark to show its subject, motion blur, a picture inside a frame upscaled past about two times | Redo: another legible image of the beat from the brief; where the brief has none, the beat moves to the caption or the brief is extended, said so |
| A mark the account crops away (an agency mark, a logo, a credit mark on a full-bleed photo) visible on a slide | Redo: crop around it with the image's position or a scaled crop, checked on the PNG. A mark the account keeps (a broadcaster's logo and labels on a frame kept whole) stays, as the spec's type has it |
| Text of the account's over the material's own text, or a tag or a note over a bright or busy region | Redo: the block moved where the type allows, or a gradient where the type has one |
| A subject lost in a crop | Redo: shift the object position, or swap for an image of the same role that keeps it |
| An image that shows other people, another production or another year than its slide's text names | Redo: an image of what the text names from the brief; where the brief has none, a line on the slide that says what the image shows where the type allows one, else the beat without the image |
| A text block or an image whose top or bottom edge, as the review script measures it, is off the spec's anatomy by more than about a twentieth of the canvas, or an empty band the reference's slide type does not have | Redo: place the block by the spec's edges; where the spec records no vertical edges, read them from the account's slide in the study's log, else set the block where the type leaves room for it, centered in that space |
| Type touching the margins the spec's type keeps | Redo: fewer lines or rows; on a type whose block is a number or a date set large (a poster, a stat), that figure's size reduced by about a tenth within the spec's estimate; body type never shrinks |
| An image upscaled more than two times at the canvas | Accept with a note in the checklist when it still reads; swap for a larger image of the same role when the brief has one |
| An image used that is not in the brief | Redo: removed; the brief is the only source of images, and a clip of the brief's cut again in the review is still the brief's |

## Hard rules

1. The slides say only what the brief carries.
   Every sentence names its fact ids, every note line its caption or source sentence; the thesis is the brief's published angle.
   A fact the post needs goes back to the research, never onto a slide from memory, except a sentence of an article the brief already read in full, added to the brief with its source and said at the checkpoint: a deck built without this put two invented claims on slides, and the user caught them.
2. Density is the spec's counts: the sub's characters, the lines and sentences per slide, the characters per line.
   A draft that put five facts and a paragraph on each slide read as an explainer; the detail goes to the caption.
3. One thesis, one thread, and text of the account's on only the slides whose type carries it.
   A deck that distributes facts across slides without a line through them reads as nothing; a deck that wrote over material the account shows as it is was not the format.
4. The register is the spec's patterns, checked sentence by sentence by script.md "Register": the headline style, the sub style, the slides' own voice and endings, no explanatory closers.
   The user's word for what this prevents is "sounds like AI".
5. Every slide is one of the spec's own slide types at the anatomy the spec gives, measured or chosen at a design pick, in the sequence of the spec's build; this skill has no layouts of its own and adds none.
   A deck composed from a catalogue of the skill's own, with the spec only adjusting it, was sent back twice as "not the format", and a deck that reused the previous deck's order where the account varies was sent back too.
6. Images and clips are the brief's, each credited in the caption; none is generated, found or stocked here, and a clip is never placed so that the post has a video.
   An image that cannot be made out at phone size does not go on a slide that has to be read: a deck delivered on blurred frames was sent back with "this cannot be seen".
7. Every PNG is looked at before it is delivered, at its native size and at phone size, and every frame of a video slide's sheet, against the verdicts.
8. Nothing is posted and nothing is spent.

## Terminology

| Term | Meaning |
|---|---|
| Thesis | The one sentence the post says: the brief's angle, or its headline when the story has no angle. |
| Beat | What one slide does in the thread; a photo-only slide is a beat. |
| Material | What a slide shows that is not the account's own: a photograph, a captured frame with its own captions and marks. A type may carry material alone, with no text of the account's. |
| Legible | An image whose subject, and any text on it, can be made out at about a third of the canvas width, as a phone shows it. |
| Video slide | A slide whose picture is a clip of the brief's: its PNG shows the clip's first frame, the poster, and its mp4 plays the clip under everything the slide draws over its picture. |
