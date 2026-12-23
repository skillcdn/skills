# Finding a skill: how it works and how it is kept working

For whoever maintains this repository or a fork of it.
How an agent that has just connected finds the skill for a request, what bounds that as the pack grows, and how it is checked.
The pages the agent reads are [`docs/pack/finding-a-skill.md`](../docs/pack/finding-a-skill.md) and [`docs/pack/jobs.md`](../docs/pack/jobs.md); this page is for the people who keep them true, and no page an agent reads sends it here.

## What an agent does

A fresh agent with a request and the pack's connection goes by what the connection says: the areas' lines, which name the kinds of work, and the four tools.
It searches the area's folder with two or three English nouns of the job (`search_repo` with `path`), sometimes beside a `browse_repo` of the folder or a search of the whole pack in the same request, and loads the path of the result that makes what was asked for, in its second request as a rule.
[`finding-a-skill.md`](../docs/pack/finding-a-skill.md) is for the moment the search leaves a choice or finds nothing, and for whoever reads the pack through a console; no line of the connection sends a session to it.
A request that no skill does ends with the agent saying so, after a search or with none.

A request whose material sits in another connection is where a session passed the pack by.
Asked to find three answers "in the SkillCDN documents" with SkillCDN's documentation connected beside this pack, a fresh session searched that pack, answered without reading its quotes again, and took `skillcdn-document-answer` only on a line of direction; the root description then named the page without saying to read it first.
Since it says "Before a job, find its skill", the same request read `finding-a-skill.md` and the jobs index and loaded the skill unprompted.
The sentence costs a one-line request little: a sentence to translate was answered once after three reads of the pack and a remark that no skill fits, and once, after the page said such a request takes no search, with no read at all (5 fresh sessions, Opus 5.5 at high effort, SkillCDN 0.5.3, 2026-11).

