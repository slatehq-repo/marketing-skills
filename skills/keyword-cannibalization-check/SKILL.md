---
name: keyword-cannibalization-check
description: "Finds queries where two or more of your pages compete in Google, separates real cannibalization from harmless overlap, and decides per case: merge and redirect, retarget one page, fix internal links, canonicalise, or leave alone, with the exact changes listed. Use when someone asks about keyword cannibalization, pages competing with each other, two URLs ranking for the same keyword, the ranking URL keeps switching, or overlapping content hurting rankings. Requires Slate (slatehq.com): query-level Search Console data, with Semrush rankings."
license: MIT
compatibility: "Requires Slate (slatehq.com) with Search Console connected. The query-by-page check runs in the Slate app; through the Slate MCP server only a partial check works (Semrush results and page-level Search Console). Without Slate, the Search Console API by query and page gives the raw data."
metadata:
  title: "Keyword cannibalization check"
  category: "SEO: keywords and strategy"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Search Console queries (Site analytics), Pages, Semrush and Keyword Tracker in the Slate app; competitor_research, keyword_research, query_pages, web_research (Slate MCP, partial check only)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/keyword-cannibalization-check"
  author: "Slate"
  version: "1.0.0"
---

# Keyword cannibalization check

Two of your pages showing for the same query is common and often fine. It becomes cannibalization when the split costs you: neither page reaches the top 3, Google keeps switching between them, or the wrong page (a blog post instead of the pricing page) is the one that ranks. This check uses Search Console data at query-and-page level to find those cases, discards the harmless ones, and gives one fix per case with the redirects, title changes and link changes spelled out.

