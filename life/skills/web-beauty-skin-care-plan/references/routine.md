# The routine, the habits, the second look and the plan document

How the plan is put together once the ingredients are chosen: the routine's shape and the order things are started in, the habits that have evidence, when the same photos are taken again, and the document the person keeps.
Read before phase 4.
Sources at the end, checked 2026-12.

## The routine's shape

Three steps carry every routine: a gentle cleanser, a moisturizer, a sunscreen in the morning.
To these the plan adds at most two actives for the main concern, the better supported first, and no more than four steps at either end of the day.

| Time | Order |
|---|---|
| Morning | Rinse or cleanse; the morning active, where there is one (vitamin C, azelaic acid, niacinamide, benzoyl peroxide); moisturizer; sunscreen |
| Evening | Cleanse; the evening active (a retinoid, or an exfoliating acid on the nights without it); moisturizer |

A medicine is used as its label says where that differs from this shape (twice a day, or evenings first).

What the person already owns comes first.
Each product from the products photo or the list gets one word and a reason: keep, move (to another time of day, or apart from what it clashes with), or drop (a duplicate, an irritant for this skin, something with no support for this concern).
A product known only by its kind ("a toner") gets its word on a condition the person can read off its label: a sunscreen is kept if it says SPF 30 or more and broad spectrum in their country's way; on skin that is dry or reacts, a toner or an essence is dropped if its list holds an exfoliating acid, alcohol near the top or fragrance; a kind no such condition bears on (a moisturizer) is kept.
A product is added only where a step has none.
A routine that already holds the right things is told so, and the plan becomes its order and its patience.

## Starting

1. **Weeks 1 and 2:** the three steps alone, with what the plan drops taken out.
   Meanwhile the first active is tested: a coin-sized amount on the inner arm twice a day for seven to ten days (AAD, 2021).
2. **Then the first active.**
   A retinoid or an acid goes on every other night at its mildest strength and is built up slowly (AAD, 2021); the others daily.
   Mild stinging or flaking from a retinoid or an acid is expected and eases with moisturizer; redness, itching or swelling means that product stops, and on skin that marks dark so does stinging, which is not pushed through ([what-changes.md](what-changes.md)).
3. **The second active**, where the plan has one, waits until the first has had four to six weeks, the time the AAD gives an acne product to show something before another is added, and is left out where the first has done enough by then.
   No body gives an interval for other products; two weeks at the least is this page's choice, so that a reaction can be traced to one product.

## Habits

Pick at most three that bear on this person, from question 6 and the concern, and say each with its grade and the concern its evidence is for.
A habit they did not report is not lectured on: where they reported none, the plan holds sun protection, and for breakouts the line on picking, and no more.

| Habit | Grade | What the studies show |
|---|---|---|
| Sun | Strong | Daily sunscreen meant 24% less skin aging over four and a half years in a randomized trial (Hughes et al., 2013). The figure that the sun causes 80% of facial aging comes from one uncontrolled study and is not quoted |
| Smoking | Moderate | In twin pairs, the twin who smoked longer looked older, a five-year difference being visible, mostly in the middle and lower face (Guyuron et al., 2009; Okada et al., 2013) |
| Alcohol | Limited | A survey of 3,267 women linked heavy drinking with lines, puffiness under the eyes and lost volume (Goodman et al., 2019) |
| Sleep | Limited | Sixty women: the poor sleepers showed more signs of aging (Oyetakin-White et al., 2015); faces after a lost night were rated less healthy, by a small margin (Axelsson et al., 2010) |
| Food, for breakouts | Limited to moderate | A diet low in sugar and refined starch is the best supported, by small trials; dairy is linked in surveys alone, whey in self-reports (Meixiong et al., 2022; Juhl et al., 2018). No food is forbidden on this evidence |
| Stress | Limited | Acne worsened during examinations in 22 students (Chiu et al., 2003) |
| Picking and squeezing | Expert consensus | Worsens breakouts and leaves scars and dark marks (AAD, 2023) |
| Exercise | Limited | Sixteen weeks of training improved skin elasticity in a trial of 56 (Nishikori et al., 2023) |
| Washing | Limited | Twice a day and after sweating, with lukewarm water, by the AAD's advice; one small trial found no clear difference between once, twice and four times |
| City air | Limited | Traffic particles went with a fifth more pigment spots in older women (Vierkötter et al., 2010) |

No evidence was found for pillowcases or for the light of phone screens; neither enters a plan.

## When to look again

