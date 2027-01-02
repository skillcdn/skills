# Jobs this pack does

What you can ask for, in your own words, and which skill does it.
One section per job: the sentence a user says, what comes back, the skill's path (load it with `load_skill` as it is), other ways the job is asked for, and the skill that looks alike but does something else.
An agent searches it, with `search_repo` scoped to `docs/pack`, where two skills look alike, and reads the one section named; [finding-a-skill.md](finding-a-skill.md) says how a skill is found, and which command each read is through a console.
Every skill in the pack has a section here.

## Marketing

### "Make an ad for this product."

- You get: a captioned vertical ad built on your reference or on an ad that is running now, its story the product's own, its lines spoken by the video model;
  you accept a credit estimate before anything is generated, then approve the portraits and a still first frame of every shot before any video is paid for.
- Skill: [`marketing/skills/higgsfield-shorts-ad/`](/marketing/skills/higgsfield-shorts-ad/SKILL.md)
- Also asked as: "make a short video ad from this reference", "a promo or a commercial for TikTok, Reels or Shorts", "an ad like this one but for my product".
- Not this one when: you want to see which ads others are running (the creative research below), a little story of block-style 3D people drawn by code with no generator to pay (the next one), or a story with no product in it (the short drama under Media).

### "Make one of those 'the town where ...' videos for our product."

- You get: a vertical film of 20 to 40 seconds as an mp4 in 9:16 and 4:5, in which block-style 3D people act out a town's one absurd rule, somebody breaks it for the reason your product exists, and the end turns;
  you approve the rule and the lines before it is drawn and hear two lines of each voice before the rest is made, every frame, effect and note is made by code, the cuts and the subtitles follow the voices, and nothing is spent unless you choose a paid voice.
- Skill: [`marketing/skills/html-block-town-shorts-ad/`](/marketing/skills/html-block-town-shorts-ad/SKILL.md)
- Also asked as: "a funny block-character short for Reels", "a 3D skit ad without paying for AI video", "an 'in this town' meme ad", "a little story ad with a twist", "make this film's cuts faster".
- Not this one when: the ad is filmed or drawn by a video model, or follows a reference video (the ad above), or the story is an episode of a series (the short drama under Media).

### "Research the ads running for this keyword."

- You get: the creatives that show proof of working in the Meta Ad Library, each broken down into hook, angle, structure and offer, the patterns across them, and directions for your own ads.
- Skill: [`marketing/skills/meta-ad-library-creative-research/`](/marketing/skills/meta-ad-library-creative-research/SKILL.md)
- Also asked as: "competitor ad research", "ad references or a swipe file for this product", "what hooks are working in Facebook and Instagram ads for this".
- Not this one when: you want to know which products or services are being advertised more and more (rising products under Product), or to make the ad itself (the ad above).

### "Book the posts I approved on our Instagram."

- You get: each approved post (a carousel of images and video slides with its caption) booked for its slot in the account's own web interface, read back on the scheduled list, and once the slot has passed found live, its address recorded and its folder filed.
- Skill: [`marketing/skills/instagram-post-scheduling/`](/marketing/skills/instagram-post-scheduling/SKILL.md)
- Also asked as: "schedule these from noon tomorrow, thirty minutes apart", "post this card news to our account at 10", "swap that booking for the video version", "move it to tomorrow", "did they all go up?".
- Not this one when: the post is still to be made (the card news under Design, one or a batch), or you want to read another account's posts (the format study under Design).

## Media

### "Make episode one of a short drama from this premise."

- You get: an episode of an original vertical short drama with every line spoken by the video model and verified, subtitles and name cards in code, and a series bible and a log the next episode starts from;
  you agree the script and the credits before anything is generated, then the portraits, the sets and a still first frame of every cut before any video.
- Skill: [`media/skills/higgsfield-shorts-drama/`](/media/skills/higgsfield-shorts-drama/SKILL.md)
- Also asked as: "a vertical drama episode from this series bible", "a scripted short with characters and dialogue", "the next episode".
- Not this one when: the video sells a product (the ad under Marketing).

## Design

### "Put this PDF into this deck, as it is."

- You get: new slides in an existing Figma Slides deck, one per page of the document, in the deck's own measured design system, every alignment and element checked by numbers and zoomed renders before you see them.
- Skill: [`design/skills/figma-slides-from-content/`](/design/skills/figma-slides-from-content/SKILL.md)
- Also asked as: "add these pages to the Figma deck in its style", "slides from this document in the deck's design", "move this proposal into our slides file".
- Not this one when: there is no deck yet and the slides are drafted from notes (the deck below).

### "Draft the slides for this meeting from these notes."

- You get: a deck as one HTML file and a PDF, with no PowerPoint file, in one of two registers, an external proposal or a corporate report:
  every slide a type and its blocks from your notes, in your own colors and font, the register confirmed on the cover and one body slide before the rest renders, the layout measured for overlaps, cuts and empty pages, the wording checked against your house style, every page looked at before you see it;
  a proposal is a structure a designer polishes or you present as it is, a report is written to be sent as it is.
- Skill: [`design/skills/html-deck-from-outline/`](/design/skills/html-deck-from-outline/SKILL.md)
- Also asked as: "a presentation from this outline", "slides for the kickoff from the meeting plan", "a proposal deck as PDF", "a status report deck", "a business plan deck from this idea", "a plan for investors", "a company presentation", "a proper PPT from this".
- Not this one when: the slides go into an existing Figma deck in its design (the Figma skill above), or the deck sells a product to its buyers (the product deck below).

### "Make a product deck that sells this to our customers."

- You get: a product deck as one HTML file and a PDF that sells a product or one of its features to buyers:
  every slide one message in a scene composed for it (a real screen, a scene drawn in the product's shapes, a chat, a customer's day) under a title that hooks in the buyer's words, what the product does read from its own pages and documents, the layout, the house style and your rejected wordings checked, every slide looked at before you see it.
- Skill: [`design/skills/html-product-deck/`](/design/skills/html-product-deck/SKILL.md)
- Also asked as: "a product introduction for our customers", "a sales deck that hooks", "a brochure deck for our service", "introduce this feature to customers as a deck", "our product introduction, with the presentation skill".
- Not this one when: the deck is a business plan, a plan for investors, a kickoff or a report from notes (the deck above), or the slides go into an existing Figma deck (the Figma skill above).

