---
name: content-audit
description: "Audits a content library into a scored inventory: every URL with its Search Console clicks, impressions and position, GA4 sessions and key events, a triage band, any cannibalisation cluster it belongs to, and one decision (keep, update, merge, redirect or delete) with a one-line reason, a target URL where needed and a priority, plus the order to do the work in and how to measure it. Use when someone asks for a content audit, a content inventory, what to prune, consolidate or delete, an annual content health check, cleanup before a redesign or migration, or a blog that slowly bleeds traffic. Requires Slate (slatehq.com): Search Console and GA4 metrics per page, with GA4 key events."
license: MIT
compatibility: "Needs Search Console and GA4 metrics for every page in the library, ideally 12 months of history. Built into Slate (app or MCP server; query-level Search Console and backlinks in the app). Without Slate, the method works on Search Console and GA4 exports joined by URL by hand."
metadata:
  title: "Content audit"
  category: "Content strategy"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_pages, web_research, keyword_research, query_webflow, query_sanity, create_artifact (Slate MCP); Pages and site analytics, Semrush, Ahrefs and Web research in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/content-audit"
  author: "Slate"
  version: "1.0.0"
---

# Content audit

Takes every page in a content library, scores it on search and business performance, and gives each one a single decision: keep, update, merge, redirect or delete, with the reason in one line and the target URL for merges and redirects. The result is an inventory the team works through in a set order, not a list of "pages to look at". Age alone never condemns a page; relevance, intent and evidence do, and a page whose link equity is unknown is redirected, not deleted.

> **Requires Slate.** This skill runs on your site's Search Console and GA4 metrics per page, including GA4 key events, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Audit our content", "content inventory", "which posts should we delete or merge", "prune the blog", "we have 400 posts and no idea what works", "clean up before the redesign", "annual content health check".
- A gradual, site-wide slide where content quality is the suspected cause.
- Not for a sudden drop (40% or more within about 30 days): use `traffic-drop-diagnosis`; a cliff is usually technical.
- Not for a refresh plan limited to decaying pages: use `content-refresh`.
- Not for confirming which of two pages should own one query: use `keyword-cannibalization-check`.
- Not for the URL map of a migration: use `site-migration-seo-plan` after this audit.

## What you need

Required:
- **The site**, with Search Console connected and GA4 for key events.
- **Scope**: the whole site, one section (`/blog/`, `/resources/`) or a URL list.

Ask for, or assume and state:
- **Which key events matter** (demo request, signup, purchase). The tool lists the synced event names; confirm which ones count.
- **Protected pages**: legal, product docs owned by another team, pages in a campaign, pages required for sales.
- **Backlink data**: referring domains per URL. Without it, equity is "unknown", never zero.
- **Last meaningful update and word count per page**, from the CMS, when available. Optional.
- **Planned changes**: a redesign or migration date, which changes the sequencing.

## Data and tools

- **In Slate:** Pages and site analytics give Search Console clicks, impressions, CTR and average position and GA4 sessions and key events per page, by channel, for any date window, plus the Search Console queries behind each page (two URLs taking turns on one query is the cannibalisation signal). Ahrefs and Semrush give referring domains per URL, the equity check before any delete. Web research lists the sitemap so pages with no traffic still enter the inventory.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, `date_range` set to `{preset: "90d"}` or explicit `{start, end}` windows, `sort` `{field: "gsc.clicks", direction: "desc"}` and `filters.channel_group: ["Organic Search"]` so GA4 numbers are organic; each row carries key event counts, and `sort` `{field: "key_events.<event_name>"}` ranks by one event. The output lists up to 40 rows per call, so page through with `page` `{limit: 40, offset: 0}`, then 40, 80 and so on. `view: "timeseries"` with a `page_id` shows whether a page slid or fell off a cliff. `query_pages` covers tracked pages only, so also run `web_research` with `action: "sitemap"` (raise `limit` above the default 100) for the full URL list. On Webflow or Sanity sites, `query_webflow` with `view: "items"` or `query_sanity` with `view: "documents"` returns the CMS items with their fields, often including dates. For a suspected cannibalisation pair, `keyword_research` with `view: "organic_results"` on the shared query shows which of your URLs ranks now. Query-level Search Console and backlinks aren't available through MCP: use the Slate app or ask for exports. `create_artifact` stores the report.
- **Without Slate:** a Search Console Performance export by page (the interface caps exports at 1,000 rows; use the API beyond that), a GA4 landing-page report with key events filtered to Organic Search, the sitemap, and a Semrush or Ahrefs export of referring domains per URL. Normalise `http`/`https`, `www` and trailing slashes before joining by URL. Same method, manual assembly.

## Procedure

