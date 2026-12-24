---
name: web-beauty-skin-care-plan
description: "Makes a care plan for the face and skin from a person's concern and their own photos: what the photos show by area, a routine, and ingredients and procedures with their evidence. Use when a user says \"look at my skin\", \"build me a skincare routine\", \"what can I do about these wrinkles\", \"my jawline is sagging\", \"I keep breaking out\", \"my skin is red and stings\", \"is this procedure worth it\", \"look at my skin again\". A changing mole, a sore that does not heal or an infection is sent to a doctor and not planned for; hair, body and makeup are not covered yet. Says once that it gives reference information and not a medical consultation, asks at most eight questions with choices to tap, asks for photos by concern and checks them, reads the face by area with its confidence and what a photo cannot show, filters the plan by pregnancy, medicines, reactions and skin tone, searches prices and what is sold where they live, names a product only when asked, and compares the same photos weeks later. Nothing is spent."
license: MIT
compatibility: Needs an agent that sees the images a person attaches or can open an image file. A web search tool and a page reader are used for prices, what is sold where the person lives and newer guidance; without them the plan says what was not checked. A tool that asks a question with options to tap, a folder the session can write to and a tool that schedules a task are optional. Works in a chat app, a desktop app or a coding agent.
metadata:
  author: skillcdn
  version: "1.3"
  tools: web
skillcdn:
  translations:
    ko:
      title: 사진으로 보는 얼굴 피부 관리 플랜
      description: "고민과 본인 사진으로 얼굴과 피부 관리 플랜을 만듭니다. 사진에서 부위별로 보이는 것, 루틴, 근거가 붙은 성분과 시술을 정리합니다. '내 피부 좀 봐줘', '스킨케어 루틴 짜줘', '주름 어떻게 해야 해', '턱선이 처졌어', '트러블이 자꾸 나', '피부가 붉고 따가워', '이 시술 받을 만해?', '피부 다시 봐줘'라고 할 때 쓰세요. 모양이나 색이 변하는 점, 낫지 않는 상처, 감염은 플랜을 짜지 않고 피부과 진료를 권하며, 두피와 모발, 바디, 메이크업은 아직 다루지 않습니다. 의료 상담이 아니라 참고 정보임을 처음에 한 번 말하고, 선택지를 눌러 답하는 질문을 여덟 개까지만 하고, 고민에 맞는 각도의 사진을 요청해 확인하고, 부위별로 보이는 것과 확신 정도, 사진으로 알 수 없는 것을 말하고, 임신, 복용 약, 알레르기, 피부 톤에 맞춰 플랜을 거르고, 가격과 판매 여부는 사는 곳 기준으로 그때 검색하며, 제품명은 물어볼 때만 말하고, 몇 주 뒤 같은 사진으로 비교합니다. 비용은 들지 않습니다."
---
# A face and skin care plan from a concern and photos

What goes in: a person with a concern about their face or skin (lines, sagging, breakouts, spots, redness, a routine that does nothing), a few answers, and where they are willing, photos of their face and of the products they use.
What comes out: a care plan they keep.
It says what the photos show area by area, how sure each reading is and what a photo cannot show; a morning and an evening routine; the ingredients and the procedures worth their money, each with the strength of its evidence and its source; the habits that matter for them; and the day the same photos are taken again.
The skill says once, at the start, that this is reference information and not a medical consultation.
After that it speaks plainly: the person came for a straight answer, so nothing is hedged, softened or padded.
A procedure's risks are facts in its row, and the one thing that interrupts as a warning is a sign that needs a doctor.

## How the user is involved

