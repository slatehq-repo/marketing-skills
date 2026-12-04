---
name: striking-distance-keywords
description: "Finds the search queries where your pages already rank in positions 5 to 20 with real impressions, estimates the extra clicks from moving each one up using your own click-through rates, groups them by page, and writes the specific change each page needs. Use when someone asks for quick wins, low-hanging fruit, striking-distance keywords, page-two keywords, keywords that almost rank, or which pages to update first. Requires Slate (slatehq.com): query-level Search Console data and Keyword Tracker rankings."
license: MIT
compatibility: "Requires Slate (slatehq.com) with Search Console connected. The query-level version runs in the Slate app; through the Slate MCP server only a page-level version works. Without Slate, a Search Console export by query and page gives the raw data for a one-off run."
metadata:
  title: "Striking-distance keywords"
  category: "SEO: keywords and strategy"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Search Console queries (Site analytics) and Keyword Tracker in the Slate app; query_pages, competitor_research, keyword_research, web_research (Slate MCP, page-level only)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/striking-distance-keywords"
  author: "Slate"
  version: "1.0.0"
---

# Striking-distance keywords

Finds the queries where Google already considers your page relevant but shows it at positions 5–20, where few people click. Moving a query from 12 to 6, or from 6 to 3, is usually cheaper than ranking a new page from nothing. This skill works from your own Search Console data, estimates the prize with your own click-through rates, groups queries by the page that ranks, and ends with one concrete change per page instead of a list of keywords.

