# The campaign recipe

How finished creatives become running ads, in the shape a working account runs them: the spec the agent writes from the plan, the script that creates the objects paused, the estimate, the activation, the record, and what a creative must be when the user has none.
The objects and their settings are in [campaigns.md](/engineering/docs/meta-marketing-api/campaigns.md); this page is the order and the choices.
Every call carries the admin token from `.meta-token` in the `Authorization` header, read by path, never on a Worker.

## The spec

`scripts/meta/campaigns/<YYMMDD>-<market>-<batch>.json`, in the shape of [campaign.example.json](../assets/campaign.example.json): the market and its ad account, dataset and Page (and the Instagram account linked to the Page, when there is one); the landing URL with the locale parameter the site uses; the objective (`OUTCOME_SALES` when the site sells, `OUTCOME_LEADS` before);
the optimization event, chosen by what the site's own ledger counts over the last seven days (`PURCHASE` from about fifty paid orders a week; `INITIATED_CHECKOUT` from about fifty checkouts a week while paid orders are under ten; `LEAD` until then; the counts come from the orders table by `status` and `created_at`, excluding zero-amount orders, and the plan says which it chose and why);
the daily budget per ad set and the campaign's spend cap (twice the first week's total, or Meta's minimum for a cap where that is more, campaigns.md "Campaign"),
both as the API takes them, whole numbers in Meta's unit for the account's currency (campaigns.md "Campaign"); the audience (country, `age_min` 18 unless the product requires more, `age_max` 65, Advantage+ audience on); the attribution window (7-day click);
the enhancements, every feature the reference lists for the creative's format named `OPT_IN` or `OPT_OUT` as campaigns.md "Creative" says (out: whatever rewrites the texts, crops or regenerates the media; the video's native subtitles out when its captions are burned in, on when it has none);
multi-advertiser ads (`OPT_OUT` unless the person asks for them, so that each test creative is read on its own placements);
the creatives, each with its file path or URL, thumbnail, name, primary text (a few sentences in the market's language), headline, call to action (`LEARN_MORE` by default, which fits a paid digital service; `SIGN_UP` for a lead site; `SHOP_NOW` for goods), and `textVariants` when several primary texts test one video.
The spec is committed; it is the record of what was created.

## The script

`scripts/meta/campaign.mjs <spec> [--apply] [--activate | --activate-ads | --cap <amount or none>]`, run with the token from `.meta-token` read by path:

1. Probe: the account's currency, time zone, status, `min_daily_budget`, `min_campaign_group_spend_cap` (Meta's minimum for a campaign's cap), payment method and own cap with what is left of it, an account that returns no payment method going to the person before anything is created (access.md "Proving access, read-only");
   the person's word that the app reads Live, asked now where the access record lacks it, since no call shows the mode and a Development app fails only at the first creative, after the campaign, the ad sets and the uploads (access.md "Access tiers and the app's mode");
   the currency's offset, 1 or 100, from the list of offset-1 currencies the script keeps itself as campaigns.md "Campaign" gives it, read again on Meta's Currencies page before the first campaign in a currency, never from the project's payments code;
   refuse a budget below the minimum, and raise a cap below Meta's minimum to it; the dataset and the Page exist and are assigned.
2. Validate: each body with `execution_options=["validate_only"]` before its own call, the campaign's before anything is created and an ad set's, a creative's and an ad's once the ids they name exist; a validation error names the field and stops the run there, what was made staying paused; its id is in the spec's `created` block already, and the next `--apply` goes on from there (step 4).
3. Upload: each video with `POST /act_<id>/advideos` (`file_url` when the site serves the file publicly, else `source` from the file; a file over about 100 MB in the chunked phases), then read each video back until its status says it is ready (`status.video_status` `ready`), retrying a creative that answers "still processing" a minute later;
   each thumbnail with `POST /act_<id>/adimages` (a still the user gave, else the video's own `picture` URL as `image_url`); a creative that already has a video id in the spec skips the upload.
4. Create, all `PAUSED`: the campaign (ABO: no budget on it, `spend_cap` from the spec; the winners' campaign: `daily_budget` and `bid_strategy`), one ad set per creative with the budget, the optimization, the audience and the window, one creative per ad set with `object_story_spec`, `url_tags`, `degrees_of_freedom_spec` and `contextual_multi_ads`, one ad per ad set.
   Names `<YYMMDD>-<market>-<creative name>`.
   Each id, an uploaded video's too, is written into the spec's `created` block as it is made, and a run that finds one there uses it and makes only what is missing, so that no second campaign stands beside the first.
   Then read each creative back (`degrees_of_freedom_spec`, `contextual_multi_ads`): a made creative cannot be changed, so one whose value differs from the spec is replaced by a new creative and its ad pointed at it, while everything is still paused; an `OPT_IN` that Meta dropped because the ad is not eligible for it is recorded, not replaced.
5. Print the plan: the objects with their ids, the daily total (`ad sets × daily budget`), the first week's spend (`daily total × 7`), the cap and the day it fills (`cap ÷ daily total` days after activation, worked out from the cap as it was set: the fourteenth at twice the first week, later where Meta's minimum set it), the optimization event and the audience,
   what is left of the account's own cap where it has one, each amount as people write it in the currency beside the value sent (`15.00 USD, sent as 1500`; `20,000 KRW, sent as 20000`); write the amounts and the day beside the ids in the spec's `created` block, and all of it into `docs/ads.md` "Campaigns".
6. `--activate`, only after the user's word: `status=ACTIVE` on the ads, then the ad sets, then the campaign; record the time.
7. `--activate-ads`, when the person will turn the campaign on by hand in Ads Manager: `status=ACTIVE` on the ads alone, under ad sets and a campaign still paused, which spends nothing; print the switches left to them (each ad set, and the campaign when it is new).
   An ad set switched on over ads still paused shows as on and delivers nothing.
   Once they say it is done, read each ad's `effective_status`: `PAUSED`, `ADSET_PAUSED` or `CAMPAIGN_PAUSED` names the switch still off; record the time when every ad reads `ACTIVE` or is in review; an ad that reads `DISAPPROVED` is reported with the reason its `issues_info` names (campaigns.md "Ad").
8. `--cap <amount>`, only after the user's word: `POST /<campaign id>` with the new `spend_cap` in Meta's unit, and `--cap none` with the value that removes it (campaigns.md "Campaign"); the new cap and the day it fills go into the spec's `created` block and `docs/ads.md`.

Without `--apply` the script stops after the campaign's validation and prints what it would create, which is what the plan checkpoint shows when the user wants to see the exact objects first.

## The estimate and the stop

The checkpoint message is phase 5's, in SKILL.md, its numbers the spec's and the account's, every amount as people write it in the currency (`15.00 USD`, `20,000 KRW`), never the value sent.
Where the account has a cap of its own, the message adds what is left of it.
On an account whose currency has offset 1 it adds: "Before I turn anything on, please open the campaign in Ads Manager and tell me the spending limit it shows; it should read <cap>." (campaigns.md "Campaign"), and nothing is activated until the amount is confirmed.
To the second answer the agent says that it sets the ads ready under the paused sets, which spends nothing, and that the person switches on each ad set and the campaign; then it runs `--activate-ads`.
Delivery starts within hours of activation and the first day spends a fraction of the budget; the first review is three full days later, and the plan's weekly total is what the operator watches on the panel against the cap, which a new market's weekly review raises, on the user's word (`--cap`), or leaves to end the test.

## Winners

An ad set that meets the scale rule of [monitoring.md](/engineering/docs/meta-marketing-api/monitoring.md) for a week is duplicated into the market's winners' campaign (a CBO campaign with `daily_budget` at the sum of the winners' budgets,
`bid_strategy=LOWEST_COST_WITHOUT_CAP`, created once per market) by creating a new ad set and ad there from the same creative id, and the test ad set is paused a day later when the copy delivers.
The winners' campaign is raised by at most 20 percent a day, with the user's word each time.

## Refreshing creatives

A new creative enters as a new ad set in the current test campaign (a new spec file with one creative, the same budget), never by swapping the creative of a running ad set, which would reset its learning and lose its history.
The mix guard holds from the second batch on: when the new ad sets would take more than half of the market's daily spend, they are staggered over days.
Each new ad set raises the daily total under the same cap, which has counted since the campaign's first day: its checkpoint shows the day the cap now fills, what is left of it divided by the new daily total, and offers to raise the cap where that day comes before the test is to end.

## When there is no creative

Phase 5 ends with the brief for one: a vertical video (9:16, up to 60 seconds, MP4, with burned-in captions since most feeds play muted;
a square or landscape video is accepted and fits fewer placements) or a square or vertical image, a primary text of two to four sentences in the market's language that says what the visitor gets and asks them to try it, a headline of a few words, and a landing page that loads in under three seconds on a phone and shows the lead moment above the fold.
`higgsfield-shorts-ad` makes such a video from the product's link and a reference ad; the delivery names it and says to run this skill again with the files, which starts at phase 5.

## What the record holds

`docs/ads.md` "Campaigns": one row per ad set with the campaign, the market, the creative name, the daily budget, the optimization event, the day activated, the day paused and why, and the ids; the spec files are the detail.
The panel reads the same table and adds the live figures.
