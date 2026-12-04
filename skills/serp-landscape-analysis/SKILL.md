---
name: serp-landscape-analysis
description: "Reads the live search results page for one query or a short list: who ranks, which features sit above the organic results, which intent and page format Google rewards, how strong the incumbents are, and an honest call on whether the query is worth pursuing. Use when someone asks what it takes to rank for a keyword, whether a keyword is winnable, who ranks for it, why a competitor ranks above them, what format a page should be, or wants the top 10 analysed before commissioning content. Needs live results and keyword data: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs live Google results plus keyword volume, difficulty and domain authority. Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server, with the agent's own web search and page fetch for the live results."
metadata:
  title: "SERP landscape analysis"
  category: "SEO: keywords and strategy"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "web_research, keyword_research, competitor_research, get_brand_context (Slate MCP); Web research, Live AI search, Semrush and Ahrefs in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/serp-landscape-analysis"
  author: "Slate"
  version: "1.0.0"
---

# SERP landscape analysis

Answers one question with evidence: what does the results page for this query look like today, and what would it take to win it? For each query it names the intent Google rewards, the page format that wins, the features that take clicks before the first organic result, the bar the top pages set, and a verdict: pursue, pursue only with a specific asset, or skip. Every claim comes from a read made in this session, not from what a model remembers about a page that changes week to week.

> **Needs live data.** Live Google results, keyword volume, difficulty and domain authority don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server and use your agent's web search for the live page.

## When to use

- "What does it take to rank for …", "can we rank for …", "is this keyword winnable", "who ranks for …", "why is X above us for …", "what format should this page be", "analyse the top 10 for …", "what SERP features show for …".
- Before commissioning a page or a brief, as a check on a cluster picked in keyword research.
- One to ten queries. For a longer list, run `keyword-research` first and read only the top clusters here.
- Not for building a ranked keyword list: use `keyword-research`.
- Not for checking your own page against its target query: use `onpage-seo-audit`.
- Not for the subtopics the top results cover that your page misses: use `content-gap-vs-top-results`.
- Not for tracking AI Overview presence and citations over time: use `ai-overview-tracker`.

## What you need

Required:
- **The query or queries** (one to ten). If you get a broad topic, expand it to the head term plus 3–5 variants with different modifiers ("best", "how to", "pricing", "for [audience]") so the read covers the topic, not one phrasing.
- **The market**: country and language. Results differ by country and by device. Default to the country most customers are in, on desktop, and say so.

Ask for, or assume and state:
- **Your domain**, to compare authority and see whether you already rank. Take it from the Brand Kit when you can.
- **What you can make**: articles only, or also tools, templates, video, product pages. A query whose winning format you can't produce is a skip.
- **The goal for the query**: traffic, sign-ups, or being cited in AI answers. It changes how much a feature-heavy page is worth.

## Data and tools

- **In Slate:** Web research reads the live Google results (organic results, People Also Ask, related searches) and the ranking pages. Semrush and Ahrefs give volume, difficulty and CPC, the structured top results with their SERP features, and the authority and traffic of each ranking domain. Live AI search shows the Google AI Overview for the query and which sources it cites. Brand Kit gives your domain and competitors.
- **With the Slate MCP server:** `web_research` with `action: "google_search"` (`query`, `locale` as the country code, `num_results`) returns organic results, People Also Ask and related searches. `keyword_research` with `view: "organic_results"` (`limit: 20`) returns the top results with Semrush's SERP-feature labels; `view: "overview"` gives volume, difficulty and CPC. `competitor_research` with `view: "overview"` gives authority and traffic for each ranking domain and for yours. `web_research` with `action: "scrape"` reads the top 3–5 pages. `web_research` with `action: "llm_search"`, set to Google AI Overview, shows the overview and its sources. Use the same country in `database` (Semrush) and `locale` (Google). Semrush-backed calls use workspace credits.
- **Without Slate:** your agent's web search for the results page (it usually hides SERP features and may be personalised: say so), web fetch for the pages, and Semrush or Ahrefs for volume, difficulty and authority. With no keyword tool, deliver intent, format and feature verdicts and label difficulty "not measured".

## Procedure