| Concern | A first sign | Photos again |
|---|---|---|
| `breakouts` | 4 to 6 weeks | At 6 and at 12 weeks |
| `spots` | 8 to 12 weeks | At 8 and at 12 weeks, then every three months, since melasma returns |
| `lines` | 12 to 24 weeks | At 12 and at 24 weeks |
| `dryness` | 2 to 4 weeks | At 4 weeks |
| `oil` | 4 to 6 weeks | At 6 and at 12 weeks |
| `eyes` | 4 to 12 weeks | At 8 to 12 weeks |
| `redness` | No trial figure was verified | At 4 weeks for a routine that was stripped back, else at 12 |
| `sagging` | None in the outline from a cream; the surface as under `lines` | At 12 weeks; after a procedure, once the swelling is gone and at the month its result is due |

The weeks count from the first change: the day the first active starts, which the plan sets, or the day of the plan where it has none.
A person who comes back before the date is looked at then, with what was not yet due said in a line.
The plan names the first of these as a date, and says what should look different by then and what it means if nothing does: the active is stepped up, changed for one that works another way, or the next thing on the list is a doctor's prescription; for sagging, that the outline was not expected to change and what a procedure would add.

## The plan document

One document, in the person's language, short enough to follow from a bathroom shelf.
A file in the session's folder where there is one, `skin-care/<YYYY-MM-DD>/plan.md` beside that day's photos; else a document the app keeps; else the message itself.
Sections with nothing to say are left out.
A second look writes a new dated folder and leaves the first as it is; where that day's folder exists already, the new one takes `-2`.

```markdown
# Skin care plan · <date>

For: <the concern, in their words>.
About you: <age band, skin type, tone answer, what applies of pregnancy, medicines, reactions; "not said" for what was skipped>. Prices and what is sold: <country>.

## See a doctor about
<only with a red flag: what, where, how soon>

## What the photos show
| Area | What shows | How sure |
What they cannot tell: <two or three items, each with what would settle it>
Photos: <date, the views, and the light and distance as far as they show or were said; saved at <path> where they were>

## Morning
| Step | What | Why, and how well supported |

## Evening
| Step | What | Why, and how well supported |

## Start in this order
<weeks 1 and 2; the first active; the second>

## Your products
| Product | Keep, move or drop | Why |

## Habits
<at most three, each with its grade>

## Procedures worth asking about
| Procedure | For | Evidence | Downtime | Lasts | What can go wrong | Price range, <place>, searched <date> |
<what does not work for this concern; what to tell the clinic about yourself; what to ask it>

## Look again on <date>
<the same photos, the same way; what should have changed>

## Sources
<each source named in the plan, with its year and link>
```

The table of what the photos show and the line on the photos are the record a second look compares against: a later session that has only this document can still say what changed.
With no photos, that section is headed as what the person described, its photo line is left out, and the day to look again asks how it feels and, for what a photo would settle, the base three.
On a second look that table gains two columns, the first reading with its date and the change, so that both stand side by side.

## Sources

- AAD, how to test skin care products, 2021, https://www.aad.org/public/everyday-care/skin-care-secrets/prevent-skin-problems/test-skin-care-products ; retinoid or retinol, 2021, https://www.aad.org/public/everyday-care/skin-care-secrets/anti-aging/retinoid-retinol ;
  acne that will not clear, 2023, https://www.aad.org/public/diseases/acne/diy/wont-clear ; face washing, https://www.aad.org/public/everyday-care/skin-care-basics/care/face-washing-101
- Hughes et al., Ann Intern Med, 2013, https://doi.org/10.7326/0003-4819-158-11-201306040-00002 ; Flament et al., 2013, https://pmc.ncbi.nlm.nih.gov/articles/PMC3790843
- Guyuron et al., Plast Reconstr Surg, 2009, https://pubmed.ncbi.nlm.nih.gov/19337100/ ; Okada et al., Plast Reconstr Surg, 2013, https://www.plasticsurgery.org/news/press-releases/face-it-twins-who-smoke-look-older-says-study-in-plastic-and-reconstructive-surgery
- Goodman et al., J Clin Aesthet Dermatol, 2019, https://pmc.ncbi.nlm.nih.gov/articles/PMC6715121
- Oyetakin-White et al., Clin Exp Dermatol, 2015, https://academic.oup.com/ced/article-abstract/40/1/17/6621145 ; Axelsson et al., BMJ, 2010, https://pmc.ncbi.nlm.nih.gov/articles/PMC3001961
- Meixiong et al., "Diet and acne: a systematic review", JAAD Int, 2022, https://pmc.ncbi.nlm.nih.gov/articles/PMC8971946/ ; Juhl et al., Nutrients, 2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC6115795
- Chiu, Chon and Kimball, Arch Dermatol, 2003, https://pubmed.ncbi.nlm.nih.gov/12873885/ ; Choi, Lew and Kimball, Pediatr Dermatol, 2006, https://pubmed.ncbi.nlm.nih.gov/17014635/
- Nishikori et al., Sci Rep, 2023, https://pmc.ncbi.nlm.nih.gov/articles/PMC10290068/ ; Vierkötter et al., J Invest Dermatol, 2010, https://pubmed.ncbi.nlm.nih.gov/20664556/
