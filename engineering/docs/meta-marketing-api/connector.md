# The official connector: a business's ads without a token

Meta hosts an MCP server, `https://mcp.facebook.com/ads`, through which an agent reads, creates, changes and publishes ads as the person who signed in to it.
It needs no Meta app, no system user and no token on the machine, so it is the shorter way for a business that has none of the three of [access.md](access.md).
What it is and what its tools are called is Meta's "Ads MCP Server" documentation (`developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/`, whose pages also open as Markdown with `.md` at the end) and its help article "Meta ads AI connectors" (both checked 2027-01).
What a run saw on a live account is marked seen, with its month.

## Which way, token or connector

| | The admin token of access.md | The connector |
|---|---|---|
| What the person does | An app, a system user, its assets, a token | One sign-in with the Facebook account that manages the ads |
| The dataset | Created by the agent | Made by the person in Events Manager; the tools read its details, statistics and quality |
| The Conversions API's token | The person, in Events Manager | The same |
| The domain's verification, the spend sync, a dashboard | Yes | No: a program that runs without the agent needs the employee token |
| Campaigns, creatives, previews, results, pausing | By script, with a spec in the repository | By the agent's tool calls, with the ids written into the record by hand |
| What it can reach | The assets given to the system user | Every ad account and Instagram account that person can reach, other businesses' among them |
| Before something is live | Objects made `PAUSED` | A draft nobody is shown, where the account has drafts |

A site's measurement is wired in the same way for both.
A project can begin on the connector and take the token when a dashboard or a nightly sync is built.

Not every business has it: Meta opens it account by account, and the help article says so at its top.
Where the sign-in works and an ad account does not answer, the token way remains.

## Connecting

- **Claude, ChatGPT, Perplexity and the other apps the help article lists:** the person adds Meta Ads as a connector in the app, signs in with Facebook and chooses the businesses and accounts.
- **Claude Code:** `claude mcp add --transport http meta-ads https://mcp.facebook.com/ads`, in the folder the ads are worked from, then `/mcp` to sign in.
  It signed in without an app of one's own (seen 2027-01).
  On a machine with no screen the sign-in page is opened by the person on their own computer, and the address their browser ends on, which does not load there, is handed back to the client.
- **With an app of one's own, or a program:** the developer page's `--client-id`, or a token in the `Authorization` header, with the permission `ads_mcp_management` beside `ads_read` or `ads_management`; an employee system user's token works and an admin one's does not (get-started page, checked 2027-01).

The person who signs in must have the ad account, the Page and the dataset in their own rights.
An agent makes no Facebook account for itself and does not use a person's: the person signs in, once.

### Kept narrow

Choosing one business at the sign-in did not narrow what the tools see: accounts of the person's other businesses were listed too (seen 2027-01).
So three things are done before the first call that writes:

1. Write down the one ad account, the one Page and the one dataset of this work, and name them in every request; nothing else is read or repeated, not even a name.
2. Add the server to the folder of the ads work and not to every session, and allow the tools by name as they are needed; `ads_activate_entity` is allowed only for the run that publishes.
   A run of its own (`claude -p "<the request>" --allowedTools "<the tools>"` in that folder) keeps the tools, several dozen of them, and their long answers out of the main conversation.
3. Offer the person the ceiling Meta itself enforces: Meta Business Suite > Settings > Integrations > Ads MCP server > the ad account, where creating campaigns, changing budgets, targeting, creatives and status are each allowed or blocked, and a budget above an amount is blocked (help article, checked 2027-01).
   The entry is missing where the business does not have it yet.

## Drafts, and what publishing takes along

On an account with draft mode every object an agent makes is a draft: it has an id, it is validated, it can be previewed, and no live read finds it.
Four things about drafts cost a run its caution (seen 2027-01):

- **A new draft is staged `ACTIVE`.**
  The documentation says that objects are created paused; on a draft the staged status read `ACTIVE`, so publishing it is turning it on.
  An ad that is not to run is staged `PAUSED`, or left out of the publication.
