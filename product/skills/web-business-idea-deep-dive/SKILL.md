---
name: web-business-idea-deep-dive
description: "Reviews one business idea in depth before anything is built, in one document: who buys and pays, the market, who already sells it, supply, the legal risks, a verdict and a pilot plan. Use when a user says \"look into this idea properly\", \"research the law, the supply, the market and the competitors for this\", \"can we do this business\", or picks one market from web-market-entry-signals, which finds the markets worth entering. Company figures come from dart-company-figures, competitors' ads from meta-ad-library-creative-research, a store's releases from web-store-release-count. Says what is sold to whom, how big the market is and when in the year it buys, the company behind each competitor with its revenue, ads, price bands and when it came in, where its material can come from, a design that avoids each legal risk, the verdict on the idea as given and on a changed form, and the questions for a lawyer. Reads public sources in parallel branches. Research, not legal advice. Nothing is spent."
license: MIT
compatibility: Needs a web search tool and a way to read a page in full (a fetch tool, a driven browser, or a shell with curl). Optional, a tool that starts agents side by side for the branches, and what the three skills it calls need (a browser for the ad library, the DART website, a shell that reaches a store). Any agent with the first two can run it.
metadata:
  author: skillcdn
  version: "1.7"
  tools: web
skillcdn:
  include:
    - /docs/market-research/evidence-grades.md
  translations:
    ko:
      title: 사업 아이디어 하나의 사업성 심층 검토
      description: 만들기 전에 사업 아이디어(사업 아이템) 하나를 깊게 검토해 문서 한 편으로 냅니다. 무엇을 누구에게 팔고 누가 돈을 내는지, 시장이 얼마나 크고 한 해 가운데 언제 사는지, 이미 파는 곳은 어디인지(운영사, 매출, 광고, 가격대, 진입 시점), 상품에 드는 자료를 어디서 구할 수 있는지, 법 위험과 각각을 피하는 설계, 원래 형태와 고친 형태의 판정, 시범 계획, 변호사에게 물을 질문을 담습니다. "이 아이템 제대로 조사해 줘", "법, 재료 확보, 시장, 경쟁자까지 종합적으로 봐 줘", "이 사업 해도 되는지 봐 줘"라고 하거나 web-market-entry-signals의 결과에서 시장 하나를 골랐을 때 쓰세요. 들어갈 시장을 찾는 일은 web-market-entry-signals입니다. 회사 숫자는 dart-company-figures, 경쟁사 광고는 meta-ad-library-creative-research, 상점의 출시 수는 web-store-release-count가 맡습니다. 공개 자료를 갈래별로 나눠 읽습니다. 법 부분은 조사이며 법률 자문이 아닙니다. 비용은 들지 않습니다.
---
# One business idea, reviewed in depth

An idea in one line goes in (what is sold, to whom, at about what price), in the user's words or as a row of a gates table; a review document comes out, opening with the decision, its parts as phase 4 lists them.
Four branches read public sources into notes of facts, and the review is written from them.
The idea is judged twice, as given and in a changed form, because an idea stopped as given often works with a narrower scope, another source of material or another way of selling.

## How the user is involved

- **Questions:** only what the request leaves open, in one message: "What is the idea in one line: what is sold, to whom, and at about what price?", and "From which country do you sell, and where are most of the buyers?" where nothing points to one (Inputs), even after a go-ahead.
- **Checkpoints:** the idea as given with the research plan, before any search; the review, read cold first, in plain words, with what the user decides.
  A store's count adds its terms stop and a load past its cap.
- **Go-ahead:** the first checkpoint is stated and not waited on.
  The review still lists what the user decides.
- **Changes mid-run:** a changed idea line re-enters at phase 2, for every branch.
  A changed country redoes the law branch from the start and reads prices, sizes and the store's storefront again in that market.
  A question after the review that asks more of one branch re-enters at it, then at phase 4, whole ([verdict.md](references/verdict.md) "After a section changed").

## Requirements

| What | Used for |
|---|---|
| A web search tool | Every branch. Recognize it by its action: a query in, titles and links out. |
| A way to read a page in full: a fetch tool, a browser the agent drives, or a shell with curl | The statute, the terms of service, the statistics table, the price page. [reading-pages.md](/docs/browser/reading-pages.md) says which tool reads what; a site the host cannot reach is met by [walls.md](/docs/browser/walls.md). |
| A file tool | The notes and the review; without one, the review goes in the reply, the notes summarized under it. |
| Optional: a tool that starts agents | The four branches side by side and the review's cold reader, as [fresh-agents.md](/engineering/docs/skillcdn/fresh-agents.md) "A subagent" says. Without it, one branch after another, and the session reads the decision alone. |

