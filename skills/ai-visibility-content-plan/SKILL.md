---
name: ai-visibility-content-plan
description: "Turns the buyer questions a brand loses in AI answers into a ranked content plan: groups lost and weak prompts by intent, checks what the engines cite and who they name instead, matches each group to an existing page or a gap, and decides create, refresh, consolidate or earn third-party coverage, ordered by buying stage. Use when someone asks what content to create for AI search, how to win more ChatGPT answers, an AEO content plan, which pages to refresh for AI visibility, or what to publish to fix lost prompts. Requires Slate (slatehq.com): AI Tracker and Prompt Analysis data."
license: MIT
compatibility: "Requires AI Tracker and Prompt Analysis data from Slate (app or MCP server); web fetch reads the site and cited pages. Opportunities, which adds Slate's own evidence-backed recommendations, is in the Slate app only."
metadata:
  title: "AI visibility content plan"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_prompt_analysis, get_visibility_report, query_citations, query_pages, web_research, keyword_research, get_brand_context, save_task (Slate MCP); Prompt Analysis, AI Tracker and Opportunities in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-visibility-content-plan"
  author: "Slate"
  version: "1.0.0"
---

# AI visibility content plan

Lost prompts are a to-do list in disguise. Each one shows a buyer question, the brands the engines name instead, and the pages they cite to answer it. This skill groups the questions you lose into page-sized clusters, checks whether you already have a page for each one, reads what wins today, and decides per cluster whether to create a page, refresh one, merge two, or win the third-party pages the engines prefer. The plan is ordered by buying stage, so the questions closest to a purchase get fixed first.

