# Inventory, decisions and cannibalisation

## Inventory columns

One row per URL. Metric columns come from the data; judgement columns are filled during analysis.

| Column | Source |
|---|---|
| URL | Tracked pages plus sitemap |
| Page type (article, guide, landing, product, category, utility) | URL pattern; confirm with the user |
| Main query | The query with the most clicks for the page (query-level Search Console) |
| Organic clicks, impressions (current and previous 90 days) | Search Console |
| CTR, average position | Search Console |
| Organic sessions, key events by name | GA4, Organic Search channel |
| Trend | Previous vs current window; timeseries shape (slide or cliff) |
| Referring domains | Ahrefs or Semrush; "unknown" when missing |
| Word count, last meaningful update | CMS or crawl; optional |
| Band (performing, decaying, dormant) | Triage |
| Cannibalisation cluster | Assigned in analysis |
| Decision | Keep, update, merge, redirect, delete |
| Target URL | For merge and redirect |
| Reason | One line, citing the row's numbers |
| Priority (1–5) | Judgement |
| Status | Backlog, in progress, shipped, verified |

Starting thresholds for "low", to adjust to the site's size: under 5 organic clicks a month; under 100 impressions a month; position worse than 30 for the main query; CTR under 1% when impressions exist; 0 referring domains (when known); last meaningful update over 24 months (when known); under 300 words for an article (when known). One low metric is not a verdict; failing most of them makes a page a redirect or delete candidate.

## The five decisions

- **Keep**: performs, matches its intent, needs nothing now. Also the default for pages under 3 months old and for cornerstone pages with strong rankings or links.
- **Update**: right topic, fixable underperformance: page-two rankings for valuable queries, decline over 6–12 months, stale facts, a weak title suppressing CTR, thin coverage. Hand it to `content-refresh` for depth.
- **Merge**: two or more pages split one intent and none ranks well, and the combined page would beat each. Fold the unique parts into the winner, redirect the others, update internal links.
- **Redirect**: no future as a page, but it has links, internal links or residual traffic. 301 to the closest topical match, or the parent hub if there is none. Never the homepage as a catch-all; search engines often treat that as a soft 404.
- **Delete**: no traffic, no rankings, no equity, no role. Return 410 (processed faster than 404 and clearly deliberate), remove it from the sitemap and remove internal links to it.

## Decision tree

```
Performing (band or protected)?
├── Yes → KEEP
└── No → On a topic the business still cares about?
         ├── Yes → The only page on that topic?
         │         ├── Yes → UPDATE
         │         └── No → MERGE into the strongest page on the topic
         └── No → Has equity (links, internal links, residual traffic)?
                  ├── Yes or unknown → REDIRECT to the closest match
                  └── No → DELETE (410)
```

## Cannibalisation

Signals: two or more URLs on one query and none in the top 5; one URL ranking, one not; a query whose ranking URL switches back and forth over weeks.

Resolutions:
1. **Merge**: same intent, heavy overlap, combined page stronger. Monitor 30–60 days.
2. **Differentiate**: genuinely different sub-intents that look alike ("project management software" and "project management software for agencies"). Rewrite titles, headings and introductions so each page owns its intent; use distinct anchors; link them to each other.
3. **Redirect**: one page clearly stronger, the other has nothing unique.
4. **Noindex the secondary**: the page must exist for users (a variant, a page sales needs) but shouldn't compete. Use `noindex, follow`, keep its self-canonical, and verify a week later.

Common patterns: an old and a new article on the same topic (merge into the older URL, which carries the links and age); a blog post and a landing page on one query (differentiate hard by intent, or retire one if they keep colliding); several "best X for Y" variants (hub takes the broad query, spokes take the variants, all linked); location variants (differentiate by place in title, heading and content).

Merge winner order: current ranking position, referring domains, URL quality (short, clean, descriptive), internal links pointing in, page age, then content quality as the tiebreaker. Never choose by publish date or by which page someone just wrote.

## Sequencing and verification

1. Redirects: mechanical, and they protect equity immediately.
2. Merges: combine before refreshing anything.
3. Updates: in priority order.
4. Deletes: only after every redirect and merge that depends on those URLs has shipped.

After each batch: redirects resolve in one hop (no chains or loops), deleted pages return the intended status, the sitemap reflects removals and canonical changes, internal links point at final URLs.

For each resolved cannibalisation cluster, watch 60 days: the winning URL's position should settle and improve, retired URLs drop out, and the cluster's total clicks and impressions should rise. If the winner hasn't improved by day 60, test a sample of old URLs, look for another page still competing for the query, and compare the winner honestly with the pages that rank above it.