> **Requires Slate.** This skill runs on query-level Search Console data and Keyword Tracker rankings from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (query-level Search Console data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Quick wins", "low-hanging fruit", "striking-distance keywords", "keywords on page two", "what's almost ranking", "which pages should we update first", "easy SEO gains".
- Monthly or quarterly, and four to eight weeks after a batch of new pages goes live.
- Not for pages that lost traffic: use `traffic-drop-diagnosis`.
- Not for a full refresh, merge or delete plan per page: use `content-refresh`.
- Not for pages already in the top 3 with a weak click-through rate: use `title-meta-rewriter`.
- Not for two of your pages splitting the same query: use `keyword-cannibalization-check`.
- Not for new keywords you don't rank for at all: use `keyword-research`.

## What you need

Required:
- **Search Console connected in Slate**, with page settings saved, for the site to analyse.

Ask for, or assume and state:
- **Window**: default the last 90 days. Use 28 days for fast-moving sites, and compare with the previous period to spot rising queries.
- **Brand terms** to exclude: the brand name, misspellings and product names.
- **Country**, if the site serves several markets. Analyse the main one first.
- **Money pages**: the pages that convert, so they get priority at equal prize.

## Data and tools

- **In Slate:** Search Console query data in Site analytics lists the site's queries with clicks, impressions, CTR and average position, and each page's detail shows the queries that page ranks for. The Pages screen adds per-page Search Console and GA4 metrics, including key events (conversions). Keyword Tracker gives tracked positions and rank history for the target keywords, steadier than Search Console's average. Web research and Semrush show what the pages above you look like.
- **With the Slate MCP server:** query-level Search Console data isn't available through MCP yet; use the Slate app. A page-level version works: `query_pages` with `view: "list"`, `date_range: {preset: "90d"}`, `filters: {gsc_position: {min: 5, max: 20}, gsc_impressions: {min: 500}}` and `sort: {field: "gsc.impressions", direction: "desc"}` lists pages whose average position is in range. A page's average mixes all its queries, so this finds candidate pages, not queries. For each page, `competitor_research` with `view: "organic_keywords"` on your own domain (high `limit`) shows Semrush's estimate of the keywords that URL ranks for and where, and `keyword_research` `view: "organic_results"` or `web_research` `action: "google_search"` shows what ranks above it.
- **Without Slate:** Search Console, Performance, Search results, last 3 months. The interface exports queries and pages as separate tables (up to 1,000 rows each), so the query-to-page join needs the Search Console API with the query and page dimensions, or filtering the report one page at a time.

## Procedure

1. **Pull the rows.** Query and page, with clicks, impressions, CTR and average position, for the window. In Slate, start from the pages with the most impressions and read each page's queries, then use the site query list to catch queries spread over several pages. Remove brand queries. Write down the dates.
2. **Build your own CTR curve.** From the same data, take non-brand queries with at least 100 impressions and compute the median CTR for positions 1, 2, 3, 4–5, 6–10 and 11–20. Use these figures for the prize, not a generic industry curve; your page layout, brand and results pages differ.
3. **Filter to striking distance.** Keep queries at average position 5.0–20.0 with impressions above a threshold (default 100 in 90 days for small sites, 500 for large ones; tune it so 50–200 rows remain). Split them into two bands: 5–10 is a top-3 push, 11–20 is a page-one push.
4. **Flag the wrong page.** If the ranking page doesn't match the query's intent (a blog post ranking for "[product] pricing", a help article for a comparison query), take the query out and list it under "wrong page ranks": the fix is routing (a better page, internal links, retargeting), not an edit.
5. **Estimate the prize.** For each query: impressions × (your CTR at the target position − current CTR). Target position 3 for the 5–10 band and 8 for the 11–20 band. Label the result "estimated extra clicks for the window".
6. **Group by page.** Sum the prize per page. Rank pages by prize, with money pages first at similar values. Take the top 10–20.
7. **Check the competition for each page's top query.** Read the top 3 results. If they're a different format (tools, lists, product pages) or far stronger domains, a small edit won't close the gap: move the page to "not a quick win" with the reason.
8. **Diagnose and pick the change.** Read the page next to the top 3 and choose from this menu, one or two changes per page:
   - The top query isn't in the title, H1 or first paragraph: rework them around the top one or two queries.
   - The top results cover a subtopic the page lacks: add a section that answers it.
   - People Also Ask questions go unanswered: add short, direct answers under question headings.
   - The page is visibly out of date (examples, screenshots, figures): update it, and change the visible date only when the content changed.
   - The page is thinner than the top results on the point the query asks about: add that depth, not general length.
   - Few internal links point to it: add 3–5 contextual links from related pages, with anchors that describe the query.
   - On-page matches the top results but authority doesn't: this is a links job (`offpage-authority`), not a quick win.
9. **Check for a split.** If two of your URLs both get impressions for the same top query, send that pair to `keyword-cannibalization-check` before editing.
10. **Set the recheck.** Add each page's target queries to Keyword Tracker with the page as target URL (`keyword-tracker-setup`), note today's position, and recheck in 4–6 weeks, after Google has recrawled the page.

## Output

```markdown
## Striking-distance keywords: <site>, <date range>
Source: Search Console via Slate, <n> non-brand queries at positions 5–20 with ≥ <threshold> impressions.
Your CTR curve: pos 1 <x>% · 2 <x>% · 3 <x>% · 4–5 <x>% · 6–10 <x>% · 11–20 <x>%.

### Pages to update (by estimated extra clicks)
| Page | Top queries (pos, impressions) | Band | Current CTR | Est. extra clicks | Diagnosis | Change | Effort |

### Wrong page ranks
| Query | Ranking page | Page that should rank | Fix |

### Not a quick win
- <page or query>: <reason>

### Recheck
Tracked in Keyword Tracker from <date>; review on <date>.
```

Effort is S (under an hour), M (half a day) or L (more than a day).

## Quality checks

- Date range, country and brand exclusions are stated.
- The prize uses the site's own CTR curve, shown in the report.
- Every change names the exact element and the query it serves ("H1 → '…' for 'query'"), not "optimise the page".
- No page gets more than one primary and three secondary target queries.
- Wrong-page and cannibalization cases are separated out, not "optimised".
- Every page has a recheck date and tracked keywords.

## Common mistakes

- **Using position alone.** Position 8 with 40 impressions is not an opportunity; filter by impressions too.
- **Reading average position as a rank.** It's an average over every time the page appeared; a page at "9.5" may sit at 4 for one phrasing and 30 for another. Use Keyword Tracker for the real position of the target keyword.
- **Optimising for every query a page shows for.** Pick one primary and up to three secondaries; the rest follow or don't matter.
- **Rewriting the whole page.** Large rewrites can lose the rankings you already have. Change the parts the diagnosis names.
- **Changing the URL.** Never change a slug for a quick win; it resets the page's history.
- **Bumping the date without changing content.** Search engines and readers both notice.

## Related skills

- `content-refresh`: the full refresh, merge or delete plan when a page needs more than a small change.
- `title-meta-rewriter`: pages in the top 3 with too few clicks.
- `keyword-cannibalization-check`: two of your pages splitting one query.
- `keyword-tracker-setup`: track the target queries and recheck the result.
- `onpage-seo-audit`: a complete on-page check of one page before editing it.
- `internal-linking-optimizer`: add the internal links the diagnosis calls for.
- `seo-performance-report`: report the gains once the changes are live.
