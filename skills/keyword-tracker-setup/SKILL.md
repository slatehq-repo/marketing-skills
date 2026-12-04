---
name: keyword-tracker-setup
description: "Chooses which keywords to track, the page that should rank for each, and the countries and devices to check, then loads them into Slate's Keyword Tracker within the plan limit and records a clean baseline. Use when someone asks to set up rank tracking, track keywords, add keywords to the tracker, monitor rankings, pick keywords to watch, or clean up a tracked keyword list. Requires Slate (slatehq.com): Keyword Tracker."
license: MIT
compatibility: "Requires Slate (slatehq.com): Keyword Tracker runs in the Slate app and isn't available through the MCP server yet. Choosing the keywords can use Search Console and Semrush data from the app or the MCP server."
metadata:
  title: "Keyword tracker setup"
  category: "SEO: keywords and strategy"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Keyword Tracker, Search Console and Semrush in the Slate app; query_pages, competitor_research, keyword_research, get_brand_context (Slate MCP) for choosing keywords"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/keyword-tracker-setup"
  author: "Slate"
  version: "1.0.0"
---

# Keyword tracker setup

A rank tracker is only as useful as its list. This skill picks the keywords worth watching (the ones tied to revenue, the ones you almost rank for, the clusters you're building), ties each to the page that should rank, sets the country and device, and loads the list into Keyword Tracker within your plan. Every later report then compares against a clean baseline. Tracking two thousand loosely chosen keywords produces noise; tracking the wrong target page hides the moment Google starts ranking a different URL.

> **Requires Slate.** This skill runs on Keyword Tracker from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Keyword Tracker isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Set up rank tracking", "track these keywords", "add keywords to the tracker", "monitor our rankings", "which keywords should we track", "clean up our tracked keywords".
- A new workspace or site; after keyword research or a cluster map; after launching a batch of pages; when entering a new country.
- Not for reading rank changes and reporting them: use `seo-performance-report`.
- Not for finding keywords: use `keyword-research`.
- Not for tracking how AI assistants answer buyer questions: use `ai-prompt-set-builder`.
- Not for finding quick wins from Search Console: use `striking-distance-keywords`.

## What you need

Required:
- **The site**: taken from the Brand Kit when it's there.
- **Markets**: the countries to track, and whether mobile matters.

Ask for, or assume and state:
- **Plan room**: how many more keywords the plan can track. Each keyword and country pair counts once.
- **Candidate sources**: a keyword research output, a cluster map, money pages, Search Console. Default: all that exist.
- **Groups** for reporting (for example money, growth, brand, competitors), kept in the plan sheet.
- **Owner and review rhythm**: who reads the reports and how often. Default weekly for money keywords, monthly for the rest.

## Data and tools

- **In Slate:** Keyword Tracker holds tracked keywords with their target URL, country and device, checks rankings, keeps rank history, and shows whether the target page is the one ranking and where the best competitor sits, alongside volume, difficulty and Search Console metrics. Slate's agent can add a prepared list to Keyword Tracker, check the room left on your plan first, and set the target URL of a keyword already tracked. Search Console in Site analytics and on the Pages screen shows what you already rank for; Semrush gives volume and difficulty; Brand Kit has the domain and competitors.
- **With the Slate MCP server:** Keyword Tracker isn't available through MCP yet; load and read it in the Slate app. To choose keywords through MCP: `query_pages` with `view: "list"` for pages with Search Console impressions; `competitor_research` with `view: "organic_keywords"` on your own domain for the keywords you rank for and their URLs; `keyword_research` with `view: "overview"` for volume and difficulty; `get_brand_context` for the domain and competitors.
- **Without Slate:** any rank tracker. The selection method and the list format below work the same way.

## Procedure

1. **Set the budget.** Plan limit minus keywords already tracked; each keyword and country pair uses one. Split the room by purpose. A sensible default: about 60% money and product terms, 25% growth clusters and striking-distance terms, 15% brand defence and competitor comparisons. State the split.
2. **Collect candidates from four sources.**
   - **Money keywords:** category, product, pricing, "best [category] for …", alternatives, versus and integration terms (`bottom-funnel-keywords`).
   - **Already ranking:** non-brand Search Console queries at positions 1–20, ranked by clicks and impressions.
   - **Planned targets:** the primary keyword of each cluster in the keyword research or cluster map, even if nothing ranks yet.
   - **Brand defence:** the brand name and "[brand] pricing", "[brand] reviews", "[brand] alternatives", "[brand] vs [competitor]".
3. **Trim.** Per cluster, track the primary keyword and at most three secondaries; tracking every variant repeats the same signal. Drop keywords with no measured volume and no Search Console impressions, unless they name a competitor you meet in deals. Drop near-duplicates.
4. **Map each keyword to a target URL.** The target is the page that should rank, not whichever page ranks today. For planned pages not yet published, leave the URL blank: Keyword Tracker maps the site's first ranking page after its first check, and you set the real target once the page is live. Where the page ranking today differs from the target, flag it for `keyword-cannibalization-check`.
5. **Set markets and devices.** Set the country explicitly for every row (two-letter code) rather than relying on a default; the search language follows the country. Desktop by default; add mobile for consumer, local and on-the-go searches. Track a second country only when you have a page meant for that market.
6. **Build the list.** One row per keyword and country, columns `keyword,target_url,country,device`. Keep group, volume, current position and reason in your own plan sheet next to it.
7. **Show it before loading.** Give the user the table, the count, and the room left on the plan after loading. If the list is over the limit, cut from the lowest-priority group, never at random.
8. **Load it.** In Slate, ask the agent to add the list to Keyword Tracker. Report how many were created, updated and skipped. Loading a keyword that's already tracked doesn't change its target URL: set those separately. Rankings appear after the first check.
9. **Record the baseline.** After the first check, save each keyword's position, ranking URL and date. A keyword with no rank means not found within the depth checked, not "zero".
10. **Set the review rhythm.** Weekly glance at money keywords; monthly report with `seo-performance-report`. Default alerts: a money keyword in the top 3 dropping 3 or more positions; any page-one keyword leaving the top 10; the ranking URL changing away from the target. Review the list every quarter: remove keywords that no longer matter, add new clusters. Pausing and deleting keywords happens in Keyword Tracker, by the user.

## Output

```markdown
## Keyword tracking plan: <site>, <countries>, <date>
Plan room: <n> available, <n> used by this list, <n> left. Split: money <n>, growth <n>, brand <n>.

| Keyword | Group | Volume (source) | Current position (source) | Target URL | Country | Device | Why tracked |
|---|---|---|---|---|---|---|---|

### Flags
- Ranking URL differs from target: <keyword>: ranks <URL A>, target <URL B>
- Planned pages (blank target until live): <keywords>

### Upload list
keyword,target_url,country,device
<rows>

### Baseline and rhythm
Baseline saved <date>. Weekly: <keywords or group>. Monthly report: <owner>. Alerts: <rules>.
```

## Quality checks

- The list fits the plan room, and the count was shown before loading.
- Every keyword has a reason to be tracked and a group.
- Every row has an explicit country; every published target has a URL that exists.
- No cluster is tracked through more than four keywords.
- Ranking URLs that differ from targets are flagged, not silently accepted.
- The baseline is saved with a date before anyone reports movement.

## Common mistakes

- **Tracking everything the research produced.** Hundreds of long-tail variants drown the signal and use the plan. Track primaries and a few secondaries.
- **Letting the tracker choose the target page.** A blank target for an existing page records whatever ranks, which hides cannibalization.
- **Only tracking keywords you already rank for.** Planned clusters belong in the tracker from day one, so progress shows.
- **Forgetting brand defence.** "[brand] alternatives" and "[brand] pricing" are where competitors and review sites take your buyers.
- **Reporting movement without a baseline.** The first check is the baseline; nothing before it is a change.
- **Adding a country without a page for it.** The rank will be your home-market page at a poor position, which says nothing useful.

## Related skills

- `seo-performance-report`: report rank movement, clicks and pages from the tracker each week or month.
- `keyword-research`: produce the clusters whose primaries you track.
- `bottom-funnel-keywords`: the money keywords to track first.
- `striking-distance-keywords`: the queries to track while you push them up.
- `keyword-cannibalization-check`: when the ranking URL isn't the target.
- `ai-prompt-set-builder`: the AI search counterpart, prompts tracked in AI Tracker.
- `scheduled-routines`: weekly checks that report only when something changed.