### "Make this month's market report from our research."

- You get: one issue as a deck, one HTML file and a PDF, from research already done:
  every slide one message carried by a chart or a picture composed for it, in your brand's own look with a magazine-style cover and contents, every number in a ledger checked against its source, logos and app screens from the companies' own pages, and a closing view that says no more than the slides before it; the next issue starts from this one's folder.
- Skill: [`design/skills/html-market-report-deck/`](/design/skills/html-market-report-deck/SKILL.md)
- Also asked as: "turn the research into a deck we hand out", "a market trend report in our brand", "an industry report for founders", "this issue of our market magazine", "a market data deck", "the next issue".
- Not this one when: the deck sells a product (the product deck above), it is an internal report or a proposal from notes (the deck from notes above), or the research is still to be done (the market entry signals under Product).

### "Show me four looks for this."

- You get: four looks for one design (a page's first screen, a deck's cover with a body slide, a post's cover, a card news format's cover and body slide) as HTML rendered in a browser and tiled on one contact sheet,
  each judged for the AI feel at desktop and phone size (a post at feed width) before you see it, with a recommendation and a runner-up, and your pick's tokens handed to the skill that builds the thing.
- Skill: [`design/skills/html-design-variations/`](/design/skills/html-design-variations/SKILL.md)
- Also asked as: "design directions for this landing page", "variations of this cover", "how else could this deck look", "alternatives to this layout".
- Not this one when: you want the idea behind the piece varied rather than its look (the concept directions under Product), or a still a generative tool must make.

### "Look at this account's posts and make ours the same way."

- You get: a card news format measured into a spec, from a reference account, one reference post, or the account you pick among a genre's candidates (the genre's common form where you ask for it), read without signing in: the canvas, every slide type's anatomy, the text density as counts, the register as patterns, the caption's parts, what the account never does.
- Skill: [`design/skills/instagram-card-news-format-study/`](/design/skills/instagram-card-news-format-study/SKILL.md)
- Also asked as: "analyze this account's card news format", "make ours like this post", "what are this account's categories and format", "what do card news in this genre look like", "a reference for a card-news series", "study these carousel posts".
- Not this one when: you want the post itself built (the build below), the story researched (the brief under Product), or the reference varied into a look of your own (the next section, which the build offers first); a request for the whole post starts with the build, which runs this study first.

### "Make our card news like this account's, but ours."

- You get: four looks for a card news format (each a cover and a body slide), from a reference measured as it is, near the reference or far from it as you ask, on one contact sheet with a recommendation, and your pick written as a format spec the card news build follows slide by slide;
  with no reference, from accounts of your kind found for you to pick one, and only where none can be read, from the genre's card news.
- Skill: [`design/skills/html-design-variations/`](/design/skills/html-design-variations/SKILL.md)
- Also asked as: "like this account's card news but a little different", "something new from this account's format", "design our card news look from references", "a card news format for our new magazine".
- Not this one when: you want a reference's format exactly as it is (the study above); the build below offers this route first when it has no spec.

### "Make the card news and show it here."

- You get: the carousel of a card news post as PNG slides built in the format spec's slide types (a reference's, or a format of your own) from a sourced brief, with an mp4 for a slide that carries one of the brief's video clips, previewed, reviewed slide by slide at phone size, delivered with the caption, the credits and a pre-publish checklist.
- Skill: [`design/skills/html-card-news-from-brief/`](/design/skills/html-card-news-from-brief/SKILL.md)
- Also asked as: "build the finished post from this brief", "make this one the same way as the last", "the slides of this post as images", "a card news carousel from these facts".
- Not this one when: there is no brief yet (the brief under Product) or no format spec (the study and the variations above); the skill asks for the reference, offers the routes to a spec in their order, the reference varied first, and says what to run first.
  A request for the whole post ("make a card news post about this, the way that account does it") runs them in order: the study (once per account), the brief, the variations unless the reference is wanted as it is, then this build.

### "Make ten posts from these topics."

- You get: that many card news posts at review, each made in its own folder by a worker agent that ran the research and the build, each read by a reviewer that made none of it, gathered in one message with a contact sheet per post and the question of which may be posted; the workers' tokens are estimated and agreed before any starts.
- Skill: [`design/skills/html-card-news-batch/`](/design/skills/html-card-news-batch/SKILL.md)
- Also asked as: "make this week's batch", "do all of these at once", "ten posts for next week from the candidate list", "remake every booked post with video".
- Not this one when: you want one post (the build above, which runs the research), or the posts booked on the account (the scheduling under Marketing).
  On a host that cannot start agents side by side it makes the posts one after another and says so.

### "Make the pixel art for our game."

- You get: the style the game's art shares (one view, one grid, one palette, a reference picture per kind) and finished sprite sheets in the game's format:
  characters in eight directions with their walks and attacks, buildings and their states, emblems and icons, tiles and map backdrops, effects, UI pieces, scenes and mock-ups of a screen, the idle and small gestures of a figure you settled,
  each held to the picture you settled, checked against every word you said about it, and laid beside the pictures you accepted and measured before it is shown, with the PixelLab generations, and any paid edits on your own image-model account, spent against the approved estimate.
- Skill: [`design/skills/pixellab-game-pixel-art/`](/design/skills/pixellab-game-pixel-art/SKILL.md)
- Also asked as: "a pixel-art style sheet for our game", "draw this unit in eight directions with a walk and an attack", "a tileset and a map backdrop", "redraw the buildings in the new style", "a new unit from the one I approved", "an idle with small gestures for the character I approved", "mock up this screen with the new unit", "make our sprites with PixelLab".
- Not this one when: you want a finished picture to become a looping title screen in which something happens (the title loop below), how the whole game is made, who decides what and how the week is cut into tasks (game production under Engineering), or looks for a page, a deck or a post (four looks above).

### "Make our title screen move."

- You get: a loop of a few seconds from a pixel-art picture you already approved: a hand opens and throws something, or tosses it up and catches it, the figure breathes, smoke and lamps move, and the painting stays as painted.
  You judge the motion first, in flat shapes over the painting, before anything is drawn or paid for; then come the frames, a sheet, a preview and, where the game plays one, a video, with the join and every export checked by script and the generated pictures spent against the approved estimate.
