---
name: technical-seo-audit
description: "Audits the technical layer of a site on a representative set of key pages: crawlability, robots.txt, XML sitemaps, status codes and redirects, canonicals, JavaScript rendering, structured data and page experience. Every finding is banded P0 to P3, backed by example URLs and paired with a fix, and the report says plainly what it could not check. Use when someone asks for a technical SEO audit, a site audit or SEO health check, why Google isn't picking up pages, a robots.txt or sitemap review, redirect chains, canonical problems, whether a JavaScript site is crawlable, or an SEO check before or after a launch."
license: MIT
compatibility: "Any AI agent that can fetch web pages, robots.txt and sitemaps. Raw HTML and response headers (curl or a similar raw fetch) make it more accurate. Search Console access, a crawler export or server logs are optional and fill named gaps."
metadata:
  title: "Technical SEO audit"
  category: "SEO: technical"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, seo_page_audit, screenshot_page, query_pages (Slate MCP); Web research, Page audit, Screenshot and Search Console page data in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/technical-seo-audit"
  author: "Slate"
  version: "1.0.0"
---

# Technical SEO audit

Checks whether search engines can crawl, render, index and trust a site, on a sample of pages that covers every template, and returns findings banded P0 to P3 with example URLs and the fix for each. It works bottom up through six layers, because a fault low down (a robots.txt block, a stray noindex) makes everything above it irrelevant, and it separates "checked and fine", "found a problem" and "couldn't check here". In [Slate](https://slatehq.com) it also runs the page audit on each URL and reads Search Console clicks for your tracked pages, so fixes are ranked by the traffic they protect.

## When to use

- "Run a technical SEO audit", "site audit", "SEO health check", "why isn't Google indexing our pages", "check our robots.txt and sitemap", "we have redirect chains", "canonical issues", "is our React/Next.js site crawlable", "SEO check before launch".
- A quarterly health check, the first week after a redesign or replatform, or the first step of a traffic-drop investigation.
- Not for one page's titles, headings and content: use `onpage-seo-audit`.
- Not for Google's reasons on specific unindexed URLs: use `indexation-diagnosis` (needs Search Console).
- Not for planning a migration: use `site-migration-seo-plan`. Speed only: `core-web-vitals-triage`. Language tags in depth: `hreflang-audit`.

## What you need

Required:
- **The domain** and the preferred version (https, www or not).

Ask for, or assume and state:
- **Goal**: routine check, pre-launch, post-launch or drop investigation. Default: routine. A drop investigation also needs the date the drop started.
- **Page set**: the URLs that matter most. If none, build 15 to 30 in step 2.
- **Platform**: CMS or framework (WordPress, Webflow, Shopify, Next.js, a single-page app). It tells you which rendering faults to expect.
- **Rough size**: tens, thousands or hundreds of thousands of URLs. Crawl budget and faceted navigation only matter at the large end.
- **Optional extras**: Search Console access or exports (Page indexing, Core Web Vitals), a crawler export (Screaming Frog, Sitebulb), server logs. Each fills a named gap; without them, list the gap instead of guessing.

## Data and tools

- **In Slate:** Web research reads each page and lists a sitemap's URLs; Page audit checks one URL at a time (metadata, headings, canonical, robots directives, structured data, links, images); Screenshot shows what actually renders; Search Console data on the Pages screen gives clicks and impressions for tracked pages, which tells you which templates carry traffic.
- **With the Slate MCP server:** `web_research` with `action: "sitemap"` (`sitemap_url`, `limit`, `include_string` to sample one section) and `action: "scrape"` (`extract_mode: "markdown"` for the text a reader sees); `seo_page_audit` per URL with `output_type: "json"` so findings aggregate; `screenshot_page` with `screenshot_type: "aboveTheFold"` to compare against the served HTML; `query_pages` with `view: "list"` sorted by `gsc.clicks` for the traffic-bearing pages; `web_research` with `action: "google_search"` for rough `site:` probes. Every call uses workspace credits, so audit the sample, not the whole sitemap.
- **Without Slate:** the agent's web fetch plus raw requests (`curl -sI` for status and headers, `curl -sL` for HTML). Many fetch tools convert pages to text and drop the `<head>`, so read canonicals, meta robots and hreflang from raw HTML. Free Google tools fill the rest: the PageSpeed Insights API for Core Web Vitals field data, the Rich Results Test and Search Console URL Inspection for what Google renders. Index counts, crawl stats and orphan pages need Search Console, a crawler or logs; when they are missing, they go in the "Not checked" list.

## Procedure

1. **Scope.** Write five lines: domain and preferred version, goal, platform, rough size, and (for a drop) the start date and anything shipped around it. Confirm what you inferred in one message.
2. **Build the page set.** 15 to 30 URLs: the homepage, every template (listing or category, detail or product, article, landing, pricing, docs) with at least two examples each, the top pages by organic clicks if you have them, and every URL the user named. On large sites, sample by template and write down the sampling rule.
3. **Check the control files.** robots.txt: returns 200 (a 5xx makes Google pause crawling; a 4xx is read as "no rules"), stays under 500 KB, doesn't disallow important paths, CSS or JavaScript, has no leftover `Disallow: /` from staging, and declares the sitemap. Sitemaps: valid XML, at most 50,000 URLs or 50 MB per file; sample 20 to 50 listed URLs and confirm each returns 200, is indexable and is its own canonical; `lastmod` should track real edits, not every build. Host versions: http to https, www to the preferred host and the trailing-slash variant each reach the final URL in one 301.
4. **Fetch every page raw.** Record per URL: status code, redirect hops, final URL, canonical, meta robots and `X-Robots-Tag` header, title, H1, hreflang, JSON-LD types, internal link count and served text length. Run the page audit on each URL when you have it.
5. **Check rendering.** Compare the raw HTML with the rendered page (screenshot or a rendered fetch). Main content, title, canonical, meta robots, internal links and structured data should all be in the server HTML. Content that appears only after JavaScript runs is a finding; a canonical or robots value that differs between raw and rendered HTML is P1. Navigation must use `<a href>` links, not click handlers.
6. **Check indexability.** Canonical pages reference themselves, with matching protocol, host and trailing slash; no canonical points to a redirect, a 404 or a noindexed URL; no mixed signals (canonical says A, sitemap lists B, internal links point to C). noindex appears only where intended (internal search, thank-you pages, staging). Request a made-up URL such as `/zz-test-404-check`: anything but 404 or 410 means soft 404s site-wide. Tracking and sort parameters should not create indexable duplicates.
7. **Check architecture and links.** Important pages sit within about three clicks of the homepage; breadcrumbs match the URL path; internal links point straight at final URLs (no redirect hops, no 404s); URLs are lowercase, hyphenated and free of session IDs.
8. **Check structured data.** Each template carries the type that fits it, with required properties filled and only facts visible on the page; Organization on the homepage; no duplicate or conflicting blocks from plugins.
9. **Check page experience and security.** HTTPS everywhere, no mixed content, viewport meta, image width and height set, no full-screen interstitial on mobile. Core Web Vitals per template from field data when available; label any lab number as lab.
10. **Probe index reality.** `site:` queries for the domain and each section, plus Search Console page counts if available. `site:` numbers are rough: use them only to spot large mismatches, such as a 2,000-URL sitemap with 40 results.
11. **Band the findings.** Read `references/audit-checklist.md` for the layer checks and the P0 to P3 definitions. Write one finding per root cause with every affected example URL, not one finding per URL.
12. **Sequence the fixes.** P0 first, then P1 in order of the traffic on the affected template. Group fixes by owner (developer, content, SEO) and name the single biggest blocker.

## Decision rules

- A canonical is a hint, not a directive. When content moved, redirect it.
- Never block in robots.txt a URL you want removed from the index: Google can't see its noindex.
- A sitemap that lists redirects, 404s or non-canonical URLs is P1, worse than a short sitemap.
- Redirects take one hop. Chains are P2, P1 on top pages; loops on important pages are P0.
- Raise crawl budget only for sites above about 10,000 URLs or with faceted navigation.
- Judge content only after indexability: advice for a noindexed page is wasted.

## Output

A Markdown report (a document or artifact when the user wants to share it), plus the findings table as CSV on request.

```markdown
## Technical SEO audit: <domain>, <date>
Goal: <routine / pre-launch / post-launch / drop since <date>>
Method: page-set audit of <n> URLs across <n> templates, plus robots.txt and sitemaps. Not a full crawl.

### Summary
- Biggest blocker: <one sentence, with the fix>
- <2-4 more critical findings>

### Layer status
| Layer | Status (OK / issues / not checked) | Main finding |
|---|---|---|
| 1 Crawlability | | |
| 2 Indexability | | |
| 3 Rendering | | |
| 4 Architecture and links | | |
| 5 Structured data | | |
| 6 Page experience and security | | |

### Findings
| # | Severity | Layer | Issue | Example URLs | Evidence | Fix | Owner | Effort |

### Not checked, and what would check it
- <check>: needs <Search Console / a crawler / server logs>

### Fix order
1. <fix> (P0, <owner>)
```

## Quality checks

- Every finding names at least one audited URL and the evidence seen (status, header, tag value).
- The method line states the page count, the templates covered and that this is not a full crawl.
- No Core Web Vitals figure, index count or crawl stat appears without its source; unmeasured checks sit under "Not checked".
- Canonicals, meta robots and hreflang were read from raw HTML, not from a text conversion.
- Findings are grouped by root cause and sorted by severity, with the biggest blocker in the summary.
- Every fix is specific enough to hand to a developer (which template, which tag, which value).

## Common mistakes

- **Reading a converted page.** Text extraction strips the `<head>`; "no canonical found" is then a tool artefact, not a finding.
- **One finding per URL.** Thirty rows saying "missing canonical" hide that one template is broken. Group by cause.
- **Treating `site:` counts as coverage.** They are estimates; only Search Console gives indexed counts.
- **Raising crawl budget on a 300-page site.** It doesn't apply; spend the report on what does.
- **Missing JavaScript-injected tags.** A canonical or schema added only by script may differ from the server HTML; compare both.
- **Claiming full coverage.** A sample of 25 pages can't prove there are no orphan pages; say what a crawl would add.

## Related skills

- `indexation-diagnosis`: Google's reasons for specific unindexed URLs, from Search Console.
- `core-web-vitals-triage`: speed problems ranked by template, with developer fixes.
- `schema-markup-generator`: write the JSON-LD the audit found missing.
- `internal-linking-optimizer`: fix orphan and under-linked pages.
- `site-migration-seo-plan`: when the audit is part of a move.
- `seo-regression-monitor`: keep the fixed state from slipping on the next deploy.
- `onpage-seo-audit`: content and metadata on individual pages.
