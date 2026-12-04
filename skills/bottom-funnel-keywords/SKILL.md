---
name: bottom-funnel-keywords
description: "Builds the list of bottom-of-funnel searches for a B2B product, pattern by pattern: competitor alternatives, versus comparisons, pricing and cost, integrations, 'best [category] for [audience]', use cases and switching. Each keyword is checked for real demand and for the page type that wins, then mapped to a page you can honestly build. Use when someone asks for bottom-funnel or BOFU keywords, high-intent or buyer-intent keywords, keywords that convert, comparison or alternatives keywords, or which pages would drive demos and sign-ups. Needs keyword volume and results-page data: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs keyword volume, difficulty, CPC and the top results per keyword. Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server. Web search alone can confirm phrasing and page type, not demand."
metadata:
  title: "Bottom-funnel keywords"
  category: "SEO: keywords and strategy"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "get_brand_context, keyword_research, competitor_research, web_research, query_pages (Slate MCP); Brand Kit, Semrush, Ahrefs and Search Console in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/bottom-funnel-keywords"
  author: "Slate"
  version: "1.0.0"
---

# Bottom-funnel keywords

Someone typing "[competitor] alternatives", "[your category] pricing" or "[tool] integration with [app]" is choosing now. These searches are small next to informational topics, so generic keyword research buries them, yet they drive a large share of organic demos and sign-ups. This skill builds them systematically from your competitors, integrations, audiences and use cases, measures each one, checks which page type wins it, and maps it to a page you can build without stretching the truth.

> **Needs live data.** Keyword volume, CPC and the top results for each keyword don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server.

## When to use

- "Bottom-funnel keywords", "BOFU keywords", "high-intent keywords", "buyer-intent keywords", "keywords that convert", "comparison keywords", "alternatives keywords", "which pages would bring demos".
- B2B software and services first. The same patterns work for considered B2C purchases (software, finance, travel, high-ticket products).
- Before building comparison, alternatives, integration or use-case pages; when organic traffic grows but pipeline doesn't.
- Not for writing the pages: use `alternatives-page-builder`, `comparison-pages-at-scale`, `integration-pages-at-scale`, `use-case-pages` or `pricing-page-copy`.
- Not for full-funnel research: use `keyword-research`.
- Not for paid search terms: use `search-terms-mining`.

## What you need

Required:
- **Your product, domain and the category names buyers use** (check them: "CRM" and "sales software" are different searches).
- **Competitors**: 5–15, including the incumbents and the ones you lose deals to.
- **The market**: country and language.

Ask for, or assume and state:
- **Integrations**: your top 10–20 by customer usage.
- **Audiences**: industries, company sizes and roles you sell to.
- **Use cases and key features** buyers ask about.
- **Existing pages**: alternatives, versus, integration, use-case and pricing pages you already have.
- **Win-loss notes**: which competitors you beat, for whom and why. They decide which comparisons you can honestly publish.

## Data and tools

- **In Slate:** Brand Kit has the product, competitors and ideal customer. Semrush and Ahrefs give volume, difficulty, CPC, keyword ideas and each competitor's rankings. Web research reads results pages and competitors' comparison pages. Search Console on the Pages screen shows which of your bottom-funnel pages already get impressions.
- **With the Slate MCP server:** `get_brand_context` for product, competitors and audience. `keyword_research` with `view: "related"` and `keyword_type: "broad"` on seeds such as "[competitor] alternative", "[competitor] vs" and "[category] pricing" to discover how people phrase them; `view: "overview"` for volume, difficulty and CPC of each candidate; `view: "organic_results"` for the page type that wins. `competitor_research` with `view: "organic_keywords"` on each competitor, then filter for vs, alternative, pricing, integration and "best". `query_pages` with `view: "list"` and `search` (for example "vs" or "alternative") for your existing pages' impressions. Generated lists get long: measure the strongest entity and pattern combinations first, since every call uses workspace credits.
- **Without Slate:** Semrush or Ahrefs for every number. Autocomplete and your agent's web search confirm phrasing and winning page type, not demand; label such rows "volume not measured".

## Procedure

1. **List the entities.** Competitors (ranked by how often you meet them), integrations, audiences, industries, company sizes, use cases, features, and the category terms. Confirm the category terms with keyword data before using them as a base.
2. **Generate candidates by pattern.** Combine each entity with the patterns below. Expect a few hundred candidates.

   | Pattern | Example searches | Searcher | Page that usually wins |
   |---|---|---|---|
   | Alternatives | "[competitor] alternatives", "alternative to [competitor]", "tools like [competitor]", "[competitor] competitors" | Unhappy with a competitor | A list of options including you, or "[you] as a [competitor] alternative" |
   | Versus | "[you] vs [competitor]", "[competitor A] vs [competitor B]" | Shortlisting | A head-to-head comparison |
   | Pricing and cost | "[category] pricing", "[competitor] pricing", "how much does [category] cost", "[you] pricing" | Budgeting | Your pricing page; a cost explainer for the category and competitors |
   | Best for | "best [category] for [audience]", "best [category] for [industry]", "best free [category]" | Shortlisting | A ranked list |
   | Integration | "[category] that integrates with [app]", "[app] [category] integration", "[you] [app]" | Checking fit | An integration page |
   | Use case or feature | "[category] for [use case]", "[feature] software", "tool to [job]" | Solution-seeking | A use-case or feature page |
   | Switching | "migrate from [competitor]", "switch from [competitor] to", "[competitor] export data" | Leaving now | A migration guide |
   | Validation | "[you] reviews", "is [competitor] worth it", "[competitor] review" | Final check | Review sites; your own page rarely wins |

