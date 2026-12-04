---
name: keyword-research
description: "Finds, sizes and prioritises keywords end to end: discovery, search intent, clusters, competitor gaps and an opportunity score, delivered as one ranked table the team works from. Use when someone asks for keyword research, what to target, what to write about, ranking opportunities, quick wins, a topical map or keywords for a content calendar. Needs keyword volume and difficulty data: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs keyword volume, difficulty and ranking data. Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server. Web search is enough only for a rough, unscored list."
metadata:
  title: "Keyword research"
  category: "SEO: keywords and strategy"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "keyword_research, competitor_research, web_research, get_brand_context (Slate MCP); Semrush, Ahrefs and Search Console in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/keyword-research"
  author: "Slate"
  version: "1.0.0"
---

# Keyword research

Finds the searches worth ranking for, tags each one with the intent the results page actually rewards, groups them into clusters that one page can win, and ranks the clusters by opportunity. The result is a prioritised table a writer or SEO lead can work from on Monday, not a raw export of 2,000 keywords. Volume shows demand; the results page shows intent; both are checked before anything gets a score.

> **Needs live data.** Keyword volume, difficulty and ranking positions don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server.

## When to use

- "Do keyword research for …", "what should we write about", "what keywords should we target", "find ranking opportunities", "quick wins", "build a topical map", "keywords for our content calendar", "we're entering a new market".
- A new site with nothing defined yet, or an existing site looking for gains.
- Not for optimising one page whose target keyword is already known: use `onpage-seo-audit`.
- Not for a deep read of a single results page: use `serp-landscape-analysis`.
- Not for keywords competitors have and you don't, on their own: use `keyword-gap-analysis`.

## What you need

Required:
- **The site** (domain) and **what it sells**, in a sentence.
- **Target market**: country and language. Volumes differ by country; default to the country most customers are in and say so.

Ask for, or assume and state:
- **Goal**: quick wins (rank within 90 days) or strategic territory (own a topic over 6–12 months). Default: a mix, quick wins first.
- **Seed topics**: 3–10 phrases a customer would type. If missing, derive them from the homepage, product pages and pricing page.
- **Competitors**: 3–5 sites that rank for your topics. If missing, find them in step 3; don't use brands the user assumes compete without checking the results pages.
- **Exclusions**: topics, products or regions to leave out.

## Data and tools

- **In Slate:** Brand Kit gives the domain, audience, positioning and competitors, so don't ask for what it already has. Semrush and Ahrefs give volume, difficulty, CPC, keyword ideas, a domain's current rankings and competitor rankings; Search Console gives the queries you already appear for.
- **With the Slate MCP server:** `get_brand_context` for the brand; `keyword_research` with `view: "overview"` (volume, difficulty, CPC), `view: "related"` (related, broad and question ideas) and `view: "organic_results"` (who ranks now); `competitor_research` with `view: "organic_keywords"` for your site's and each competitor's top keywords; `web_research` with `action: "google_search"` to read a results page; `query_pages` for Search Console clicks and impressions on your tracked pages. Each Semrush-backed call uses workspace credits, so batch seeds and don't re-pull the same keyword.
- **Without Slate:** Semrush or Ahrefs through their API or MCP server for every number. With web search alone you can do discovery and intent, but not volume, difficulty or positions: deliver a "directional" list, label it so, and never estimate the numbers.

## Procedure