- **Publishing a campaign publishes everything staged under it.**
  The tool's own description: "Without object_ids, a staged campaign publishes its subtree".
  To publish some of it, `ads_activate_entity` gets the exact list, the unpublished parents in it, with `allow_partial_publish` true; the rest stays a draft.
- **Publishing may take money from the card at once, whatever the start time.**
  A campaign with a lifetime budget of 60 USD and a start almost two hours later was published, and the card's owner was told of 58.60 USD within a minute, with nothing delivered.
  Meta's help describes such an amount as a temporary hold that the bank gives back in days; whether this one was is not known here.
  So nothing is published "for the review only": the films are approved and the person has been told that the card will be asked, first.
- **A published thing answers `PUBLISHING`,** which is a handoff and no proof: the live objects are read back until each has its status.

A pause of a live object is `ads_update_entity` with `{"status":"PAUSED"}` and nothing else in the same call; with another field beside it, the pause is staged and not in effect.
`ads_activate_entity` is never called after it.

## From files to a published ad

The settings are those of [campaigns.md](campaigns.md); this is the order and the edges of the tools.

1. **The campaign and the ad set.**
   `ads_create_campaign`, then `ads_create_ad_set` with the promoted object (the dataset and the event), the placements inside `targeting`, and the budget in Meta's unit.
   For a test with a fixed sum, a `lifetime_budget` with a start and an end on the ad set is the ceiling: it needs no daily arithmetic and no spend cap, and nobody has to be there to end it.
2. **The media.**
   `ads_creative_upload_media` with `upload_source` `URL` and a public address of the file.
   A file replaced at the same address gets a new query (`?v=2`), so that no cached copy is fetched.
   A video is ready a minute or two later: `ads_get_ad_videos` until `status.video_status` is `ready`; a creative made earlier is refused with "still processing", and nothing is created.
3. **The creative.**
   One creative holds the 4:5 file as the fallback and the 9:16 file for stories and Reels, by `placement_customizations`.
   Its `instagram_user_id` decides the name people see on Instagram.
   A business with no Instagram account linked to the Page runs under the Page's own hidden Instagram identity: a creative made without an id showed the Page's name, and the id an ad of it reads back is the one to reuse, while an id taken from the account's older ads showed another brand's name.
   A creative without any id was refused on one ad of four with error 1772103, "Instagram account missing", and accepted with that id.
4. **The ad,** `ads_create_ads`, one or several in a call.
   A draft ad's creative is replaced with `ads_update_entity`; the creative itself is never edited.
5. **The preview.**
   `ads_get_ad_preview` for the feed and for Reels, each opened and looked at: the name, the text, the crop, and what the app's own buttons cover ("What the app covers" below).
6. **The read-back.**
   The drafts of the campaign: every object validated with no active error, the dates, the amount, the two or three ads that are to run.
   The video ids in the staged creative differ from the uploaded ones: Meta keeps a copy for each creative, and equal lengths are the check.
   A description may stand there that nobody sent, taken by Meta from the page the ad leads to.
7. **The word, then the publication,** as above: the person has seen the finished creatives and the sum and knows that the card may be charged or held at that moment.
   The review comes after it, so the start time lies some hours later; it holds the delivery back and not the card.

The choice `self_ai_disclosure` on a creative cannot be changed afterwards: what the law of the market and Meta's policy ask of media made with AI is read on the day, and the person decides.

## What the app covers

On a 1080 by 1920 Reels ad, Meta's guide asks that 14 percent at the top, 35 percent at the bottom and 6 percent at each side stay free of words (checked 2027-01).
In the preview, "Reels" and the camera stood over the top 190 pixels and the account, the text and the button over the bottom 480 (seen 2027-01), so a title begins below 190 and captions end above 1440.

## The signal, before money

- A test `Lead` sent by the server was accepted at once (`events_received: 1`) and the new dataset's statistics stayed empty for about an hour, with a last-fired time of 1970 (seen 2027-01).
  An empty screen in the first hour is no fault, and nothing is turned on before the event is seen.
- Meta's own reader opens the ad's address when an ad is made, previewed and reviewed, so arrivals by the address alone count machines: a visit counts as an ad's when it carries `fbclid`.
- No tool creates a dataset or its token: the person does, in Events Manager.