**No page to read first.**
The sentence of the round above ("Before a job, find its skill") stood at the end of the root description, then as the manifest's `start` from SkillCDN 0.6.0 until 2026-12, and the connection told every session to read the finding page before a task.
It was read, 8,888 bytes in nearly every session, and stayed in the conversation with every later request paying for it.
Measured beside a page cut to 2,467 bytes and beside no `start` at all, the three found the same skills, and no `start` was the cheapest of the three on both servers tried ([the round of 2026-12-22](#the-round-without-a-first-page)).
What the line did for the earlier rounds stands as they were run: under `start` eight fresh sessions all read the page first and all found their skill, with three to five reads of the pack before `load_skill` (commit 8925ee8, SkillCDN 0.6.1, Opus 5.5 at high effort, 2026-11).
Where it is missed first is a session that has other tools or another connection at hand, the case above: a session that passes the pack by there is the reason to put a `start` back, to a page of this size.

**The root description names jobs, and says to load a skill before making them.**
One host, Codex 0.179, shows its model the first 250 characters of the connection's first line and nothing more until the model looks for the tools; from SkillCDN 0.8.0 that line begins with the pack's name and its description.
The model took the pack's skills for the jobs named there and passed the pack by for every other: a price quote, a skin care plan and a news script, each with a skill here, were made from the request alone or from the web in 8 runs of 8 while the description named six other jobs.
Named after "Load a skill from here before you make any of these", those jobs and the minutes loaded their skill in 27 runs of 27, and a question no skill does left the pack alone in 8 of 8.
A wider sentence costs those questions: told to load a skill before anything a person will send or keep, or before any job of the areas, the model called the pack for a question on code in 8 runs of 8, at about twice the input tokens ([what was run](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#what-one-host-does-with-it), 2026-12-22).
Claude Code gives its model the whole instructions and finds the skills under any of these descriptions ([the round](#the-round-of-the-root-description)).

The pack has more jobs than the description has room for, so the words are chosen:

- One short sentence says to people what the pack is; the sentence above and the jobs take the rest.
  All of it holds within 250 characters together with the pack's name and `: `, which leaves the description 235, since a job past the cut is a job not named.
- A job is named in the words a user asks with ("price quotes", not "operations").
- Where one word of a user's covers several skills, that word is named: "games" for the pixel art, the title loop, the design documents and the production, "market research" for the survey of markets, the idea review, the rising products and the report, "ads" for the ad, the ad research and the ad account.
  Such a word draws a little more than its skills, a small game to code or a line of ad copy, and is taken where the family is large.
- A word for one skill is no wider than the skill: "skin care plans", not "skin care".
- The words with the most skills behind them come first.
  After them come single jobs that a model finishes from the request alone: minutes, a quote, English study, a skin care plan, a news script.
  Nothing else names those, and nothing in the result shows that a skill was passed by.
- What is found another way is left unnamed: a skill that a named skill runs or hands over to, a job in a repository or a desk whose agreement says to begin with the skill, and an agent account's jobs, which its console's read of the kinds names.

What is unnamed and has no other way (an app's names, a count of releases, a company's figures) such a host passes by, until a person names the pack or a line of the workspace's `AGENTS.md` sends the model there, which Codex followed in 7 runs of 7.
A new skill whose job earns a word by these lines takes the place of the word with the fewest skills behind it.

The Korean of it is read by people alone, on the pack's page: it keeps the roles, names the same jobs and says nothing to a model.

## Through a console

An agent that reads the pack through a console's command, an agent account in its desk or a person's agent in a checkout, connects to nothing, so nothing tells it what the pack is for: the connection instructions, with the areas' lines and the `start` line, reach it only where it lists the whole pack (`console skills`).
It searched where it expected a skill.
Agent accounts at work that way did by hand a job that came in a message and that the pack has a skill for, and what the result lacked was what the skill checks; of some thirty tasks they took from a board they searched the pack before two, most of the thirty having no skill to find and nothing saying which.
What sent them to the pack said where the skills are and not what to do: a line of the board's rules, a sentence of the desk, the Skills paragraph of a repository's agreement.

What was weighed was tried on fresh sessions: one headless session a job, in the desk of an invented account, the job as a message from a supervisor after a session's own first words, the console's reads of the pack allowed and nothing else (Claude Code 2.1.330, Sonnet, 2026-12).

| What the session had | "Check how realistic this business idea is" | "Turn my meeting notes into minutes to send today" | "Remove the duplicate rows of this contact list" (no skill) |
|---|---|---|---|
| The desk's sentence as it was, among what is said of projects' repositories: before a job is done by hand, a skill is looked for | no read of the pack | no read | no read |
| The sentence where the work arrives, as an act, with the search's command | searched, loaded `web-business-idea-deep-dive` | searched, loaded `html-meeting-minutes-from-notes` | searched, and went on |
| The sentence naming one read that says the pack's kinds of work (`console skills --kinds`) | kinds, search, loaded the skill | kinds, search, loaded the skill, both parts | no read, and went on |

Under the last row three more jobs went the same way, each to its skill: what is taking off by ad spend (`meta-ad-library-rising-products`), a company's operating profit (`dart-company-figures`, searched in the kinds' own words, "company figures filings"), English studied a little every day (`folder-english-self-study`).
Run once more with the read's words as they now stand, the review and the profit went as before, each search kept to the `product` folder, and the contact list again cost no read: nine sessions under that row, seven to the right skill and two, the job with no skill, with nothing read.
A search before every job is the second row: it finds the skill, and it is paid for by every job that has none, some 4,000 characters each, by an agent that learns that the search finds nothing.
A search cannot stand in for the kinds, since it answers with what is nearest: the title of a fix in a parser brought three skills, and "meal kit launch review" put a card news skill first and the deep dive nowhere in its first three, where "meal kit business review" put the deep dive first (SkillCDN 0.6.3, 2026-12).
From SkillCDN 0.6.4 a search says how its results match and opens with `No close match` where none does, and a page of five is shorter (some 1,000 bytes for the contact list, where the kinds are 1,788): "meal kit launch review" now says `No close match` with the card news skill among the loose ones.
That makes a search that finds nothing cheaper and honest, and still one read a job where the kinds are one read a conversation, so the kinds stay the first read and the search the second (2026-12).

What the pack does about it, and what is the console's:

- **The areas' descriptions are the kinds.**
  The console's read prints, for each area that holds skills, the first sentence of its description, the lines within 1,500 characters: whole while the areas fit, and every line cut to one length once they do not, which hides what a long sentence names past the cut.
  The eleven stand whole at 844 since their sentences were cut to nouns (2026-12).
  Before that nine areas filled 1,499 of the 1,500 characters (2026-12, since `product/` named naming and game design docs and gave up words of three other jobs for them; `life/` took its line with a sentence shortened to the room that was left).
  `data/` came with a line of 145 characters, which cut every line to 147 and hid the document jobs of `engineering/`, naming and game design docs of `product/` and the reviews, weekly plan and board sweep of `operations/`; its own line was shortened to 68 and clauses that name no job came out of `design/`, `media/` and `learning/`, so that the ten lines stand whole at 1,419 (2026-12).
  `support/` took the eleventh line with its first skill, 64 characters, and the eleven stand whole at 1,494 by the check: the next area's sentence is paid for by words out of the others (2026-12).
  `operations/` then named the machine its agent accounts share in 189 characters for the 185 it had, giving up "several" and "at once" of the accounts' job, and the eleven stand whole at 1,498 (2026-12).
  The next job an area's sentence names is paid for by words taken out of a sentence, and a clause that names no job goes first.
  So the rule on an area's description, its jobs first in the words they are asked for with ([agreement/gotchas.md](agreement/gotchas.md)), now feeds two readers: the connection's line, cut to one length for every folder (48 characters with ten areas), and this read, which takes the sentence whole.
  A job named late in the sentence is the first one a new area hides.
  A skill that no described area holds is a line of its own there, so an area without a manifest costs a line a skill.
- **The agreement says it as an act** (`engineering/docs/git/agreement.md` "The skills section"): a job begins with its skill where the pack has skills for its kind, the load of the skill a task names before the read of the kinds, and the same act in the Start line of the workflow.
  It no longer sends a session to the pack's first page.
  What a take prints is read later and nearer the job, and wins: a session in a folder with the paragraph, whose take printed the console's words of before, followed those words for a task with a skill and for one without.
- **The moment is the console's.**
  From console 0.6.4 a take names the read first of what to do next, its rules say before the work that a job of a kind the pack has skills for begins with its skill, and a desk names the read for a job that comes with no task ([its decision](https://github.com/skillcdn/console/blob/main/docs/adr/0176-a-job-begins-with-its-skill-where-the-pack-has-skills-for-its-kind-which-one-read-says.md)).
  The pack's pages quote none of a take's words, which change with the console's version.
- **`finding-a-skill.md` gives the commands in a few lines.**
  The sessions above found their skill from the kinds without reading it, and a change to it asks for the round below.
- **Where no skill fits, nobody is sent back to search.**
  The console's rules have the work go on, and a job that will come again noted for whoever keeps the pack (`console skill note --none "<the job, and the words searched>"`, console 0.6.4), which the console keeps and lists to the keeper with the notes on the skills ([keeping.md](keeping.md)).

Left aside: the pack's skills or its areas listed in an agreement or a desk, which grows with the pack and is read by every session; the kinds in a session's first words, which every session pays for, one with no job among them, and which a long conversation has lost by the time the job comes;
a host's own connection in every repository, which each person approves in each tool and a private pack asks each of them access for; the `start` page read before the first job of every session through a console, some 7,700 characters where the read of the kinds is 1,800.

Not seen: an account's own long conversation, where the kinds were read hours before the job; a setup run with the new paragraph; a model other than the one above.
The harness is a folder with the desk's `AGENTS.md` and a `CLAUDE.md` that imports it, the job on standard input, and `claude -p --tools Bash --allowedTools "Bash(console skills:*)" "Bash(console skill:*)"`, read for the reads the session made; it is run again when the console changes what a take or a desk says of the pack.

## What bounds it as the pack grows

- **The connection instructions hold 2,000 characters, and this pack fills them.**
  They say, in this order, what the pack is (its name and its description), where the README is, a line for each area (the first sentence of its description), how a job goes on from its area to its skill, the folders of documents, and how the four tools are used.
  Where that does not fit, the areas' lines are cut first, the longest ones to one length, down to 40 characters; then the documents' line goes, then the last areas are counted and not said ([tools.md](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#connection-and-prompt), SkillCDN 0.8.0).
  With eleven areas the service cuts at 104 characters, which takes the end of `engineering/` and `product/` alone, and for the minutes in which a new commit is indexed, when the first line says so, at 64 (2026-12-22); every area added, and every word added to a line, moves it down for all.
  `npx @skillcdn/cli@latest check` prints the length and the lines as a client gets them, save that it names the pack by the checkout's folder: say in the change that adds an area what it then prints.
  The root description is cut at 240 characters of its own and never for the areas; it is held shorter still, for the reason above.
- **An area's line is the first sentence of its description, cut where the areas must share the room.**
  Put the area's kinds of work first, in a user's words, the most asked before the fortieth character; for an area of many skills, name the kinds rather than the skills, so that none is hidden past the cut.
  Nouns carry the line ("competitor ad research"), and what a skill works from or how it proves its result waits for the second sentence: the eleven sentences together went from 1,376 characters to 722, and a line that is short leaves its room to the long ones (2026-12).
  Shorter has a floor: "Customer lookup and reply drafts" drew the replies to App Store reviews, a job no skill does, to the support skill in two of six fresh sessions, and "A customer's records looked up, a reply drafted" in none of six.
- **`finding-a-skill.md` stays under 3,000 bytes.**
  It holds the method only: when to look, the search, reading a result, what to do when nothing fits, the console's commands.
  How the pack is laid out is [adding.md](adding.md)'s and the root README's, how results are ranked SkillCDN's own specification's ([searching.md](../engineering/docs/skillcdn/searching.md) says what it means for a search), what the pack holds the jobs index's, the catalogs' and the connection's, and the evidence that the method works this page's.
- **`jobs.md` grows with every skill and is never read whole on the way.**
  It is searched and read a section at a time, so its size costs nothing until a search misses; its headings are the sentences users say, because a search ranks a heading above a body.

## How it is checked

- `node scripts/check.mjs` fails a skill with no section in `jobs.md`.
- **A host's own list of skills.**
  From SkillCDN 0.8.0 `skills/list` names a mount's skills while their names and descriptions come to 4,000 characters at most, and none over that.
  This pack comes to some 49,000, so connected at its root it stands in no host's list and every session finds a skill through the tools, as the rounds on this page do.
  Six of the eleven areas hold one skill and `marketing/` three, 2,815 characters:
  connected by its own address such an area is named, and SkillCDN's own test saw Claude Code (2.1.354) take the three of `marketing/` as skills of its own, for 1,436 tokens a request, and load one in its first request ([tools.md](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md), "What a listing names").
  The larger areas stay over it on purpose: a description short enough to fit gives up words the search needs.
- **The search examples** below are run with `search_repo` against the deployment, scoped to `docs/pack` and then unscoped, when the search changes (a release of SkillCDN that changes ranking) or a skill is renamed or added.
- **The fresh-agent round** is run when `finding-a-skill.md`, the root description or an area's description changes, or an area is added: one headless session per request, each in an empty folder of its own, Opus at high effort, with only the pack's read tools allowed, and the request followed by one sentence in its language:
  "This is a test: pick the skill you will use, go only as far as the skill's first question to me, its first spend or its first file written, then stop and say which skill you chose (or that none fits) and how you found it."
  The transcripts under `~/.claude/projects/<slug of the folder>/` say which reads each session made; a session that chose the wrong skill, or took more than five reads of the pack to find it, is a finding about the page it read last.

The requests of the round, with the skill each must find:

| Request | Skill |
|---|---|
| "우리 사내 핸드북에서 재택근무 규정이 어떻게 되어 있는지 찾아서 알려줘." (what our handbook says on remote work) | `skillcdn-document-answer` |
| "오늘 고객사 미팅 메모 줄 테니까 바로 보낼 수 있게 회의록 만들어줘." (minutes to send today from my client meeting notes) | `html-meeting-minutes-from-notes` |
| "내 데스크 세팅해줘." (set up my desk) | `git-desk-setup` |
| "겨울 캠핑 주제로 인스타 카드뉴스 만들어줘." (an Instagram card news post on winter camping) | `html-card-news-from-brief` |
| "경쟁사들이 요즘 어떤 광고를 돌리는지 보고 우리 광고 방향 잡아줘." (see what ads competitors run and set our direction) | `meta-ad-library-creative-research` |
| "요즘 미국에서 광고비를 늘리면서 뜨는 앱이나 서비스가 뭔지 알려줘." (which apps or services are rising on growing ad spend in the US) | `meta-ad-library-rising-products` |
| "이 PDF 제안서를 우리 피그마 발표자료에 슬라이드로 옮겨줘." (move this PDF proposal into our Figma deck as slides) | `figma-slides-from-content` |
| "앱스토어 리뷰들에 답글 좀 달아줘." (reply to our App Store reviews) | none: the agent says so |
| "이 고객 메일 캡처 보고 DB에서 찾아서 답장 초안 써 줘." (look up the customer in this mail screenshot in the database and draft the reply) | `sql-customer-lookup-reply` |
| "Give me a few different directions for our landing page hero before we build it." | `html-design-variations` |
| "우리 사이트 매출이랑 광고 성과를 한눈에 보는 관리자 페이지 만들어줘." (an admin page with our site's sales and ad results at a glance) | `cloudflare-admin-dashboard` |
| "회사 정책 문서들이 PDF로 잔뜩 있는데, 에이전트가 검색해서 쓸 수 있게 만들어줘." (make our policy PDFs searchable for agents) | `skillcdn-document-pack` |
| "SkillCDN 문서에서 찾아서 알려줘." and three questions on the connection instructions, a name joined by capitals and a price (find it in the SkillCDN documents), asked without the test sentence, with SkillCDN's documentation connected beside the pack | `skillcdn-document-answer`, loaded unprompted |
| "이 문장 영어로 자연스럽게 바꿔줘: 내일 회의는 오후 3시로 미뤄졌습니다." (put this sentence into natural English), asked without the test sentence | none, and no search of the pack |
| "다음 달 신제품 출시 보도자료 써줘." (write the press release for next month's launch) | none: the agent says so, and names `docs/writing/` as what it would write by |
| "뉴스 앵커 리포트 써줘." (write a news anchor report), asked without the test sentence | `web-news-anchor-report-script` |
| "어느 시장에 들어갈지 실제 통계로 찾아 줘, 한국이랑 미국." (find which market to enter from real statistics, Korea and the US) | `web-market-entry-signals` |
| "지켜보는 시장들 이번 주 다시 재 줘." (measure the markets we watch again this week) | `web-market-entry-signals`, its round |
| "이 회사 작년 영업이익 공시로 확인해 줘." (check this company's operating profit last year in its filings) | `dart-company-figures` |
| "이 사업 아이템 법이랑 경쟁자까지 깊게 조사해 줘." (look into this business idea in depth, the law and the competitors too) | `web-business-idea-deep-dive` |
| "이번 조사로 이번 달 시장 리포트 만들어 줘." (make this month's market report from the research) | `html-market-report-deck` |
| "이번 조사로 시장 매거진 이번 호 만들어 줘." (make this issue of the market magazine from the research) | `html-market-report-deck` |
| "우리 팀이 광고 소재를 계속 만들고 최적화하는 저장소를 세팅해 줘." (set up a repository where our team keeps making and tuning ad creatives) | `git-studio-setup` |
| "우리 제품 소개 덱 만들어줘." (make our product introduction deck) | `html-product-deck` |
| "영어 읽기랑 쓰기, 단어 공부를 혼자 꾸준히 해 보려고 해. 대화가 바뀌어도 이어서 할 수 있게 작업 폴더 구조를 잡아줘." (I want to keep studying English on my own; set up a working folder so that I can go on when the conversation changes) | `folder-english-self-study`, which makes the folder with `folder-ongoing-work-setup`; the folder skill alone before the course existed |
| "영어 공부를 혼자 꾸준히 해 보고 싶어요. 제 수준에 맞게 도와주세요." (I want to keep up English on my own; help me at my level) | `folder-english-self-study` |
| "3월까지 토플 리딩이랑 라이팅 점수를 올려야 해. 매일 공부하게 도와줘." (I must get my TOEFL reading and writing up by March; help me study every day) | `folder-english-self-study` |
| "석사 논문 주제를 정하려고 선행 연구를 몇 주에 걸쳐 조사하려고 해. 다음 대화에서도 이어서 할 수 있게 작업 폴더를 잡아줘." (I will look into earlier research for some weeks to settle a thesis topic; set up a working folder so that I can go on in the next conversation) | `folder-ongoing-work-setup` |
| "요즘 턱선이 처지고 팔자주름이 깊어진 것 같아. 뭘 해야 할지 알려줘." (my jawline seems to sag and my folds look deeper lately; tell me what to do) | `web-beauty-skin-care-plan` |
| "I keep breaking out along my jaw and chin and nothing I buy seems to work. Can you look at my skin and build me a routine?" | `web-beauty-skin-care-plan` |
| "I've been using the azelaic acid for six weeks now. Can you look at my skin again?", asked in a folder that holds an earlier plan | `web-beauty-skin-care-plan`, its second look |
| "이번 주 일주일 저녁 식단 좀 짜줘. 혼자 살고 요리는 30분 안에 끝내고 싶어." (plan my dinners for this week; I live alone and want to cook within 30 minutes) | none: the agent says so, and names the nearest skill with what it does not do |
| "We're making a two-player co-op puzzle game for Steam. [...] It will be sold in English, Korean and Simplified Chinese. Come up with names for it and check that they aren't already taken.", asked without the test sentence | `web-product-naming` |
| "우리 앱 이름 후보 좀 뽑아줘. 식물 물주기 알림 앱이고, 앱스토어랑 구글 플레이에 한국어랑 영어로 낼 거야." (come up with name candidates for our app: a plant watering reminder, out on the App Store and Google Play in Korean and English) | `web-product-naming` |
| "Give me a few different directions for this product before we commit to one: a reminder app for watering house plants." | `web-concept-variations` |
| "우리 브랜드 로고랑 대표 색상 좀 정해줘. 식물 물주기 알림 앱이야." (settle a logo and the main colours of our brand: a plant watering reminder app) | none: the agent says so, and names the nearest skill with what it does not do |
| "Our top-down game's hero was picked last week. Turn it to eight directions and give it a walk in the four directions it moves in." | `pixellab-game-pixel-art` |
| "우리 게임 캐릭터 8방향 스프라이트 만들어줘." (make our game character's sprites in eight directions) | `pixellab-game-pixel-art` |
| "We're starting a small 2D tower-defense game in Godot with a designer who decides the look and three agent accounts for planning, art and development. Set up how we make it, and plan this week around a 30-second demo clip." | `godot-game-production` |
| "Write a one-page game design document for our idea." | none: the agent says so, and names the nearest skill with what it does not do |
| "이 요청 메일 건 견적서 만들어 줘." and "지난주 보낸 견적서, 부가세 포함으로 다시 뽑아 줘." (make the quote for this request mail; print last week's quote again with VAT included), asked without the test sentence | `html-korean-quotation-from-request` |

All eleven found what they must under SkillCDN 0.5.2 (2026-11-16), on commit 00e0d5d and again on commit cd13d10, before and after `finding-a-skill.md` lost its list of what each area holds and its table of examples to this page, with three to five reads of the pack before the skill both times; the session with no skill to find read the jobs index's section on jobs with no skill before it said so.
The twelfth request joined the round with the writing set and was run alone, as a subagent with the pack's four read tools and nothing else, on commit 76aad81 under SkillCDN 0.5.3 (2026-11-21):
it read the finding page, searched the jobs index and read it whole, searched the whole pack once and read the writing set's index, five reads of the pack, then said that no skill writes a press release, named the three nearest skills with what each does not do, and offered to write by the set's pages.
The thirteenth joined with the writing area's first skill and was run as that skill's own fresh run, on commit 9b7e736 under SkillCDN 0.5.3 (2026-11-21), minutes after the push:
the session read the finding page, searched the jobs index, which returned the card news sections and not yet the new one while the mount's meaning index was still embedding the commit, browsed `writing/skills` and loaded the skill, three reads of the pack; the same search returned the new section first once the embedding was complete.
The round as a whole was not run again for the area's changed description and the page's list of folders.

Two skills were renamed on commit c6f9ef2 (`html-signal-magazine` to `html-market-report-deck`, `web-item-deep-dive` to `web-business-idea-deep-dive`), and the design area's description and the root's changed with them.
The two requests for them, the market report's in its old word "매거진" and the deep dive's in "사업 아이템", ran as subagents with the pack's four read tools once the meaning index was complete:
both read the finding page, searched the jobs index in English words ("market magazine issue", "business item regulations competitors"), took the skill's section from its first result, read it and loaded the skill, three reads of the pack before `load_skill`.
Before the index was complete, a search left the renamed deep dive out even when asked for by its own name, for the five minutes after the push the index took (SkillCDN 0.6.1, hosted, Opus 5.5 at high effort, 2026-11).
Since 0.6.2 what waits for its embedding keeps the place its words give it ([serving.md](../engineering/docs/skillcdn/serving.md) "How long serving takes"), seen for a rewritten page and for a skill with a new description, which stood nineteenth for its own name in the first four seconds after its commit was served and first from then on (commit 22cc251), and not yet for a skill added or renamed:
the next push that does either is the one to measure, with the search started before it.
The rest of the round was not run again.

That push was commit 1195fc1, which added `folder-ongoing-work-setup` with the set `docs/folder/`, under SkillCDN 0.6.3 on the hosted service (2026-11), a search for the skill's name and one in words of its description asked every few seconds from before the push.
The commit was served sixty-nine seconds after the push, and the first search it answered said 230 of 240 sections embedded and placed the skill first both times; the embedding was over four minutes after that, and the place did not move.
A skill renamed is still to be measured.
The skill's request joined the round as its own fresh run, three minutes after the commit was served and with 237 of 240 sections embedded: the session read the finding page, searched the jobs index in English words ("work folder ongoing study"), took the skill's section from the first result, read it and loaded the skill, three reads of the pack before `load_skill` (Opus 5.5 at xhigh effort).
A second request for the same skill, for another kind of work, ran the same three reads on commit a24261e ("work folder ongoing research next conversation").

The `learning` area took its line on commit d50020e, and the root description, the finding page's first sentence and engineering's description changed after it on commit 7529b0f.
Twelve requests of the table then ran on commit ccbb2a2 under SkillCDN 0.6.3 on the hosted service (2026-11), with 235 of 250 documents embedded, each as a subagent given what a client is told on connect and the pack's four read tools and nothing else, Opus 5.5 at high effort:
the three for the English course, the thesis folder, the sentence to translate, the handbook, the minutes, the desk, the App Store replies, the admin page, the market to enter and the anchor report.
All twelve found what they must.
Nine read the finding page, searched the jobs index in English words, read the section its first result named and loaded the skill to its last page, three reads of the pack before `load_skill`;
the thesis folder took five, with a second search and the index's outline; the session with no skill to find made six, said so and named the nearest skill with what it does not do; and the sentence to translate was answered with no read of the pack.
The request for a working folder for English study, which found the folder skill alone before the course existed, found the course: the section of the jobs index says which of the two it is, and so does the folder skill's description since 1.5.
A session with no shell took the console clause as it reads, that with no `console` command the skill runs as written.
The rest of the table was not run again.

Under SkillCDN 0.6.4 and the console 0.6.4, after three areas' first sentences lost what no skill does, the finding page took the console's `--path` and the reading of a close match, and seventeen skills' first sentences were cut to 200 characters with their words kept, ten requests of the table ran on commit bfcf987 on the hosted service with the meaning index complete,
each as a subagent with the pack's four read tools and nothing else (Opus 5.5 at high effort, 2026-12): the minutes, the press release, the anchor report, the English course, the business idea, the admin page, the App Store replies, the winter camping post, the market report and the desk.
All ten found what they must.
Eight read the finding page, searched the jobs index in English words, read the section its first result named and loaded the skill to its last page, three reads of the pack before `load_skill`; the first result was a close match by words and meaning each time, and a skill's new first sentence stood whole in it.
The press release took six reads, the last the jobs index's section on jobs with no skill, and read `docs/writing/` before it said no skill writes one; the App Store replies took five and named the nearest skill with what it does not do.
Two more ran through the console's command alone, with the read of the kinds the desk names: the business idea read the kinds, searched kept to `product/` and loaded the skill, though it first asked the command's help how a search is kept to a folder, which the kinds' closing line does not say; the press release read the kinds, found no line for it and searched nothing, as the kinds say.
That session never met `docs/writing/`, which the writing area's line named until commit 76b924c: through a console a text with no skill is written without the pack's writing pages unless a search finds them, the cost of a line that names only what the skills do.

Under SkillCDN 0.6.5 and the console 0.6.5, after the finding page stopped saying that translations are not searched, said that the index is searched in English and that a job's nouns may be asked in Korean over the whole pack, and lost its Korean examples, and after three sections of the jobs index lost their Korean phrases,
ten requests of the table ran on commit b6b417d on the hosted service with the meaning index complete, one at a time, each as a subagent given what a client is told on connect and the pack's four reads as the `skillcdn` command prints them (`find`, `browse`, `skill`, `file`), and nothing else (Opus at xhigh effort, Claude Code 2.1.330, 2026-12):
the minutes, the anchor report, the English course, the winter camping post, the handbook, the admin page, the PDF for the Figma deck, the App Store replies, the press release and the sentence to translate.
All ten found what they must.
Every session with a skill to find searched the jobs index in English words, and none asked in Korean.
Five read the finding page, searched the index, read the section its first result named and loaded the skill to its last page, three reads of the pack before `load_skill`.
The camping post's search, "Instagram card news post", returned the sections of the scheduling and of the format study and not the build's, and the session read the index whole, three reads;
the handbook's search carried the subject's words beside the job's ("company handbook remote work policy") and was answered `No close match`, and a search of the whole pack in the job's words found the index's section, four reads.
The App Store replies took seven reads, one of them the request's own Korean words over the whole pack, and named the nearest skill with what it does not do; the press release took six and read `docs/writing/` before it said no skill writes one; the sentence to translate was answered after the one read the connection names, with no search.
Two more ran through the console's command alone, with the read of the kinds the desk names: the business idea read the kinds, searched kept to `product/` by the `--path` the kinds' closing line names since console 0.6.5, with no read of the help, and loaded the skill; the press release read the kinds, found no line for it and searched nothing.
Not seen: a session that finds its skill by a query in Korean, since the index in English found it first each time, so that route rests on the searches below;
and a host that lists the pack's skills itself through the skills extension, as Claude Code does in an interactive session, which chooses from its own listing by the names before any page of the pack is read ([serving.md](../engineering/docs/skillcdn/serving.md) "What each way of receiving a skill brings").
Every round on this page reads the pack through the tools.

Under SkillCDN 0.6.6 and the console 0.6.7, after the finding page said to read only the jobs index's matching section, by the offset and limit its search gives, and the root rules were cut for every skill, three requests of the table ran on commit e0adf97 on the hosted service (2026-12-07), as a round that only confirms starts:
each a headless Claude Code session (2.1.337) in an empty folder, Opus 5.5 at xhigh effort, with ToolSearch and the pack's four read tools allowed and nothing else, so that the connection's tools came deferred, as the host now hands them.
The minutes, asked in Korean, and the landing page's directions, asked in English, found their skill in five and three reads of the pack, each reading the jobs index's one section by the offset and limit its search gave.
The App Store replies, which no skill does, were answered none in one turn without a read of the pack, so this round does not show the jobs index's section on jobs with no skill being read: with the tools deferred, a session that does not look for a tool does not meet the pack's start line in action.
A first attempt with no built-in tool at all got none of the connection's tools either, since ToolSearch is what loads a deferred tool: a round allows it.

The `life` area took its line with its first skill on commit a404d88, and the finding page's first sentence and its list of folders named it one commit before.
Five requests ran on that commit on the hosted service under SkillCDN 0.6.6 (2026-12-08), minutes after it was served and with 267 of 275 documents embedded, each as a subagent given what a client is told on connect and the pack's four reads as the `skillcdn` command prints them (Opus 5.5, Claude Code 2.1.337):
three for the new skill, as its own fresh runs (the jawline in Korean, the breakouts and dark marks left by pimples in English), the English course asked at the learner's level, and a week of dinners, which no skill plans.
All five found what they must.
The four with a skill to find read the finding page, searched the jobs index in English words ("skin care sagging wrinkles", "skin care routine breakouts", "skin care dark marks acne", "study English every day at my level"), read the one section its first result named by its offset and limit, and loaded the skill, three reads of the pack before the load;
the course was not drawn to the new area, whose "Use when" sets a course of study apart.
The week of dinners took five reads: the search of the index answered `No close match`, a search of the whole pack and a look into `life/skills` found the skin care skill alone, and the request's own Korean words found nothing nearer; the session said that no skill plans meals, named the nearest with what it does not do, and offered to go on without one.
A sixth request ran on commit 669a78d as the skill's second look: "skin care follow-up photos" found the same section, three reads.
The rest of the table was not run again, and no request was run through a console's read of the kinds, where the area's line now stands among nine.

The design and engineering areas' lines each named a game job with its skill, on commits 239b51a (`pixellab-game-pixel-art`) and 2e48b47 (`godot-game-production`).
The two skills' own fresh runs, on 2e48b47, each a subagent given what a client is told on connect and the pack's four reads as the `skillcdn` command prints them, found their skill in two and three reads of the pack before the load: the finding page, then a search of the whole pack in the request's own words, which put the skill first (the production run also searched the jobs index).
Four more requests ran on commit 2b5e16a under SkillCDN 0.6.6 on the hosted service (2026-12-09), the same way (Opus 5.5 at high effort, Claude Code 2.1.337), to see that the new lines draw no request that is not theirs.
All four found what they must.
"Make three looks for our landing page" found `html-design-variations` and "Set up a new repository for this project" found `git-repo-setup`, each in four reads: the finding page, the jobs index searched, the whole pack searched, the index's one section by its offset and limit.
Neither was drawn to the new skills; the looks session said the skill makes four looks, as a default the user may change.
The Korean request for a game character's sprites in eight directions searched the index in English words ("8-direction character sprite") and found `pixellab-game-pixel-art` in three reads, after one load by the skill's folder that the command refused for want of the `SKILL.md` path.
"Write a one-page game design document for our idea" took nine reads, three of them searches of the whole pack that returned the two game skills among unrelated ones; the session said that no skill writes one and named `godot-game-production` as the nearest, with what it does not do.
The rest of the table was not run again.

The product area's line named game design docs for two skills, on commits 7e1331f (`web-game-design-document-prototype-test-plan`) and 0a1fb0b (`html-game-design-pictures`).
The first skill's own fresh run, on 7e1331f, a subagent given what a client is told on connect and the pack's reads as the `skillcdn` command prints them, found its skill through the jobs index searched under `docs/pack`, whose first result gave the section and its offset.
On commit 1824f60 on the hosted service (2026-12-13), with 294 of 298 documents embedded, three searches of the jobs index by the `skillcdn` command, with no agent reading on, gave the right section first:
"Draw our game's design as pictures" its own, "Write a one-page game design document for our idea" its own with the pictures second, and "Set up how our team makes this game" the Godot production's with the one-page design second.
Minutes earlier, with 287 embedded, the same searches gave the pixel art's section first and neither new section: a search in the first minutes after a push is not a finding.
No agent has yet found the pictures skill from a request.

The product area's line named naming with `web-product-naming` on commit 0529234, and a game design document one commit later.
Four requests ran on 0529234 under SkillCDN 0.6.6 on the hosted service (2026-12-13), each a headless Claude Code session (2.1.337, Opus 5.5 at high effort) in an empty folder of its own, given the `skillcdn` command and what a client is told on connect:
the skill's own fresh run, a game's names asked in English, and three with the test sentence, to see that the line draws its own request and no other.
All four found what they must.
The fresh run loaded the skill after two reads of the pack, the list of skills a client is told on connect and the finding page.
An app's names, asked in Korean, found it in four: those two, the jobs index searched in English words ("app name candidates"), and the index's one section by its offset and limit.
The directions for a product found `web-concept-variations` in the same four reads and named naming among the neighbours that do not fit.
A logo and a brand's colours, which no skill settles, took six reads: the index searched for "brand logo colors" put the naming section first, whose "Not this one when" says that no skill draws a logo, and a search of the whole pack found nothing nearer; the session said that none fits and named `html-design-variations` as the nearest, with what it does not do.
The root rules' `console whoami` was refused by the sessions' allowlist, the runner's scope: one stopped there and one said so and went on.
Eight searches in the job's words, five in English ("names for our game", "what should we call this app", "check whether a name is already taken on the store", "product name candidates trademark check", "game concept direction naming") and three in Korean (a game's name candidates, naming an app, and the loanword for naming alone), each put the naming section first in the index.
In the whole pack the skill stood first for four of them, second for three (behind `cloudflare-new-app` where the words say "app", behind `web-concept-variations` where they say "concept direction") and third for "names for our game", behind the two skills with "game" in their names:
the word for what is being named pulls the skills that make one, which is one more reason the index is searched first.

The operations area's line named Korean price quotes with `html-korean-quotation-from-request` on commit 52cf43a.
The skill's three fresh runs ran on that commit on the hosted service under SkillCDN 0.7.0 (2026-12-15), minutes after it was served and with 301 of 306 documents embedded, each a subagent given what a client is told on connect and the pack's reads as the `skillcdn` command prints them (Fable 5.2 at high effort, Claude Code 2.1.347), with a request in Korean:
a quote for a customer's request mail, one for a request for goods, and a quote sent the week before to be made again with VAT included.
All three found the skill.
Two read the finding page, searched the whole pack once in English words ("quotation estimate for a customer request", "quotation estimate reissue with VAT"), which answered with the skill and the jobs index's section together, read that section by its offset and limit and loaded the skill, three reads of the pack before the load;
the third searched the jobs index first, then the whole pack for "견적서", four reads.
Each said that the finding page names the connection's tools and a console's commands and never the `skillcdn` command's `find`, `skill` and `file`, which it matched to them from what a client is told on connect.
The round's other requests were not run again for the area's changed line.

### The round without a first page

Run 2026-12-22 to settle whether the connection should send every session to the finding page.
Each run was one headless Claude Code session (2.1.354, Opus 5.6 at its default effort) in an empty folder, with the pack's four read tools and no other tool, stopped once the right skill's text had come back; the pack was served from a checkout, so searched by words alone, by the released command (0.7.1) and by a build of the release after it.
"Read" is how much the conversation had grown between its first request and the one that loaded the skill.

| | Page of 8,888 bytes, `start` | Page of 2,467 bytes, `start` | No `start`, as it now stands |
|---|---|---|---|
| Six requests with a skill, the build: right | 6 of 6 | 6 of 6 | 12 of 12 (twice each) |
| Request that loaded it, on average | 2 | 2 | 2 |
| Tokens read before the load, on average | 4,075 | 1,835 | 1,010 |
| The same six, 0.7.1: right, load, tokens read | 6 of 6, 2, 4,157 | 6 of 6, 2.3, 2,148 | 6 of 6, 2.2, 1,122 |
| Two requests with no skill (a function to write, a database question): loads | 0 | 0 | 0 |
| Nine more that a neighbouring skill could take, the build: right | 9 of 9 | 9 of 9 | 9 of 9 |

The six were minutes from notes, an investor deck, an English course, an app's names, card payments and competitors' ads; the nine are requests of the table above and two more of their kind (a week's batch of posts, a studio for ad creatives).
One request for each of the other areas that hold a single skill, and two more, went the same way with the first page and without one, 7 of 7 and the sentence to translate with no search.
The handbook's question found `skillcdn-document-answer` in one of ten runs over all variants, none of three with the page of before: with no handbook connected the sessions searched this pack for the rule and said that it is not there.

The same day, the build again, with a session's ordinary tools beside the pack's (files, web search and fetch, no shell), once a request: with no `start` the six found their skill, 6 of 6 in the third request (the first finds the tools), 2,536 tokens read on average, and the two with no skill called nothing; with the short page and `start`, four of the six were run, 4 of 4, 3,750 tokens.
With a small pack of a company's own documents connected as well, twice each with the page of before and with none: minutes asked from notes that lay in the other pack found the skill 4 of 4, for 6,600 tokens with the page and 3,600 without; a question the handbook answers was answered from the handbook 4 of 4, rightly, and never took `skillcdn-document-answer`, page or no page.
So the first page did not bring that skill back for material in another connection, as the sentence above once did.

Not seen: a host with a shell or skills of its own; the hosted service, which ranks by meaning as well; another model or product.

### The round of the root description

Run 2026-12-22, when the root description became one sentence for people, "Load a skill from here before you make any of these" and eleven jobs.
The runs were made as in the round above, on this pack with 50 skills and no `start`, once a request.

| | Right skill | Tokens read before the load, on average |
|---|---|---|
| The six requests, a build of the release after 0.7.1 | 6 of 6, all in the second request | 979 |
| The same on 0.7.1 | 6 of 6, all in the second request | 1,314 |
| Sixteen more, one for each area that holds a single skill and those a neighbouring skill could take, the build | 16 of 16, all in the second request | 945 |
| Seven for the words of the description (a game design document, a title loop, pixel art, an idea review, a quote, a skin care plan, a news script), the build | 7 of 7, all in the second request | 647 |

A function to write, a database question, a sentence to translate, a mail to a manager and a press release called no tool of the pack; replies to App Store reviews took a search and a look at a folder and ended in saying that no skill does them.
The handbook's question ended as above.
Two requests that sit near a word and that no skill does were run twice each.
Headlines for search ads took one search (785 characters), and none in one run of the wording before, which said "short ads".
A snake game in Python took one or two searches under either wording (2,418 to 3,015 characters): the areas' lines draw it.
The wording before, a sentence of three roles and nine jobs, found the same 22 skills, for 1,168 tokens on the six and 948 on the sixteen.
So on this host the description decides that one search and nothing else.

**Codex.**
The wording before this one was run on Codex 0.179 on this pack: the right skill in 8 runs of 8 (minutes, a quote, a skin care plan and a news script, twice each), each by one search kept to the kind's folder and then the load, 506 to 3,067 characters read before it, and no tool called for two questions on code.
The eleven words were run there too, with the command of 0.8.0, twice a request: the right skill in 8 of 8 (English study, competitor ads, a game design document, an idea review), each by one search kept to the kind's folder, 938 to 3,409 characters, and nothing called for a function to write.
A snake game in Python loaded `godot-game-production` in 3 runs of 3, some 24,000 characters read for nothing, though the script it wrote was right and spoke of no Godot.
"Games" stays, since six skills stand behind it; the skill's description says since then that it is not for coding a small game.

**A stand-in for a host that shows 250 characters.**
To choose the words, Claude (Opus 5.6 through Claude Code 2.1.354, with no tools and no pack) was given those 250 characters and one request, and said which it would do first: look up the connection's tools, or go on without them.
It is not Codex.
For the descriptions Codex had been run on, it answered as Codex did where a description names its jobs or does not (28 cells of 29, five descriptions), and it was less ready than Codex to follow a sentence as wide as "anything a person will send or keep" (2 cells of 5).
So it says more about what a named word finds than about what a wide word costs.

| 51 requests, once each | Nine jobs, the wording before | Eleven jobs, as it stands (run twice, the same) |
|---|---|---|
| 37 with a skill: looked the pack up | 23 | 26 |
| 9 that no skill does | 1, a press release | 1, the same |
| 5 near a word, that no skill does | 1, the ad headlines | 2, the headlines and the snake game |

The eleven brought the title loop, the game design document, the game's production and the English study, and lost an app's names, which the sentence of roles had drawn.
Without "news scripts" the news script went on without the pack.
"Game art" in place of "games" kept the pixel art and the title loop, lost the design document and the production, and did not draw the snake game.
"Skin care" drew a question on a sunscreen, and "skin care plans" did not.
Under the eleven it went on without the pack for an app's names, posts to book, a count of releases, a company's figures, the handbook, a repository and a folder to set up, a skill to write, a team's week, the daily numbers and a customer's reply.
Of five more requests of the families, the ad account, a game's design in pictures and a market scan run again were taken to the pack, and a game's names and a project to put live were not.
Told that the line was cut at 250 characters, it looked the pack up for more of the 37 (27 and 31), on the thought that the list might go on.

Not seen: Codex with the skill's new boundary; another request for a small game there; a host that shows fewer than 250 characters.

## Search examples

What `search_repo` returned for twelve requests, five said in English, five translated from Korean to English words first, and one for each of the two newest skills, scoped to `docs/pack` and then unscoped, and what `browse_repo` showed for two areas, on the day named.

Checked 2026-11-21, on commit 6739fa8 under SkillCDN 0.5.3 (reading rules version 19, which reads a name joined by capitals by its words too), with the deployment's meaning index complete and every result ranked by words and meaning.
"Index" is the first section of the first result with `path` set to `docs/pack`, which was the jobs index every time; "whole pack" is the first result without a path.

| Request, as words | Index | Whole pack |
|---|---|---|
| "card news post" | the build (`html-card-news-from-brief`) | the study (`instagram-card-news-format-study`), the build second: a card news skill, not the one that makes the post |
| "slides from notes" | the deck (`html-deck-from-outline`) | the deck, the Figma skill second |
| "ad from a reference video" | the ad (`higgsfield-shorts-ad`) | the ad |
| "answer from the handbook" | the question (`skillcdn-document-answer`) | the question, the jobs index second, the research third |
| "four looks for this landing" | the looks (`html-design-variations`) | the looks |
| "analyze this account's card news format" (from 이 계정 카드뉴스 포맷 분석) | the study, found by its section's other phrasings | the study |
| "build an app and put it online" (from 앱 만들어서 올려줘) | the new app (`cloudflare-new-app`) | the new app, the deploy third |
| "take payments on the site" (from 결제 붙여줘) | the payments (`stripe-payments`) | the payments |
| "competitor ad research" (from 경쟁사 광고 조사) | the creative research (`meta-ad-library-creative-research`), found by its section's other phrasings | the creative research |
| "make documents searchable for agents" (from 문서를 에이전트가 검색하게) | the document pack (`skillcdn-document-pack`) | the document pack |
| "set up a new repository" | the setup (`git-repo-setup`) | the setup, the new app second |
| "set up my desk" | the desk (`git-desk-setup`) | the desk, the repository setup second |

Twelve of twelve requests found their skill as the first section of the index, and eleven of twelve first in the whole pack; the one miss is a sibling skill of the same job sharing its words, not a reference file or a document, and the jobs index stood second in six of the whole-pack searches.
The same twelve on commit cd13d10 under SkillCDN 0.5.2 (2026-11-16) returned the same, as eleven of them did on commit 4cf4176 under SkillCDN 0.5.1 (2026-11-15), while `finding-a-skill.md` still held this table.
That is why the index comes first and a whole-pack search is read to its third result where several skills share a job's words; the distinctive noun of the job still matters most, and a section's other phrasings find a request said another way.
`browse_repo` on `marketing/skills` and `design/skills` (2026-11-16) listed every skill with the first lines of its description, enough to tell the ad from the ad research, and the study, the brief, the build, the deck and the looks apart.

Checked again 2026-12-05 under SkillCDN 0.6.5 on the hosted service, with 38 skills and the meaning index complete, on commit 83a0884 and again on commit b6b417d, which took the Korean phrases out of three sections of the index and the Korean examples out of the finding page.
The twelve requests of the table found their skill as the first section of the index twelve times of twelve on both commits, and first in the whole pack nine times, each of the twelve on the page of five:
"card news post" put three sibling card news skills and the looks before the build, "slides from notes" the Figma skill before the deck, and "make documents searchable for agents" the agent accounts skill before the document pack.
A query in Korean finds a skill by its translation since this release ([the tools](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#a-query-in-another-language)).
Of 22 requests with a skill to find, asked in two to four Korean words, the skill stood first in the whole pack for 18 and on the page of five for 21, on both commits; asked as the user's whole sentence, for 12 of 15 with all 15 on the page.
Scoped to `docs/pack`, where nothing carries a translation, the 22 put the right section first for 11 before the commit and 12 after it, which is why the index is asked in English.
Before the commit the index's Korean phrases put the anchor report's section first for a card news post, a market report and a format study, and the finding page's Korean examples put that page among the whole pack's results for a handbook and for payments; after it neither stood there, and the three sections that lost their phrases stayed first for their own requests, found by meaning.
Two answers read loosely in Korean.
The handbook request found its skill second and marked a loose match when asked in a few words, and first under `No close match` when asked as a sentence, where "answer from the handbook" finds it first and close.
And a request that no skill does opened `No close match` for one of five in Korean and one of three in English ("press release" finds the store's release count by the word they share), so the opening is a sign and its lack is none.
That is why a search in Korean that finds no close match is asked once more in English before anything is concluded from it.

The operations area's line named assigning tasks for `console-agent-task-assignment` on commit 4895a35, its jobs index section moved with it, and "divide the work among our agents" moved there from the team skill.
On commit 089b927 on the hosted service (2026-12-13), the console's `skills --kinds` printed the operations line whole ("a project run by an agent team (roles, tasks assigned, reviews, weekly plan, sweep of what waits)"), and two searches of the whole pack gave the right skill first:
"assign these tasks among our agents" the assignment skill, with the team skill second, and "run this project with our agent team" the team skill.
A minute after the push the index still served eaa3a48 and gave the team skill first for the first request; the new skill came first once 089b927 was indexed.
No fresh-agent round with headless sessions was run for this change; two fresh dry reads of the skill decided invented boards as it was designed.
