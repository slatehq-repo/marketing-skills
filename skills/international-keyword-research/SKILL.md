---
name: international-keyword-research
description: "Researches keywords for a new country or language from that market's own searches instead of translating the home list: local terms, spellings and borrowed English words, volumes from the country's own database, intent checked on the local results page, local competitors, and a keyword set mapped to the pages to localise or create. Use when someone asks for international keyword research, keywords for a new market or language, localising SEO, keywords in Spanish, German, French or Japanese, or expanding a site to another country. Needs keyword data per country: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs keyword volume, difficulty and results per country. Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server with the target country's database. A native speaker's review is strongly recommended."
metadata:
  title: "International keyword research"
  category: "SEO: keywords and strategy"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "keyword_research, competitor_research, web_research, get_brand_context (Slate MCP); Semrush, Ahrefs and Web research in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/international-keyword-research"
  author: "Slate"
  version: "1.0.0"
---

# International keyword research

Builds a keyword set for a new market from how that market searches. Translated keyword lists miss most of it: German software buyers often search the English term, Spanish speakers in Mexico and Spain use different words for the same thing, and the local competitors are rarely the ones you meet at home. This skill starts from the meaning of your home-market clusters, finds what people in the target country actually type, measures each candidate in that country's database, checks it on the local results page, and maps the winners to pages.

> **Needs live data.** Keyword volume, difficulty and results for each country don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server and choose the target country's database.

## When to use

- "International keyword research", "keywords for Germany / Mexico / Japan", "localise our SEO", "what do people in France search for …", "we're launching in a new country", "our translated pages get no traffic".
- Before translating or creating pages for a market; when choosing which pages to localise first.
- Not for language and region tags (hreflang) and the technical setup: use `hreflang-audit`.
- Not for adapting the copy itself: use `transcreation`.
- Not for AI visibility by country and language: use `multilingual-ai-visibility`.
- Not for research in your home market: use `keyword-research`.

## What you need

Required:
- **The target market as a country and language pair**: Mexico and Spanish, Switzerland and German, Canada and French. One run per pair.
- **The home-market starting point**: a keyword research output or cluster map, or your top pages. If there's none, derive 20–30 concepts from the product and pricing pages and say so.
- **What you sell there**: the products and pages you'll offer in that market.

Ask for, or assume and state:
- **Local competitors** if known; otherwise found in step 6.
- **A native speaker** to review the final terms. Without one, every choice not confirmed by local results is labelled unverified.
- **Volume threshold**: lower than at home in a smaller market. Default: 20 a month in mid-size markets, 10 in small ones.

## Data and tools

- **In Slate:** Semrush and Ahrefs give volume, difficulty, CPC and keyword ideas for each country, and local competitors' rankings. Web research reads Google's results for a chosen country. Brand Kit gives products and positioning.
- **With the Slate MCP server:** `keyword_research` with `database` set to the target country's Semrush database (for example `de`, `fr`, `es`, `mx`, `br`, `jp`; Semrush uses `uk` for the United Kingdom) with `view: "overview"` for volume, difficulty and CPC, `view: "related"` with `keyword_type` set to `related`, `broad` or `questions` for local ideas, and `view: "organic_results"` for the local top results. `competitor_research` with the same `database` and `view: "organic_keywords"` for local competitors and for your own domain in that market. `web_research` with `action: "google_search"` and `locale` set to the country code to read the live local page. `get_brand_context` for products. Semrush-backed calls use workspace credits.
- **Without Slate:** Semrush or Ahrefs with the country database. Your agent's web search often can't set the country; when it can't, say the results-page checks are not local.

## Procedure

