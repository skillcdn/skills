# Cast images

Every person in the ad has an approved portrait, and every generated shot an approved still first frame.
The method every Higgsfield skill shares (which image models and how they are found, the style line, the portrait prompt, the approval loop, how a frame becomes a take, reuse by id) is in [/docs/higgsfield/cast.md](/docs/higgsfield/cast.md); this page is what the ad adds: who is cast, where a face may come from, and what the shot list keeps.
Read before the cast list is written in phase 3.

## Who needs a portrait

One portrait per cast member in the shot list: the people named in the brief's "Cast" section, rewritten in phase 3 for the user's product and for what must differ.
A voice-over, or a speaker who stays outside the frame, needs no portrait; the frame prompt says that this person is not visible (a back, a shoulder, or nothing), so that the model invents no second face.
A product is not a cast member; it appears through the product site's images, a user-supplied image or an overlay, as [editing-decisions.md](editing-decisions.md) says.

A portrait's description names none of the reference's people, and a portrait never shows a real person or a celebrity likeness, a logo on clothing, or text.

## The product's own people

A person the product's own site presents (its founder, its face, a mascot) is the advertiser's own asset and may be cast when the composition calls for it.
Their site photo, imported with `media_import_url`, is then the portrait itself; when the plan wants a different look (period clothing, a setting) or the ad is animated (the person drawn in the style line from the photo), the image model makes the portrait with that photo as its reference input, and the user approves it like any other.
The plan checkpoint says whether a site person appears.
When the reference is an earlier ad of the same product and shows that persona, the persona is still cast from the site's photo and the plan's description.

## In the ad's medium

The image models follow the brief's medium: for live action, the identity model from a text description; for an animated or stylized reference, the reference-capable model with the style line, which makes the portraits and the first frames alike.
Each is found at run time in the catalog's image shortlist by its `purpose`, as the shared page says, locked at its cheapest setting and quoted once for the estimate.
A first frame carries the shot's starting emotion and the product image where the product appears; the take prompt carries the turn.
For animation the take prompt says that this is a drawn, animated scene whose style holds throughout, so the model does not drift toward photoreal.

## A generated person who recommends

A market can require a label in the picture on an AI-generated person who recommends a product, apart from the platform's switch for AI-made content.
Korea's Fair Trade Commission, in its guideline on endorsements, has since 2026-06-01 required a label such as "virtual person" (in Korean) close to such a person for as long as they are on screen, and holds a recommendation told as an experience that did not happen unfair with the label on (checked 2026-12).
A product category's own advertising rules can bar a generated expert's recommendation outright, label or not:
in Korea a generated doctor, pharmacist, professor or other expert may not recommend, endorse or be shown using food, health foods, medicines, quasi-drugs or cosmetics from 2026-11-27, nor medical devices from 2026-12-10 (the Ministry of Food and Drug Safety's announcement as the press reported it, checked 2026-12).
There the figure is cast as no expert, or neither speaks of the product nor is shown using it.
In phase 3, when a generated person recommends the product or speaks of it to the camera, read the ad's market's rules at run time (its advertising or consumer authority's guidance on endorsements by virtual or AI-generated people,
and the product category's own advertising rules), and the plan says who recommends, what the rules allow of them, whether a label is required, its words in the ad's language and where it sits.
Every first-frame description of a shot showing that person then keeps an even area beside the face, dark enough for small white text, which no caption or other text takes; the label is laid there in code in phase 8, for as long as the person is on screen.
A label found only after the takes are paid for has no room beside the face and lands on it or on the captions.

## What the shot list keeps

The approved portrait's media id or job id, and the words the portrait settled (its clothing and the two or three most identifying traits, repeated in every frame and take prompt for that character).
A later run for the same brand can reuse an approved portrait instead of generating a new one: offer it, and let the user decide.
