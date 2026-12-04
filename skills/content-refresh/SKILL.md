---
name: content-refresh
description: "Turns content decay into a plan: finds the pages losing search clicks from per-page Search Console and GA4 trends, separates real decay from seasonality and SERP changes, and gives each page one decision (refresh, merge, delete, monitor or leave alone) with the depth of work and a recovery target checked at 30 and 90 days. Use when someone asks which posts to update, why blog traffic is eroding, for a content refresh or pruning plan, what to do with old content, or whether to refresh, merge or delete pages. Requires Slate (slatehq.com): Search Console and GA4 metrics per page, with Semrush ranking data."
license: MIT
compatibility: "Needs Search Console and GA4 metrics per page for two date windows, and keyword ranking data for the results pages. Built into Slate (app or MCP server; query-level Search Console in the app). Without Slate, the same method works on Search Console and GA4 exports joined by hand."
metadata:
  title: "Content refresh"
  category: "SEO: on-page and content optimisation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_pages, keyword_research, competitor_research, web_research, create_artifact (Slate MCP); Pages, Site analytics, Semrush and Web research in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/content-refresh"
  author: "Slate"
  version: "1.0.0"
---

# Content refresh

Finds the pages that are losing search traffic and decides what each one needs: a refresh at the right depth, a merge into a stronger page, a delete with a redirect, or nothing at all. Every decision names the signal behind it and a recovery target to check at 30 and 90 days, so refresh work is judged by results instead of activity. Pages that still perform are left alone; refreshing a stable page at position 2 because "it's been a year" is how good pages get broken.

> **Requires Slate.** This skill runs on your site's Search Console and GA4 metrics per page, read alongside Semrush rankings, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Which posts should we update?", "our blog traffic keeps dropping", "content decay", "refresh old articles", "prune the blog", "refresh or delete?", "rankings are slipping on older posts".
- A quarterly review of a blog, resource centre or docs section.
- Not for a sudden drop across the site (40% or more within about 30 days): use `traffic-drop-diagnosis` first; a cliff is usually technical, not content.
- Not for scoring every page in the library, decaying or not: use `content-audit`.
- Not for a detailed list of what one page is missing against the results: use `content-gap-vs-top-results` (step 9 calls it).
- Not for publishing the changes: use `page-fix-publisher`.

## What you need

Required:
- **The site**, with Search Console connected (GA4 too, for conversions).
- **Scope**: the whole blog, a folder (`/blog/`, `/guides/`) or a list of URLs.

Ask for, or assume and state:
- **Business value**: which pages or sections lead to signups, demos or sales. GA4 key events answer this when they are synced; otherwise ask.
- **Capacity**: refreshes the team can ship per month. Default: 4–8.
- **Known seasonality**: peaks and troughs in the year (B2B dips late December; retail peaks in Q4).
- **Exclusions**: legal pages, product docs owned by another team, pages already in a rewrite.
- **Past refreshes**: URLs and dates, so a page refreshed last quarter isn't judged on the old baseline.

## Data and tools

- **In Slate:** Pages and site analytics give Search Console clicks, impressions, CTR and average position, and GA4 sessions and key events, per page and by channel, for any two date windows; site analytics also gives the Search Console queries behind each page (which queries a page lost). Semrush shows who ranks now and keyword volume trends. Web research reads your page and the current results page.
- **With the Slate MCP server:** `query_pages` with `view: "list"` and `date_range` `{start, end}`, run once for the current window and once for the previous one, `sort` `{field: "gsc.clicks", direction: "desc"}`, `filters.gsc_impressions` `{min: 500}` to drop noise and `filters.channel_group: ["Organic Search"]` to keep GA4 numbers organic; `view: "timeseries"` with a `page_id` to see whether a page fell off a cliff or slid; `view: "summary"` for its key events. Query-level Search Console (which queries a page lost, cannibalisation) is not available through MCP yet: use the Slate app, or ask for a Search Console query export filtered to the page. As a rough substitute, `competitor_research` with `view: "organic_keywords"` on your own domain lists Semrush keywords with the ranking URL and previous position. `keyword_research` with `view: "organic_results"` shows who ranks now; `web_research` with `action: "scrape"` reads a page and `action: "google_search"` reads the live results. `create_artifact` stores the plan. `query_pages` covers tracked pages only: say so if the scope includes untracked URLs.
- **Without Slate:** export Search Console Performance by page for both windows (the interface exports at most 1,000 rows; use the API for more), the queries for each candidate page, and GA4 landing pages filtered to Organic Search with key events. Join them by URL yourself, normalising `http`/`https`, `www` and trailing slashes first. Semrush or Ahrefs for current rankings. The method is the same; the assembly is manual.

## Procedure

