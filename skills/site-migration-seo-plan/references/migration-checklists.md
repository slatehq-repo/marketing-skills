# Migration checklists

Copy the lists that apply into the plan, add an owner and a date to each line, and tick them off in the monitoring log.

## Pre-launch (from about 30 days out)

Baseline and inventory:
- [ ] 16 months of Search Console clicks and impressions per page exported and saved.
- [ ] Top queries saved for every Tier 1 page.
- [ ] Rankings recorded for the 30 to 50 queries that bring revenue.
- [ ] Organic landing pages and conversions from analytics saved.
- [ ] Backlinks and referring domains per URL saved (if available).
- [ ] robots.txt, every sitemap and the raw HTML of the top 100 pages saved.
- [ ] URL inventory built from all sources, normalised and tiered.

Redirect map:
- [ ] Every Tier 1 and Tier 2 URL has a decision.
- [ ] Every target returns 200, is indexable and self-canonical (test on staging).
- [ ] No chains: earlier redirects updated to point at the final new URLs.
- [ ] Pattern rules tested against 20 real URLs each, including edge cases (trailing slash, uppercase, query strings, encoded characters).
- [ ] Media files and PDFs with traffic or links included.
- [ ] Redirect rules fit the platform's limits (rule count, pattern syntax, execution order).

Staging:
- [ ] Staging behind authentication (password or IP allowlist), not only robots.txt or noindex.
- [ ] Internal links, canonicals, hreflang, Open Graph URLs and structured data all use final new URLs.
- [ ] New XML sitemaps list only new canonical URLs.
- [ ] The production robots.txt is prepared separately and contains no `Disallow: /`.
- [ ] No noindex in templates that will go live (check meta robots and the `X-Robots-Tag` header).
- [ ] Tier 1 pages pass the parity check (intent, main content, title, H1, structured data, internal links).
- [ ] Analytics and tag manager installed on the new site; conversions tested.
- [ ] New Search Console property verified (domain moves); the old property stays verified.
- [ ] Rollback plan written: who decides, how to revert DNS or the deploy, how long it takes.

## Launch day

- [ ] Final snapshot of the old site taken just before cutover.
- [ ] Deploy; staging protection removed from production; robots.txt and meta robots checked on 10 pages.
- [ ] Every Tier 1 redirect tested: first response 301 or 308, `Location` equals the map's target, one hop, final status 200.
- [ ] 50 random Tier 2 and Tier 3 redirects tested the same way.
- [ ] http, https, www and non-www variants of old URLs each reach the final URL in one hop.
- [ ] New sitemaps submitted; a sitemap of old URLs kept submitted for a few weeks so redirects get recrawled.
- [ ] Domain moves: Change of Address filed in Search Console (old property to new); Site Move filed in Bing Webmaster Tools.
- [ ] Indexing requested for the top 10 to 20 new URLs through URL Inspection.
- [ ] Owned links updated: social profiles, directory listings, business profiles, email templates, ad final URLs, partner pages.

## After launch

Days 1 to 3:
- [ ] Server logs or a crawl checked for new 404s and 5xx on old and new URLs.
- [ ] Redirect test re-run on Tier 1.
- [ ] Page indexing report watched for "Not found (404)", "Redirect error" and "Excluded by noindex" on the new property.

Week 1:
- [ ] Daily: Tier 1 clicks against the same weekdays before launch.
- [ ] Redirect loops or chains fixed as found.
- [ ] Top backlinks (by referring domain strength) listed for outreach to update to new URLs.

Weeks 2 to 4:
- [ ] Full redirect pass over the whole map; failures fixed.
- [ ] Crawl of the new site: internal links that still point at old URLs updated.
- [ ] Structured data re-validated on each template.
- [ ] Core Web Vitals per template compared with the old site.

Months 2 and 3:
- [ ] Clicks and rankings by tier compared with baseline.
- [ ] The 20 pages that lost the most clicks checked for parity and internal links.
- [ ] Redirects confirmed live; plan to keep them for at least a year, ideally permanently.

## Recovery protocol

Run it when Tier 1 clicks are down more than 20% after 14 days, allowing for seasonality.

1. Test every Tier 1 old URL: 404s, 5xx, chains or wrong targets are fixed first.
2. Check robots.txt, meta robots and `X-Robots-Tag` on the new templates for leftover staging blocks.
3. Confirm the new sitemaps were processed and list only new canonical URLs.
4. Compare the biggest losers with their saved snapshots: missing content, changed intent, lost internal links.
5. Check canonicals: new pages must not point at old URLs or at each other by mistake.
6. On multilingual sites, check that hreflang points at new URLs and that return links exist.
7. Request indexing for the fixed URLs and log each fix with its date.

Most migrations with a complete map and preserved content settle within a few weeks to a few months; domain changes usually take longer than same-domain moves. If losses persist after about three months, the cause is usually content or structure, not crawling.

## Failures and how to prevent them

| Failure | Prevention |
|---|---|
| Old URLs return 404 | A map built from several sources, tested before cutover |
| Redirect chains | Every old URL points at its final new URL |
| Rankings lost on key pages | Same intent, content and internal links on the new page |
| Staging indexed, or noindex shipped live | Authentication on staging; robots and noindex checks on launch day |
| Parameters create duplicates on the new site | Parameter and canonical rules set before launch |
| Mixed http and https content | Asset URLs audited; https forced |
| Search Console blind spots | Both properties verified; Change of Address filed for domain moves |
| Sitemap lists old URLs | New sitemaps contain only new canonical URLs |
| Language versions lost (international sites) | hreflang remapped to new URLs with return links |
