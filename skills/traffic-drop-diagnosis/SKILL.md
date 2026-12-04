---
name: traffic-drop-diagnosis
description: "Explains why organic search traffic dropped, stalled or spiked: confirms the change is real, measures its size, start date and shape, finds where it is concentrated (pages, sections, branded or not, country, device), then tests causes in order of likelihood (tracking, seasonality, technical changes, page-level losses, results-page changes, algorithm updates, competitors) until the evidence supports one. Ends with a one-sentence cause, the evidence, the fix and a realistic recovery timeline. Use when someone says traffic dropped, organic is down, we lost rankings, what happened after an update, migration, redesign or deploy, a page fell out of Google, or traffic is flat despite publishing. Requires Slate (slatehq.com): Search Console and GA4 data per page, with Semrush ranking data."
license: MIT
compatibility: "Needs Search Console and GA4 metrics by day and by page, plus keyword ranking data. Built into Slate (app or MCP server; site-wide totals and query-level Search Console in the app). Without Slate, the same method works with direct Search Console and GA4 access."
metadata:
  title: "Traffic drop diagnosis"
  category: "SEO: on-page and content optimisation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_pages, competitor_research, keyword_research, web_research, seo_page_audit, create_artifact (Slate MCP); Site analytics, Pages, Semrush, Keyword Tracker and Bot Analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/traffic-drop-diagnosis"
  author: "Slate"
  version: "1.0.0"
---

# Traffic drop diagnosis

Finds the cause of an organic traffic drop by working through the likely explanations in order and testing each against data, instead of blaming "the algorithm". It confirms the drop is real, measures it, finds where it is concentrated, and only then looks at technical changes, page-level losses, changes to the results page, algorithm updates and competitors. The answer is one sentence (cause, evidence, fix, timeline), or the two leading explanations and the data that would decide between them when the evidence is split.

> **Requires Slate.** This skill runs on your site's Search Console and GA4 data, by day and by page, read alongside Semrush rankings, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Our traffic dropped", "organic is down 30%", "we lost rankings", "what happened after the Google update", "traffic fell after the migration / redesign / deploy", "this page disappeared from Google", "traffic is flat even though we publish every week", "we got a spike and don't know why".
- Stakeholders need an explanation and a plan quickly.
- Not for slow decay across older posts: use `content-refresh`.
- Not for known pages that aren't indexed: use `indexation-diagnosis`.
- Not for planning a migration: use `site-migration-seo-plan`.
- Not for routine reporting: use `seo-performance-report`.
- Not for metrics outside search (signups, paid, email): use `metric-change-explainer`.

## What you need

Required:
- **The site**, with Search Console connected (and GA4 for sessions and conversions).
- **The symptom**: roughly when it started and how big it looks.

Ask in one message, before pulling data:
- **Recent changes**: deploys, redesigns, CMS or framework changes, URL or navigation changes, migrations, robots.txt, noindex or canonical edits, deleted or merged content, consent banner or analytics tag changes. Recent deploys are the first suspect.
- **Markets**: countries and languages that matter.
- **Known seasonality** and campaigns that inflated the previous period.
- **Business impact**: did signups or revenue move too, or only sessions?

## Data and tools

- **In Slate:** Site analytics gives site-wide Search Console and GA4 totals by day and the Search Console queries behind them (branded against non-branded, lost queries, country, device). Pages gives per-page clicks, impressions, CTR, position, sessions and key events by channel. Semrush shows ranking changes for your domain and competitors; Keyword Tracker shows rank history for tracked keywords; Bot Analytics (when Cloudflare is connected) shows crawler errors and blocks. Web research reads results pages and update news.
- **With the Slate MCP server:** `query_pages` with `view: "list"` for the current and previous windows (`date_range` `{start, end}`, `sort` `{field: "gsc.clicks", direction: "desc"}`, `filters.channel_group: ["Organic Search"]` to keep GA4 to organic), then `view: "timeseries"` with a `page_id` for each affected page to see the daily shape and start date. Site-wide totals and query-level Search Console are not available through MCP yet: get them in the Slate app or from Search Console, and don't add GA4 sessions across pages to make a site total (one visit can touch several pages). `competitor_research` with `view: "organic_keywords"` on your domain and on competitors lists keywords with position, previous position and the ranking URL; `keyword_research` with `view: "organic_results"` shows who ranks now; `web_research` with `action: "google_search"` reads the live results and finds update news; `seo_page_audit` on affected URLs checks status, canonical, robots and indexability signals; `create_artifact` stores the diagnosis.
- **Without Slate:** Search Console Performance (compare dates; split by page, query, country, device and search appearance), Page indexing, URL Inspection and Manual actions; GA4 landing pages filtered to Organic Search; the Google Search Status Dashboard for update dates; Semrush or Ahrefs for position history. Same method, gathered by hand.

