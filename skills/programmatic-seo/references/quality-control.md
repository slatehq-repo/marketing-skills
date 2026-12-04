# Quality control at scale

Nobody can read 10,000 pages. Quality at scale comes from sampling, automated checks, a hard failure threshold, indexing gates and cohort tracking. Without them a set degrades quietly until a core update exposes it.

## Sample sizes

Sample at random, stratified across: sparse vs rich rows, old vs new pages, popular vs niche categories, and template versions.

| Pages in the set | Pages to read per cycle |
|---|---|
| Under 1,000 | 50 (or all, under 50) |
| 1,000–10,000 | 100 |
| 10,000–100,000 | 150 |
| Over 100,000 | 200 |

Cadence: every new batch, then monthly for sets that change often and quarterly for stable ones.

## Automated checks (every page)

| Check | Flag when |
|---|---|
| Headings | Not exactly one H1; H2s out of order or missing from the template set |
| Required fields | Any required field empty on a live page |
| Body length | Below the template's minimum (often 300–500 words for data pages); send back to draft or backfill |
| Duplication | Body text overlaps another page in the set by more than about 80%; typical cause: "A vs B" and "B vs A" both live without a canonical |
| Internal links | Fewer than 10 or more than 50 links in the body and link slots |
| Broken links | Any internal or outbound link returning 404 or 5xx |
| Structured data | Invalid, or missing the required properties for its type |
| Field population | Any optional field filled on fewer than half the pages: make it required, backfill it, or drop it |

## Manual review (sampled pages)

Read each sampled page as someone who just clicked it in search:
- Do the first 200 words answer the likely query, in language specific to this row?
- Compared with two siblings, is it different on substance?
- Is it as useful as the best page ranking for its query now?
- Are numbers sourced and dated? Would an AI engine have a clean, self-contained answer to quote?
- Does it still sound like the brand, not generic filler?

A page that fails any of these counts as a failure.

## The 5% threshold

If more than 5% of the sample fails manual review, stop generating new pages. Fix the template or the data, re-sample, and resume only when the new sample passes. "Ship the next batch and fix later" is how sets that look fine at launch get hit a year later.

If 30% or more fail, the program itself is wrong for that segment: prune back to the segments that pass and stop generating the rest.

## Indexing gates

- Before scaling past the pilot: at least half the pilot pages get impressions within four weeks.
- Before each larger batch: the previous batch is mostly indexed.
- Watch Search Console's page indexing report for "Crawled - currently not indexed" and "Discovered - currently not indexed": a growing count means the engine doesn't value the pages or can't reach them. Fix quality and internal links; publishing more makes it worse.

## Crawl and sitemaps (sets over about 10,000 pages)

- Split sitemaps by category or batch under a sitemap index; 50,000 URLs per file is the protocol limit, 10,000–25,000 is a practical size.
- `lastmod` reflects when the data changed, not when the page was regenerated.
- Pages that fail the required-field rule get no public URL; live pages that become thin get `noindex` and leave the sitemap.
- Decide canonicals at template time: one canonical for reversed pairs ("A vs B" / "B vs A") and for reordered filter phrasings.

## Cohort tracking

Track impressions, clicks, average position, AI citations and engagement by cohort: launch batch, template version, data-source version. A set can look healthy overall while one cohort decays. A gap between cohorts points to whatever changed between them.

## Refresh

- Volatile fields (prices, availability, ratings): daily to weekly, automated.
- Slow fields (statistics, classifications): quarterly.
- Static fields: never.
Template changes roll out cohort by cohort with 30 days of monitoring each, and a way to roll back.

## Pruning

- No impressions after 6 months: noindex, merge into a stronger page, or redirect.
- No traffic after 12 months: review for removal.
- Time-bound pages ("best X this year") retire earlier; stable reference pages get more patience.

A set of 4,000 pages that earn traffic is healthier than the same 4,000 plus 6,000 that never do.

## Symptoms and causes

| Symptom | Likely cause | Fix |
|---|---|---|
| Hubs rank, child pages don't | Children are weakly linked | Add sibling and hub links |
| Most pages not indexed | Thin or duplicate pages, or too many at once | Raise the required-field bar, noindex the weakest, slow the rollout |
| Pages look identical | Template doesn't surface varying fields, or the data can't differentiate | Move distinctive fields to the top; reconsider the set |
| Traffic but no conversions | The pattern's intent isn't a buying intent | Change the call to action or the pattern; more pages won't fix it |
| A template change needs thousands of manual edits | Pages were written once, not rendered from data | Regenerate from the Sheet; keep the data as the source of truth |