- Skill: [`design/skills/pixellab-title-screen-loop/`](/design/skills/pixellab-title-screen-loop/SKILL.md)
- Also asked as: "animate this pixel art and loop it", "a looping title animation from this picture", "an animated menu background for our game", "make the hand toss the coin at the viewer", "the hand in our loop looks broken", "the throw has no snap".
- Not this one when: the picture is still to be made, or you want sprite sheets, a character's idle with small gestures, or one moving part of a still picture (the pixel art above); a video that promotes the game is shot from the game itself (game production under Engineering).

## Product

### "What is taking off in this market?"

- You get: a ranked report of what advertisers are putting new money behind in a sector, item by item and theme by theme, with the ads, the sellers and the risks, and a snapshot the next run is compared with; given topics fixed earlier, the same counts again per country, set beside the last snapshot.
- Skill: [`product/skills/meta-ad-library-rising-products/`](/product/skills/meta-ad-library-rising-products/SKILL.md)
- Also asked as: "winning or trending products", "what is hot in this field right now", "new product ideas from what people are buying", "which AI tools are being pushed", "count these topics again the same way", "compare the ads for these topics in Korea and the US".
- Not this one when: you want the creatives of one keyword or competitor studied (the creative research under Marketing), a market judged on more than its ads, with statistics and filings (the entry signals below, which count the ads with this skill), or the topics of a market scan's watch list counted again (the scan again, below, which does it with this skill).

### "Find a market we could enter."

- You get: a table that judges every theme, per country, on four questions (are many people already paying, is it growing, are new competitors coming in, are the ones who came in earning), each verdict with its graded number and its address; a note of sourced facts per branch of the research; and a watch list of what to measure again.
  Korea and the US unless you say otherwise.
  It judges and you pick.
- Skill: [`product/skills/web-market-entry-signals/`](/product/skills/web-market-entry-signals/SKILL.md)
- Also asked as: "where is money moving now", "a growing market with new entrants", "business ideas that use AI even if AI is not what we sell", "which market is worth entering, from real statistics", "look again at the ideas I dropped".
- Not this one when: you want only what advertisers are pushing in one sector (rising products above), one idea looked into in depth with its law and competitors (the deep dive below), or one company's numbers (the company figures below).

### "Run the market scan again and tell me what moved."

- You get: one round over the watch list: every metric that is due read again from its source and added as one observation, the ads counted the same way as last time and set beside the last snapshot, each theme's status moved by fixed rules, and a report of three lists only: what rose to candidate, what is cooling, and which set-aside themes newly pass a question.
  The date of the next round.
- Skill: [`product/skills/web-market-entry-signals/`](/product/skills/web-market-entry-signals/SKILL.md), its round
- Also asked as: "measure the markets we watch again", "update the watch list", "the two-weekly market monitoring", "are the ads for these up since last time", "add this metric to the watch list and read it".
- Not this one when: there is no watch list yet (the survey above writes the first one), or the counts are wanted for topics outside a watch list (rising products above, in its watch mode).

### "Look into this idea properly before we build it."

- You get: one review document of a business idea, read cold by a second reader before you see it and opening with one screen that carries the decision:
  what is sold to whom and who pays, the market's size with every assumption in a table and the weeks of the year it buys, the competitors with the company behind each, its revenue, price bands and when it came in,
  every route to the material the product needs, the legal risks by article or case with a design that avoids each, a verdict on the idea as given and on a changed form, the price set against what the buyer would do instead, what one sale leaves and the cash it takes,
  a first test that takes money or a signed word from strangers, a pilot in stages with a stop line each, and the questions for a lawyer.
- Skill: [`product/skills/web-business-idea-deep-dive/`](/product/skills/web-business-idea-deep-dive/SKILL.md)
- Also asked as: "research the law, the supply, the market and the competitors for this", "can we do this business", "dig into the market I picked", "is this legal and who else sells it", "a review document for this idea".
- Not this one when: you want to know which market to enter (the entry signals above), one company's figures checked against its filings (the company figures below), or a competitor's ad creatives studied (the creative research under Marketing).

### "Count what this store has released in this category over the last years."

- You get: one data file of one store and storefront:
  for each category, the products released in each quarter or year (counted whole or by their positions in the listing, said which), the band of their list prices, the sign of sales each shows (reviews, ratings, users) with its spread and its sum, the best sellers, the products announced, and the whole store's releases beside them, every count graded measured with the store, the query and the day;
  the products themselves in a CSV beside it.
  The store's terms and its `robots.txt` are read first; where they forbid reading the store by script, the run stops and asks you.
- Skill: [`product/skills/web-store-release-count/`](/product/skills/web-store-release-count/SKILL.md)
- Also asked as: "how many e-books came out in this genre on this store each year", "what do prices and reviews look like for new products here", "how crowded is this category in the store", "what is coming out in this category", "count the plugins released in this category by quarter".
- Not this one when: you want the market judged or an idea reviewed (the entry signals and the deep dive above, which read this file), apps found by search terms in an app store for a theme (the entry signals count them themselves), what is taking off by its ads (the rising products above), or what buyers write in their reviews (this skill counts reviews and reads none).

### "Find this company's operating profit in its filings."

