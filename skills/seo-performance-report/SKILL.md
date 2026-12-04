---
name: seo-performance-report
description: "Reports organic search performance for a week or a month: site clicks, impressions, CTR and organic key events against a matched comparison period, branded and non-branded search apart, the pages and queries that gained and lost most with the reason each moved, tracked-keyword rank movement, known events laid over the trend, and three to five next steps, with Search Console, GA4 and rank-tracker numbers kept apart. Use when someone asks for an SEO report, monthly SEO performance, a Search Console report, an organic traffic update, rank movement this week, or how SEO is doing. Requires Slate (slatehq.com): Search Console, GA4 and Keyword Tracker data."
license: MIT
compatibility: "Needs Slate in the Slate app: site analytics (site-wide Search Console and GA4 totals, Search Console queries), Pages and Keyword Tracker. Through the Slate MCP server only per-page Search Console and GA4 data for tracked pages is available: no site totals, queries or rankings."
metadata:
  title: "SEO performance report"
  category: "Analytics and reporting"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Site analytics, Pages and Keyword Tracker in the Slate app; query_pages, create_artifact (Slate MCP) for tracked pages only"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/seo-performance-report"
  author: "Slate"
  version: "1.0.0"
---

# SEO performance report

Reports how organic search did over a week or a month in a form a team can act on: site totals against a matched period, branded and non-branded search apart, the pages and queries that moved most with the reason for each move (more impressions, a better position or a better CTR), how tracked keywords moved, and what to do next. Search Console clicks, GA4 sessions and rank-tracker positions measure different things; the report keeps them in separate columns and never adds page rows together to invent a site total.

> **Requires Slate.** This skill runs on Search Console, GA4 and keyword ranking data from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Search Console queries, site totals and Keyword Tracker rankings aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "SEO report", "monthly SEO performance", "Search Console report", "organic traffic update", "how is SEO doing", "rank movement this week", "SEO numbers for the client".
- A recurring weekly or monthly report, or a check 30 and 90 days after a batch of content or fixes went live.
- Not for finding why traffic dropped: use `traffic-drop-diagnosis`.
- Not for setting up which keywords to track: use `keyword-tracker-setup`.
- Not for the whole marketing week across channels: use `weekly-marketing-report`.
- Not for which pages drive signups and pipeline: use `content-roi-report`.

## What you need

Required:
- **The site** and its Search Console property and GA4 property.
- **The period**: weekly (last full week against the week before) or monthly (calendar month against the previous month and the same month last year). Default: monthly.

Ask for, or assume and state:
- **Brand terms**: the brand name, misspellings and product names, to split branded from non-branded queries. Brand Kit has them.
- **Key events that matter** (signup, demo request). Default: the key events the workspace syncs.
- **Known events in the period**: releases, migrations, content published, tracking changes.
- **Audience**: SEO team (full detail) or leadership (summary and table only).

## Data and tools

- **In Slate:** site analytics gives site-wide Search Console and GA4 totals against the previous period and the site's Search Console queries; Pages gives Search Console and GA4 per page, with sessions and key events split by channel (key events counted by the landing page of the session); Keyword Tracker gives each tracked keyword's position over time and its movement. Ask Cowork for each by window. Site-wide GA4 totals come for rolling windows (such as the last 30 days) and without a channel split: state the exact dates they cover.
- **With the Slate MCP server:** only tracked pages. `query_pages` with `view: "list"`, `date_range: {start, end}` (once per window), `sort: {field: "gsc.clicks", direction: "desc"}` and `filters.channel_group: ["Organic Search"]` for organic sessions and key events per landing page; `view: "timeseries"` with a `page_id` for one page's daily curve. No site totals, queries or rankings through MCP: label the report "tracked pages only" and never add page rows into a total.
- **Without Slate:** Search Console Performance exports by date (for totals), by query and by page; a GA4 landing-page report for the Organic Search channel with key events; a rank tracker export for the same dates.

## Procedure

