# Diagnosis layers

Five layers, worked in order. Stop when the evidence is enough. Each layer narrows where to look in the next.

## Layer 1: is the change real?

| Check | What it means |
|---|---|
| GA4 organic sessions and Search Console clicks move together (within about 20%) | The change is in search, not in tracking |
| GA4 fell, Search Console didn't | Tracking: tag removed, consent banner change, GA4 filter or channel rules. Not an SEO problem |
| Search Console fell, GA4 didn't | Check for a Search Console reporting change or a property/filter mix-up before anything else |
| Same dip in the same weeks last year | Seasonality |
| Comparison window includes a holiday, launch or campaign the other doesn't | Re-cut the windows to match |
| Impressions fell, clicks didn't | Often low-value impressions disappearing (deep positions, image results); low priority unless clicks follow |

If the change isn't real or is seasonal, say so and stop.

## Layer 2: where is it concentrated?

| Pattern | Likely causes |
|---|---|
| Everything dropped at once | Site-wide: robots.txt block, sitewide noindex, migration or routing fault, manual action, a broad algorithm update |
| One section or template | A template change (canonical, rendering, internal links), a topic-level quality issue, a section-specific update |
| A handful of pages | Page-level: an edit, a competitor, a results-page change, cannibalisation |
| Branded queries down | Brand demand fell (seasonality, PR, campaign ended) or brand results changed; not an SEO ranking problem |
| Non-branded down, branded steady | Ranking or results-page changes |
| One country down | Local update, hreflang fault, geo redirect, a local competitor |
| Mobile down, desktop steady | Mobile rendering, mobile usability, page experience regression |
| One search appearance down (images, video, rich results) | Lost eligibility: schema error, image indexing, a feature Google stopped showing |

## Layer 3: what happened on each page?

For the 5–10 pages that lost the most clicks, compare position, CTR and impressions across the two windows.

| Pattern | Cause | Next step |
|---|---|---|
| Position fell, results page looks the same | Competitors improved, or the page aged | Read the pages above you (`content-gap-vs-top-results`) |
| Position fell, a strong new domain appeared | Share taken by a competitor | Study what they publish; decide if you can match it |
| Position fell right after an edit | The edit broke something (content removed, title changed, links lost) | Compare the before and after versions |
| Position steady, CTR fell | A results-page feature took clicks (AI Overview, featured snippet, ads, video), or Google rewrote your title | Check the live results; `title-meta-rewriter`, `featured-snippet-optimizer` |
| Position steady, impressions fell | Demand fell | Check keyword volume trend; adjust expectations |
| Page no longer indexed | Technical: noindex, canonical, robots, redirect, soft 404 | Layer 4 |
| Two of your URLs swapping positions | Cannibalisation | `keyword-cannibalization-check` |
| Internal links to the page fell (navigation or hub change) | Less internal authority | Restore links |

## Layer 4: technical checks

Spot-check the affected URLs from outside and ask the user for what only they can see.

- robots.txt: nothing new blocked (compare with an archived copy if the history is unclear).
- No `noindex` in meta robots or `X-Robots-Tag` on affected pages.
- Canonicals point to the page itself or the intended URL, not to the homepage or a staging host.
- Redirects: one hop, permanent (301 or 308), no chains or loops; old URLs from a migration all redirect to the right new ones.
- Status codes: no new 404s, 410s or 5xx on affected URLs.
- Rendering: the main content and links are in the HTML crawlers receive, especially after a framework or theme change.
- Sitemap lists the affected URLs and is current.
- Hreflang (multilingual sites) is reciprocal and points to live URLs.
- Crawl stats in Search Console (user check): crawl requests and response times normal.
- Every deploy date checked against the drop start date.

| Symptom | Likely cause |
|---|---|
| Whole site falls within days of a deploy | robots.txt block, sitewide noindex, routing or rendering broke |
| Many 404s after a redesign | URL structure changed without redirects |
| 5xx errors in crawl stats | Server, hosting, CDN or firewall problems, including bots being blocked |
| Pages indexed as the wrong URL | Canonicals changed by a template |
| Countries swapping traffic | Hreflang broken |

## Layer 5: the outside world

Only after layers 1–4 don't explain it.

- **Algorithm updates:** compare the start date with the Google Search Status Dashboard. A drop that starts during a core update's rollout, with layers 1–4 clean, is likely quality-related: review content usefulness and trust signals (`eeat-audit`); recovery usually comes, if at all, with a later update.
- **Competitors:** did the pages above you change, or did a new domain arrive across many of your queries?
- **Vertical or demand shift:** did competitors lose too? If the whole category lost traffic (AI answers, falling interest), it isn't your site; reset targets.
- **Manual actions and security issues:** the user checks Search Console.
- **Links:** a large loss of referring domains around the start date (needs backlink data).

## The cause statement

```
<Site> lost <n>% of organic clicks starting <date>
because <cause>,
shown by <2–3 specific data points with sources>.
Recovery requires <actions>
and should take <timeline>, confidence <high / medium / low>.
```

Illustrative example (not real data): "Example.com lost about a third of organic clicks from <date> because a deploy the day before added a noindex tag to the blog template, shown by indexed blog pages falling from <n> to <n> in Search Console and URL Inspection reporting 'Excluded by noindex' on sampled posts. Recovery requires removing the tag and resubmitting the sitemap, and should take 2–6 weeks, confidence high."

## When the evidence splits

1. Name the top two explanations with the evidence for each.
2. Recommend the lowest-risk action that helps under both.
3. Name the data that would decide (a URL Inspection result, a query export, a crawl log, two more weeks of data after a fix).
4. Set a date to look again.

## Recovery expectations

| Cause | Typical recovery |
|---|---|
| Technical fault fixed (noindex, robots, redirects) | Days to weeks after recrawl; request indexing for key URLs |
| Page-level content or competitor loss | Weeks to months after a real improvement |
| Core update quality issue | Often not until a later core update, and only after real improvements |
| Results-page feature took clicks | May not recover; aim for the feature or change the KPI |
| Falling demand | No recovery to expect; reset the baseline |
