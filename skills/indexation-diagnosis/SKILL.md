---
name: indexation-diagnosis
description: "Works out why pages aren't in Google's index and what to do about each group: reads Google's stated reasons from Search Console (Page indexing report, URL Inspection), checks every candidate URL live (status code, robots.txt, noindex, canonical, rendered content, internal links), separates technical blocks from Google's quality choices, groups the causes by template, and writes fixes with realistic timelines. Use when someone says pages aren't indexed, 'Crawled - currently not indexed', 'Discovered - currently not indexed', 'Google chose different canonical', soft 404s, excluded by noindex, a new page isn't on Google, or the indexed page count dropped. Needs Search Console: page data is built into Slate (slatehq.com); the indexing reasons come from a Search Console export."
license: MIT
compatibility: "Needs Search Console: the Page indexing report and URL Inspection results (export, paste or the Search Console API), plus clicks and impressions per page. Page data is built into Slate (app or MCP server). The agent also needs web fetch, ideally raw HTML and headers, to check each URL."
metadata:
  title: "Indexation diagnosis"
  category: "SEO: technical"
  requires: "data"
  data-needed: "Search Console access"
  slate-tools: "query_pages, web_research, seo_page_audit (Slate MCP); Search Console page data, Web research and Page audit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/indexation-diagnosis"
  author: "Slate"
  version: "1.0.0"
---

# Indexation diagnosis

Explains why pages are missing from Google's index, group by group, and gives each group one decision: fix it, improve it, accept it or remove it. It starts from Google's own stated reason for each URL, then checks the page itself, because the report says what Google concluded and the page shows why. It separates the states you caused (noindex, robots blocks, broken canonicals, soft 404s) from the ones Google chose (crawled or discovered but not indexed, a different canonical picked), since the first get a code fix and the second need better or fewer pages, not a resubmission.

> **Needs live data.** Search Console data doesn't come with your AI agent. [Slate](https://slatehq.com) includes Search Console clicks and impressions per page, which show the pages Google never shows in results: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, export the Pages report from Search Console. Either way, Google's stated reasons (the Page indexing report and URL Inspection) come from Search Console itself: export the report or paste the inspection results.

## When to use

- "Our pages aren't indexed", "Search Console shows 4,000 'Crawled - currently not indexed'", "'Discovered - currently not indexed' keeps growing", "Google chose a different canonical", "soft 404 errors", "our new blog posts don't show up on Google", "indexed pages dropped by half".
- After a launch, a migration, a template change or a CMS plugin update, or when a section never gets impressions.
- Not for a full technical check: use `technical-seo-audit`.
- Not for pages that are indexed but rank poorly: use `onpage-seo-audit` or `content-refresh`.
- Not for a fall in traffic with indexing intact: use `traffic-drop-diagnosis`.

## What you need

Required:
- **The domain** and **Search Console access or exports**: the Page indexing report (each reason with its count and example URLs; filter to "All submitted pages" to focus on URLs you want indexed) and the Sitemaps report.

Ask for, or assume and state:
- **Which pages matter**: URLs or sections. Default: every URL in the XML sitemaps, which is the site's own list of pages it wants indexed.
- **URL Inspection results** for up to 20 to 50 key URLs: coverage state, Google-selected and user-declared canonical, last crawl date, crawl and indexing allowed. Pasted from the tool, or through the URL Inspection API (about 2,000 inspections per property per day).
- **When it started** and what changed around then (launch, migration, template, plugin, robots.txt edit).
- **Platform**: CMS and framework, which suggests likely causes (SEO plugins that noindex archives, client-side rendering).

## Data and tools

- **In Slate:** Search Console data on the Pages screen gives clicks and impressions per tracked page: a wanted page with zero impressions over 90 days is a strong candidate for "not indexed" (or indexed and never shown). Web research reads each URL and lists sitemaps; Page audit checks robots directives, canonical and content on one URL. The Page indexing report and URL Inspection aren't in Slate; they come from Search Console.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, `date_range.preset: "90d"` and `filters.gsc_impressions` `{max: 0}` for zero-impression pages (it covers the pages Slate tracks); `web_research` with `action: "sitemap"` for the wanted-URL list; `seo_page_audit` with `output_type: "json"` per candidate; `web_research` with `action: "scrape"` for the rendered text; `web_research` with `action: "google_search"` and a quoted URL or `site:` query as a rough spot check only.
- **Without Slate:** Search Console exports (Performance by page for impressions, Page indexing per reason), URL Inspection pasted or through a Search Console API connection, and raw fetches (`curl -sI` for status, redirects and `X-Robots-Tag`; `curl -sL` for the HTML head).

## Procedure