1. **Fix the query set and the market.** Write down each query, country, language and device. If you inferred any of them, confirm in one message before spending credits.
2. **Read each live page.** Record three things. (a) Everything above the first organic result, in order: ads, AI Overview, featured snippet, video, local pack, shopping, top stories. (b) The top 10 organic results: URL, domain, page type (article, list, comparison, product or pricing page, tool, category page, forum thread, video, docs) and the visible updated date. (c) People Also Ask questions and related searches. If the live read fails, use the structured results and say the feature list may be incomplete.
3. **Price the features.** Classify each one with `references/serp-features.md`: what it signals and how many clicks it leaves for organic results. Judge the organic space as ample, squeezed or little.
4. **Call the intent from the results, not the words.** All articles: informational. Lists, comparisons and product pages together: commercial investigation. Product, pricing and sign-up pages: transactional. One brand's pages with sitelinks: navigational. For a mixed page, count it ("6 of 10 are lists") and name the dominant and the secondary intent.
5. **Name the winning format and the spec.** The winning format is the page type that holds most of the top 10, weighted to the top 3. Read the top 3–5 pages and note what they share: depth (sections, rough length), structure (tables, steps, FAQ), assets (original data, a tool, templates, screenshots, video), freshness, and angle. What they share is the spec to beat.
6. **Measure the bar.** Note volume, difficulty and CPC with source and date. Compare the authority of each ranking domain with yours. Count the big publishers, marketplaces, forums and platform-owned pages (the search engine's own properties, or a vendor ranking for its own product). When difficulty says easy but page one is full of strong domains, trust the page. If you have no earlier snapshot, say the read is a single point in time.
7. **Decide per query** with the decision rules below, and name the asset when the verdict depends on one.
8. **Write it up** in the output format. One query stays in the chat; several get one document with a comparison table ranked by winnability.

## Decision rules

- **Pursue** when the winning format is one you can make, at least 3 of the top 10 are domains with authority at or below yours or pages that are thin or clearly dated, and the features leave visible organic space.
- **Pursue with an asset** when the top 3 are strong but share a gap you can fill: original data, a free tool, product screenshots, a named expert, a template. Name the asset; without it, the verdict is skip.
- **Skip** when the platform itself, marketplaces or 8 or more large publishers hold the top 10 and you have no unusual asset; when a local pack or shopping grid owns the page and you can't compete there; or when an AI Overview, a featured snippet and a video block together leave little to click, unless being cited is the goal.
- **Target the adjacent query** when the head term is out of reach but a variant you found in step 1 or in People Also Ask has a softer page.
- **Mixed intent:** make the dominant format and open it in a way that serves the secondary one, for example a comparison page that starts with a two-sentence definition.

## Output

```markdown
## SERP landscape: "<query>", <country>, <device>, read <date>
Volume <n> · KD <n> · CPC <n> (<source>, pulled <date>)

**Verdict:** <Pursue / Pursue with <asset> / Skip / Target "<adjacent query>">. <One sentence why.>

Above the organic results: <features in order>. Organic space: <ample / squeezed / little>.
Intent: <dominant> (<x of 10>); secondary <intent or none>.
Winning format: <page type>. Shared traits: <depth, structure, assets, freshness>.

| # | URL | Domain type | Page type | Authority | Updated | Why it ranks |
|---|---|---|---|---|---|---|

The bar to clear: <the specific depth, structure, asset, freshness and authority gap>.
People Also Ask to cover: <questions>.
```

For several queries, add a summary table on top, sorted by verdict:

| Query | Volume | KD | Intent | Winning format | Features above organic | Incumbents | Verdict | Asset needed |
|---|---|---|---|---|---|---|---|---|

## Quality checks

- Every query has a country, language, device and read date.
- The intent verdict cites the result mix ("7 of 10 are comparison pages"), not the wording of the keyword.
- Every feature listed was seen in this session's read; features not visible are marked "not checked".
- Every "what it takes" is specific: format, depth, asset, freshness or authority gap. "Write better content" is not an answer.
- Volume, difficulty and authority carry a source and pull date; nothing is estimated from memory.
- Skips are called plainly, with the reason, so nobody re-argues them next quarter.

## Common mistakes

- **Presenting a remembered results page as current.** Results pages change often; every claim must trace to a read in this session.
- **Reading intent from the keyword.** "Project management" looks informational; its page is product pages and lists.
- **Trusting a low difficulty score** when Wikipedia, Reddit and large publishers fill the top 5.
- **Ignoring what sits above the first result.** A position-1 ranking under an AI Overview, a snippet and a video block earns far less than the volume suggests.
- **Recommending a format you can't produce.** If tools win the page and you only write articles, skip or pick the adjacent query.
- **Mixing markets.** A US read says little about the UK or Germany; read each market separately.

## Related skills

- `keyword-research`: find and rank the queries before reading their results pages.
- `content-brief`: brief a writer on a query you decided to pursue.
- `content-gap-vs-top-results`: compare your existing page with the top results, section by section.
- `onpage-seo-audit`: check your own page against the query it targets.
- `featured-snippet-optimizer`: shape an answer to win the snippet this read found.
- `ai-overview-tracker`: watch which of your keywords trigger AI Overviews and whether you're cited.
- `competitor-seo-analysis`: the whole picture of why a competitor wins, beyond one results page.
