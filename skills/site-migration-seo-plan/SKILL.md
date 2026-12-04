---
name: site-migration-seo-plan
description: "Plans the SEO side of a site migration (domain change, new CMS or platform, URL restructure, merging sites, subdomain to subfolder): a baseline of what earns traffic, a complete URL inventory, a tiered redirect map with one-hop 301s, staging and launch-day checks, monitoring windows for the weeks after, and the triggers for a recovery plan. Use when someone is changing domains, replatforming, redesigning with new URLs, consolidating sites or sections, asks for a redirect map, a migration checklist, or why traffic fell after a launch. Needs Search Console data: built into Slate (slatehq.com), or export it from Search Console."
license: MIT
compatibility: "Needs Search Console page data (clicks and impressions per URL) to know what to protect, and Search Console itself after launch for indexing reports and the Change of Address tool. Page data is built into Slate (app or MCP server); otherwise a Search Console export. Backlinks per URL from Semrush or Ahrefs are optional but recommended."
metadata:
  title: "Site migration SEO plan"
  category: "SEO: technical"
  requires: "data"
  data-needed: "Search Console access"
  slate-tools: "query_pages, web_research, import_csv_to_sheet, edit_sheet_rows, get_sheet_rows (Slate MCP); Search Console page data, Sheets, Semrush and Ahrefs in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/site-migration-seo-plan"
  author: "Slate"
  version: "1.0.0"
---

# Site migration SEO plan

Plans a migration so search traffic survives it: record what earns traffic before anything changes, map every valuable old URL to its new home in one hop, test the map on staging and on launch day, and watch the right numbers for three months with clear triggers for action. The redirect map is the core of the work, and this skill builds it from data (clicks, impressions, backlinks) rather than from the sitemap alone, so the pages that matter get a human check. It also snapshots the old pages before launch, because after cutover there is nothing left to compare against.

> **Needs live data.** Search Console traffic per URL, the record of which pages earn clicks and must be protected, doesn't come with your AI agent. [Slate](https://slatehq.com) includes it: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, export the Pages report from Search Console (Performance, last 16 months) and share the file. Indexing reports and the Change of Address tool live in Search Console either way.

## When to use

- "We're moving to a new domain", "we're replatforming from WordPress to Webflow", "the redesign changes our URLs", "we're merging the blog subdomain into the main site", "build our redirect map", "migration checklist", "traffic fell after we relaunched".
- Ideally 30 or more days before launch; still useful on launch week and in the weeks after.
- Not for designing the new structure itself: use `site-architecture-planner`, then this.
- Not for a drop with no migration behind it: use `traffic-drop-diagnosis`.
- Not for a routine technical check: use `technical-seo-audit`.

## What you need

Required:
- **Old and new**: domains, platforms and URL patterns, or the planned new structure.
- **Launch date** and who owns redirects, the new templates and Search Console.

Ask for, or assume and state:
- **Migration type**: domain change, platform change, URL restructure, host or protocol change, merge, subdomain to subfolder (often several at once).
- **Search Console** access to the old property, and a verified property for the new domain if it changes.
- **Backlink data** per URL (Semrush or Ahrefs). Without it, protect pages by traffic only and say so.
- **Where redirects live**: server config, CDN rules, the CMS's redirect manager, a framework config. Each has limits on rule count and pattern syntax.
- **Staging URL** and how it is protected.

## Data and tools

- **In Slate:** Search Console data on the Pages screen gives clicks and impressions per tracked page; site analytics in the app adds query-level Search Console data for the top pages; Semrush and Ahrefs give backlinks and referring domains per URL (app only); Web research reads pages and lists sitemaps for the inventory and the snapshot; Sheets holds the redirect map with one row per URL.
- **With the Slate MCP server:** `query_pages` with `view: "list"` and `date_range` set to `preset: "365d"` (or `start` and `end` for a longer window, if the synced data goes back that far), sorted by `gsc.clicks`, paging through with `page.limit` and `page.offset` (it covers the pages Slate tracks, so combine it with the sitemap); `query_pages` with `view: "timeseries"` per key page for the after-launch comparison; `web_research` with `action: "sitemap"` and `action: "scrape"` for the inventory and the pre-launch snapshot; `import_csv_to_sheet`, `edit_sheet_rows` and `get_sheet_rows` for the redirect map. Backlinks and query-level data aren't available through MCP yet; use the Slate app.
- **Without Slate:** a Search Console Performance export (Pages tab, 16 months; Queries filtered per top page), an analytics export of organic landing pages, a Semrush or Ahrefs export of pages with referring domains, a crawler for the old site, and `curl -sI` (or any tool that shows every hop) to test redirects. Search Console's URL Inspection, Page indexing report and Change of Address tool are needed after launch, with or without Slate.

## Procedure