- You get: one line per Korean company with its revenue and operating profit as the audit report or the business report on DART states them, in won, with the basis, the check of what the company announced against the filing, how the website and the filer were shown to be one company, and what the filing shows besides (the audit opinion, one customer's share, the parent).
- Skill: [`product/skills/dart-company-figures/`](/product/skills/dart-company-figures/SKILL.md)
- Also asked as: "can we use the revenue they announced", "is this website really that company", "compare these companies on audited numbers", "they say they are profitable, are they".
- Not this one when: the company files in the United States (its filing is on SEC EDGAR: the entry signals and the deep dive read such a filing as part of their own work, and no skill does it alone), or you want its ads (the creative research under Marketing) or the market around it (the market entry signals).

### "Show me five different ways to get this reference's effect."

- You get: four to six concept directions that keep a reference's mechanism and change what the viewer would recognize, each a position on the concept axes with its opening lines, judged for the AI feel before you see it, on one sheet with a recommendation and a runner-up, and your pick written for the skill that makes the thing.
- Skill: [`product/skills/web-concept-variations/`](/product/skills/web-concept-variations/SKILL.md)
- Also asked as: "concept directions for this product", "alternatives to this idea that still work the same way", "variations on this reference", "directions before we make the post or the deck".
- Not this one when: you want the looks of one direction (the looks under Design), or the thing itself made (the producing skill, which the handoff names).

### "Come up with names for this product."

- You get: five to eight names for a product, an app or a game that is not made yet, each with its form in every language it will sell in (kept, written by sound, translated or made anew), how each form sounds and what else it means there, and what a search of the store, of a second store and of the web found for every form on the day, graded same, near, crowded or none found;
  a recommendation and a runner-up; and, after your pick, a record of the name with a brief for the trademark search and, if you ask, a first look at a public register.
  Nothing is registered or reserved.
- Skill: [`product/skills/web-product-naming/`](/product/skills/web-product-naming/SKILL.md)
- Also asked as: "name our game", "what should we call this app", "name candidates in English, Korean and Chinese", "is this name already taken on the store", "check these names before we pick one", "a working title for the project", "naming".
- Not this one when: you want directions for the thing itself (the concept directions above), a look for the name or a logo (the looks under Design make a page's or a cover's look, and no skill draws a logo), the product's texts translated (no skill yet), or an opinion that the name can be used or registered, which is a lawyer's; this skill prepares that search and does not replace it.

### "Find some hot issues in these categories and I will pick one."

- You get: a ranked list of candidate stories found in the outlets and where people are talking, with the hottest stories a rule kept off the list shown first; then, for the pick, a topic brief:
  every fact traced to the sentence of an article read in full, the angle as a published interpretation, numbers cross-checked, what no article confirmed, and the story's video clips and images with captions, credits, sizes and legibility.
  In an account's folder it follows the account's policy and its ledger.
- Skill: [`product/skills/web-card-news-topic-brief/`](/product/skills/web-card-news-topic-brief/SKILL.md)
- Also asked as: "research this topic for a post with sources and images", "fact-check this story before it is designed", "a sourced brief for a card news post", "what happened this week in these categories", "find the next topics for our account", "something hot in the communities".
- Not this one when: you have the facts and want the slides (the build under Design), or you want the format (the study and the variations under Design).
  A story told as a news script starts at the anchor report under Writing, which runs this skill first, without images.

### "Write a one-page game design document for our game idea."

- You get: the game on one page (the hook line, the opening scene, the loop with its lengths, the rules of a first session, the scope by counts, what it will not do, the nearest games opened on the store, the risks), every line marked as your decision, a proposal or an open question;
  and a test plan for its prototype: the rule for going on, fixing or changing the core, fixed before a build is seen, the builds you play in their order with the question each closes, what a miss leads to, and what is not made until the core passes; before the first build, its exact rules with their first values;
  once a build exists, how it is checked before you play it, how its numbers are tuned, and what is done on the day the core changes.
- Skill: [`product/skills/web-game-design-document-prototype-test-plan/`](/product/skills/web-game-design-document-prototype-test-plan/SKILL.md)
- Also asked as: "a GDD for this game", "what should our prototype prove", "a playtest plan with pass marks", "go or no-go criteria for the prototype", "we played the build, update the design and the test plan", "the core of our game changed, what now".
- Not this one when: the game is being made and you want its design drawn as pictures from its data (below), who owns what and the week's tasks (game production under Engineering), its art (the pixel art under Design), or whether the genre sells at all (the store's release count and the idea review above).

### "Draw our game's design as pictures."

- You get: while the game's core still changes, one picture a question you are deciding, two or three options side by side with only their difference marked;
  once it is settled, a handful to a dozen pictures of the game: the flows (one session, what lies between sessions, the player's whole way) and the systems (each kind of content, each set of rules, the premise and the principles), every box with a label you point at to correct it and a mark (built, decided, open, proposed);
  a small tool in the game's repository that draws them again with one command, the built numbers and the art read from the game's own data at each draw; and a README on how to redraw and how to change a box.
- Skill: [`product/skills/html-game-design-pictures/`](/product/skills/html-game-design-pictures/SKILL.md)
- Also asked as: "a visual game design document", "show what is built and what is still undecided", "diagram the game's flow and systems", "D4 should be three, not four", "the data changed, draw the pictures again".
- Not this one when: the game is still an idea and you want it on one page with what its prototype must show (the one-page design above), slides for a meeting (the decks under Design), or the game's own art (the pixel art under Design).

## Engineering

### "Make what we just did into a skill."

- You get: a skill in this repository, or a fork of it, that a fresh agent runs from the files alone: designed from the session's own work, checked, tried once, listed in the catalogs.
- Skill: [`engineering/skills/skillcdn-skill-authoring/`](/engineering/skills/skillcdn-skill-authoring/SKILL.md)
- Also asked as: "write a skill from this work", "turn this workflow into a skill", "fold what this run taught back into the skill".
- Not this one when: the skill exists and the question is whether it still works (the verification below).

### "Verify this skill."

- You get: what a fresh agent had to guess in the skill's files, a run of the served skill with its checkpoints answered as you would, and the findings folded back into it; or, for the whole pack, a report on every skill that changed, its gaps and any step that is unsafe to run; or, for the pack's keeper, every note the skills' users left answered, with the skills changed from them one at a time.
- Skill: [`engineering/skills/skillcdn-skill-verification/`](/engineering/skills/skillcdn-skill-verification/SKILL.md)
- Also asked as: "dry-read this skill", "test the skill from a fresh session", "does the fix hold", "check the skill after the tool changed", "bring the skills up to date after the new release", "review what changed in our skill pack this week", "is any of our skills unsafe to run", "work through the notes on our skills", "what did people report about our skills".
- Not this one when: the skill is not written yet (the authoring above).

### "Make these documents searchable for our agents."

- You get: your PDFs, Word files, slides and exports as a pack of documents in your own repository, or published to your installation's own directory:
  one file per document or chapter with a title and a description, each original kept beside its chapters, a map per set, figures kept with their words and scans transcribed, checked and committed; an agent then finds a section by its words, reads it in one call and reaches the original behind it.
- Skill: [`engineering/skills/skillcdn-document-pack/`](/engineering/skills/skillcdn-document-pack/SKILL.md)
- Also asked as: "turn these files into a pack", "a handbook our agents can search", "add these documents to the pack", "make the manual readable by agents", "publish this pack to our server", "the new edition of the spec came out, update the pack".
- Not this one when: the pack exists and you have a question for it (the question below).

### "What does the handbook say about this?"

- You get: the answer now, in two or three sentences, then the quotes that support it, each with the path, the heading and the offset of its section, every quote read once more before it is sent so that a reader who opens the citation finds the words, and what the pack does not say stated plainly with the nearest passage.
  A reference across many documents is compiled the same way, searched until no new section turns up.
  Nothing is spent, and nothing is written into the pack unless you ask for the answer to be kept: then it is committed to the pack's repository as a research note the next search finds.
- Skill: [`engineering/skills/skillcdn-document-answer/`](/engineering/skills/skillcdn-document-answer/SKILL.md)
- Also asked as: "answer this from our documents", "is this true according to the manual", "which document covers this", "what do our documents say about this", "compile a reference from the archive", "research this across our documents and keep the note", "check this claim against the manual and keep the result".
- Not this one when: the documents are not in a pack yet (the document pack above).

### "Set up a new repository for this project."

- You get: a git repository in the layout every repository of this pack shares, committed and pushed:
  `AGENTS.md` as the working agreement with `CLAUDE.md` importing it, a README in your language, `docs/` for the brief, the architecture and the decisions, one check with a first test and continuous integration, and a console project the repository is bound to, with its rules, its first goal and its tasks, whose pack the repository's skills are read from.
- Skill: [`engineering/skills/git-repo-setup/`](/engineering/skills/git-repo-setup/SKILL.md)
- Also asked as: "start a repo for this", "set up a repository for my team", "make this repo ready for the team and agents", "connect this repository to the console", "write the AGENTS.md for this new project".
- Not this one when: the app itself is to be built and put live (the new app below, which runs this skill for its repository); the repository keeps producing one kind of thing (the studio below, which runs this skill too); the repository is your own desk (the desk below).

### "Set up a repository where we keep making our card news."

- You get: a studio, committed and pushed:
  the repository the setup skill lays out, with its unit of production and the unit's states (the approval a person's alone), or two units where rounds of ongoing work run on what is made, a ledger so that nothing is made or tried twice,
  a review screen served on your machine, one check, and a small pack of the studio's own, in which each job has a skill that extends a skill of this pack with your standing answers, and what the studio learns is kept as pages by topic.