> **Requires Slate.** This skill runs on AI Tracker and Prompt Analysis data (each tracked prompt's mention rate, buying stage and question type, the brands named instead, and the pages cited) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "What content should we create for AI search", "how do we win more ChatGPT answers", "AEO content plan", "which pages to refresh for AI visibility", "what to publish for the prompts we lose".
- After an `ai-visibility-report`, to turn its lost prompts into work for the next quarter.
- Not for rewriting one page: use `aeo-page-optimizer`.
- Not for a content strategy beyond AI visibility: use `content-strategy`.
- Not for third-party targets alone: use `ai-citation-gap-finder`.

## What you need

Required:
- **AI Tracker with Prompt Analysis**: prompts with at least 3 answers each in the window. Brand and competitors come from Brand Kit.
- **The site**: its sitemap or page list.

Ask for, or assume and state:
- **Window**: default the last 60 days.
- **Capacity**: pages the team can create or refresh per month. Default 4 to 6.
- **Page types the team can make**: articles, comparison pages, landing pages, docs, tools. A cluster that needs a type you can't make goes to a different route.
- **Focus**: a product line or segment to weight.

## Data and tools

- **In Slate:** Prompt Analysis splits tracked prompts by buying stage and question type with each prompt's mention rate; AI Tracker shows who is named and what is cited per prompt; Pages shows which of your tracked pages earn AI citations, with Search Console and GA4 metrics. Opportunities (app only) holds Slate's evidence-backed recommendations: check it first and reuse a move already proposed for a cluster instead of adding a duplicate.
- **With the Slate MCP server:**
  - `query_prompt_analysis` with `view: "breakdown"`, `groupBy: "buyingStage"`, then `view: "prompts"` with each `groupKey` for `answers`, `mentionRatePct` and `avgPosition` per prompt.
  - `get_visibility_report` with `promptIds` (up to 10) for the brands named on a cluster's prompts.
  - `query_citations` with `view: "urls"` and `promptIds` for what is cited, by `category` (owned, competitor, mentioned, not mentioned).
  - `query_pages` with `view: "list"` and `include.ai: true` for your pages' AI citations; `web_research` with `action: "sitemap"` for the full inventory and `action: "scrape"` to check a page's coverage.
  - Optional: `keyword_research` (`view: "overview"`) for search demand on the cluster's keyword; `save_task` to put approved items on the team's list.
- **Without Slate:** no prompt-level win and loss data. A plan from guessed questions is a normal content plan; use `content-strategy` instead.

## Procedure

1. **Pull prompts by stage.** For each stage, every prompt with its answers, mention rate and average position. Classify: lost (0% with 3+ answers), weak (under 25%, or named but average position worse than 3), won (50% or more), thin (fewer than 3 answers: leave out, list separately).
2. **Cluster lost and weak prompts.** Prompts belong together when they share the stage, the intent and the page type that would answer them ("best invoicing tool for agencies" and "invoicing software for small creative studios"). Never mix stages or page types in one cluster. Expect 3 to 8 prompts per cluster.
3. **Read what wins each cluster.** Brands named instead (from the prompts' entity table) and the URLs cited, by category. Note the winning page type: comparison page, listicle, guide, pricing page, docs, integration page, template, review-site category.
4. **Match to your pages.** For each cluster, find the owned page that should answer it (inventory, then a quick read). Decide:
   - **Refresh**: a page covers the intent but isn't cited or named.
   - **Consolidate**: two or more pages split the intent; merge into the stronger URL and redirect the other.
   - **Create**: no page covers it.
   - **Earn coverage**: the cited pages are almost all third-party listicles or review sites; an owned page alone won't move it. Route to `ai-citation-gap-finder` and `third-party-citation-outreach`, and add an owned page only if a winning owned type exists.
   - **Skip**: the winning type is one you can't make, or the prompt isn't worth it.
5. **Score each cluster** with the table in Decision rules and rank by score.
6. **Fill the calendar** to the team's capacity: within each stage, refreshes before creates (faster to ship and recrawl), Purchase and Consideration before Discovery.
7. **Write a one-line brief per item**: the primary prompt, the answer the page must give in its first two sentences, the criteria and competitors to cover, the proof needed, and the target URL or proposed slug. Hand each to `content-brief` or `aeo-page-optimizer`.
8. **Set the check-back**: re-read the cluster's prompts 4 to 6 weeks after each page ships.

## Decision rules

Score = stage + gap + size + winnability (higher first):

| Factor | Points |
|---|---|
| Stage | Purchase 4, Consideration 3, Discovery 2, Support 1 |
| Gap | Lost 2, weak 1 |
| Size | 1 prompt 0, 2–4 prompts 1, 5+ prompts 2 |
| Winnability | Refresh of an owned page that already ranks or is cited for nearby prompts 2; create a page type you make well 1; needs third-party coverage first 0 |

Ties go to the cluster where a named competitor wins with a page type you can make better. Never plan one page per prompt.

## Output

```markdown
## AI visibility content plan: <brand>, <window>, <date>
Prompts analysed: <n> (lost <n>, weak <n>, won <n>, thin <n>). Capacity: <n> pages a month.

### Plan (ranked)
| # | Cluster (primary prompt) | Prompts | Stage | Status | Named instead | Cited now (type) | Action | Target URL or slug | Page type | Score |

### Briefs (one line each)
<#: answer to give, criteria to cover, proof needed, next skill>

### Routed elsewhere
<clusters for third-party coverage, skipped clusters and why, thin prompts>

### Calendar
| Month | Item | Action | Owner | Check-back date |
```

## Quality checks

- Every cluster lists its prompts, their stage and mention rate, and the window.
- Every action names an existing URL or a proposed slug; nothing says "create content about X".
- Refresh and consolidate decisions rest on a read of the owned page, not its title alone.
- Clusters routed to third-party coverage say which cited pages drive them.
- Thin prompts (under 3 answers) are listed apart and never drive an item.

## Common mistakes

- **One page per prompt.** It splits authority and creates near-duplicates. Cluster first.
- **Creating when a refresh would do.** An existing page with the right intent ships faster and keeps its history.
- **Ignoring the winning page type.** If engines cite comparison pages, a blog post won't win the slot.
- **Discovery first.** Easy informational wins feel productive; Purchase and Consideration gaps cost deals.
- **Owned pages only.** When every cited source is a listicle or review site, the work is off-page.

## Related skills

- `ai-visibility-report`: the lost prompts this plan starts from.
- `aeo-page-optimizer`: execute each refresh.
- `content-brief`: brief a writer on each new page.
- `ai-citation-gap-finder`: clusters that need third-party coverage.
- `content-refresh`: the wider refresh process for pages that also lost search traffic.
- `alternatives-page-builder`: when the winning type is a comparison or alternatives page.