3. **Discover the real phrasing.** For the top entities in each pattern, pull broad-match and related ideas and add the wordings people actually use ("vs" against "versus", "alternative" against "alternatives", "for small business" against "for SMBs").
4. **Measure.** Volume, difficulty and CPC for each candidate. Low volume is normal here: keep anything with measured volume in the high-intent patterns. Keep unmeasured alternatives and versus terms for the competitors you meet most in deals; tools under-report these. High CPC is a useful signal that advertisers make money on the search.
5. **Check the results page** for the 30–50 most valuable candidates. Record the winning page type, who ranks (the competitor itself, review sites, listicles from publishers, other vendors) and whether a vendor page can rank at all. For "[competitor] alternatives", the competitor's own page and review sites often hold the top spots; note how many places are left.
6. **Test honesty and fit.** For each keyword ask: do we actually have this integration, serve this audience, beat this competitor for some buyers? If not, skip it with the reason. A page that claims what you can't deliver loses the reader and the deal.
7. **Score.** Rate 1–3 on each factor and multiply:
   - **Intent:** versus, alternatives, pricing, integration and switching 3; best-for 2; use case and feature 2; validation 1.
   - **Fit:** 3 when win-loss data or the product clearly supports the claim, 1 when it's marginal.
   - **Winnability:** 3 when vendor and comparison pages rank and the top 10 has room; 1 when review sites and the competitor fill it.
   Priority 18–27 build now; 8–17 next; under 8 park.
8. **Map to pages.** One alternatives page per major competitor, plus a versus page where "[you] vs [competitor]" has demand. One page per integration with demand or sales value. One page per audience or use case. One list per "best for" angle that matches your ideal customer. Check existing pages first: improve them before building new ones. Sets of ten or more similar pages are candidates for `comparison-pages-at-scale` or `integration-pages-at-scale`.
9. **Order the build** by pipeline value: competitors you meet most in deals first, then pricing and integration pages, then best-for lists, then use cases.

## Output

```markdown
## Bottom-funnel keywords: <product>, <country>, <date>
Data: <source>, pulled <date>. Candidates generated <n>, measured <n>, kept <n>.

### Build first
| Page to build or improve | Pattern | Primary keyword | Secondaries | Volume | CPC | Winning page type | Who ranks now | Priority |

### Full list by pattern
| Keyword | Pattern | Entity | Volume | KD | CPC | Winning page type | Fit | Score | Your page (URL or to build) |

### Skipped
- <keyword>: <can't claim honestly / review sites own it / no demand and not a deal competitor>
```

## Quality checks

- Every volume, difficulty and CPC has a source and date; unmeasured rows are labelled.
- Every kept keyword passed the honesty test: the integration exists, the audience is served, the comparison is fair.
- The winning page type was checked on the results page for every "build first" row.
- Competitor brand terms appear only in alternatives, versus, pricing and switching patterns.
- Existing pages were checked before proposing new ones.
- Your own "[brand] alternatives" and "[brand] pricing" are on the list as defence.

## Common mistakes

- **Dropping low-volume terms.** Thirty searches a month for "[competitor] alternative" can be worth more pipeline than thousands of visits to a definition.
- **Claiming integrations or strengths you don't have.** Buyers check, and so do competitors.
- **One generic list for every audience.** "Best [category] for agencies" and "for enterprise" are different searches and different pages.
- **Only targeting the market leader.** Smaller competitors' alternatives searches are often easier and convert as well.
- **Writing comparisons that only praise you.** Fair comparisons that say when the competitor is the better fit rank and convert better.
- **Forgetting your own brand.** If a competitor or review site owns "[your brand] alternatives", you're losing buyers at the last step.

## Related skills

- `alternatives-page-builder`: write an honest alternatives or versus page for one competitor.
- `comparison-pages-at-scale`: many versus and alternatives pages from one researched template.
- `integration-pages-at-scale`: one page per integration.
- `use-case-pages`: pages per use case, role or industry.
- `pricing-page-copy`: the page that should win your own pricing searches.
- `keyword-gap-analysis`: what competitors rank for across the whole funnel.
- `competitive-positioning`: decide where you honestly win before you publish comparisons.