1. **Fix matched windows.** Same length, same weekdays. Search Console runs 2–3 days behind, so end the window on the last complete day and say so. For year over year by week, go back 364 days so weekdays line up. Search Console keeps 16 months: older comparisons need a stored export.
2. **Take site totals from the property level.** Clicks, impressions, CTR and position from a date-level report, not by adding page or query rows: query tables leave out anonymised queries, and page tables count an impression for each of your URLs shown. Organic key events add up across landing pages (each key event has one), so their total is safe. Organic sessions come only from GA4's whole-property Organic Search channel; if all you have is page rows, leave organic sessions out rather than adding pages (one session can view several pages).
3. **Split branded and non-branded.** Queries containing brand terms against the rest. Note that anonymised queries can't be classified, so the two don't add up to the total. Non-branded is the number SEO work moves; branded follows brand demand.
4. **Explain each page mover.** Top 10 gainers and losers by click change, among pages with at least 100 clicks in either period (lower the floor for small sites and say so). For each, split clicks into impressions × CTR: impressions down at the same position means less demand or seasonality; position down means lost rankings; CTR down at the same position means the results page changed (an AI Overview, ads, a new snippet) or the title stopped working.
5. **List query movers.** Top non-branded gainers and losers, new queries with 50 or more impressions, and queries at positions 5–20 with 100 or more impressions (the quick-win pool).
6. **Report rank movement.** For tracked keywords: counts improved, declined, unchanged, newly ranking and lost; counts in the top 3 and top 10 against the previous period; keywords that moved 3 or more positions, with volume. Read moves of 1–2 positions as noise, 3–5 as worth watching, more than 5 or off page one as worth investigating. A tracker position (one location, one device, one day) is not Search Console's average position (an average over every impression): never compare the two directly.
7. **Lay known events over the trend.** Content published, site releases, confirmed Google updates, holidays, tracking changes. Write "coincided with" unless a page-level check ties the event to the move.
8. **Read average position with care.** It is weighted by impressions: a site that starts appearing for many new low-ranking queries can see average position worsen while clicks grow. Report position per query or per page, not as the headline.
9. **Decide the escalations.** Non-branded clicks down 20% or more against both the previous period and last year: hand off to `traffic-drop-diagnosis`. A key page that lost more than 5 positions on its main keyword: flag it with the page and the keyword.
10. **Write next steps.** Three to five, each tied to a page, query or keyword in the report.

## Output

```markdown
## SEO performance: <site>, <window> vs <comparison> (and <same period last year>)
Sources: Search Console <property>, GA4 <property>, rank tracker <location/device>. Data through <date>.

<3-sentence summary: non-branded clicks trend, biggest mover and why, the next step>

### Site totals
| Metric | This period | Previous | Change | Last year | Source |
(clicks, impressions, CTR, non-branded clicks, branded clicks, organic sessions, organic key events)

### Pages that moved
| Page | Clicks then → now | Impressions change | Position then → now | CTR change | Why it moved |

### Queries that moved (non-branded)
| Query | Clicks then → now | Position then → now | Note |

### Rankings
| Improved | Declined | New | Lost | Top 3 | Top 10 |
Notable moves: <keyword, from → to, volume, ranking page>

### Context
<events in the period, labelled coincided with / confirmed>

### Next steps
1. <action> (<page / query / keyword>), owner <...>
```

## Quality checks

- Windows are equal length, weekday-aligned and end on a complete day.
- Site totals come from property-level data; no page or query rows were added up.
- Search Console, GA4 and tracker numbers sit in separate, labelled columns.
- Every page mover has a reason (impressions, position or CTR), not just a delta.
- Average position is never the headline metric.
- Events are labelled "coincided with" unless tied to a page.

## Common mistakes

- **Adding up page rows.** GA4 page sessions overlap and Search Console page impressions double count; the site total comes from the property.
- **Comparing unequal windows.** A 31-day month against a 30-day month, or five weekends against four, creates a change that isn't there.
- **Reading Monday's data on Monday.** The last 2–3 days of Search Console fill in later.
- **Mixing clicks and sessions.** They count different things and never match; don't explain the gap as lost traffic.
- **Celebrating branded growth as SEO.** Branded clicks follow brand demand and campaigns. Report them apart.
- **Tracker rank against Search Console position.** Different measurements; compare each only with itself.

## Related skills

- `traffic-drop-diagnosis`: when the report shows a drop that needs a cause.
- `striking-distance-keywords`: work the positions 5–20 pool from this report.
- `keyword-tracker-setup`: choose and organise the keywords the rank section reads.
- `content-roi-report`: which pages turn organic visits into signups and pipeline.
- `weekly-marketing-report`: SEO as one section of the team's week.
- `metric-change-explainer`: explain a non-search metric the same way.
