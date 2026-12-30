# Campaigns: the objects and the settings that run

What a campaign is made of in the Marketing API and the settings the reference accounts run with, written as shapes: the objective and the budget level, the ad set's optimization and audience, the creative and its enhancements, the ad, the URL tags that make the site's attribution work, naming, the order of creation, activation, and the changes that send an ad set back into learning.
Enum values and limits are the API's as checked in 2026-10; `GET` on an existing object shows the current shape, and the ad set and ad creative references are the source.

## The objects

```
campaign (objective, budget when CBO, status)
  ad set (budget when ABO, optimization event, audience, placements, attribution window, schedule, status)
    ad (creative, status)
      creative (page, video or image, texts, call to action, link, URL tags, enhancements)
```

Every object is created with `status=PAUSED` and the whole tree is activated at once after the user's word; an object created `ACTIVE` would start spending as soon as its parents are active.
An object delivers only when it and every parent are `ACTIVE`: an ad set switched on by hand in Ads Manager over ads still `PAUSED` shows as on and delivers nothing, for days if nobody looks (a fork's report, 2026-12).
So where the person will turn the campaign on by hand, the ads are set `ACTIVE` first, under their ad sets and campaign still paused, which spends nothing and leaves one switch per ad set and the campaign's ("Order and activation").

## Campaign

`POST /act_<id>/campaigns` with `name`, `objective=OUTCOME_SALES` (a site that sells; `OUTCOME_LEADS` when the goal is a sign-up and nothing is sold yet), `special_ad_categories=[]` (required, empty for ordinary goods; `HOUSING`, `EMPLOYMENT`, `CREDIT`, `FINANCIAL_PRODUCTS_SERVICES` and the others when the law applies), `buying_type=AUCTION` (the default), `status=PAUSED`.
The budget sits at one level:

| Level | Shape | Used for |
|---|---|---|
| Ad set budgets (ABO) | No budget on the campaign; `daily_budget` on each ad set | Testing creatives: one ad set per creative, each with the same small budget, so that every creative gets its own spend and a clean read |
| Campaign budget (CBO) | `daily_budget` and `bid_strategy=LOWEST_COST_WITHOUT_CAP` on the campaign, none on the ad sets | Running proven creatives together and letting delivery shift budget to what converts |

The reference accounts run both at once: ABO campaigns named for a market and a test batch, and one or two CBO campaigns per market that hold the winners (observed 2026-10).
`spend_cap` on a campaign is the hard ceiling for a new market's first weeks: the plan sets it at twice the first week's total, or at Meta's minimum, about 100 USD in the account currency, where that is more (checked 2026-12); the ad account names its own as `min_campaign_group_spend_cap` (a field of Meta's Python SDK, 2026-12, not read on a live account).
It caps what the campaign spends in all, not in a week or a month: the reference gives it no period (checked 2026-12), and it counted everything a campaign had spent since it was made (a fork's report, 2026-12).
Once the spend reaches it, every ad set under the campaign stops delivering and nothing says so: the campaign, its ad sets and its ads still read `ACTIVE`, and `issues_info` is empty (a fork's report, 2026-12).
So the day the cap fills, the cap divided by the daily total, is written down when the campaign is made and again whenever its daily total changes; a campaign that is to run past that day has its cap raised, `POST /<campaign id>` with the new `spend_cap`,
or removed, the same call with `spend_cap=922337203685478` (campaign reference "Updating", checked 2026-12), on the user's word, since either is a spend.
What is left of it: `GET /<campaign id>?fields=spend_cap`, in the unit below, against `GET /<campaign id>/insights?fields=spend&date_preset=maximum`, a decimal amount of the currency (`maximum` reaches 37 months back; reference, checked 2026-12).
The ad account can carry a cap of its own, at which all its delivery stops: `GET /act_<id>?fields=spend_cap,amount_spent`, where a `spend_cap` of 0 means none, read in the currency's basic unit (cents for USD), and `amount_spent` is what counts against it (ad account reference, checked 2026-12).
The access probe reads both, in a call of their own ([access.md](access.md) "Proving access, read-only"), and what is left of an account's cap is said beside the campaign's before anything is turned on.

`daily_budget`, a campaign's `spend_cap` and the account's `min_daily_budget`, which is the floor, are whole numbers in Meta's own unit for the account's currency, which is neither ISO 4217's minor unit nor a payment provider's:
the Marketing API's Currencies page (`developers.facebook.com/docs/marketing-api/currencies`) gives each currency an offset, 100 for hundredths and 1 for whole units, and names bids by it, and the Budgets page puts budgets at the same level as bids (both checked 2026-12).
A `spend_cap` in a currency of offset 1 is not tried: on such an account the person reads the cap Ads Manager shows on the paused campaign and confirms the amount before anything is turned on.
Offset 1 stood for CLP, COP, CRC, HUF, IDR, ISK, JPY, KRW, PYG, TWD and VND, and 100 for every other currency (2026-12-31).
COP, CRC, HUF, IDR and TWD have two decimals in ISO 4217, so an amount helper written for payments makes a budget and a cap a hundred times too large on an account in one of them: the offset is read from that page on the day, never taken from such a helper.

## Ad set

`POST /act_<id>/adsets` with `campaign_id`, `name`, `status=PAUSED`, `daily_budget` (ABO only), `billing_event=IMPRESSIONS`, `optimization_goal=OFFSITE_CONVERSIONS`, `bid_strategy=LOWEST_COST_WITHOUT_CAP` (no cap:
the account's history shows nothing else), `destination_type=WEBSITE`, `promoted_object={"pixel_id":"<dataset id>","custom_event_type":"PURCHASE"}` (`LEAD` until purchases exist, then `PURCHASE` once the site records about fifty a week, which is the volume delivery needs to learn on), `attribution_spec=[{"event_type":"CLICK_THROUGH","window_days":7}]` (the account default;
a view-through day is sometimes added), `start_time` now, no `end_time` with a daily budget, and the targeting:

```json
{"geo_locations":{"countries":["<ISO code>"],"location_types":["home","recent"]},
 "age_min":18,"age_max":65,
 "targeting_automation":{"advantage_audience":1}}
```

Broad: the country, the legal age floor, and Advantage+ audience on, which must be stated explicitly on creation since v23.0 (changelog, checked 2026-10); no interests, no custom audiences in the test batch.
Placements are automatic when `publisher_platforms` is omitted.
`age_min` of 18 to 25 and `age_max` 65 are what the Advantage+ audience accepts as limits it keeps (reference, checked 2026-10).
The reference accounts run every ad set on this shape, with a narrower age band only in a few deliberate tests.

Readable fields for monitoring: `effective_status` (`ACTIVE`, `PAUSED`, `CAMPAIGN_PAUSED`, `ADSET_PAUSED`, `WITH_ISSUES`, `IN_PROCESS`), `learning_stage_info` (`status` `LEARNING`, `SUCCESS` or `FAIL`, and `conversions` since the last significant edit; only for active ad sets; checked 2026-10), `daily_budget`, `budget_remaining`.

## Uploading a video and a thumbnail

`POST /act_<id>/advideos` with `file_url` (a public URL of the finished video) or `source` (the file as form data; a large file goes through the chunked phases `start`, `transfer`, `finish` with `upload_session_id`), and `name`; the answer is the video id.
Processing takes a minute or more: read the video back (`GET /<video id>?fields=status`) until its status says it is ready (`status.video_status` `ready`); when the field is not returned, a creative created too early answers that the video is still processing, and the creation is retried a minute later.
A thumbnail: `POST /act_<id>/adimages` with the still (`bytes` as base64 or `filename`), whose `hash` is the creative's `image_hash`; or `image_url` of a frame the site serves.
The video's own `picture` field is a generated thumbnail when nothing better exists.

## Creative

`POST /act_<id>/adcreatives` with `name`, `object_story_spec` and the two extras:

```json
{"page_id":"<page id>","instagram_user_id":"<optional>",
 "video_data":{"video_id":"<video id>","image_hash":"<thumbnail hash>",
   "message":"<primary text>","title":"<headline>",
   "call_to_action":{"type":"LEARN_MORE","value":{"link":"https://<site>/<landing>?<locale parameter>"}}}}
```

An image ad uses `link_data` with `image_hash`, `link`, `message`, `name` (the headline) and the same `call_to_action`.
A token whose app is still in Development mode is refused here and at no earlier call: it created the campaign, the ad sets, the video and image uploads and the previews, and the creative answered error 100, subcode 1885183 (a fork's report, 2026-12),
which Meta's error reference words as "Ads creative post was created by an app that is in development mode. It must be in public to create this ad." (checked 2026-12); the switch to Live is [access.md](access.md) "Access tiers and the app's mode".
The call-to-action type is one of the API's enum (`LEARN_MORE`, `SIGN_UP`, `SHOP_NOW`, `GET_OFFER`, `SEE_DETAILS` is what the reference ads carry); the allowed set depends on the objective.
`url_tags` on the creative adds the attribution parameters to every link click without putting them in the link:

```
utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}&campaign_id={{campaign.id}}&adset_id={{adset.id}}&ad_id={{ad.id}}
```

Meta fills the braces at delivery; the site's attribution reads the ids ([measurement.md](measurement.md)).
A creative whose texts come in several variants is one creative with `asset_feed_spec` (several `bodies`, one `titles`, `optimization_type` `DEGREES_OF_FREEDOM`), which the reference uses for a text test on one video.

`degrees_of_freedom_spec` chooses the automatic enhancements, each feature by its own key: `{"creative_features_spec":{"<feature>":{"enroll_status":"OPT_IN"},"<feature>":{"enroll_status":"OPT_OUT"}}}`.
The bundle `standard_enhancements` is refused on creation from v22.0 on (Meta's v22.0 notice, checked 2026-12; error 100, subcode 3858504, "deprecated, set individual features", on v27.0, a fork's report, 2026-12); a `GET` may still show it on an older creative, where it does nothing unless it reads `OPT_IN`.
The feature keys of the day are the ones the Advantage+ Creative reference lists for the creative's format, and `GET /<creative id>?fields=degrees_of_freedom_spec` shows what a creative holds.
A key omitted from the spec takes Meta's default for it, which is on for some (`adapt_to_placement`, reference, checked 2026-12), so the spec names every feature of the format, each `OPT_IN` or `OPT_OUT`; an opted-in feature the ad is not eligible for is dropped from the creative's spec, which its read-back shows.
The running accounts opt out of everything that rewrites text, crops or regenerates media (observed 2026-10).
The video's native subtitles (`ig_video_native_subtitle`) go `OPT_OUT` on a video whose captions are burned in, where they showed the words twice, and `OPT_IN` on one without (a fork's report, 2026-12).

Multi-advertiser ads, a unit that shows the ad beside other advertisers' ads, are a field of their own outside `degrees_of_freedom_spec`:
`contextual_multi_ads={"enroll_status":"OPT_OUT"}` beside `object_story_spec` in the creative's `POST` keeps the ad out of them, and a creative that leaves the field out is enrolled (the default for creatives made since 2024-08-19, multi-advertiser ads reference, checked 2026-12) and reads back with the field empty (a fork's report, 2026-12).

A made creative takes only `name`, `status` and `adlabels` (ad creative reference, checked 2026-12): a change to its features or to `contextual_multi_ads` answers error 100, subcode 1815573 (a fork's report, 2026-12).
Such a setting is changed by creating a new creative and pointing the ad at it, which is a creative change ("What resets learning" below) once the ad has run, so every creative is read back (`GET /<creative id>?fields=degrees_of_freedom_spec,contextual_multi_ads`) before anything is turned on.

## Ad

`POST /act_<id>/ads` with `name`, `adset_id`, `creative={"creative_id":"<id>"}`, `status=PAUSED`.
On an ad account with no payment method the call answered an error saying the account has none, under a paused ad set and after the campaign, its ad sets and its creatives were made (a fork's report, 2026-12).
The ad account reference says otherwise, that such an account still creates ads, which get no delivery (`funding_source`, checked 2026-12); on either reading the access probe reads the payment method before anything is created ([access.md](access.md) "Proving access, read-only").
Tracking specs for the dataset are added by Meta from the ad set's promoted object.
The ad's `effective_status` and the campaign's `WITH_ISSUES` are where a rejected creative shows; `GET /<ad id>?fields=effective_status,issues_info` names the policy reason.

## Names

`<YYMMDD>-<market>-<creative or angle>` for ad sets and ads (the ad set and its single ad share the name), `<YYMMDD>-<market>-<batch> ABO` or `<market> winners CBO` for campaigns: the date says when it started, the market says which dataset and ledger it belongs to, the creative name joins it to the creative's file.
A copy carries the original name and a suffix.
The dashboard reads the market from the name's second token when the account mapping has none.

## Order and activation

1. Prove access and read the account's currency, time zone and minimum daily budget; read the dataset id, the Page id and the Instagram account linked to the Page.
2. Upload the videos, wait for `ready`; upload the thumbnails.
3. Campaign, then one ad set per creative, then one creative and one ad per ad set, all paused; `execution_options=["validate_only"]` on a first try validates a body without creating it.
   Each creative is read back against the spec (its features and `contextual_multi_ads`); one that differs is replaced by a new creative while the ad is still paused, and an `OPT_IN` Meta dropped as ineligible is recorded, not replaced.
4. Show the plan with the daily total (`ad sets × daily budget`), the first week's spend, the spend cap with the day it fills and the exact objects created; on the word, set `status=ACTIVE` on the ads, then the ad sets, then the campaign.
   Delivery starts within hours; the first day spends a fraction of the budget.
5. Where the person turns it on by hand instead: set `status=ACTIVE` on the ads alone and tell them which switches are left (each ad set, and the campaign when it is new).
   Once they say it is done, read each ad's `effective_status`: `ACTIVE` is on; `PAUSED`, `ADSET_PAUSED` or `CAMPAIGN_PAUSED` names the switch still off; a review status is read as "Ad" says.

## What resets learning

An ad set learns on its first conversions and exits learning after about fifty optimization events in a week; a change to targeting, to the optimization event, to the creative, to the bid, or a budget change larger than about 20 percent sends it back into learning and discards what it learned (Meta's guidance as read in the dashboard and in a run's change history, checked 2026-10).
A budget is lowered only to at least 10 percent above what was already spent that day (ad set reference, checked 2026-10).
The rule the operators keep: raise a budget by at most 20 percent at a time, once a day, and never edit several things of one ad set on the same day.