Check the first two before the first message; without either, stop and say what to add.
The three skills it calls check their own tools.

Links that start with `/` are files of the pack this skill is from: a copy of this directory, a plugin or a mount below the root that lacks one reads it through the pack's connection (`https://skillcdn.ai/gh/skillcdn/skills`) or at `github.com/skillcdn/skills`.

The area's rules take this form here: what was observed stands in the notes and the sections with its grade and its address, the verdict is the inference, naming the sections it rests on, and the sizing's assumptions and all not verified are listed in the review.

## Inputs

| Input | Source |
|---|---|
| The idea | The request, or the row the user picked from the gates table (`report.md`) of [web-market-entry-signals](/product/skills/web-market-entry-signals/SKILL.md): its theme, country and the addresses under its evidence start the notes. A row is a theme, not an offer: the line is proposed from it (the customer its note names, the price band under its evidence) and said to be the run's at the first checkpoint. An entry picked from a report of [meta-ad-library-rising-products](/product/skills/meta-ad-library-rising-products/SKILL.md) is taken the same way, its sellers the competition note's first names. A table with no pick: ask which row. No idea and no table: the question above. |
| Country | The request, the picked row, or the user's company as the session knows it; else the one country whose main language the request is in (English points to none: asked). A seller in one country selling mostly to buyers in others names both, its own and the buyers' main ones, two at most: the first two the user names, else the two with the most buyers by a cited source; the rest listed in the review as not researched. Stated at the first checkpoint. |
| What the user rules out | Optional, the user's own: a business they already run, a form that failed them before. It narrows the changed form and is written nowhere but as "ruled out by the user". |
| Everything else | Derived and shown at the first checkpoint: who pays when it is not who uses, the material the product is made from, the store it sells in, if any (the one named, else its kind's largest by sales in the buyers' main countries, an assumption said so, and one alone where it would sell in several), with the category in the user's words and an assumed storefront, which the count's plan fixes, the branches and their budgets, today's date from the system, and the idea's folder: `<YYYY-MM-DD>-<idea>/`, the idea in a few hyphenated words, inside the market folder of [watch-record.md](/docs/market-research/watch-record.md). |

## Workflow

Each phase produces a named result in the idea's folder.
The reference a phase names is read before it.

### Phase 1: Intake

Produces **the idea as given**: one line (what is sold, to whom, at what price), who pays, the kinds of material the product is made from, the country, the store and the date.
Split the host's search allowance between the branches, or, where the host states none, set fifteen a branch and twenty for the law with ten more for each further country, and say each branch's share, with the store's count and its pages ([branch-note.md](references/branch-note.md) "Budgets"), before any search.

Checkpoint: the line, who pays, the material, the country, the store, its category, storefronts and count's cap, the four branches with their budgets, and "OK, or change the line".

### Phase 2: Branches

Produces **four notes**, `notes/<branch>.md`, by [branch-note.md](references/branch-note.md).
One agent a branch where the host starts them side by side; else the session works the branches in turn, by the same pages.
Where the idea sells in a store, the session counts it first with [web-store-release-count](/product/skills/web-store-release-count/SKILL.md) ([store-sizing.md](references/store-sizing.md) "The count"): `law` and `supply` start meanwhile, `market` and `competition` once its snapshots are written.

| Branch | Finds | By |
|---|---|---|
| `competition` | Who sells the same result to the same payer, the company behind each, its price bands, when it came in | [competitors.md](references/competitors.md) |
| `market` | How many could buy, what they spend today, when in the year they buy | [sizing.md](references/sizing.md), with store-sizing.md where the idea sells in a store, and the sources of [sources.md](/docs/market-research/sources.md) |
| `supply` | Every route to the material, what each yields, costs and risks | [supply.md](references/supply.md) |
| `law` | The laws the idea meets, by article or case, and a design that avoids each risk | [legal-table.md](references/legal-table.md) |

### Phase 3: Sections

Produces the review's four **sections**, each from its note and checked against "Verdicts" before the next.

1. **Competition.**
   From the session, in the idea's folder: [dart-company-figures](/product/skills/dart-company-figures/SKILL.md) for each Korean operator, and [meta-ad-library-creative-research](/marketing/skills/meta-ad-library-creative-research/SKILL.md) once for those that sell through ads, as [competitors.md](references/competitors.md) "Revenue" and "Ads" say.
2. **Market.**
   The assumptions table, three sizes kept apart, the calendar.
   Figures are written by [facts.md](/docs/writing/facts.md).
3. **Supply.**
   The routes table and the combination that reaches what a pilot needs, each route's legal standing the law note's row it points at.