- Skill: [`engineering/skills/git-studio-setup/`](/engineering/skills/git-studio-setup/SKILL.md)
- Also asked as: "make this repo our ad creative studio", "a repo for the team to run ad optimization in", "a repo where we make ad creatives every week and keep optimizing them", "set our content production up so the know-how stays", "add a job to our studio".
- Not this one when: the repository holds code or documents and produces nothing day after day (the new repository above, which this skill runs first); one post or one ad is wanted now (the skill that makes it).

### "Set up my desk."

- You get: your own desk as a private git repository at your git host account: the folder `console desk` writes for you, committed and pushed as `<account>/desk`, with git LFS where you will keep large files and, where you ask for them, your desk's pages built and served on your own machine.
  What the desk keeps and shows comes next, from the console's own skill keeping-a-desk.
- Skill: [`engineering/skills/git-desk-setup/`](/engineering/skills/git-desk-setup/SKILL.md)
- Also asked as: "desk setup", "set this desk up as a repository of mine", "bring its pages up", "set up the desk of this agent account".
- Not this one when: the repository is a project's, for a team (the new repository above); something is to be kept on the desk or shown on its pages (the console's own skill keeping-a-desk, shipped with its command), or a console built for the organization (building-a-console, beside it).

### "Set up a folder so we can keep working on this next time."

- You get: a working folder for work that takes many sessions (a course of study, a research question, a book, a search), in a place a later session opens again:
  `AGENTS.md` as its start page with the session's routine and the map, `profile.md` for you as far as the work needs, `plan.md` for the stages and what comes next, `log.md` with a line a session, and the work's own records, each read back from where it was written.
  A later session with no skill goes on from the start page alone.
- Skill: [`engineering/skills/folder-ongoing-work-setup/`](/engineering/skills/folder-ongoing-work-setup/SKILL.md)
- Also asked as: "keep track of where we left off", "remember my progress between chats", "make a folder for my study plan", "I want to pick this up tomorrow where we stopped", "set up a workspace for my research".
- Not this one when: the work is studying English (the course under Learning, which makes its folder with this skill and adds the level check and the daily sittings); the work is a team's or is code (the new repository above); the folder is your desk on a console (the desk above); one answer finishes the work, which then needs no folder.

### "Build me an app for this and put it online."

- You get: a TypeScript web app in a repository set up for a team, with its console project: mobile-first, every language in from the first commit, ready for search and AI engines, with a share image and favicon set, sign-in, a database, analytics, tests and one check; then live on Cloudflare.
  A domain or a paid plan is bought only on your word for its price; without a domain it is live on a free address.
- Skill: [`engineering/skills/cloudflare-new-app/`](/engineering/skills/cloudflare-new-app/SKILL.md)
- Also asked as: "make a website for this idea", "a new web app with sign-in and a database", "build and launch this service", "a rota only our team can open".
- Not this one when: the project exists and only needs to go live (the deploy below); it is one page that everybody shares live, with no account (the live room below).

### "Make a live page where anyone can ask and an AI answers in front of everyone."

- You get: one page with no sign-up, where what a visitor writes and the answer appear for everybody at the same moment; the small program that runs the model on your own machine and opens no door there; names and contacts hidden, a card for somebody in danger, reports and a switch that closes the writing, all in code; tests that show nobody can tell two questions of one person;
  a test room beside the real one, a check that wakes somebody when it stops, and the day's use counted against the free plan before launch.
- Skill: [`engineering/skills/cloudflare-live-room/`](/engineering/skills/cloudflare-live-room/SKILL.md)
- Also asked as: "a live Q&A page for our event", "a support wall where the answers are public", "a chat for our game's lobby", "a board on the big screen that people write to from their phones", "everyone on the page should see it at the same moment".
- Not this one when: people sign in, or it has pages of their own (the new app above); the help is one customer's private matter (the reply under Support).

### "Put this project live on Cloudflare."

- You get: the project at its address on Workers with its database, storage, secrets and domain in place, deploying itself on every push, with a record in the project of what exists and how to run it.
  A domain or a paid plan is bought only on your word for its price; without a domain it is live on a free address.