1. **Define the wanted set.** List URLs that should be indexed: sitemap URLs plus priority sections. Leave out filter combinations, internal search, tag archives and thin utility pages unless the user wants them indexed. Not every URL should be in Google.
2. **Read Google's view.** From the Page indexing report, record each reason, its count among submitted URLs, the trend and example URLs. Inspect the key URLs: state, Google-selected canonical against the declared one, last crawl, whether crawling and indexing are allowed, and the fetched page.
3. **Add the traffic view.** Wanted URLs with zero impressions over 90 days join the candidate list, even if the report doesn't list them yet.
4. **Check each candidate live.** Record: status code and redirect hops, robots.txt rule, meta robots and `X-Robots-Tag`, canonical target and its status, raw against rendered content, the share of text unique to the page (versus header, footer and template), the number of internal pages linking to it, sitemap inclusion and `lastmod`.
5. **Classify by state and cause.** Read `references/indexing-states.md`. Put each candidate in one of two families: **blocked** (noindex, robots.txt, 4xx, 5xx, soft 404, redirect, canonical to another URL) or **Google's choice** (crawled or discovered but not indexed, duplicate with a different canonical chosen).
6. **Group by pattern.** Count candidates per template, folder and reason. "90% are `/tag/` pages" is a decision about tags, not 900 separate problems. Note when the problem started relative to changes.
7. **Decide per group.** Fix (an unintended block), improve (thin, duplicate or poorly linked pages worth keeping), accept (pages that shouldn't be indexed: take them out of the sitemap), or remove (delete with 404 or 410, or merge with a 301).
8. **Write the fixes.**
   - Unintended noindex or robots block: remove it at the template or plugin level.
   - Canonical mismatch: align canonical, internal links, sitemap and hreflang on one URL; if the pages truly duplicate each other, accept Google's choice or merge.
   - Soft 404: return a real 404 or 410, or give the page real content.
   - Crawled, not indexed: make the page clearly more useful than similar pages, merge near-duplicates, add links from strong related pages.
   - Discovered, not indexed: cut low-value URLs that use up crawling, link the wanted pages from pages Google crawls often, keep `lastmod` honest, check server response times.
9. **Validate and set timelines.** Use "Validate fix" in Search Console for each fixed reason, and request indexing only for the 10 or so most important URLs. Technical fixes usually show within days to a few weeks; quality-driven states take weeks to months. Re-check at 2 and 6 weeks.

## Decision rules

- A rising "not indexed" count is fine when it's made of URLs you don't want indexed. Judge only the wanted set.
- Requesting indexing is a nudge, not a fix. Repeated requests for a page Google judged low value change nothing.
- Never block a URL in robots.txt to remove it from the index: Google can then no longer see its noindex.
- The Indexing API is only for job posting and livestream pages; don't use it for ordinary pages.
- When Google picks a different canonical, check which signals point where before overriding it; often the site itself sends mixed signals.

## Output

```markdown
## Indexation diagnosis: <domain>, <date>
Wanted URLs: <n> (<source>). Search Console data: <report export date, inspection count>. Impressions: <source, 90 days to <date>>.

### Summary
- <n> wanted URLs not indexed, <n> groups. Biggest group: <reason, template, cause>.

### By reason and pattern
| Reason (Search Console) | Wanted URLs | Template or folder | Cause found | Decision (fix / improve / accept / remove) | Fix | Owner |

### Key URLs
| URL | State | Google canonical | Declared canonical | Status | Robots | Inlinks | Impressions (90d) | Cause | Fix |

### Timeline
- Fixes shipped: <date>. Validate fix: <date>. Re-check: <2 and 6 weeks>.

### Not checked
- <what is missing: inspection results, server logs, rendered HTML>
```

## Quality checks

- Every state comes from Search Console with an export or inspection date; nothing is inferred from `site:` counts.
- Every cause was confirmed on the live URL (status, header or tag value seen).
- Findings are grouped by pattern, with counts, before any per-URL list.
- Each group has exactly one decision and an owner.
- Pages that shouldn't be indexed are labelled "accept", not "fix".
- Timelines are stated as ranges with a re-check date, not promises.

## Common mistakes

- **Treating every excluded URL as a problem.** Parameter, tag and filter URLs are often excluded on purpose.
- **Resubmitting instead of fixing.** "Crawled, currently not indexed" is a judgement on the page; resubmitting it doesn't change the page.
- **Checking only the text version.** Noindex in an HTTP header or a canonical added by a script won't show in a text conversion.
- **Reading the declared canonical only.** Google's chosen canonical is the one that counts; compare both.
- **Ignoring internal links.** Pages linked from nowhere but the sitemap are the first to sit in "Discovered".
- **Fixing URL by URL.** One template change usually clears the whole group.

## Related skills

- `technical-seo-audit`: the full crawl, render and index check.
- `internal-linking-optimizer`: link the wanted pages Google hasn't reached.
- `content-refresh`: improve pages Google crawled but chose not to index.
- `site-migration-seo-plan`: when the drop in indexed pages follows a move.
- `keyword-cannibalization-check`: when near-duplicate pages compete for one canonical.