4. **Law.**
   The head, the risk table, the design principles, the questions for a lawyer.

### Phase 4: Verdict

Produces **`review.md`**, in the user's language and the shape of [review.example.md](assets/review.example.md): the four sections, then, as [verdict.md](references/verdict.md) says,

- **The idea as given:** holds, or is stopped, reason by reason, each naming its section.
- **A changed form**, judged by the same four sections, or "none", with why.
- **Where to win and what to avoid**, from the competitors' observed gaps.
- **The offer** against each of the buyer's other ways, doing it themselves included, with what each costs them, and where the first week disappoints.
- **What one sale leaves**, the guesses it hangs on, each at twice, and the cash beside the full cost.
- **The first test**, which takes money or a signed word from strangers before anything is built or paid for, then **a pilot** of the form that holds, in stages measured by how the product is paid for, each with a stop line that can be read on its day.
- **For the user to decide**, then the sources and what was not verified.
- **The decision**, written last and placed first: one screen that carries the decision alone.

Then the cold read: a fresh agent is given the review and none of the research, and each of its findings is answered in the review (verdict.md "The cold read").

Checkpoint: the decision as the review opens with it, what the cold read found and what it changed, what the user decides, what was not verified, where the file is, the ad research's shortlist where one waits, and a count the store paused.
Phase 5 waits for the user's word.

### Phase 5: Deliver

The idea's folder holds `review.md` and `notes/`.
Where the market folder has a `watch.json`, change that theme's line, or add one with the status `watch`, as watch-record.md "The file" defines it: `name` (the changed form, unless the theme holds another country's gates:
then the name stays and the changed form opens `note`), `ai_role`, `doc` (the review's path), `note`, and a metric with its first observation for each figure worth measuring again.
No status is moved and no id renamed; `log.md` gets one dated line either way.
Say in one message what was made and that the review is internal: which of its numbers may appear in anything published is the user's to say.

## Verdicts

| Result | Accepted | Accepted with a change | Redone |
|---|---|---|---|
| A competitor | Its operator, with the page that names it | Operator not found: "operator unconfirmed" | A list of app or site names: fill operator, price band and entry date |
| The market's size | Base and spend from official statistics or a count of the store it sells in, every assumption a row | Spend is an estimate, or sales a proxy's multiple: its grade and a range | A share with no source multiplied in, or any share of the whole inside a store or where a few products take most sales: find its source, read entrants' outcomes, or take it out |
| A legal risk | The article, the case or the platform's clause, at its source's address | Commentary only: marked as commentary and turned into a question | "It is fine" with no basis: deleted |
| The verdict | Two forms, each sentence naming its section | No changed form: "none", with why | Stronger than its sections, or an inference without its counts: lowered, or the counts named |
| The offer | Every other way of the buyer's with its cost, the cheaper ones said to be | A cost that is an estimate: said so | Set only beside competitors' prices, or no first week: the buyer's other ways read, the disappointment written |
| The test and the pilot's lines | Money or a signed word from strangers, each line a number read on its day | A blank line: its stage waits for the user | First customers neither tested nor called a hope, a line its date cannot read or no result could cross: rewritten |
| The decision | One screen that a reader of nothing else can decide from | | Longer, or holding what no section carries: cut |

## Hard rules

1. The law section begins by saying it is research and not legal advice.
   A statute or a case is cited by its source's address, commentary is marked as commentary, and what is unsure or disputed becomes a question for a lawyer, never a conclusion.
2. Every figure carries its grade and its address, and is used only when its sentence was read on its page.
3. A price is a band from the cheapest to the dearest of a kind of product.
   One value, or a ratio of two single values, is not a finding.
4. A competitor is described by what was observed: its prices, its scope, when it came in, the evidence of a gap.
   No sentence passes judgment on a company.
5. The verdict comes in two forms, as given and changed, and says nothing its sections do not carry; an inference says it is one and names the counts it rests on.
6. The price is argued against what the buyer would do instead, each way with its cost to them, and a cheaper way is said to be cheaper.
7. Only money or a signed word from people with no tie to the seller counts as a first customer; friends and related parties are practice.
8. The review goes to the user only after a reader who saw none of the research has read it, or says that none did.

## Terminology

| Term | Meaning |
|---|---|
| Idea as given | The user's idea in one line, before any change. |
| Changed form | The idea with its scope, its material's source or its way of selling changed so that what stopped it no longer does. |
| Branch, note | One of the four lines of research, and the file of facts and sources it writes. |
| Operator | The company behind a service, as its terms or its business details name it. |
| Material | What the product is made from: documents, data, images, people's work. |
| Route | One way to obtain the material. |