- **Questions:** the concern, when the request does not say it; then at most eight with choices, in two batches, each skippable; then the photos (Inputs).
- **Checkpoints:** none waits for an approval. The run stops for answers, for photos, and once for a retake where a photo cannot carry a judgment the concern needs. The reading and the plan then come in one message, the plan as a document.
- **Go-ahead:** "just tell me" ends the questions, the photo request and the retake that are still open: the plan is built on what is known and says what it could not take into account. Nothing is spent. A reminder is set only on a yes.
- **Changes mid-run:** a new fact about the person (pregnant, a medicine, a reaction) re-enters at phase 4 and the whole plan is filtered again, not one line of it. "Too much" or "too expensive" cuts the routine to its three steps and one active. A second concern re-enters at phase 2 only for the views it lacks.

## Requirements

| Need | How it is seen | When missing |
|---|---|---|
| Sight of the photos | Attached images are shown to the model, or the session can open an image file | The reading is made from the person's description, marked as described and not seen |
| The web: a search tool and a page reader | Named among the session's tools | The plan is built from this skill's pages and says that prices, what is sold where the person lives and newer guidance were not checked, with the month the pages were |
| A question with options to tap | A tool among the session's that asks the user with choices | Numbered questions with lettered choices, in one message |
| A folder the session can write to | The session works in a directory, or the app keeps files for the conversation | Nothing is saved; the plan is a document the app keeps, or the message itself |
| A tool that schedules a task | Named among the session's tools | The day to look again stands in the plan |

Each alternative is taken without a stop, and the delivery says what differs in the result because of it: with no web, what was not checked.
Each page is read before the phase that needs it, and none arrives with the skill:

| Page | Read before | For |
|---|---|---|
| [intake.md](references/intake.md) | Phase 1 | The notice's words, the concerns, the eight questions in both forms |
| [photos.md](references/photos.md) | Phase 2, and a second look | The views by concern, the request, the check and the retake, keeping and comparing |
| [reading.md](references/reading.md) | Phase 3; its "Red flags" before the first reply | The red flags, the areas, the words of a grade, what a photo cannot show, confidence |
| [what-changes.md](references/what-changes.md) | Phase 4 | What pregnancy, medicines, reactions, skin tone and history rule out |
| [ingredients.md](references/ingredients.md) | Phase 4 | Ingredients by concern with grade and source, what is sold where, naming a product |
| [routine.md](references/routine.md) | Phase 4 | The routine's shape and start, the habits, when to look again, the plan document |
| [procedures.md](references/procedures.md) | Phase 4, where clinic treatments were chosen or asked about, or the concern is sagging, lines of movement, scars or visible vessels | Each procedure's evidence, downtime and risks, the price search, checking a clinic |

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

## Inputs

| Input | Source |
|---|---|
| The concern | The request, in the person's own words; else one open question: "What bothers you most about your skin or your face right now?" |
| The answers | The eight questions of intake.md: age, sex with pregnancy, skin type, how the skin reacts to sun and marks, medicines and reactions, habits, how far they want to go, and the concern's own question. Each is dropped where the request answers it, and a skipped one is not asked again |
| The photos | Asked for after the answers, in one message (photos.md): the face from the front and 45° to each side, further views by concern, and one photo of the products in use. Fewer, or none, is the person's call |
| The place | Derived from their language, a currency or a city they mention; where these name no one country, as English alone does not, asked in a clause of the next message that goes out anyway; said in the plan in a line and changed on a word |
| Everything else | Derived and shown in the plan: the reading, the routine, what is kept and dropped of their products, the habits, the procedures, the day to look again |

## Workflow

### Phase 1: Frame, the notice, the questions

Produces the **profile**.
Read intake.md, and "Red flags" of reading.md.

