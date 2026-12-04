---
name: topic-cluster-map
description: "Turns a keyword list into a site map of topics: keywords grouped into clusters by shared search results, one primary keyword and one page per cluster, clusters arranged under hub pages, each mapped to an existing URL or marked as a page to create, with the internal links between them. Use when someone asks for a topic cluster map, a topical map, a hub and spoke plan, content clusters, a keyword-to-page map, or how to organise keywords into pages. Needs keyword volume and results-page data: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs keyword volume and the top 10 results per keyword. Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server. The agent's web search can stand in for results data on lists under about 50 keywords."
metadata:
  title: "Topic cluster map"
  category: "SEO: keywords and strategy"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "keyword_research, web_research, query_pages, Sheets tools (Slate MCP); Semrush, Ahrefs, Search Console and Sheets in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/topic-cluster-map"
  author: "Slate"
  version: "1.0.0"
---

# Topic cluster map

Takes a flat keyword list and decides which keywords share a page, which pages sit under which hub, and which of those pages already exist. Keywords are grouped by the results Google shows for them, not by shared words, so two pages never end up chasing the same searches. The result is a map the whole team can plan from: hub by hub, one row per page, with the URL, its status (keep, improve, merge, create) and the links it needs.

> **Needs live data.** Keyword volume and the top results for each keyword don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server; for a short list, your agent's web search can compare results pages by hand.

## When to use

- "Topic cluster map", "topical map", "hub and spoke", "content clusters", "map keywords to pages", "how should we organise these keywords", "which page should target what".
- Right after keyword research, before a content calendar, or when a blog has grown without structure.
- Not for finding the keywords in the first place: use `keyword-research`.
- Not for designing one pillar page in depth (outline, sections, its own cluster): use `pillar-content-architecture`.
- Not for URL structure and navigation menus: use `site-architecture-planner`.
- Not for adding links to pages that already exist: use `internal-linking-optimizer`.

## What you need

Required:
- **The keyword list**: 50–1,000 keywords, with volume if you have it (from `keyword-research` or an export). If you only have seed topics, run a short discovery first and say so.
- **The site's domain** and what it sells, so hubs follow the business.
- **The market**: country and language. Results differ by market.

Ask for, or assume and state:
- **The sitemap URL** (default `/sitemap.xml`), to map existing pages.
- **Hub ideas** the business wants to own. If missing, they come out of step 6.
- **Sections to leave out**: docs, careers, legal.

## Data and tools

- **In Slate:** Semrush and Ahrefs give volume, difficulty and the top results for each keyword. Web research reads the sitemap and pages. Search Console on the Pages screen shows which existing pages already earn impressions. Sheets holds the keyword list and can fill a cluster column row by row with an AI column.
- **With the Slate MCP server:** `keyword_research` with `view: "overview"` for volume and difficulty, and `view: "organic_results"` (`limit: 10`) for each keyword's top 10 URLs, the input to clustering. `web_research` with `action: "sitemap"` (`sitemap_url`, `include_string` such as "/blog/", `limit`) lists existing pages. `query_pages` with `view: "list"` shows which pages already get impressions. For lists over a few hundred rows, use the Sheets tools (`import_csv_to_sheet`, `manage_sheet_columns`, `execute_sheet`). Each results pull uses workspace credits; step 3 says how to keep the count down.
- **Without Slate:** volume and top results from Semrush or Ahrefs exports, the sitemap from your browser, and a spreadsheet. Your agent's web search can compare top 10s for small lists, but it may be personalised: note it.

## Procedure

1. **Clean the list.** Remove duplicates and near-duplicates (plurals, word order), other brands' terms, navigational queries and anything off-topic. Tag intent: informational, commercial investigation, transactional. Reuse tags from keyword research if they exist.
2. **Pre-group by topic and intent.** Make rough editorial groups by head term and intent ("email deliverability, informational"; "email deliverability tools, commercial"). This keeps comparisons small. A keyword that fits two groups goes in both for now.
3. **Compare results within each group.** Pull the top 10 organic URLs for each keyword (ignore ads and features; strip tracking parameters). To save calls, compare each keyword first with the group's highest-volume keyword, and pull pairs only where that test is unclear. For lists over ~300 keywords, pull results for the top 3–5 keywords per group and assign the long tail editorially, then spot-check 10%.
4. **Apply the thresholds.**
   - 4 or more shared URLs: same page.
   - 2–3 shared URLs: same hub, separate pages that link to each other.
   - 0–1 shared URLs: different clusters.
   - Different intent: different pages, whatever the words.
