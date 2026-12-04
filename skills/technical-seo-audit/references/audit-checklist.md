# Audit checklist: six layers, bottom up

Work up from layer 1. A failure in a lower layer makes the layers above it moot: a page that can't be crawled can't be indexed, and schema on a noindexed page does nothing. For each layer, the first list is what a page-set audit can verify from fetched pages and control files; the second is what needs other data. Put the second list under "Not checked" when that data is missing.

## 1. Crawlability: can crawlers reach the URLs?

Verify from the page set and control files:
- robots.txt returns 200, parses cleanly, stays under 500 KB and has no rule that blocks an important section.
- CSS and JavaScript files are not disallowed (blocked assets break rendering).
- No `Disallow: /` or blanket rules left over from a staging environment.
- The sitemap is declared in robots.txt (or submitted), returns 200 and is valid XML; a sitemap index lists child sitemaps that all resolve.
- Sampled sitemap URLs return 200, are indexable and are their own canonical.
- Internal links in the sampled pages resolve without 404s and without passing through redirects.
- Important pages are not marked noindex or nofollow by meta tag or `X-Robots-Tag` header.

Needs a crawler or server logs: infinite URL spaces (calendars, filter combinations, session parameters), how often Googlebot actually reaches each section, crawl requests wasted on low-value URLs, orphan pages.

## 2. Indexability: which crawlable URLs should be indexed?

Verify from the page set:
- One URL per piece of content. Canonical tags on canonical pages point to themselves, with the exact protocol, host and trailing slash.
- No mixed signals: the canonical, the sitemap and internal links all name the same URL.
- No canonical points to a redirect, a 404, a noindexed page or a page in another language.
- noindex where it belongs (internal search results, filtered views, thank-you pages, staging) and nowhere else.
- Honest status codes: 200 for live pages, 301 or 308 for moved ones, 404 or 410 for gone ones. A made-up URL returns 404, not a 200 "not found" page (soft 404).
- Redirects observed while fetching are single hops; http to https and host and slash normalisation are one hop each.
- Tracking, sort and session parameters don't create indexable duplicates.

Needs Search Console: indexed versus submitted counts, the Page indexing report's reasons ("Crawled, currently not indexed", "Duplicate, Google chose different canonical"), the canonical Google selected per URL, manual actions.

## 3. Rendering: does the served HTML match what users see?

Verify by comparing raw HTML with the rendered page:
- Main content, title, meta description, canonical, meta robots, hreflang and JSON-LD are present in the server HTML.
- No value changes between raw and rendered HTML (a script rewriting the canonical or adding noindex is a P1 finding).
- Content isn't hidden behind clicks, tabs that load on demand, or infinite scroll without paginated URLs.
- Above-the-fold images are not lazy-loaded; below-the-fold images are.
- Users and crawlers get the same substantive content (no cloaking).

Needs Search Console: URL Inspection's rendered HTML and screenshot, which show what Google's renderer actually saw.

## 4. Architecture and links

Verify from the page set:
- URLs follow the site's hierarchy; important pages are within about three clicks of the homepage through the main navigation.
- Breadcrumbs are present on deep templates, match the URL path and carry BreadcrumbList markup.
- Internal anchors describe the target ("pricing for agencies", not "click here").
- URL hygiene: lowercase, hyphens, short, no session IDs, one trailing-slash policy, one host.

Needs a crawler: the full internal-link graph, click depth for every URL, orphan pages, how link equity spreads.

## 5. Structured data

Verify per template:
- JSON-LD with a type that fits the template (Organization on the homepage, Article or BlogPosting on posts, Product on product pages, BreadcrumbList on deep pages, SoftwareApplication on app pages).
- Required properties filled for the rich result the page aims at; values match visible content.
- No duplicate or contradictory blocks (two Organization blocks with different names, a plugin and a theme both emitting Product).
- Authors and publishers on content pages are named and consistent.

Recommend testing candidates in the Rich Results Test before shipping. Search Console's enhancement reports show errors at scale.

## 6. Page experience and security

Verify from the page set:
- HTTPS on every URL, no mixed-content references in the HTML, HSTS header present.
- Viewport meta present; layout readable at phone width; no full-screen interstitial on arrival.
- Images have width and height (protects against layout shift) and use modern formats where possible.

Needs field data (Chrome UX Report through PageSpeed Insights or the CrUX API, or the site's own real-user monitoring): Core Web Vitals at the 75th percentile. Lab scores explain causes but are not the pass or fail measure. Page experience matters, but it doesn't outrank relevance.

## Severity bands

| Band | Meaning | Examples |
|---|---|---|
| P0, blocking | Important pages can't be crawled or indexed, or are being removed | noindex on money pages, robots.txt blocking the site or a key section, canonicals on key pages pointing elsewhere, redirect loops |
| P1, high | Indexing or rendering problems that cost traffic now | canonical or robots changed by JavaScript, soft 404s at scale, redirect chains on top pages, sitemap full of redirects or 404s, main content only after interaction |
| P2, medium | Suboptimal, not blocking | missing or incomplete schema, stale `lastmod`, redirect chains on minor pages, breadcrumbs missing, partial mobile issues |
| P3, low | Polish | long URLs, minor header gaps, documentation of rules |

Raise a finding one band when it affects the pages that carry most organic traffic or revenue; lower it one band when it touches only pages nobody searches for.

## Findings table

| Column | What goes in it |
|---|---|
| Severity | P0 to P3 |
| Layer | 1 to 6 |
| Issue | One root cause, in one sentence |
| Example URLs | Up to five audited URLs, then "and <n> more on the same template" |
| Evidence | What was observed: status code, header, tag value, raw versus rendered difference |
| Fix | The change, specific to template and tag |
| Owner | Developer, content, SEO |
| Effort | S (hours), M (days), L (a sprint or more) |

## Judgement calls

- "Verified fine", "found a problem" and "couldn't check here" are three different results. Report all three.
- A redirect beats a canonical when content moved.
- A short sitemap of clean canonical URLs beats a complete one full of junk.
- When one template causes most findings, say so first: one template fix often clears dozens of rows.