1. **Define the market precisely.** Country, language, currency, and whether you sell and support there. Note shared-language traps: Spain, Mexico and Argentina Spanish; Portugal and Brazil Portuguese; France, Belgium and Canada French; and multilingual countries (Switzerland, Belgium, Canada, India).
2. **Start from meaning.** From the home list take the 20–50 clusters that matter, each with its primary keyword, intent and page. Write each concept as one plain sentence ("software to schedule social media posts").
3. **Generate local candidates per concept.**
   - The direct translation.
   - Local synonyms and everyday terms, including the regional variant.
   - The English term, often used as-is in B2B technology in Germany, the Netherlands, the Nordics, and in katakana in Japan.
   - Spelling and script variants: accents left off, ß or ss, ae for ä, kanji and katakana.
   - Local modifiers for price, free, best and comparison in that language.
4. **Measure every candidate** in the target country's database: volume, difficulty, CPC. Keep candidates with any measured volume, plus unmeasured ones the native reviewer insists on (marked).
5. **Pick the winner per concept.** The primary keyword is the highest-volume candidate whose local results page shows the same intent as at home. Keep one to three variants as secondaries. When two candidates have similar volume but different results, they're different intents: keep both, as separate rows.
6. **Find what translation can't.** Pull related and question ideas for each winner in the local database. Find 2–4 local search competitors (the domains that keep appearing in the local top 10s) and pull their top keywords. Look for local-only topics: regulation, tax and invoicing rules, local payment methods, local integrations, public holidays and local events.
7. **Check the local results page** for each primary. Note the winning format, which local players rank, and whether global sites (including your home-market competitors) rank at all. If the top 10 is all local, expect to need local proof: prices in local currency, local customers, local examples.
8. **Score and prioritise.** Use the same factors as `keyword-research` (volume, business relevance, difficulty checked against the local top 10, intent match) and add market readiness: can you sell, bill and support this in that country? A cluster you can't serve yet is parked.
9. **Map to pages.** For each cluster: localise an existing page (name it and the local primary keyword for its title, H1 and slug), create a market-only page for local-only topics, or skip for lack of demand. Hand the URL structure and language tags to `hreflang-audit`.
10. **Mark what needs a native check.** Every term chosen without native confirmation or clear local-results evidence is labelled, so the reviewer knows where to look.

## Output

```markdown
## International keyword research: <country>, <language>, <date>
Data: <Semrush/Ahrefs> <country> database, pulled <date>. Local results read with locale <code>: <yes/no>.
Native review: <name or "not yet">.

### Mapped clusters
| Home concept (home keyword) | Local primary | Local variants | Volume | KD | Local intent | Local top players | Page action | Native check |
|---|---|---|---|---|---|---|---|---|

### Local-only opportunities
| Keyword | Volume | KD | Why it's local | Page to create |

### Skipped or parked
- <concept>: <no demand / can't serve the market yet / results page owned by local marketplaces>
```

## Quality checks

- Every volume comes from the target country's database with a pull date, never from global or home-market volume.
- Each primary keyword's intent was checked on that country's results page, or labelled "not checked locally".
- Regional variants of a shared language are not mixed in one list.
- Borrowed English terms were measured alongside the translations.
- Local competitors are named from local results, not assumed from the home market.
- Every term without native confirmation is labelled.

## Common mistakes

- **Translating the head terms.** The translation is often the third or fourth most-searched way to say it, or not used at all.
- **One Spanish, one French.** Spain and Mexico, France and Canada search differently; research each market.
- **Using global volume** or the home market's volume to size a local market.
- **Ignoring English.** In many B2B markets the English term out-searches the local one.
- **Copying home competitors.** Local search competitors are often local firms, directories and publishers.
- **Home-market thresholds.** A 100-a-month cut-off that works in the US removes most of the opportunity in a smaller country.

## Related skills

- `keyword-research`: the home-market research this starts from, and the scoring it reuses.
- `transcreation`: adapt the pages' copy once the local keywords are chosen.
- `hreflang-audit`: the language and region tags for the new pages.
- `multilingual-ai-visibility`: how AI assistants answer in that market.
- `serp-landscape-analysis`: read one local results page in depth.
- `topic-cluster-map`: organise the local keywords into hubs and pages.
- `site-architecture-planner`: decide subfolders, subdomains or country domains.