- Skill: [`engineering/skills/cloudflare-deploy/`](/engineering/skills/cloudflare-deploy/SKILL.md)
- Also asked as: "deploy this to Cloudflare Workers", "attach the domain and make every push deploy", "set up the database and the secrets for production", "keep the site closed until launch day, then open it".
- Not this one when: there is no project yet (the new app above).

### "Take payments on the site."

- You get: a buy flow on Stripe's hosted Checkout with the order ledger, the webhook and refunds handled, the products and prices registered by the agent, proven in a sandbox and then switched to live money, with the few dashboard items only the owner can set listed for them.
- Skill: [`engineering/skills/stripe-payments/`](/engineering/skills/stripe-payments/SKILL.md)
- Also asked as: "add checkout to the site", "sell this with Stripe", "charge for this feature", "add a subscription".
- Not this one when: you want the screens that show the money and refund orders (the admin dashboard below).

### "Connect Meta ads and run them."

- You get: the site measuring leads, checkouts and purchases without sending anything private, the datasets and the domain set up, and campaigns built from finished creatives the way a working account runs them, turned on only after the budget is confirmed, with the rules by which they are watched and changed.
- Skill: [`engineering/skills/meta-ads-setup/`](/engineering/skills/meta-ads-setup/SKILL.md)
- Also asked as: "set up the Meta pixel and the Conversions API", "run Facebook and Instagram ads for the site", "launch campaigns from these creatives".
- Not this one when: you want to research other advertisers' ads (the Meta Ad Library skills under Marketing and Product) or make the creative (the ad under Marketing).

### "Give me an admin to watch sales and ads."

- You get: a separate Worker only the operator can open, behind Cloudflare Access, with the funnel and the system's health, the costs where the app logs its AI use or you enter them, the orders once payments are set up and the campaigns once ads are,
  the controls you choose (refunds, pausing an ad, its budget), an audit log of every action and a daily digest in the chat you name.
- Skill: [`engineering/skills/cloudflare-admin-dashboard/`](/engineering/skills/cloudflare-admin-dashboard/SKILL.md)
- Also asked as: "an operator dashboard for orders and campaigns", "an admin panel behind a login", "a back office for the site".
- Not this one when: the site is not live on Cloudflare with a database yet (the deploy above); you want only yesterday's numbers in the team's chat (the daily report under Data).
  Without payments or ads it is still built, and those panels wait.

### "Review the code of our live site and tell me what to fix first."

- You get: a short report you decide from, for a website or web app that is live and has customers: whether anything must be stopped tonight, the fixes bundled in an order with their days and "this before that", every finding in what happens to a customer or the business,
  what one look at a setting would settle, what to fix before a switched-off feature is switched on, what was checked and holds, and what nobody looked at.
  Each finding was carried from what a person can do to the bad result, another agent tried to disprove it, and the weighty ones were checked by hand; no code is changed, and the live site is not touched.
  The plan says how many agents it takes and waits for your word.
- Skill: [`engineering/skills/git-live-site-code-review/`](/engineering/skills/git-live-site-code-review/SKILL.md)
- Also asked as: "is anything wrong with our site before we spend on ads", "audit our web app", "find the bugs that cost us customers", "is our checkout safe", "can anyone see what is private on our service".
- Not this one when: you want one change or pull request reviewed, which needs no skill; you want the faults fixed, which are tasks of their own after the report; you want payments built (the payments above) or the money watched day by day (the admin dashboard above);
  you do not hold the site's code.

### "Set up how our team makes this game."

- You get: a production sheet for a small 2D game in Godot (who decides the direction and the look, which folder each discipline owns, the data files the game reads for content, art, the screen layout and the look values, the check and the clip command every review stands on,
  the review route and the handover rule) written into the repository's agreement and the board on the project owner's word, and a week worked back from what the person will see at its end, cut into tasks by discipline with their reviewers.
- Skill: [`engineering/skills/godot-game-production/`](/engineering/skills/godot-game-production/SKILL.md)
- Also asked as: "split the game work between the designer and our agents", "plan this week around a demo video", "who owns the screen layout", "how do we review the art", "hand this game over to another agent".
- Not this one when: you want the art itself (the pixel art under Design), or a console team's roles and reviews for work that is not a game (the agent team under Operations), or a new repository laid out from nothing (the repository setup above), or the game on one page with what its prototype must show (the game design document under Product),
  or a small game coded in one request (no skill does that).

## Operations

### "Write up today's client meeting from my notes and make the minutes to send."

- You get: the minutes as one HTML file and an A4 PDF from your notes:
  decisions, questions and answers, items to confirm, actions with owners and planned dates, and the next meeting, each in one plain sentence, in grayscale with the client's logo first, checked against your house style and looked at page by page before you see them, with what stayed internal and what to confirm before you send them.
  Sending is your own step.
- Skill: [`operations/skills/html-meeting-minutes-from-notes/`](/operations/skills/html-meeting-minutes-from-notes/SKILL.md)
- Also asked as: "meeting minutes for the client", "minutes to send today", "write up the kickoff meeting", "turn these meeting notes into minutes as a PDF", "a meeting record for the partner".
- Not this one when: you want slides from the meeting (the deck under Design), or a note for your own team that need not leave the organization.

### "Make the quote for this request."

- You get: a Korean quotation as an A4 PDF and one HTML file from the customer's request: one line for each thing they asked to have priced, your supplier block, the quote amount in figures and in Korean words with its VAT basis, and the terms you decided, on one page or as a cover sheet with a detail sheet;
  every amount worked out again and every page looked at before you see it, with what to decide before you send it.
  Where the customer asks for the effort behind a quote you sent, the detail sheet gives each line's role and M/M beside its amount.
  A price, a term or an M/M nobody stated is asked for, never invented.
  Sending is your own step.
- Skill: [`operations/skills/html-korean-quotation-from-request/`](/operations/skills/html-korean-quotation-from-request/SKILL.md)
- Also asked as: "write a quotation from this customer's mail", "an estimate for this job as a PDF", "a quote with a cover sheet and a detail sheet", "the same quote with VAT included", "move our spreadsheet quote to a PDF form", "the customer wants the M/M behind the quote we sent, for their outsourcing review", "add a detail sheet with person-months to the quote".
- Not this one when: you want a tax invoice or a transaction statement issued, or a cost statement worked out for a public tender (no skill does), a deck that argues for the work (the decks under Design), or the minutes of the meeting where the price was discussed (the minutes above).

### "Get this contract signed by email."

