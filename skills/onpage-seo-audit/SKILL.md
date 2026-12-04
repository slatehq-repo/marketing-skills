---
name: onpage-seo-audit
description: "Audits one page, or a short list of key pages, against the query each should rank for: title, meta description, headings, body content, internal links, images, URL and schema, each scored Pass, Needs work or Fail with the evidence quoted, then drafts the replacement title, description, H1 and outline ready to paste. Use when someone asks to audit or optimise a page for SEO, review a title tag, meta description or H1, check header structure or internal links, asks why a page isn't ranking for its keyword, or wants a landing page checked before launch."
license: MIT
compatibility: "Any AI agent that can read a web page. Web search helps to compare the page with what ranks now; keyword volume (Semrush or Ahrefs) and Search Console data for the page are optional."
metadata:
  title: "On-page SEO audit"
  category: "SEO: on-page and content optimisation"
  requires: "none"
  data-needed: "None"
  slate-tools: "seo_page_audit, web_research, keyword_research, query_pages, get_brand_context (Slate MCP); Page audit, Web research, Semrush, Search Console page data and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/onpage-seo-audit"
  author: "Slate"
  version: "1.0.0"
---

# On-page SEO audit

Audits a page against the one query it should rank for, across eight on-page checks, and drafts the fixes as text you can paste into the CMS. Each check is scored Pass, Needs work or Fail with the current value quoted, and the bar is set by the pages that rank for that query today, not by a generic checklist. A page that already passes is reported as passing and left alone. In [Slate](https://slatehq.com) it also reads your Brand Kit, so drafted titles and descriptions use your positioning and voice without you pasting them.

## When to use

- "Audit this page for SEO", "optimise this landing page", "why isn't this page ranking for <query>", "check my title and meta description", "is our H1 right", "SEO review before we launch this page".
- One page, or up to about 10 key URLs (product, pricing, top articles). For more, audit one page per template and apply the findings to the template.
- Not for crawling, indexing, redirects or speed across a site: use `technical-seo-audit`.
- Not for choosing which query a page should target: use `keyword-research`.
- Not for rewriting titles and descriptions across dozens of pages: use `title-meta-rewriter`.
- Not for a full list of subtopics the ranking pages cover and yours misses: use `content-gap-vs-top-results`.
- Not for applying the fixes in the CMS: use `page-fix-publisher`.

## What you need

Required:
- **The page**: a live URL, or the draft HTML or text for an unpublished page.
- **The target query**: one phrase the page should rank for. If missing, infer it from the title, H1 and first paragraph, or take the query with the most impressions for the page in Search Console, and confirm it before scoring. Without a target query an audit is opinion.

Ask for, or assume and state:
- **Market**: country and language. Default: the site's main market.
- **Page role**: commercial (sells or converts), informational (teaches) or navigational (brand, login, contact). Infer from the page.
- **Voice and positioning** for drafted copy: the Brand Kit, a style guide, or the homepage.
- **Competitor URLs**: 2–3 pages to compare against. If missing, use the top organic results for the query.
- **CMS limits**: which fields the team can edit (some templates lock the H1 or append the brand to every title).

## Data and tools

- **In Slate:** Page audit gives the structural read of the URL (title, meta description, headings, canonical, robots, schema, images, links and flagged issues). Web research reads the page body and the Google results for the query. Semrush shows the query's volume and which keywords the URL already ranks for; Pages and site analytics give the page's Search Console clicks, impressions and average position. Brand Kit supplies voice, differentiators and CTAs.
- **With the Slate MCP server:** `seo_page_audit` with `url` and `output_type: "json"` for the structural checks; `web_research` with `action: "scrape"` and `extract_mode: "markdown"` to read the body as a visitor does (it returns the main content only, so navigation and footer links are not in it); `web_research` with `action: "google_search"`, `query` and `locale` for the top results, People Also Ask and related searches; `keyword_research` with `view: "overview"` for the query's volume and difficulty, and `view: "organic_results"` for the pages that rank; `query_pages` with `view: "list"` and `search` set to the URL path to find the page, then `view: "summary"` with its `page_id` for clicks, impressions and position (tracked pages only); `get_brand_context` for voice. Research calls use workspace credits, so audit the page once and reuse the result.
- **Without Slate:** read the page source (view-source or the agent's web fetch) and use the agent's web search for the results page. Some fetch tools strip `<script>` tags, so JSON-LD can look missing when it is there: confirm structured data in the raw source or Google's Rich Results Test before reporting it absent. Keyword volume from Semrush or Ahrefs and a Search Console export for the page are optional; label anything not measured as inferred.

## Procedure

1. **Fix the target query.** One primary query per page, plus up to three close variants. If another page on the same site targets the same query (search `site:<domain> <query>`, or check which URLs get impressions for it in Search Console), stop: optimising both makes them compete. Flag it and route to `keyword-cannibalization-check`.
2. **Check the page can rank at all.** Status 200, no `noindex` in the meta robots tag or the `X-Robots-Tag` header, a canonical that points to itself (or deliberately elsewhere), and the main text present in the server HTML rather than only after JavaScript runs. Any failure here is Critical and goes to `technical-seo-audit`; no title rewrite helps a page search engines can't index.
3. **Record the current state exactly.** Title, meta description, H1, the H2 and H3 outline, canonical, schema types, images (alt text, file names, dimensions, lazy loading), internal links in and out of the body, URL, word count. Quote values; don't paraphrase them.
4. **Read the page as the searcher.** Do the first 100 words answer the query or state what the page offers? Does the body deliver what the title promises? Name the page type: guide, list, comparison, tool, product page, category page.
5. **Calibrate against what ranks.** Search the query in the target market and read the top 3–5 organic results: page type, depth (sections, rough length), formats (tables, steps, screenshots, video), freshness, and how their titles are built. If most of the top results are a different page type from yours (product pages where you have an article, or the reverse), that is the first finding, ahead of any tag fix.
6. **Score the eight checks** (title, meta description, headings, body content, internal links, images, URL, schema) as Pass, Needs work or Fail, using `references/onpage-checklist.md`. Every score carries the quoted evidence and, below Pass, the specific fix.
7. **Prioritise.** Critical: broken, missing or actively hurting (no title, duplicate title, no H1 or an H1 on another topic, a page-type mismatch, schema that contradicts the visible page, broken internal links). Important: works but underperforms. Polish: small gains. Cap the list at about 10 fixes per page; a longer list means it isn't prioritised.
8. **Draft the replacements.** Title (two options for revenue pages, one for the rest) and meta description, each with a character count; H1; an H2 outline that covers the sub-questions the ranking pages answer; a first paragraph if the current one doesn't answer the query; 2–4 internal links (source page, anchor text, target), using only URLs you confirmed exist in the sitemap or by site search. For schema, name the type and the properties to fill and pass the JSON-LD work to `schema-markup-generator`.
9. **Write the verify-after-publish list** for whoever ships the change.

## Decision rules

- **Lengths are display limits, not ranking rules.** Titles of 50–60 characters, descriptions of 140–160, with the important words first. Say "may be cut off in results", never "too long for Google".
- **Title and H1 share a promise, not a string.** Same topic and intent; different wording is fine.
- **No keyword density targets.** Use the query where a reader expects it (title, H1, opening, one H2); flag repetition that reads unnaturally.
- **Leave winners alone.** A page in positions 1–3 with stable clicks gets only Critical fixes. Cosmetic edits to a page that works carry risk and no gain.
- **Don't promise rich results.** FAQ and HowTo markup rarely produce rich results now; recommend schema that matches the page, not schema for decoration.

## Output

A report per page, under about 1,500 words. For several pages, open with a cross-page summary: defects shared by a template (fix once in the CMS), pages competing for the same query, and the order to work in.

```markdown
## On-page audit: <URL>
Target query: <query> (<country>) | Page role: <commercial/informational/navigational> | Date: <date>
Data: <page audit / page source>, results read <date>, <Search Console: clicks, impressions, position for <window>, or "not available">

### Summary
<2–3 sentences: what works, what is broken, what to fix first.>

| Check | Score | Note |
|---|---|---|
| Title | Pass / Needs work / Fail | |
| Meta description | | |
| Headings | | |
| Body content | | |
| Internal links | | |
| Images | | |
| URL | | |
| Schema | | |

### Critical fixes
- **Current:** "<exact value>" **Problem:** <why> **Fix:** <replacement>

### Important fixes
### Polish

### Drafted replacements
- Title: "<current>" → "<proposed>" (<n> characters)
- Meta description: "<current>" → "<proposed>" (<n> characters)
- H1: "<current>" → "<proposed>"
- Outline: H1 / H2 / H3 tree
- Internal links: <source page> → <target page>, anchor "<text>"

### Verify after publishing
- [ ] Title, description and H1 on the live page match the approved text
- [ ] Schema validates in the Rich Results Test
- [ ] New internal links resolve with a 200
- [ ] If the URL changed: 301 from the old URL, internal links updated, sitemap updated
```

## Quality checks

- The target query is stated, and was confirmed or labelled as inferred.
- Indexability was checked before any on-page finding.
- Every score quotes the current value; nothing is described from memory of the site.
- The comparison with ranking pages names the URLs read and the date.
- Every drafted title and description has a character count, is unique on the site, and only promises what the page delivers.
- Internal link suggestions point to URLs confirmed to exist.
- Numbers (volume, clicks, position) carry their source and window, or are absent.

## Common mistakes

- **Auditing without a query.** "Make it more SEO" produces decoration. Establish the query first.
- **Tag fixes on the wrong page type.** If Google ranks product pages for the query, a better-tagged blog post still loses. Report the mismatch first.
- **Keyword density advice.** Repeating the phrase five times is not a fix; covering the topic the searcher needs is.
- **Trusting a scrape for schema.** Text extraction often drops JSON-LD. Check the raw source before saying schema is missing.
- **Rewriting a page that already wins.** Position 2 with steady clicks needs nothing cosmetic.
- **Inventing internal link targets.** Suggest only pages that exist.

## Related skills

- `technical-seo-audit`: when the page can't be crawled, rendered or indexed.
- `keyword-research`: when the page has no clear target query.
- `content-gap-vs-top-results`: the full list of subtopics the ranking pages cover that this one misses.
- `title-meta-rewriter`: titles and descriptions across many pages, starting with low click-through ones.
- `schema-markup-generator`: write the JSON-LD this audit recommends.
- `eeat-audit`: authors, sources and trust signals in depth.
- `page-fix-publisher`: apply the approved fixes in WordPress, Webflow, Sanity or Strapi.