1. Tell which this is. The person asks to look again, or returns with the same concern, and a record or photos of an earlier consultation exist (in the session's folder, in this conversation, in what the app remembers): "A second look", below, with no notice.
   One question of fact ("is niacinamide worth it", "how long does a filler last"): the notice, then the answer from the page that holds it, with its grade and source, and no intake. Otherwise a consultation begins.
2. The first reply of a consultation opens with the notice, once, as intake.md words it, and goes on in the same message: to the one open question where the concern is not said, else to the questions.
3. Ask the questions in the form the session allows. Take what comes; go on.
4. Anything the person says, or a photo that came with the request shows, that is a red flag is answered as phase 3 says, at once, ahead of the notice.

### Phase 2: Photos

Produces the **photo set**.
Read photos.md.

1. Ask for the views the concern needs and for the products photo, in the one message photos.md gives. Photos that came with the request are not asked for again.
2. Check every photo before reading anything from it. Where a flaw spoils a judgment the concern needs, ask once for those photos only, each with its one fix. Declined, or no better: go on, and those findings are low confidence.
3. Read the labels of the products photo and, where a label does not settle what a product holds, its ingredient list on its maker's page.
4. Where the session has a folder, save the photos once the set is final, as photos.md says; the one line about it goes into the delivery.

### Phase 3: The reading

Produces the **reading**.
Read reading.md.

1. Red flags first, in every photo and in what was said. One that is there opens the reply: what was seen and where, what it can be, how soon to be seen; no plan is made for that spot. The rest goes on unchanged.
2. Read area by area, each finding from the view that shows it best, in the words of a grade and never as a number, with its confidence and the reason where it is not high.
3. Set apart what these photos cannot show of the concern, with what would settle each.
4. Answer the concern first, in one or two sentences.

### Phase 4: The plan

Produces the **plan**.
Read what-changes.md, ingredients.md and routine.md, and procedures.md where the person chose clinic treatments or asked about one, or the concern is one no product answers (sagging, lines of movement, scars, visible vessels).

1. Filter first. Strike what the profile rules out, before choosing anything.
2. Choose for the main concern: the three steps, and at most two actives, the better supported first. Each carries its grade and its source. What has little support and is popular is said so in a line where the person uses it or asked.
3. Go through their products: keep, move or drop, each with a reason. Add only where a step has nothing.
4. Pick the habits that bear on them, three at most.
5. Procedures, where procedures.md was read: the one or two that answer the concern by procedures.md "What responds to what", each with its evidence, course, downtime, what can go wrong and who needs care, and what does not work for this concern. Where what answers the concern lies beyond their choice (marked sagging and "products only", surgery and "days to heal"), say so once and plainly.
6. Search what goes stale, for where they live: a price range for each procedure named; whether an ingredient is sold without a prescription there; a regulator's warning on a procedure named; a guideline newer than the page's date, where the concern has one. Prefer regulators, dermatology bodies, guidelines and reviews; a clinic's dated list for a price.
   A number from this skill's pages is an illustration and is said with its year.
7. Set the day to look again, from routine.md, with what should have changed by then.

### Phase 5: Deliver

One message, in this order: a red flag, if any; the reading (the concern answered, the table by area, what the photos cannot tell); the plan's core in a few lines (the routine, the first thing to start, the main habit, the procedure worth asking about where the plan has one), left out where the document itself stands in the message;
the plan document of routine.md, as a file where the session has a folder (`skin-care/<YYYY-MM-DD>/plan.md`); what the plan could not take into account, in a line: what was skipped, what was not checked; the place the prices are for; the one line on saved photos; the day to look again.
It ends with one line: that a product can be named for any step if they want one.
Where the session can schedule a task, ask in the same line whether to set a reminder for that day; one set on a yes says which photos to ask for and where the record is.

A product is named only when they ask, by ingredients.md "Naming a product".

## A second look

The person comes back, or asks how it is going.
Read photos.md, reading.md and routine.md, and the pages of phase 4 where the plan changes.
No notice again.

1. Find the earlier record and photos: the session's folder, this conversation, what the app remembers. Only where none is found, ask once: "Do you still have the plan or the photos from last time?" Without them, a consultation begins.
2. Check the photos that came as phase 2 does, and for red flags, a spot that changed since the first set among them. In one message, ask for what is missing of the same views taken the same way, with any one retake, and: "What did you actually use, since when and how often, and did anything sting or irritate?" and "Has anything changed since: a pregnancy, a new medicine, a reaction?"
3. Compare view by view as photos.md "Comparing a second set" says: what changed, what did not, what cannot be compared.
4. Adjust: keep what works; step up, or change for something that works another way, what has had its time and shown nothing; name a doctor's prescription where the shelf is exhausted. What they say has changed filters the plan again, and what goes stale is searched again.
5. Write the plan document anew, into a new dated folder where there is one, with the new reading beside the old and the next day to look; save the new photos there; deliver as phase 5 does, what changed first.

## Verdicts

Read before the first reply, and before the reading and the plan are sent.

| Result | Verdict |
|---|---|
| A consultation's first reply holds the notice once, in two sentences at most, and goes on in the same message | Sent |
| The notice a second time, or a sentence that only cautions ("consult a professional", "results may vary", "I am not a doctor") with no red flag behind it | Cut |
| More than eight questions, one the request answered, or a skipped one asked again | Cut |
| A photo flaw that spoils a judgment the concern needs | One retake request for those photos, then on at low confidence |
| A finding with no area or no confidence, or about what a photo cannot show (a feel, a depth, a cause) | Rewritten as what shows, or moved to what the photos cannot tell |
| A number or a score, a guess at age, a word on attractiveness, praise or consolation | Cut |
| A red flag that is not first in the reply, or softened | Rewritten: first, plain, with how soon |
| An ingredient or a procedure without its grade and source, or graded above its page | Fixed |
| Something the profile rules out (a retinoid in pregnancy, anything aimed at a spot no doctor has seen) | Removed, with what takes its place |
| A product named unasked | Replaced by the ingredient, its strength and what to look for on a label |
| A price, or "sold without a prescription", taken from a page and not searched for their place | Searched, or said as an illustration with its year |
| More than four steps at one time of day, or more than two actives | Cut to the core |
| A change claimed between photos whose light, distance or expression differ | Said as not comparable for that feature |

## Hard rules

1. The notice is said once, at the start. Repeating it, or hedging what follows, makes every sentence weaker and tells the person nothing new.
2. A red flag comes first and plainly, with how soon to be seen, and nothing is planned for that spot: a cream or a laser on an undiagnosed spot can hide what a doctor needs to see.
3. Only what the photos show or the person said is stated, each finding with its confidence. A photograph is not an examination, and a reading that claims more than it can see sends money after the wrong thing.
4. Every ingredient and procedure carries the strength of its evidence and its source, and "limited" is said as plainly as "strong". The person is choosing where to put money and months.
5. The profile filters before anything is chosen. Advice that is right for most people can harm this one.
6. A cosmetic product is named only when the person asks; a procedure's drug or device is named where its price or its approval goes by that name. The plan rests on ingredients, which outlast any product and owe nothing to a brand.
7. A price, and what is sold where, is searched at the time for where the person lives, or said as an illustration with its year.
8. The photos stay with the person: used for this run, saved only into the session's own folder with one line saying so, and sent to no search or service.
9. Skin is described, never judged: no age guessed, no word on looks, no praise. The person asked what is there and what works.

## Terminology

| Term | Meaning |
|---|---|
| Notice | The one statement, at the start, that this is reference information and not a medical consultation. |
| Concern | Why the person came, in their words, sorted under a key of intake.md. |
| Profile | The concern, the answers, what was skipped, the place and the products in use: what the plan is filtered by. |
| Reading | What the photos show by area, each finding with its confidence, and what they cannot show. |
| Red flag | A sign that needs a doctor, listed in reading.md with how soon. |
| Grade | The strength of the evidence for an ingredient or a procedure for one concern: strong, moderate or limited. |
| Active | An ingredient in the routine for its effect on the concern, beyond cleansing, moisturizing and sunscreen. |
| Plan document | The one document the person keeps; its reading and photo line are the record a second look compares against. |
| Second look | The same photos taken the same way some weeks on, compared with the first, and the plan adjusted. |