- You get: the signed copy of a PDF you bring, with no paid e-signature service: the document given a number and a hash, your own responsible person's reply first, each signer asked by email for one sentence, and each reply held to its address, its mail authentication, the request it answers and the words before it counts;
  then one PDF with the document, a certificate page of who signed from where and when, and the original attached, sealed with a public time stamp and checked.
  Each message is shown before it goes, and nobody is signed for.
- Skill: [`operations/skills/email-document-signing/`](/operations/skills/email-document-signing/SKILL.md)
- Also asked as: "get this signed without DocuSign", "send this agreement out for signature", "collect e-signatures on this PDF", "does this reply count as a signature", "has this signed PDF been changed since".
- Not this one when: the paper itself is not written yet (the employment contract under People writes one kind; no skill writes the others), the law wants it by hand, before a notary or with a certificate of its own (the skill says which, and stops), or a quotation is only to be sent (the quote above).

### "Set up these agent accounts."

- You get: several agent accounts of your SkillCDN Console set up from the administrator's side: a plan with every person's part first; each account made, with its identity, its own user on the machine, its seat of the agent product and its runner; and a checklist an account, each line read from a command, with what still waits and on whom.
  A seat of the agent product, or a login a service bills for, is bought only on your word for its price.
- Skill: [`operations/skills/console-agent-accounts-setup/`](/operations/skills/console-agent-accounts-setup/SKILL.md)
- Also asked as: "add agents to our team", "hire agents for marketing and support", "set the new agents up on our machine", "are the agents all set up?".
- Not this one when: the accounts run and the question is who does what (the team below); an agent account sets up its own desk (the desk under Engineering); it is one account on a machine of its own, which the console's own skill running-an-agent, shipped with its command, says in full.

### "Run this project with our agent team."

- You get: a team sheet for one project (who does what, who decides what, who reviews what), written into what the project adds to its rules on its owner's word, with the team's channels and a week of goals and ready tasks; and on any later day a sweep of the board:
  each waiting decision with its person and its address, the reviews older than a day with who judges them, another reviewer proposed where one is away, the plan counted against the real pace, and the accounts that cannot work.
