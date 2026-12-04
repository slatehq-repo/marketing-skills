---
name: title-meta-rewriter
description: "Rewrites title tags and meta descriptions across many pages, starting with the pages Google already shows often but few people click: it builds the site's own click-through curve by position, ranks pages by clicks missed, and drafts a title and description per page that match the query and the results page, with character counts and a baseline to judge the change after four weeks. Use when someone asks to rewrite titles or meta descriptions, improve click-through rate, fix high-impression low-click pages, fix truncated or rewritten titles, replace CMS default titles, or run a bulk title audit. Needs Search Console data: built into Slate (slatehq.com), or export it from Search Console."
license: MIT
compatibility: "Needs Search Console clicks, impressions, CTR and position per page (query-level data improves it). Built into Slate (app or MCP server; query-level data in the app); otherwise a Search Console export or API access. Web search helps to read the competing titles."
metadata:
  title: "Title and meta description rewriter"
  category: "SEO: on-page and content optimisation"
  requires: "data"
  data-needed: "Search Console access"
  slate-tools: "query_pages, web_research, keyword_research, competitor_research, get_brand_context, import_csv_to_sheet, manage_sheet_columns, execute_sheet (Slate MCP); Pages, Site analytics, Sheets and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/title-meta-rewriter"
  author: "Slate"
  version: "1.0.0"
---

# Title and meta description rewriter

Rewrites titles and meta descriptions in bulk, in the order that recovers the most clicks: pages that already rank on page one and get plenty of impressions but fewer clicks than the site's other pages at the same position. Each rewrite matches the main query and what the results page rewards, stays true to the page, and ships with a baseline so the change can be judged after four weeks. It doesn't touch pages that already earn their clicks.

> **Needs live data.** Search Console clicks, impressions, click-through rate and position per page don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, export the Performance report from Search Console (the Pages tab, plus the Queries tab filtered to each candidate page) and paste it, or connect the Search Console API.

## When to use

- "Rewrite our title tags", "improve our CTR", "write meta descriptions for these pages", "lots of impressions, few clicks", "our titles get cut off", "Google is rewriting our titles", "every page has the CMS default description", "bulk title audit".
- After a redesign or migration that reset titles to templates.
- Not for a full audit of one page: use `onpage-seo-audit`.
- Not for pages at positions 11–20 that need better content to reach page one: use `striking-distance-keywords`.
- Not for product and category pages at catalogue scale: use `ecommerce-seo`.
- Not for applying the new titles in the CMS: use `page-fix-publisher`.

## What you need

Required:
- **The site**, with at least 28 days of Search Console data (90 is better).

Ask for, or assume and state:
- **Scope**: whole site, a section, or a list of URLs. Default: the whole site, top 50 candidates.
- **Template behaviour**: does the CMS append " | Brand" to every title? This changes the space you have and prevents a doubled brand.
- **Voice and naming rules**: product names, capitalisation, words to avoid (Brand Kit or style guide).
- **Market**: country and language for reading results pages.
- **Pages to exclude**: legal, pages under test, pages changed in the last 28 days.

## Data and tools

- **In Slate:** Pages and site analytics give clicks, impressions, CTR and average position per page for any window; site analytics also gives the Search Console queries for each page (query level), which tells you the main query to write for. Sheets holds the bulk table and can draft options row by row with an AI column. Web research reads the live results page; Brand Kit supplies voice and naming.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, `date_range` `{preset: "90d"}`, `filters.gsc_impressions` `{min: 500}`, `filters.gsc_position` `{max: 10}` and `sort` `{field: "gsc.impressions", direction: "desc"}`; CTR is clicks divided by impressions. Query-level Search Console is not available through MCP yet: infer each page's main query from its title, H1 and slug and label it inferred, or check it with `competitor_research` (`view: "organic_keywords"` on your own domain lists Semrush keywords with the ranking URL) and `keyword_research` (`view: "overview"`). Read current titles and descriptions with `web_research` (`action: "scrape"`) and the competing titles with `action: "google_search"`. For 50 or more pages, load the table into a Sheet with `import_csv_to_sheet`, add a drafting column with `manage_sheet_columns` and run it with `execute_sheet`. `get_brand_context` for voice.
- **Without Slate:** export Search Console Performance by page for 90 days, then the queries for each candidate page; crawl the site or read each page for its current title and description. The interface exports at most 1,000 rows; use the API for larger sites.

## Procedure