1. **Set the windows.** The last 90 complete days against the 90 before, plus the same 90 days a year earlier when seasonality is plausible. Search Console lags 2–3 days, so end the current window on the last complete day.
2. **Pull per-page numbers**: clicks, impressions, CTR and position in both windows; organic sessions and key events. Drop pages below a noise floor (for example, fewer than 50 clicks in the previous window): a fall from 8 clicks to 4 is noise.
3. **Screen for decay.** Decaying: clicks down 15% or more against the previous window and not matched by the same dip a year earlier. Stable: within 15%. Sharp: down 40% or more within about 30 days; send these to `traffic-drop-diagnosis` and don't draft prose over a page that may be broken.
4. **Read the pattern before choosing a cure.**
   - Clicks, impressions and position all down: lost rankings. A content problem or a stronger competitor.
   - Position steady, impressions steady, clicks down: the results page changed (an AI Overview, a featured snippet, more ads). Fix the title and description or target the feature; a rewrite won't help.
   - Position steady, impressions down: demand fell. Check the keyword's volume trend; don't refresh for searches that no longer happen.
   - Two of your URLs taking turns on the same queries: cannibalisation. The answer is a merge, not two refreshes.
5. **Check the five refresh signals** on each candidate: traffic decay, a ranking loss that has lasted 30 days or more, stale facts (old statistics, product names, screenshots, dead links), a shift in what the results page rewards (format or angle), and drift from your current positioning or product. Read the page and the live results to judge the last three. No signals: leave it. Three or more: top of the queue.
6. **Place each page on the value grid.** Value combines business value (key events, product relevance), traffic and strategic role (a hub page, a page that earns links or AI citations). Keep "high value" to roughly the top fifth; if half the library is high value, the grid stops sorting anything.
   - High value, decaying: refresh first. Give it 60–70% of capacity.
   - Low value, decaying: merge or delete, rarely refresh.
   - High value, stable: leave alone. Touch it only with approval and a plan to revert.
   - Low value, stable: leave alone.
7. **Give every page one decision**: refresh, merge, delete, monitor or no action. For refreshes, set the depth: light edit, substantial revision, full rewrite or restructure. Use the decision flow and depth rules in `references/disposition-and-depth.md`. Deletes, and merges that retire a high-value URL, need explicit approval and always come with a 301.
8. **Write a recovery target for each refresh** before any drafting: the signal that triggered it, the depth, the expected result ("clicks back within 10% of the previous window within 90 days") and how it will be measured (the same page and metrics at 30 and 90 days after publishing). If the honest trigger is "it was on the schedule", it isn't a candidate.
9. **Draft the top items when asked.** Keep the URL and the sections that rank (map the page's main queries to its sections first); update facts with dated sources; rewrite only to the chosen depth. For what to add, run `content-gap-vs-top-results` on the page. Change the visible "updated" date only when the content changed materially.
10. **Plan re-promotion and measurement.** Update the sitemap `lastmod`, add links from newer related posts, and re-share substantial revisions with a note on what changed. At 90 days, judge each refresh: strong (20% or more above the pre-refresh baseline), modest (5–20%), none (within 5%), or worse (below baseline). Review failures: wrong depth, wrong decision, wrong cause, or a topic in decline.

## Output

A refresh plan (artifact, document or sheet), ordered by grid position and then by clicks lost.

```markdown
## Content refresh plan: <site or section>, <date>
Windows: <current start–end> vs <previous start–end> (and <last year> for seasonality). Data: Search Console and GA4 via <source>, pulled <date>.
Scope: <n> pages checked, <n> above the noise floor, <n> decaying, <n> sent to traffic-drop-diagnosis.

### Queue
| URL | Clicks (prev → now) | Position (prev → now) | Key events | Pattern | Signals | Grid | Decision | Depth | Recovery target | Effort |

### Merges and deletes (need approval)
| URL | Decision | Survivor or redirect target | Reason |

### Left alone on purpose
- <URL>: stable, high value. No action.

### Measurement
Check dates: <publish + 30 days>, <publish + 90 days>. Verdict bands: strong / modest / none / worse.
```

## Quality checks

- Every number names its window and source; pages outside the tracked set or below the noise floor are listed as such, not as "no traffic".
- Seasonality was checked against the same window last year before calling a page decaying.
- Every page in the queue names its triggering signal; none is there because of its age alone.
- Merge and delete appear as real decisions, each with a redirect target.
- High-value stable pages are not in the refresh queue without explicit approval.
- Sharp drops went to diagnosis, not to drafting.
- Each refresh has a measurable target and two check dates.

## Common mistakes

- **Refreshing on a calendar.** Age isn't a signal. Pages that perform get damaged by "maintenance".
- **Month-over-month comparisons.** Thirty-day windows turn holidays and noise into false decay. Use 90 days and last year.
- **Rewriting when the results page changed.** Steady position with falling clicks is a snippet problem, not a content problem.
- **Refreshing what should be merged.** Two pages splitting one query each decay; polishing one fixes nothing.
- **Light edits by default.** Swapping statistics on a page that lost its format match won't move it.
- **Bumping the date without changing the content.** Readers notice, and it doesn't restore rankings.
- **Shipping silently.** A refresh nobody links to or re-shares recovers slowly.

## Related skills

- `traffic-drop-diagnosis`: sharp or site-wide drops, before any content work.
- `content-audit`: score the whole library, not only decaying pages.
- `content-gap-vs-top-results`: what to add to a page chosen for refresh.
- `keyword-cannibalization-check`: confirm which page should own a query before a merge.
- `title-meta-rewriter`: pages whose clicks fell while position held.
- `page-fix-publisher`: apply approved refreshes in the CMS.
- `seo-performance-report`: track the 30- and 90-day results.