## Procedure

1. **Capture the symptom and history.** Write down what changed, when, by how much, and every change made to the site in the eight weeks before. Ask for what you can't see.
2. **Quantify.** Pull daily clicks and impressions for at least 16 weeks. Find the exact start date and the shape: a cliff (a step over one to three days) points to a deploy, a technical fault, a manual action or an update; a slide (weeks) points to competition, decay or falling demand. Compare the last 28 days with the previous 28 and with the same 28 days last year.
3. **Confirm it's real, and stop if it isn't.** If GA4 organic sessions fell while Search Console clicks held, it's tracking (tag, consent banner, GA4 settings), not search. If last year shows the same dip, it's seasonality. If the comparison windows contain different holidays or a one-off campaign, re-cut them. Say so plainly and stop; diagnosing a non-problem burns credibility.
4. **Localise.** Is it one page, one section, or the whole site? Branded or non-branded queries? One country or device? Use the pattern table in `references/diagnosis-layers.md` to turn the shape into likely causes, and carry the most affected segment forward.
5. **Go page by page** on the 5–10 pages that lost the most clicks. For each: did position fall, did CTR fall at a steady position, or did impressions fall at a steady position? These three point to different causes (ranking loss, a results-page change, falling demand).
6. **Read the results pages** for each affected page's main queries: what ranks now, which features appeared (AI Overview, featured snippet, video, forum results, more ads), which domains are new. A page can lose clicks without losing rank.
7. **Check the technical layer** for the affected URLs: status codes, noindex, canonicals, robots.txt, redirects, rendering, sitemap, hreflang. Match every change date against the start date. Ask the user for what only they can see (deploy log, server errors, crawl stats).
8. **Check the outside world last**: algorithm update dates against the start date, whether competitors fell too (a vertical shift) or rose (a share shift), keyword volume trends (demand), and manual actions or security issues in Search Console.
9. **State the cause** in one sentence using the template in the reference. If the evidence splits, give the top two explanations, the evidence for each, the lowest-risk action that helps in both cases, and the data that would decide between them.
10. **Plan the fix and the timeline.** Technical fixes recover in days to weeks once recrawled; content and quality issues in weeks to months, often not before the next core update; clicks lost to a new results-page feature may not come back, so the target changes instead.

## Output

A short stakeholder summary on top, the evidence below (artifact or document).

```markdown
## Traffic drop diagnosis: <site>, <date>
What happened: <organic clicks fell <n>% from <date>, concentrated in <segment>.>
Why: <one-sentence cause>
Evidence: <3–5 data points, each with source and window>
What we're doing: <3–5 specific actions, each with an owner>
When to expect recovery: <timeline and confidence: high / medium / low>
What to watch: <leading indicators: impressions on <pages>, indexed count, position on <queries>>

### Appendix
| Layer | Check | Result | Evidence |
| Real? | GA4 vs Search Console, last year, windows | | |
| Where | pages, sections, branded, country, device | | |
| Pages | position / CTR / impressions per page | | |
| Results pages | features, new domains | | |
| Technical | status, robots, canonical, redirects, rendering | | |
| External | updates, competitors, demand, manual actions | | |
Not checked (and why): <list>
```

## Quality checks

- The drop was confirmed real (tracking, seasonality and window choice ruled out) before any cause was discussed.
- The scope (site, section, page) and the branded split were established before the cause.
- Every number has a source, a date window and the comparison window.
- Every cause was tested against data; a matching date alone didn't close the case.
- Segments the data couldn't show (server logs, country split through MCP) are listed as not checked, with who can provide them.
- The recovery timeline is honest about uncertainty and the possibility that some traffic won't return.

## Common mistakes

- **Blaming the algorithm first.** Rule out tracking, seasonality, deploys and page-level causes before naming an update.
- **Treating correlation as proof.** A deploy and a drop on the same day point to the deploy; find the mechanism (a noindex, a broken redirect) before calling it.
- **Month-over-month only.** Year-over-year separates seasonality from a real change.
- **Mixing branded and non-branded.** A branded drop is a demand or brand problem; non-branded is an SEO problem. Different owners.
- **Summing page sessions for a site total.** Page rows double-count visits; use a property-level total.
- **Forcing a single answer.** Two hypotheses with a test plan beat one confident wrong answer.

## Related skills

- `content-refresh`: slow decay across older pages.
- `indexation-diagnosis`: pages dropped from the index.
- `technical-seo-audit`: a full technical check once a technical cause is suspected.
- `site-migration-seo-plan`: redirect maps and checks after a migration.
- `serp-landscape-analysis`: read a changed results page in depth.
- `seo-regression-monitor`: catch the next noindex or canonical change before it costs traffic.
- `ai-overview-tracker`: whether AI Overviews now answer your queries.