1. **Pull the page table**: URL, clicks, impressions, CTR, average position, for the last 90 days.
2. **Build the site's own CTR curve.** Group non-branded pages with 500 or more impressions into position bands (1–2, 3–4, 5–7, 8–10) and take the median CTR of each band. Keep the homepage and brand pages out; brand searches inflate CTR. Use the site's curve, not an industry table: results pages differ too much by niche.
3. **Pick candidates.** Average position 10 or better, impressions in the top fifth of the site (or at least 500), CTR below 70% of the band median. Rank by missed clicks: impressions × (band median CTR − page CTR). Start with the top 20–50.
4. **Remove false candidates.** Pages where a featured snippet, AI Overview, video carousel or ads take the clicks (check the live results; send snippet cases to `featured-snippet-optimizer`); pages changed in the last 28 days; pages whose impressions come from many unrelated queries at deep positions (page-level averages hide this; query data shows it).
5. **Gather per page**: the main query (from query data, or inferred and labelled), the page type, the current title and description, what Google displays for the query (if the shown title differs from yours, Google rewrote it), and the titles of the top five results.
6. **Write the title.** Follow the patterns in `references/title-meta-patterns.md`. Main query in the first few words; then the reason to click (a specific outcome, scope, audience, number, format or freshness, only if the page delivers it); brand at the end only if it helps and the template doesn't add it; 50–60 characters with the key words in the first 50; unique on the site; same promise as the H1.
7. **Write the description.** 140–160 characters: what the reader gets, one specific that backs it (a number, a scope, a proof point), and what they can do next. The main query once, naturally. Unique, and true to the body: Google replaces descriptions that don't match the page.
8. **Check the set.** No duplicates across pages; no doubled brand; no claim the page can't support; no year unless the page is updated each year; slugs unchanged (change the title, not the URL).
9. **Give options where they matter**: two or three titles for the top 10 pages by missed clicks, one for the rest.
10. **Set the baseline and the test.** Record each page's clicks, impressions, CTR and position for the 28 days before publishing and the publish date. Ship in batches, not one page a day, and judge after 28 days: CTR against the baseline at a similar position, or against the band median if position moved.

## Output

A table the owner can approve line by line (document, CSV or Sheet), plus a short summary.

```markdown
## Title and description rewrites: <site>, <date>
Data: Search Console via <source>, <window>. Site CTR curve: positions 1–2 <x%>, 3–4 <x%>, 5–7 <x%>, 8–10 <x%>.
Candidates: <n> pages, est. missed clicks <n>/month (estimate from the curve, not a forecast).

| URL | Main query (source) | Position | Impressions | CTR vs band | Current title | Proposed title (chars) | Current description | Proposed description (chars) | Reason |

### Left alone
- <URL>: CTR at or above band median.
- <URL>: clicks taken by a featured snippet; see featured-snippet-optimizer.

### Measure
Baseline window: <dates>. Publish date: <date>. Check: <publish + 28 days>.
```

## Quality checks

- Every metric names its window; inferred queries are labelled inferred.
- The CTR curve comes from this site's data, and brand pages were excluded from it.
- Every title and description has a character count and is unique across the site.
- No title or description promises a number, year, price or feature the page doesn't show.
- The brand appears at most once per title, accounting for any template suffix.
- Pages whose clicks go to results-page features are separated, not rewritten.
- A baseline and check date are recorded.

## Common mistakes

- **Starting with the worst CTR, not the most missed clicks.** A 1% CTR on 200 impressions matters less than 3% on 40,000 where 6% is normal.
- **Using a generic CTR table.** Results pages vary by niche; compare pages with the site's own curve.
- **Rewriting titles that already win.** Above-median CTR at position 1–3 means leave it.
- **Clickbait that the page breaks.** Higher CTR followed by quick returns to the results doesn't last.
- **Changing slugs with titles.** URLs carry links; change the title and leave the URL alone.
- **Judging after a week.** Recrawl and position noise need about four weeks.
- **Changing one page a day.** Batches with a recorded date make results readable.

## Related skills

- `onpage-seo-audit`: a full audit of one page, beyond its title and description.
- `featured-snippet-optimizer`: when a snippet takes the clicks at your position.
- `striking-distance-keywords`: pages at positions 11–20 that need content, not copy.
- `serp-landscape-analysis`: read a results page in depth before writing for it.
- `page-fix-publisher`: push the approved titles and descriptions to the CMS.
- `seo-performance-report`: track the CTR change after publishing.
