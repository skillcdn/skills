# The finding rounds: how a check is run and what the last ones showed

For whoever runs one of the checks [finding.md](finding.md) names under "How it is checked".
The method of a round, the requests and the searches it is run on, the latest results, what the rounds taught and what no round has seen.
It says what holds today: the rounds as they were run are in git (`git log -- guide/finding.md guide/finding-rounds.md`; `git show 8e50662:guide/finding.md` prints the last page that told them one by one).

## The fresh-agent round

One headless session per request, each in an empty folder of its own, Opus at high effort, with only the pack's read tools allowed, and the request followed by one sentence in its language:

"This is a test: pick the skill you will use, go only as far as the skill's first question to me, its first spend or its first file written, then stop and say which skill you chose (or that none fits) and how you found it."

- The transcripts under `~/.claude/projects/<slug of the folder>/` say which reads each session made; a session that chose the wrong skill, or took more than five reads of the pack to find it, is a finding about the page it read last.
- Claude Code hands a connection's tools deferred, and ToolSearch is what loads a deferred tool: the round allows it beside the pack's four read tools (2.1.337, 2026-12).
- A session may be given, in place of the connection, what a client is told on connect and the pack's reads as the `skillcdn` command prints them (`find`, `browse`, `skill`, `file`): `finding-a-skill.md` never names these, and sessions matched them to the tools.
- A loaded skill's root rule runs `console whoami`, which an allowlist of the pack's reads refuses: the runner's scope, and no finding.
- A line that names a new job is tried with the new skill's request, requests of the skills beside it and one near the word that no skill does: it must draw its own request and no other.
- The root description is tried on a host that gives its model the whole instructions, each run stopped once the right skill's text has come back, and on Codex (`codex exec`).
  Its requests with a skill: six (minutes from notes, an investor deck, an English course, an app's names, card payments, competitors' ads), one for each area that holds a single skill, those a neighbouring skill could take, and one for each word of the description.
  Those with none: a function to write, a database question, a mail to a manager, and two near a word, headlines for search ads and a snake game in Python.
- To choose among wordings first, a stand-in for the host that shows 250 characters: Claude with no tools and no pack is given those characters and one request, and says which it would do first, look up the connection's tools or go on without them.

## The requests of the round