1. **Set the universe.** Combine the tracked pages with every sitemap URL in scope. Pages with no recorded activity still get a row; they score zero by definition. If the inventory is much smaller than the user describes, stop and reconcile before scoring: a wrong universe invalidates every decision.
2. **Set the windows.** The last 90 complete days for current numbers, the 90 days before for trend, and the last 12 months for pages that look dormant (a seasonal page can be empty for a quarter). Search Console lags 2–3 days; end on the last complete day. With under 90 days of history, say the trend signals are weak and lean toward keep and update.
3. **Fill the inventory** with the columns in `references/decision-rules.md`: metrics from the data, judgement columns during analysis.
4. **Triage into bands.** Performing: 100+ organic clicks in 90 days, or position 1–10 for its main query, or any key events, or 10+ referring domains, or published within the last 3 months. Decaying: 5–100 clicks, position 11–50, or a clear decline over 6–12 months. Dormant: under 5 clicks in 90 days and none of the performing signals over 12 months. Adjust the numbers to the site's size and say how; bands are defaults, not verdicts.
5. **Find cannibalisation clusters.** Group URLs by their main query. Two or more URLs on one query with none in the top 5, a weak page shadowing a strong one, or a query whose ranking URL keeps switching: mark the cluster. Resolve each with the options in the reference (merge, differentiate, redirect, noindex the secondary).
6. **Decide every row.** Follow the decision tree in the reference: performing pages are kept; relevant underperformers are updated if they are the only page on their topic and merged if they are not; off-topic pages with equity are redirected to the closest match; pages with no equity, no traffic and no role are deleted (410, removed from the sitemap and from internal links). Unknown equity defaults to redirect. Every row gets a one-line reason that cites its own numbers.
7. **Pick merge winners by signal, not by recency.** In order: current ranking, referring domains, URL quality, internal links pointing in, age, then content quality as the tiebreaker.
8. **Prioritise 1–5** by traffic and conversion potential. Page-two pages (positions 11–30) with recent decay and existing key events are usually the fastest wins.
9. **Sequence the work.** Redirects first (they protect equity at once), merges second (never polish a page about to absorb another), updates third (by priority), deletes last (after everything that depends on those URLs has shipped). Deletes and merges that retire a page with traffic need the owner's approval.
10. **Set the measurement.** Organic clicks and key events for the audited set at 30, 60 and 90 days after each batch, plus spot checks that redirects resolve in one hop and deleted URLs return 410.

## Output

An audit report (artifact or document) and the full inventory (CSV or sheet).

```markdown
## Content audit: <site or section>, <date>
Windows: <current> vs <previous>; 12-month check <start–end>. Data: Search Console and GA4 via <source>, pulled <date>. Key events counted: <names>.
Universe: <n> URLs (<n> tracked, <n> from the sitemap only). Backlink data: <source or "not available: equity unknown">.

### Totals
| Decision | Pages | Share | Organic clicks (90 days) |

### Top 20 actions
| Priority | URL | Band | Clicks (prev → now) | Position | Key events | Decision | Target URL | Reason |

### Cannibalisation clusters
| Query | URLs | Resolution | Winner |

### Sequence
1. Redirects (<n>) 2. Merges (<n>) 3. Updates (<n>) 4. Deletes (<n>, need approval)

### Measurement
Check dates: <batch + 30, 60, 90 days>. Metrics: organic clicks and key events for the audited set.
```

## Quality checks

- Every row has a decision and a one-line reason that cites its own metrics.
- Pages with no data say "no data", are decided on content grounds and are labelled lower confidence.
- No delete where referring domains are unknown or above zero; those rows are redirects or flagged for a backlink check.
- Merge winners were chosen by signal order, and every merge and redirect names a target URL that exists.
- No redirect points to the homepage as a catch-all.
- Pages under 3 months old, seasonal pages and protected pages are not pruned on low numbers.
- Every number names its window and source.

## Common mistakes

- **Deleting by date.** An old page that still answers its query is an asset. Age isn't a signal.
- **Bulk deletes by traffic alone.** New pages, seasonal pages and niche pages that convert survive low sessions.
- **Updating two pages that should be one.** Two thin pages improved to medium pages still compete. Merge first.
- **Picking the newest page as the merge winner.** Accumulated rank and links decide, not effort.
- **Treating missing backlink data as zero.** Redirects are cheap; lost equity isn't.
- **An audit with no measurement.** Without 30/60/90-day checks nobody can tell whether the cleanup worked.

## Related skills

- `content-refresh`: the depth of work for each page marked update.
- `keyword-cannibalization-check`: confirm the winner for a cluster before merging.
- `traffic-drop-diagnosis`: sharp drops found during the audit.
- `site-migration-seo-plan`: when the audit feeds a migration.
- `content-roi-report`: which surviving pages drive signups and pipeline.
- `page-fix-publisher`: ship approved updates and redirects in the CMS.