5. **Name each cluster.** Primary keyword: the highest-volume keyword with the cluster's intent. Secondaries: the rest (aim for 3–15). Record total volume and the page type that wins its results page.
6. **Build the hubs.** Group clusters under 4–10 hubs, each a broad topic the business wants to own. The hub page targets the broadest cluster ("[topic]", "[topic] guide", "what is [topic]"); the others are spokes. Attach commercial clusters (pricing, comparisons, "best [category]") to the hub that leads to the product. A hub with more than 15 spokes should split; a hub with fewer than 3 is a cluster, not a hub.
7. **Map to existing pages.** For each cluster, find the page that already serves it: the URL with Search Console impressions for its keywords, or a sitemap title that matches. Give it a status:
   - **Keep:** a page exists and ranks in the top 10.
   - **Improve:** a page exists but ranks lower or misses secondaries.
   - **Merge:** two or more pages serve the cluster; pick one, send the pair to `keyword-cannibalization-check`.
   - **Create:** no page. Propose a short slug.
8. **Lay out the links.** Every spoke links to its hub and the hub links to every spoke. Spokes link to 1–3 siblings where a reader would need them. Commercial spokes link to the product or pricing page. Anchors use the target cluster's primary keyword or a natural variant; vary them across links.
9. **Check the map.** No two clusters share a primary keyword. No cluster has more than ~40 keywords (split it). Every cluster has exactly one URL. Every create-status page has a hub.
10. **Order the build.** Within each hub: improve before create, then by cluster volume weighted by business relevance. Hubs whose hub page doesn't exist yet start with the hub page.

## Output

A map in Markdown plus the full table as a sheet or CSV.

```markdown
## Topic cluster map: <site>, <country>, <date>
<n> keywords → <n> clusters in <n> hubs. Data: <source>, pulled <date>.
Clustering: shared top-10 results for <n> keywords; <n> assigned editorially.

### Hub: <topic> (hub page: <URL or proposed slug>, status <keep/improve/create>)
| Cluster (primary keyword) | Secondaries | Volume | Intent | Page type | URL | Status | Links to |
|---|---|---|---|---|---|---|---|

### Merge candidates
- <cluster>: <URL A> and <URL B>

### Unclustered or parked
- <keyword>: <reason>

### Build order
1. <page>: <why first>
```

Full table columns: keyword, volume, KD, intent, cluster, role (primary or secondary), hub, page type, URL, status, links to, method (results-checked or editorial).

## Quality checks

- Every cluster with more than one keyword was checked on shared results, or is labelled editorial.
- One primary keyword per page; no primary appears in two clusters.
- Every existing URL in the map was seen in the sitemap or in Search Console; none is guessed.
- Volumes carry a source and date; totals are sums of measured volumes only.
- Each hub links down to its spokes and each spoke links up to its hub.
- The market is stated and matches the data.

## Common mistakes

- **Clustering by shared words.** "CRM for startups" and "CRM startup ideas" share words and nothing else. Use the results.
- **Mixing intents on one page.** "Email marketing tips" and "email marketing software" are two pages.
- **Hubs that follow the org chart** instead of how people search. A hub should be a topic with demand, not a team's name.
- **Planning only new pages.** Existing pages that already rank should anchor the clusters; otherwise the plan creates cannibalization.
- **Giant clusters.** Forty keywords on one page means two or three pages were merged by mistake.
- **No links in the plan.** A cluster map without the hub and spoke links is just a list.

## Related skills

- `keyword-research`: build and score the keyword list this map organises.
- `pillar-content-architecture`: design one hub page and its cluster in depth.
- `site-architecture-planner`: turn the hubs into URL structure and navigation.
- `internal-linking-optimizer`: add the planned links to pages that exist.
- `keyword-cannibalization-check`: settle the merge candidates.
- `editorial-calendar-builder`: put the create and improve rows on a dated calendar.
- `content-brief`: brief writers on each cluster.