- Skill: [`operations/skills/console-agent-team-operations/`](/operations/skills/console-agent-team-operations/SKILL.md)
- Also asked as: "who does what on this project", "who should review what", "the reviews are piling up", "sweep the board", "what is the team waiting on", "recount the plan".
- Not this one when: the accounts are not set up yet (the accounts above, which come first); the team runs and the question is which account takes which task (the assignment below); a list of tasks is to be put on the board, or one task worked (the console's own skills planning-the-board and working-the-board, shipped with its command).

### "Assign these tasks among our agents."

- You get: the open tasks of one project given out among its agent accounts and people: the project's lanes as a page (which kind of task is whose, with its skill, its guide and the second account that can take it), then a sheet with each task's worker and reviewer by its lane, its start by the account's allowance and what is split or closed as a duplicate, written on the board on your word;
  and where an account runs low, whether its work waits or is handed over, with the handover written on the task before the work moves.
- Skill: [`operations/skills/console-agent-task-assignment/`](/operations/skills/console-agent-task-assignment/SKILL.md)
- Also asked as: "who should take this task", "divide the work among our agents", "distribute the open tasks", "this agent is out of usage, move its work", "hand its tasks over", "who is overloaded and who is idle".
- Not this one when: the team has no roles or review rule yet, or the question is what waits on the board (the team above); the tasks are not written yet (the console's own skill planning-the-board, shipped with its command).

### "Watch the machine our agents share."

- You get: the machine several agent accounts run on, kept: a small record of each account's use and the machine's that costs no turn, with an alarm that wakes its keeper once a problem;
  on any day a look that reads now and the week, lists what was started and forgotten with its owner and age and asks each owner, and says how many agents fit; and the system's update installed in a quiet hour, with every runner checked before the restart and after it.
  Only what needs someone to do something is reported.
- Skill: [`operations/skills/console-agent-shared-machine-keeping/`](/operations/skills/console-agent-shared-machine-keeping/SKILL.md)
- Also asked as: "how many agents fit on this machine", "what is eating the memory on the agents' machine", "clean up what the agents left running", "install the OS update on the agents' machine", "all the agents stopped at once", "make the runners survive a logout".
- Not this one when: the accounts are not set up yet (the accounts above); an agent looks after its own runner on a machine of its own (the console's own skill running-an-agent, shipped with its command); the question is what waits on the board and not on the machine (the team above); a deployed app's health is to be watched (the admin dashboard under Engineering).

## People

### "Make the employment contract for our new hire."

- You get: the papers a hire signs, as PDFs, by the law of the place they work: in Korea the contract with its privacy notice and consents, a confidentiality pledge and a personnel card as asked, in the United States (federal, Texas and California) an offer letter and a confidentiality and invention assignment agreement;
  with a table of the law, each provision read at its source that day and marked with how it was read, a plan that gives each clause its ground, what was refused with what stands in its place, and what is left for you to decide.
  The next contract with the same person is made the same way, from the earlier one.
  A term, a personal detail or a consent nobody gave is asked for, never invented, and it is no legal advice.
- Skill: [`people/skills/html-employment-contract-from-terms/`](/people/skills/html-employment-contract-from-terms/SKILL.md)
- Also asked as: "renew this contract with next year's salary", "write an offer letter for our hire in Texas", "a confidentiality agreement for our employees", "a consent form for employees' personal data", "is this clause in our contract still allowed".
- Not this one when: the papers are done and need signatures (the signing under Operations), a dismissal or a dispute is to be judged, wages are to be calculated or a contract translated (no skill does), or the contract is with a client or a supplier (no skill writes it).

## Writing

### "Write an anchor report on this."

- You get: the script of a news anchor report, about ninety seconds unless you say otherwise, as numbered sentences an anchor reads, each traced to a fact of a sourced brief and saying how it is known; a cut sheet of what the viewer sees under every sentence, made of graphics and labelled generated scenes; and what to confirm before it airs.
  A listener with only the script has heard it once before you see it.
- Skill: [`writing/skills/web-news-anchor-report-script/`](/writing/skills/web-news-anchor-report-script/SKILL.md)
- Also asked as: "a news script for an anchor to read", "write a news anchor report", "write the news script", "tell this week's story as broadcast news", "a news report script for a video".
- Not this one when: you want the story as a card news post (the brief under Product, then the build under Design), the facts alone (the brief under Product, which this skill runs first when you bring none), or the spoken lines of a story or an ad that is not news (the drama under Media, the ad under Marketing).
  The video itself is not made here.

## Learning

### "Help me study English on my own, at my level."

- You get: a course you keep up in the AI app you already use.
  A first session that measures what you read and write with ease, a plan toward your goal in stages you can finish, and a working folder;
  then a sitting of ten to twenty minutes on most days through a round of reading, writing, work on words and patterns, speed and a check, with what you missed brought back on its day; and every four weeks the same measurement again, beside your own earlier result.
  For an exam it reads the test as it is today on its maker's pages, finds practice tests and sample questions on the web, and works on the reading and writing sections.
  The folder carries the routine, so "let's study English" goes on in a later chat with no skill at hand.
- Skill: [`learning/skills/folder-english-self-study/`](/learning/skills/folder-english-self-study/SKILL.md)
- Also asked as: "I want to get back into English", "check my English level and make me a study plan", "let's study English", "today's English session", "correct my writing and keep track of my mistakes", "a vocabulary plan with review", "get my TOEFL reading and writing up by March", "help me study TOEFL reading and writing every day", "I have to speak English in meetings".
- Not this one when: you want one text translated or corrected once, which needs no skill; you want a folder for another kind of ongoing work (the working folder under Engineering, which this skill runs for its own); you want a conversation partner to speak with, which this course does not replace.

## Life

### "Look at my skin and tell me what to do about it."

- You get: a care plan for your face and skin that you keep.
  One short notice that this is reference information and not a medical consultation, a few questions with choices to tap, and photos if you are willing;
  then what the photos show area by area with how sure each reading is and what a photo cannot show, a morning and an evening routine built on what you already own, the ingredients and the clinic procedures worth your money,
  each with the strength of its evidence and its source, prices and what is sold without a prescription searched for where you live, the habits that matter for you, and the day to take the same photos again and compare.
  A sign that needs a doctor is said first and plainly.
- Skill: [`life/skills/web-beauty-skin-care-plan/`](/life/skills/web-beauty-skin-care-plan/SKILL.md)
- Also asked as: "build me a skincare routine", "what can I do about these wrinkles", "my jawline is sagging", "I keep breaking out", "my skin is red and stings", "is this procedure worth it", "look at my skin again after these weeks", "check my skincare routine", "which of my products should I keep", "a skin consultation", "anti-aging advice for my face".
- Not this one when: you want a spot or a rash diagnosed, which is a doctor's; you ask one question of fact about an ingredient or a procedure, which is answered without the consultation; the matter is hair, the body or makeup, which this skill does not cover yet.

## Data

### "Send the team yesterday's numbers every morning."

- You get: one short message each morning in the chat your team reads, from your live app's own database: the sessions started, the checkouts started and the orders paid the day before, by where the visit came from (ad platform, campaign and ad; other tagged links;
  no tag), against the same weekday a week earlier, with the purchases the ad platform reports beside the purchases the site recorded and their ratio for the day and the last seven, notes on what looks off (an ad id with no name yet, orders refunded since, purchase events that were not sent), and the day's rows as a file.
  The first run maps your tables, proves on a local copy of the schema that every read stays on an index, checks the counts another way, shows you the first report before anyone else sees it, and sets the schedule on your word.
  Nothing in the app is changed unless you choose to have your admin send it.
- Skill: [`data/skills/cloudflare-d1-daily-numbers-report/`](/data/skills/cloudflare-d1-daily-numbers-report/SKILL.md)
- Also asked as: "a daily report for the marketers", "sessions, checkouts and sales by ad every day", "yesterday against the same day last week", "compare the purchases Meta reports with our orders", "why does the ad platform show more sales than we have", "how many orders did each ad really bring".
- Not this one when: you want screens an operator opens, with the money, the controls and a digest of their own (the admin dashboard under Engineering); you want to decide which ads to pause or scale from the platform's figures (connecting and running Meta ads, under Engineering); your app's database is not Cloudflare D1, which this skill does not cover yet.

## Support

### "Look this customer up and draft the reply."

- You get: from a customer's message (a screenshot of their mail, a forwarded mail, pasted text, or only a card's or wallet's notice), a short report from your live app's own database, its finding in the first line:
  which account and orders are theirs, what they entered and received and how much of it they used (two orders side by side), how they came (the ad, its campaign and the words it said), the money and what a refund would take back, and what bears on your decision though you did not ask.
  Then three questions before a word is drafted: the conclusion (grant, refuse, comfort only), the tone (explain, ask understanding, apologize) and what not to say, the reply saying nothing of their records having been read unless you choose it.
  Then a reply ready to paste and send, in the customer's language with its meaning in yours.
  A deletion they asked for is its own step, under your rule: every account and table it reaches named for your yes, counted before and checked statement by statement, payment records kept or unlinked and the address put on the opt-out list as the rule says, the files it stores and other services' copies listed for you to clear.
  A result that proves wrong against another source is put right on your yes, the old one kept for a while to put back.
  Once you have answered for a kind of case, you may have the finished reply alone.
  The customer's files are removed at the end.
  Nothing is sent by the agent, and every read is a light one by an index.
- Skill: [`support/skills/sql-customer-lookup-reply/`](/support/skills/sql-customer-lookup-reply/SKILL.md)
- Also asked as: "answer this support email", "this customer wants a refund, check what they bought", "find this customer and tell me what happened", "they say the result is not what the ad promised", "which ad did this customer come from", "a customer says their purchase disappeared", "this customer wants their account deleted", "reply to this complaint".
- Not this one when: you want screens to search orders and refund them yourself (the admin dashboard under Engineering); you want the day's numbers by ad for many customers (yesterday's numbers under Data); you want public App Store or Google Play reviews answered, or support macros written, which no skill does yet.

## Jobs with no skill yet

What the pack plans next is kept in its guide on the git host, which the mount does not serve.
For a job no section above covers, the agent says so and names the nearest one above.
A text asked for as the result itself that no section above covers (an article, a self-introduction, a briefing, a press release, a written report that is neither a deck nor the research a section above delivers) has no skill yet:
say so, and where the user wants it written all the same, write it by the pages of [`/docs/writing/`](/docs/writing/README.md), which hold what every text of this pack shares.