1. **Classify the move.** List which types apply. Change of Address applies only to domain or subdomain moves; a platform change may keep every URL; a restructure needs the most redirects. Write the risk level: domain change plus new URLs plus new platform at once is the riskiest combination; suggest splitting it if the timeline allows.
2. **Baseline (before anything changes).** Export 16 months of clicks and impressions per page, the top queries for the top pages, rankings for the 30 to 50 queries that bring revenue, organic landing pages and conversions, and backlinks per URL. Save robots.txt, sitemaps and a raw-HTML snapshot of the top 100 pages (title, meta description, canonical, H1, structured data types, word count, internal links).
3. **Build the URL inventory.** Combine: sitemap URLs, Search Console pages with at least 1 click or 10 impressions in 16 months, URLs with at least one referring domain, analytics landing pages with organic sessions in 12 months, and a crawl of the old site. Include images and PDFs that get traffic or links. Normalise (host case, trailing slash, tracking parameters stripped) and deduplicate.
4. **Tier the URLs.** Tier 1: the pages that together bring about 80% of organic clicks, plus any page with 10 or more referring domains or a conversion role. Tier 2: anything else with clicks or links. Tier 3: no clicks, no links.
5. **Write the redirect map.** One row per old URL. Same content: its new URL. Merged: the page that absorbed it. Removed but valuable: the closest page on the same topic, or keep the page. Removed with no value: 410. Never send everything to the homepage (Google treats that as a soft 404). Use pattern rules for systematic changes and explicit rows for exceptions; check rule order. Every target must return 200, be indexable and be its own canonical. Every redirect is a 301 or 308, in one hop.
6. **Check parity for Tier 1.** Compare old snapshot and new page: same intent and main content, title and H1 close in meaning, structured data kept, internal links to it kept, no large cuts to sections that matched top queries. Flag any Tier 1 page whose new version drops more than about a third of its content.
7. **Prepare staging.** Read `references/migration-checklists.md` and run the pre-launch list: staging behind authentication, new internal links pointing at final URLs, self-referencing canonicals, updated hreflang, new sitemaps, production robots.txt ready, analytics and the new Search Console property in place. Test every Tier 1 redirect and a sample of the rest on staging if the setup allows.
8. **Run launch day.** Deploy, lift staging blocks, check robots.txt and meta robots, test all Tier 1 redirects (status, target, hops, final 200) and 50 random others, submit the new sitemaps, keep a sitemap of old URLs submitted for a few weeks, file Change of Address (and Bing's Site Move) for domain moves, and request indexing for the top URLs.
9. **Monitor in windows.** Days 1 to 3: 404s, 5xx, redirect tests, stray noindex. Week 1: new-property indexing and Page indexing errors daily; Tier 1 clicks against baseline. Weeks 2 to 4: a full pass over the redirect map, chains collapsed, old URLs still linked internally. Months 2 and 3: traffic and rankings by tier against baseline, with parity checks on the biggest losers.
10. **Act on triggers.** Any Tier 1 URL returning 404 or 5xx: fix the same day. Tier 1 clicks down more than 20% after 14 days (against the same weekdays before launch, allowing for seasonality): run the recovery protocol in the reference. New-property indexed pages flat after 14 days: look for a crawl blocker. Keep redirects for at least a year, ideally for good, and keep the old domain registered.

## Output

1. **Migration plan** (document): type and risk, baseline summary, tier counts, owners, the dated checklist, monitoring windows and triggers.
2. **Redirect map** (sheet or CSV):

```markdown
| Old URL | Tier | Clicks (16 mo) | Impressions | Referring domains | New URL | Rule (pattern / explicit) | Code | Target status | Parity (Tier 1) | Notes |
```

3. **Monitoring log** (after launch):

```markdown
| Date | Window | Check | Result | Action | Owner |
```

## Quality checks

- Every URL with clicks or referring domains in the baseline has a row and a decision.
- No redirect target is itself a redirect, a 404 or a noindexed page; no row points to the homepage by default.
- Every Tier 1 row had a parity check against the saved snapshot.
- Baseline numbers name their source and date range; nothing is estimated.
- Staging was protected by authentication, and the production robots.txt was checked on launch day.
- The plan names an owner and a date for every checklist item.

## Common mistakes

- **Mapping only the sitemap.** Old URLs with links or traffic are often missing from it. Build the inventory from several sources.
- **Redirecting everything to the homepage.** Google treats it as a soft 404 and the pages' value is lost.
- **Chains from earlier migrations.** Old to older to new adds hops; point every old URL straight at its final URL.
- **No snapshot.** After cutover the old pages are gone, and "what changed?" can't be answered.
- **Staging protected by robots.txt or noindex alone.** Leaked staging URLs get indexed, and the noindex sometimes ships to production. Use authentication.
- **Removing redirects after a few months.** Links and bookmarks keep arriving for years. Keep them.

## Related skills

- `site-architecture-planner`: design the new structure before mapping to it.
- `technical-seo-audit`: audit the new site in its first week.
- `traffic-drop-diagnosis`: when traffic hasn't recovered by month three.
- `broken-link-fixer`: clean up broken backlinks and internal links after launch.
- `hreflang-audit`: re-check language tags on a multilingual migration.
- `seo-regression-monitor`: keep watching key pages once the move settles.