> **Requires Slate.** This skill runs on query-level Search Console data (which of your pages get impressions for each query) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (query-level Search Console data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Keyword cannibalization", "pages competing with each other", "two URLs ranking for the same keyword", "the ranking page keeps changing", "we have three posts on the same topic", "should we merge these pages".
- After a content audit, before publishing a new page on a topic you've covered, after a migration, or when a keyword's ranking jumps around.
- Not for traffic that fell for other reasons: use `traffic-drop-diagnosis`.
- Not for deciding which page should target what in a new plan: use `topic-cluster-map`.
- Not for a keep, update, merge or delete verdict on every page: use `content-audit`.
- Not for queries where one page is stuck at positions 5–20 on its own: use `striking-distance-keywords`.

## What you need

Required:
- **Search Console connected in Slate**, with page settings saved.

Ask for, or assume and state:
- **Window**: default the last 90 days, long enough that a short Google test doesn't look like a conflict.
- **Brand terms** to exclude.
- **Scope**: the whole site or a section (blog, docs, product pages).
- **Suspected pairs**, if the user already has some.
- **Money pages**: pricing, product, demo and comparison pages, which win ties.

## Data and tools

- **In Slate:** Search Console query data in Site analytics lists the site's queries with clicks, impressions, CTR and position, and each page's detail shows the queries that page gets impressions for; joined by query, they show which pages share it. The Pages screen gives per-page Search Console and GA4 metrics, key events (conversions) and a daily series. Semrush lists your domain's ranking keywords with the URL that ranks. Keyword Tracker shows which URL ranks for a tracked keyword over time. Web research reads the pages.
- **With the Slate MCP server:** query-level Search Console data isn't available through MCP yet; use the Slate app. A partial check works: `competitor_research` with `view: "organic_keywords"` on your own domain and a high `limit` lists keywords with the URL Semrush sees ranking (look for near-identical keywords mapped to different URLs, and large position swings). `keyword_research` with `view: "organic_results"` (`limit: 30`) for a suspected keyword shows whether two of your URLs appear. `query_pages` with `view: "list"` and `search` (a topic word) finds pages on the same topic with their impressions and average position. `web_research` with `action: "scrape"` reads both pages.
- **Without Slate:** the Search Console API (or a connector) with the query and page dimensions for 90 days. The Search Console interface shows it one query at a time: filter by the query, then open the Pages tab.

## Procedure

1. **Pull query-by-page rows** for the window. In Slate, read the queries of every page in scope from its detail and join them by query. Remove brand queries. Keep queries with at least 100 impressions (scale the threshold to the site so 100–500 queries remain).
2. **Find candidates.** A query is a candidate when two or more of your URLs each receive at least 10% of its impressions. Add queries where Keyword Tracker or the daily data shows the ranking URL switching.
3. **Discard harmless overlap.**
   - One URL gets 85% or more of the clicks and sits at position 3 or better: fine.
   - Both URLs show together on page one (a double listing): usually a win; leave it.
   - The query is ambiguous and each page serves a different reading of it, and both rank well: leave it.
4. **Classify the real cases.**
   - **Split:** impressions divided, neither URL in the top 3, positions unstable.
   - **Wrong page:** the ranking page doesn't match the query's intent (an article outranks the product or pricing page for a buying query).
   - **Flip-flop:** the ranking URL alternates between checks.
   - **Near-duplicate:** two pages say substantially the same thing (an old and a new version of "best X tools", a blog post and a landing page with the same copy).
5. **Group by page pair.** List every shared query for each pair with impressions, clicks and positions. Severity: **high** when the shared queries carry 20% or more of either page's impressions or include a money query; **medium** for 5–20%; **low** below that.
6. **Judge each pair.** Read both pages and the live results for the main shared query. Note which page matches the winning format, which has more links, traffic and conversions (Pages screen, key events), and what unique content the weaker page holds.
7. **Pick the fix.**
   - **Merge and redirect** when both pages serve the same intent and neither is clearly better. Keep the URL with more links, traffic and history; move the weaker page's unique sections into it; 301 the weaker URL to it; update internal links to point at the survivor; remove the old URL from the sitemap.
   - **Retarget** when the weaker page can serve a different query. Name the new target, change its title, H1 and opening around it, and link from it to the primary page with the primary's keyword as anchor.
   - **Fix internal links** when the right page exists but internal anchors for the keyword point at the other one. List the pages and anchors to change.
   - **Canonical** when near-duplicates must both exist (filtered category pages, a print version, syndicated copies): `rel="canonical"` on the copy, pointing at the primary.
   - **Noindex** for pages users need but search doesn't (thin tag pages, internal search results). Not a default fix for duplicates.
   - **Leave alone**, with the reason, for anything that failed step 3's tests on a second look.
8. **Write the change list.** For each case: redirects (from, to), title and H1 changes (old, new), anchors to change (on which page, from what to what), canonicals, and who needs to approve. Money pages and merges of pages with conversions need the owner's agreement before anyone acts.
9. **Set the recheck.** Track the main query in Keyword Tracker with the survivor as target URL, and repeat the query-by-page pull in 4–8 weeks. Success: the primary URL holds 80% or more of the query's impressions and its position has improved or held.

## Output

```markdown
## Keyword cannibalization check: <site or section>, <date range>
Source: Search Console via Slate, <n> non-brand queries with ≥ <threshold> impressions.
Candidates: <n>. Real cases: <n> (high <n>, medium <n>, low <n>). Harmless overlap: <n>.

### Cases to fix
| Pages (impression share, avg position) | Shared queries (top 3) | Type | Severity | Primary URL | Fix | Exact changes | Owner sign-off |

### Checked and fine
- <query>: <URL A> holds <x>% of clicks at position <n>

### Recheck
<date>: repeat the pull; target ≥80% of impressions on the primary URL.
```

## Quality checks

- Date range, brand exclusions and impression threshold are stated.
- Every case shows the impression split and positions it rests on; none is inferred from similar titles alone.
- Harmless overlap is listed, so nobody "fixes" a double listing.
- Every merge names the survivor, the redirect and the internal links to update.
- No page is deleted or noindexed without a stated reason and a redirect or alternative.
- Changes to money pages are marked for owner sign-off.

## Common mistakes

- **Calling every overlap cannibalization.** Most shared queries are harmless; act only where the split costs positions or sends buyers to the wrong page.
- **Judging by titles.** Two similar titles can serve different intents; two different titles can compete. Use the query data.
- **Short windows.** A week of data mistakes a Google test for a conflict; use 90 days.
- **Redirecting without moving content.** The weaker page's unique sections and its internal links must go to the survivor.
- **Canonical as a merge.** A canonical is a hint for near-identical pages, not a way to combine two different articles.
- **Fixing and not checking.** Without a recheck, you don't know whether the survivor took the traffic.

## Related skills

- `content-audit`: the full inventory, where merge candidates usually first appear.
- `topic-cluster-map`: assign one primary keyword per page so the problem doesn't come back.
- `striking-distance-keywords`: once the split is fixed, push the survivor up.
- `internal-linking-optimizer`: carry out the anchor changes across the site.
- `content-refresh`: rework the surviving page after a merge.
- `site-migration-seo-plan`: when many redirects are involved.
- `traffic-drop-diagnosis`: when the problem is a drop rather than a split.