1. **Ground the brief.** Write down in five lines: what the business sells, who buys, the market, the goal, the exclusions. Confirm anything you inferred in one message before spending data credits.
2. **Mine what's already working.** Pull the keywords the site ranks for now. Positions 5–20 with real volume are the quick-win pool: list them separately with the URL that ranks. If the site ranks for nothing, skip to step 3.
3. **Check who you actually compete with.** For each seed, look at the top 10 results. The sites that keep appearing are the search competitors, which may differ from business competitors. Keep 3–5. Pull each one's top organic keywords.
4. **Discover wide.** For each seed, pull related, broad-match and question ideas. Add the competitor keywords from step 3. Aim for 200–500 candidates for a normal project; more is noise.
5. **Clean the pool.** Remove duplicates and near-duplicates (plural, word order), competitor brand terms, terms with no plausible buyer, and anything in the exclusions. Mark the keywords both you and competitors rank for (shared), only they rank for (gap), and only you rank for (yours).
6. **Tag intent from the results page, not the wording.** Informational, navigational, commercial investigation or transactional. For anything ambiguous, look at the actual top 10: all articles means informational; "best of" lists and comparisons mean commercial investigation; product and pricing pages mean transactional. Note the page type that wins (guide, list, comparison, tool, product page). Rules and examples: `references/intent-and-clustering.md`.
7. **Cluster.** Group keywords one page can rank for together: same intent and at least 3 shared URLs in their top 10, or clearly the same topic. Each cluster gets a primary keyword (highest volume with the cluster's intent) and 5–15 secondaries. Aim for 20–50 clusters. Never plan one page per keyword.
8. **Score each cluster.** Use the weighted score in `references/opportunity-scoring.md`: volume, business relevance, difficulty (checked against who actually ranks), intent match (can you make the page type that wins?) and position potential. Adjust the weights to the goal from step 1. Drop clusters whose winning page type you can't make, whatever the score.
9. **Decide the action per cluster:** new page, update an existing page (name the URL), merge pages, or park. Use the bands in the scoring reference: 80–100 this quarter, 60–79 within six months, 40–59 watch, under 40 park.
10. **Write it up** in the output format below. Put quick wins first, then the top clusters, then the parked ones with one-line reasons.

## Output

A short report plus the full table (CSV or a sheet when the user wants one).

```markdown
## Keyword research: <site>, <country>, <date>
Goal: <quick wins / strategic / mix>. Data: <Semrush/Ahrefs/Slate>, pulled <date>.

### Quick wins (already ranking 5–20)
| Keyword | Volume | Position | URL | What to change |

### Top clusters
| Cluster (primary keyword) | Secondaries | Total volume | KD | Intent | Winning page type | Gap status | Score | Action |

### Parked (and why)
- <cluster>: <reason>

### What this means
3–5 sentences: where to start, what to build first, what to ignore.
```

Full table columns: keyword, volume, KD, CPC, intent, cluster, role (primary/secondary), current position, ranking URL, gap status, score, band, action, notes.

## Quality checks

- Every volume, KD and position came from a named data source with a pull date. Nothing is estimated from memory.
- Every keyword has an intent tag, and every ambiguous one was checked against its results page.
- Clusters, not single keywords: each priority cluster has a primary keyword and secondaries.
- KD was sanity-checked against the actual top 10 for every top-priority cluster.
- Each top cluster passes the business test: a reader can get from that search to something the business sells.
- The market (country, language) is stated and matches the data pulled.
- Low-volume numbers carry a caveat when a decision depends on them (a "50 a month" keyword may be 5 or 200).

## Common mistakes

- **Chasing volume.** A 70-a-month keyword you can rank for and that leads to a demo beats a 7,000-a-month keyword you can't.
- **Guessing intent from words.** "CRM software" looks informational; its results page is lists and product pages. Check the results.
- **Trusting KD blindly.** A KD-15 page full of Forbes, Reddit and Wikipedia is harder than a KD-40 page of small blogs.
- **One page per keyword.** It creates thin pages that compete with each other. Cluster first.
- **Skipping existing rankings.** Pages already at positions 5–20 are the fastest wins and usually get missed.
- **Business competitors instead of search competitors.** The sites that rank for your topics are the ones to study, even if you never meet them in a sale.
- **Inventing numbers** when the data tool fails. Say what's missing and deliver the qualitative work.

## Related skills

- `serp-landscape-analysis`: read one results page in depth before committing to a cluster.
- `keyword-gap-analysis`: only the keywords competitors win and you don't.
- `topic-cluster-map`: turn the clusters into a hub-and-spoke site plan.
- `striking-distance-keywords`: the quick-win pool from Search Console, tracked over time.
- `content-brief`: brief a writer on a cluster from this research.
- `bottom-funnel-keywords`: only the alternatives, comparison and pricing searches.