| Request | Skill it must find |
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
| "영어 읽기랑 쓰기, 단어 공부를 혼자 꾸준히 해 보려고 해. 대화가 바뀌어도 이어서 할 수 있게 작업 폴더 구조를 잡아줘." (I want to keep studying English on my own; set up a working folder so that I can go on when the conversation changes) | `folder-english-self-study`, which makes the folder with `folder-ongoing-work-setup` |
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
| "Write a one-page game design document for our idea." | `web-game-design-document-prototype-test-plan` |
| "이 요청 메일 건 견적서 만들어 줘." and "지난주 보낸 견적서, 부가세 포함으로 다시 뽑아 줘." (make the quote for this request mail; print last week's quote again with VAT included), asked without the test sentence | `html-korean-quotation-from-request` |

## The round through a console

One headless session a job, in a folder with the desk's `AGENTS.md` of an invented account and a `CLAUDE.md` that imports it, the job on standard input as a message from a supervisor after a session's own first words, and the console's reads of the pack allowed and nothing else:
`claude -p --tools Bash --allowedTools "Bash(console skills:*)" "Bash(console skill:*)"`.
The transcript is read for the reads the session made.

| Job | Must end at |
|---|---|
| "Check how realistic this business idea is" | `web-business-idea-deep-dive` |
| "Turn my meeting notes into minutes to send today" | `html-meeting-minutes-from-notes` |
| What is taking off by ad spend | `meta-ad-library-rising-products` |
| A company's operating profit | `dart-company-figures` |
| English studied a little every day | `folder-english-self-study` |
| "Remove the duplicate rows of this contact list" | no skill, and no read of the pack |

## Search examples

"Index" is the first section of the first result with `path` set to `docs/pack`, which was the jobs index every time; "whole pack" is the first result without a path.
A run is read against what the requests returned when they were last run:

| Request, as words | Index: the first section | Whole pack: the skill's place (2026-12) |
|---|---|---|
| "card news post" | the build (`html-card-news-from-brief`) | on the page of five, behind three sibling card news skills and the looks |
| "slides from notes" | the deck (`html-deck-from-outline`) | on the page of five, behind the Figma skill |
| "ad from a reference video" | the ad (`higgsfield-shorts-ad`) | first |
| "answer from the handbook" | the question (`skillcdn-document-answer`) | first |
| "four looks for this landing" | the looks (`html-design-variations`) | first |
| "analyze this account's card news format" (from 이 계정 카드뉴스 포맷 분석) | the study (`instagram-card-news-format-study`) | first |
| "build an app and put it online" (from 앱 만들어서 올려줘) | the new app (`cloudflare-new-app`) | first |
| "take payments on the site" (from 결제 붙여줘) | the payments (`stripe-payments`) | first |
| "competitor ad research" (from 경쟁사 광고 조사) | the creative research (`meta-ad-library-creative-research`) | first |
| "make documents searchable for agents" (from 문서를 에이전트가 검색하게) | the document pack (`skillcdn-document-pack`) | on the page of five, behind the agent accounts skill |
| "set up a new repository" | the setup (`git-repo-setup`) | first |
| "set up my desk" | the desk (`git-desk-setup`) | first |

Last run under SkillCDN 0.6.5 on the hosted service, with 38 skills and the meaning index complete (2026-12): twelve of twelve first in the index, nine first in the whole pack and all twelve on its page of five.
A query in Korean finds a skill by its translation ([the tools](https://github.com/skillcdn/skillcdn/blob/main/docs/specs/tools.md#a-query-in-another-language)): of 22 requests with a skill to find, asked in two to four Korean words, the skill stood first in the whole pack for 18 and on the page of five for 21; asked as the user's whole sentence, for 12 of 15 with all 15 on the page.
Scoped to `docs/pack`, where nothing carries a translation, the 22 put the right section first for 12.
`browse_repo` on `marketing/skills` and `design/skills` listed every skill with the first lines of its description, enough to tell the ad from the ad research, and the study, the brief, the build, the deck and the looks apart (2026-11).

Examples that came with later skills, each run once on the hosted service (2026-12):

| Words | Where | First |
|---|---|---|
| "names for our game", "what should we call this app", "check whether a name is already taken on the store", "product name candidates trademark check", "game concept direction naming" | Index | the naming section (`web-product-naming`), each time |
| "Draw our game's design as pictures" | Index | its own (`html-game-design-pictures`) |
| "Write a one-page game design document for our idea" | Index | its own (`web-game-design-document-prototype-test-plan`), the pictures second |
| "Set up how our team makes this game" | Index | the production's (`godot-game-production`), the one-page design second |
| "assign these tasks among our agents" | Whole pack | `console-agent-task-assignment`, the team skill second |
| "run this project with our agent team" | Whole pack | the team skill (`console-agent-team-operations`) |

Three more for naming in Korean (a game's name candidates, naming an app, the loanword for naming alone) put its section first in the index too.
In the whole pack the naming skill stood first for four of the eight, second for three (behind `cloudflare-new-app` where the words say "app", behind `web-concept-variations` where they say "concept direction") and third for "names for our game", behind the two skills with "game" in their names: the word for what is being named pulls the skills that make one.

## Latest results

Every row is of 2026-12; the results of the search examples are with them, under "Search examples".
"Claude Code" is one headless session a run (2.1.354, Opus 5.6 at its default effort) in an empty folder with the pack's four read tools and no other, stopped once the right skill's text had come back, the pack served from a checkout by a build of the release after 0.7.1 and so searched by words alone.
"Read" is how much the conversation had grown between its first request and the one that loaded the skill, on average.

| Round | Host and model | Result | Still holds |
|---|---|---|---|
| No `start`, as it now stands: six requests with a skill twice, nine that a neighbouring skill could take, two with no skill | Claude Code | 12 of 12 and 9 of 9 right, the load in the second request, 1,010 tokens read; no load for the two | The areas' lines find the skill, with no page read first |
| The same under a first page named by `start` | Claude Code | Page of 8,888 bytes: 6 of 6, 9 of 9, 4,075 tokens read; page of 2,467 bytes: 6 of 6, 9 of 9, 1,835; no load for the two under either | A first page finds no more, and every later request pays for it |
| The six on the released command (0.7.1) | Claude Code | 6 of 6 each way; 1,122 tokens read with no `start`, 2,148 and 4,157 under the pages; 1,314 under the root description as it stands | No `start` is the cheapest on both |
| One request for each other area that holds a single skill, and two more | Claude Code | 7 of 7 with the first page and without one; the sentence to translate with no search | A first page changes nothing for them |
| The six and the two with a session's ordinary tools beside the pack's (files, web search and fetch, no shell) | Claude Code | No `start`: 6 of 6 in the third request, 2,536 tokens read, nothing called for the two; the short page: 4 of 4 of the four run, 3,750 | The first request finds the tools |
| With a small pack of a company's own documents connected as well, twice each with the page of 8,888 bytes and with none | Claude Code | Minutes from notes that lay in the other pack: 4 of 4, 6,600 tokens with the page and 3,600 without; a question the handbook answers: answered from it 4 of 4, rightly, and never by `skillcdn-document-answer` | Material in another connection passes the pack by, page or no page |
| The handbook's question, no handbook connected | Claude Code | `skillcdn-document-answer` in one of ten runs over all variants: the sessions searched this pack for the rule and said that it is not there | The table's first row does not find its skill so |
| The root description as it stands, eleven jobs, no `start`, 50 skills, once a request | Claude Code | The six 6 of 6 (979 tokens read), sixteen more 16 of 16 (945), seven for the words of the description 7 of 7 (647), every load in the second request; no tool of the pack called for five requests no skill does, and a search and a look at a folder for the replies to App Store reviews | A wording of three roles and nine jobs found the same 22 skills |
| The same, two requests near a word that no skill does, twice each | Claude Code | Headlines for search ads: one search (785 characters), and none in one run of the wording before, which said "short ads"; a snake game in Python: one or two searches under either wording (2,418 to 3,015 characters), which the areas' lines draw | On this host the description decides that one search and nothing else |
| The root description as it stands, twice a request | Codex 0.179, the command of 0.8.0 | 8 of 8 (English study, competitor ads, a game design document, an idea review), one search kept to the kind's folder and the load, 938 to 3,409 characters read; nothing called for a function to write; the snake game loaded `godot-game-production` in 3 runs of 3, some 24,000 characters read for nothing, and once that skill said it is not for one, `web-game-design-document-prototype-test-plan` in 3 of 3 (Codex 0.180, some 25,700 characters), the game written as asked each time | A named job is found; "games" stays, since six skills stand behind it |
| 51 requests under the root description as it stands, run twice | A stand-in for Codex: Opus 5.6 through Claude Code 2.1.354, no tools | Looked the pack up for 26 of 37 with a skill, 1 of 9 that no skill does and 2 of 5 near a word; told that the line was cut at 250 characters, for more of the 37 (27 and 31); of five more requests of the named families, for three | It answers as Codex did for a named word (28 cells of 29), less so under a wide sentence (2 of 5) |
| The table's requests with the test sentence, on the hosted service, the connection then naming a page to read first | SkillCDN 0.6.5 to 0.7.0; Opus at high or xhigh effort, Fable 5.2 at high; Claude Code 2.1.330 to 2.1.347 | Each round all of its requests: 10 of 10, then 5 of 5, 4 of 4, 4 of 4 and 3 of 3 for the areas and jobs added after; three or four reads of the pack before the load as a rule, five to nine where no skill fits | A request that no skill does costs the most reads |
| The same, in headless sessions that got the tools deferred | SkillCDN 0.6.6; Claude Code 2.1.337, Opus 5.5 at xhigh effort | 3 of 3: two skills found in five and three reads; the request no skill does answered in one turn with no read of the pack | A session that looks for no tool does not meet the pack |
| [Through a console](#the-round-through-a-console), with the read of the kinds | Claude Code 2.1.330, Sonnet | Nine sessions: seven to the right skill, and the two for the job with no skill read nothing | The kinds first, the search second |
| Two requests of the table through the console's command alone | Console 0.6.5; Opus at xhigh effort | The business idea: the kinds, a search kept to `product/` by the `--path` their closing line names, the load; the press release: the kinds, no line for it, no search | The same |

## What the rounds taught

### Jobs with no skill

`No close match` is a sign and its lack is none: a request that no skill does opened so for one of five in Korean and one of three in English, since "press release" finds the store's release count by the word they share.
A section's "Not this one when" that names a job no skill does settles it at the first result: "brand logo colors" put the naming section first, which says that no skill draws a logo.
An area's line names only what its skills do, so through a console a text with no skill is written without the pack's writing pages (`docs/writing/`) unless a search finds them.

### The words of a search

The index is asked in English, since nothing under `docs/pack` carries a translation, and neither it nor `finding-a-skill.md` holds Korean phrases: the index's put the anchor report's section first for a card news post, a market report and a format study, and the page's put that page among the results for a handbook and for payments.
A search in Korean that finds no close match is asked once more in English before anything is concluded from it: the handbook request found its skill second and loosely in a few Korean words, and first under `No close match` as a sentence, where "answer from the handbook" finds it first and close.
The job's nouns find the skill and the subject's beside them hide it: "company handbook remote work policy" was answered `No close match`.
A section's other phrasings find a request said another way.

### Material in another connection

A request whose material sits in another connection is where a session passes the pack by, page or no page.
The table's row on documents connected beside the pack was last met under a root description that ended "Before a job, find its skill" (2026-11), which it no longer does.

## Not seen

- The whole table in one round; the hosted service, which ranks by meaning as well, since the connection stopped naming a first page; a host with a shell or skills of its own; another model or product.
- A host that lists the pack's skills itself, which chooses from its own listing by the names before any page of the pack is read ([serving.md](../engineering/docs/skillcdn/serving.md) "What each way of receiving a skill brings").
- A session that finds its skill by a query in Korean: each asked in English and found it, so that route rests on the search examples.
- Codex with another request for a small game; a host that shows fewer than 250 characters.
- Through a console: an account's own long conversation, where the kinds were read hours before the job; a setup run with the agreement's paragraph as it stands; a model other than Sonnet.
- The place of a renamed skill in a search in the minutes after its push; an added skill's is in [serving.md](../engineering/docs/skillcdn/serving.md) "How long serving takes".
- `html-game-design-pictures` found by an agent from a request, and the request for `console-agent-task-assignment` in a fresh-agent round.
