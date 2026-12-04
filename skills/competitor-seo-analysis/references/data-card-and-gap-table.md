# Data card, gap scoring and projections

Templates and rules for `competitor-seo-analysis`. Load this when building the data cards (step 3), scoring the gap table (step 9) or when the user asks for forward numbers.

## The data card

One column per domain, yours first. Fill every cell from a tool pulled in this run, or write "not returned".

| Metric | You | Comp 1 | Comp 2 | Comp 3 | Source |
|---|---|---|---|---|---|
| Authority score / Domain Rating | | | | | |
| Est. organic traffic (monthly) | | | | | |
| Est. traffic value | | | | | |
| Organic keywords (total) | | | | | |
| Keywords in top 10 | | | | | |
| Referring domains | | | | | app or Semrush/Ahrefs |
| Branded share of traffic | | | | | derived |
| Branded search volume | | | | | keyword overview on the brand name |
| Top 5 pages by traffic | | | | | |
| Main page types that rank | | | | | read from top pages |

Notes:
- **Branded share**: from the keyword pull, sum the traffic of keywords containing the brand name (and its variants), divide by the total traffic of the keywords pulled. With only the top 100 keywords it's an approximation: say so.
- **Top pages** usually explain the lead faster than any metric. Read them.
- Traffic and traffic value are modelled estimates. Use them to compare domains, never as a forecast of your own traffic.

## Head-to-head table (results-page overlap)

| Keyword | Volume | Your position | Their position | Winning page type | Features on the page | Likely reason they win |
|---|---|---|---|---|---|---|

"Likely reason" takes one of: page type (they have the type that wins, you don't), depth, links to the page, freshness, brand, results features (an AI Overview or a forum block takes the clicks). Write one, with the observation behind it.

## Gap matrix (content)

| Query | Comp 1 pos | Comp 2 pos | Comp 3 pos | Your pos | Volume | KD | Status |
|---|---|---|---|---|---|---|---|

Status:
- **Pure gap**: two or more competitors in the top 10, you not ranking in the top 100. Highest value.
- **Weak coverage**: you rank 11–50. Often the fastest wins: improve the existing page.
- **Shared**: you and they rank in the top 10. Defend, or leapfrog with a better page.

Then cluster: keywords one page can answer together (same intent, overlapping top results). Per cluster record the sample queries, total volume, average difficulty, the domains that own the results page today (named), whether an AI Overview shows, and the format that wins.

## Scoring the gap table

For each row, rate 1–3:
- **Fit**: does the search lead to something you sell, for your ICP? 3 = directly, 1 = loosely.
- **Winnability**: who owns the results page? 3 = peers you can match, 2 = bigger brands but beatable pages, 1 = the platform itself, marketplaces, or forum threads.
- **Effort**: 1 = one page or a fix in weeks, 2 = several pages or a new asset, 3 = a link campaign over quarters.

**Priority score** = volume at stake × Fit × Winnability ÷ Effort. Use it to order rows, then sanity-check the top five with judgement: a lower-scoring row tied to your sharpest differentiator can go first.

Effort guides (adjust to the team):
- Rewrite or expand an existing page: 1–2 weeks.
- New comparison, alternatives or use-case page: 2–4 weeks per page.
- New linkable asset (dataset, calculator, template library): 1–2 months to build, a quarter to earn links.
- Closing a referring-domain gap of a few dozen quality domains: two quarters or more.

## The authority plan (when the links angle ran)

- State your referring domains against the set's median, and roughly how many quality domains separate you from the next competitor.
- Rank the domains that link to two or more competitors and not to you. For each: why they link (a list, a review, a data citation, a partner page) and which asset of yours (existing or planned) earns the same link.
- Name 1–3 asset types that the competitors' most-linked pages prove work in this niche.

## Projections (only when asked)

Every projection is a scenario, never a forecast.

1. Per cluster: total monthly volume.
2. Pick a realistic target position for your authority and apply a click-through rate: roughly 25–30% at position 1, 15% at 2, 10% at 3, 5–7% at 4–5, 2–4% at 6–10. Halve it when an AI Overview or heavy results features sit above the organic results.
3. Ramp: about 10% of the target in months 1–2, 40% by months 3–4, full from month 6, slower when your authority is well below the page owners.
4. Show conservative, base and upside as a range.

Sanity check: if the projected traffic for a set of clusters is higher than the estimated traffic a competitor already earns from them, the projection is wrong.

## Example (illustrative, fictional domains and round numbers)

A fictional project-management tool, `taskforge.example`, against two rivals:

| Gap | Size | Evidence | Effort / time | Move |
|---|---|---|---|---|
| No comparison pages for "<category> vs" searches | example: 9 keywords, about 4,000 searches a month | Comp 1 holds 6 of the 9 with /vs/ pages; we rank for none | 4 pages, about 6 weeks | Build /vs/ pages for the three rivals buyers name most, with pricing as of the check date |
| Weak coverage on "sprint planning template" cluster | example: we rank 14–22 on 5 keywords | Our page has no downloadable template; the top 3 all do | 1 page update, 2 weeks | Add a free template and a worked example to the existing page |
| Referring-domain gap | example: about 60 domains below the set median | 18 domains link to both rivals' annual survey | A data study, 1 quarter | Publish our own benchmark survey and pitch the 18 domains |

Skip example: "agile methodology" cluster, owned by a dominant vendor and encyclopedias; off our ICP of small engineering teams.
