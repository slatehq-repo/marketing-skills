# Opportunity scoring

Score clusters, not single keywords. Two modes: a quick score for small lists, a weighted score for full projects.

## Quick score (under ~30 clusters)

Rate each cluster 1–5 on:
- **Opportunity:** volume, how many clicks the results page leaves for organic results (answer boxes and ads take some), and whether searchers are buyers.
- **Difficulty:** authority and depth of the pages that rank now, and how fresh they are.
- **Fit:** serves your audience, supports your positioning, links naturally to a product or pricing page.

Priority = Opportunity + Fit − Difficulty. Produce the top fifth first.

## Weighted score (full projects), 0–100

Normalise five inputs to 0–100, then weight them.

**1. Volume (20%)**, on a log scale because volume is skewed:

| Monthly volume | Score |
|---|---|
| 0–100 | 20 |
| 101–500 | 40 |
| 501–2,000 | 60 |
| 2,001–10,000 | 80 |
| 10,000+ | 100 |

**2. Business relevance (30%)**, how close the search is to money:

| Stage | Score | Example |
|---|---|---|
| Ready to buy | 100 | "[product] pricing", "buy [product]" |
| Comparing | 80 | "best [category] for [use case]", "[A] vs [B]" |
| Has the problem | 60 | "how to [solve the problem]" |
| Learning the topic | 40 | "[topic] guide", "what is [topic]" |
| Adjacent | 20 | Related topic, weak path to the product |
| Off topic | 0 | Drop it |

SaaS weights comparing highly; ecommerce weights ready-to-buy; publishers weight volume at every stage.

**3. Difficulty, inverted (15%)**

| KD | Score |
|---|---|
| 0–10 | 100 |
| 11–30 | 80 |
| 31–50 | 60 |
| 51–70 | 40 |
| 71–100 | 20 |

Override KD when the results page disagrees with it: big publishers, Reddit and Wikipedia in the top 5 make it harder than the number says; small blogs and forum threads make it easier.

**4. Intent match (20%)**, can you make the page type that wins?

| The top 10 is mostly | Article | Tool | Product page |
|---|---|---|---|
| Articles | 100 | 20 | 0 |
| Tools or calculators | 20 | 100 | 0 |
| Product pages | 0 | 0 | 100 |
| Marketplaces | 20 | 40 | 60 |
| Videos | 40 | 60 | 0 |
| A mix | 60 | 60 | 60 |

If you can't make the winning page type, drop the cluster whatever its total.

**5. Position potential (15%)**, realistic top-3 within six months:

| Where you rank now | Your authority vs the top 10 | Score |
|---|---|---|
| Top 3 | Any | Not a target: defend it |
| 4–10 | Equal or higher | 100 |
| 11–20 | Equal or higher | 80 |
| 11–20 | Lower | 60 |
| 21+ | Equal or higher | 50 |
| Not ranking | Higher | 60 |
| Not ranking | Equal | 40 |
| Not ranking | Lower | 20 |

**Score** = volume × 0.20 + relevance × 0.30 + difficulty × 0.15 + intent × 0.20 + position × 0.15

| Score | Band | When |
|---|---|---|
| 80–100 | Top priority | This quarter |
| 60–79 | Strong | Within six months |
| 40–59 | Watch | Review quarterly |
| Under 40 | Park | Review yearly |

Example: 1,800 a month (60), comparing (80), KD 25 with a beatable top 10 (80), articles win and you write articles (100), you sit at 14 with authority above the average (80). 12 + 24 + 12 + 20 + 12 = 80: top priority.

## Weights by goal

- **Quick wins:** volume 15%, relevance 25%, difficulty 25%, intent 20%, position 15%.
- **Strategic territory:** volume 25%, relevance 35%, difficulty 10%, intent 20%, position 10%.
- **Defending:** score only shared keywords (you and competitors both rank) and raise position to 25%, taking it from volume.

## Scoring mistakes

- Treating a low-volume estimate as exact.
- Believing KD without looking at the results page.
- Scoring before tagging intent.
- Scoring once: re-score each quarter, because results pages change.
- Keeping a high score with no path to revenue.
- Letting the formula decide. It informs the call; the goal makes it.
