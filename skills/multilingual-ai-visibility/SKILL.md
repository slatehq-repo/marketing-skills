---
name: multilingual-ai-visibility
description: "Measures and improves AI visibility market by market: native-language prompt sets per country, tracked in each country, with mention rate, share of voice, cited sources and sentiment compared across markets, local competitors and local sources included, and a gap diagnosis and action plan per market. Use when someone asks how visible the brand is in ChatGPT or Google AI in Germany, Spain, Japan or any other market, for international AEO or GEO, AI visibility by country or language, or before expanding content into new languages. Requires Slate (slatehq.com): AI Tracker prompts run per country, with visibility, citation and sentiment data by country."
license: MIT
compatibility: "Needs AI answers collected per country over time, with mentions, citations and sentiment. Built into Slate (app or MCP server). Keyword demand per country comes from Semrush in Slate."
metadata:
  title: "Multilingual AI visibility"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "manage_topics, bulk_prompts, manage_prompts, list_topics_prompts, get_visibility_report, query_citations, query_sentiment, query_prompt_analysis, web_research, keyword_research, get_brand_context (Slate MCP); AI Tracker and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/multilingual-ai-visibility"
  author: "Slate"
  version: "1.0.0"
---

# Multilingual AI visibility

Shows how AI engines treat the brand in each market, measured the way buyers there ask: prompts written natively in the market's language, run from that country, against the competitors and sources that matter locally. Each market gets its own mention rate, share of voice, cited domains and sentiment, and a shared core of equivalent prompts makes markets comparable. The diagnosis separates the usual causes (no local page, local sources that never mention you, wrong local facts, a translation that answers a different question) and ends with a plan per market, not one global average that hides them.

> **Requires Slate.** This skill runs on AI Tracker prompts run per country, with visibility, citation and sentiment data by country, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "How visible are we in ChatGPT in Germany?", "AI visibility by country", "international AEO", "do AI engines recommend us in Spanish?", "which markets should we localise for AI search?"
- Before or after launching localised content, entering a market, or when sales in one market report that buyers never hear of you.
- Not for a single-market visibility report: use `ai-visibility-report`.
- Not for hreflang and indexing of language versions: use `hreflang-audit`.
- Not for keyword research per country for SEO: use `international-keyword-research`.
- Not for adapting copy into another language: use `transcreation`.

## What you need

Required:
- **Markets**: each as a country plus a language (Mexico/Spanish, Spain/Spanish, Switzerland/German, Switzerland/French). Start with 2–6.
- **Engines** per market. Check each engine is offered in that market and language before tracking it.

Ask for, or assume and state:
- **Local competitors** per market (default: ask local sales; global competitors alone miss them).
- **Local pages**: which language versions of the site exist, by URL.
- **Native reviewer** per language to check prompts and findings. Without one, label the prompt set "unreviewed".
- **Budget**: tracker runs = prompts × engines × countries × runs per month. State the total before loading anything.

## Data and tools

- **In Slate:** AI Tracker runs each prompt in the countries you set (every engine runs in every country chosen for that prompt); a prompt's language is simply the language you write it in. Topics group prompts, so one topic per market keeps them apart. Overview, citations, sentiment and Prompt Analysis filter by country. Live AI search runs a one-off check from a chosen country. Semrush gives keyword demand per country database. Brand Kit holds your competitor list; keep local competitors there too, so reports and share of voice include them.
- **With the Slate MCP server:** `manage_topics` with `action: "create"` per market; `bulk_prompts` with `action: "upload"`, `csvContent`, `platforms`, `countries` (ISO codes such as `["DE"]`) and `cronExpr`, or `manage_prompts` with `countries` for single prompts; `list_topics_prompts` with `view: "prompts"`, `topicId` and `location` to check what's tracked; `get_visibility_report` with `region` (the country code) and `topicId`, `view: "both"`; `query_citations` with `view: "domains"` or `"urls"` and `region`; `query_sentiment` with `region`; `query_prompt_analysis` with `region` and `topicIds`; `web_research` with `action: "llm_search"` and `country`, or `action: "google_search"` with `locale`; `keyword_research` with `database` set to the country; `get_brand_context`. An unsupported country returns an error that names it.
- **Without Slate:** there is no practical substitute for repeated, per-country AI answers at volume. Engines' APIs mostly don't let you set the country, and manual checks through a VPN are a handful of samples, not a measurement. Say so if the user has no tracker.

## Procedure

1. **Define the markets.** For each: country, language, engines, local competitors, local page URLs, reviewer. Note where one language spans several countries (Spanish in Mexico and Spain) and where one country has several languages (Switzerland, Canada, Belgium, India): track each pair separately.
2. **Build a native prompt set per market.** 20–50 prompts each, researched in the language (`ai-question-research`), not translated from English: local category names, currencies, payment methods, regulations and competitors. Include a core of 10–15 prompts with the same meaning in every market, written natively, and keep a mapping table (core ID → prompt text per market) so markets can be compared.
3. **Set up tracking.** One topic per market ("DE · German"), prompts uploaded with that market's country and engines, on a weekly schedule. Add local competitors to the Brand Kit. Show the user the prompt list, the run count and the schedule, and load only after their yes.
4. **Wait for enough data.** At least two runs (two weeks on a weekly schedule) before comparing markets, four before reading trends.
5. **Read each market.** With the country filter and the market's topic: mention rate, share of voice, average position and the engine split; the most-cited domains and whether they are local (local publications, review sites, forums, marketplaces) or global; which of your pages are cited and in which language; sentiment and its themes; Prompt Analysis by buying stage.
6. **Compare on the core prompts.** Mention rate per market on the core set only, side by side. Treat a gap of under 10 points as noise unless each market has 20 or more prompts with answers.
7. **Diagnose each weak market.** Check, in order:
   - **No local page**: engines cite your English page or a competitor's local page. Fix: a local page that answers the cluster.
   - **Local sources ignore you**: cited local domains never mention you. Fix: outreach and listings (`third-party-citation-outreach`).
   - **Wrong local facts**: price in the wrong currency, "not available in this country", a local namesake. Fix: local facts on the site and profiles.
   - **Translation, not localisation**: your local page exists but uses the wrong category word or answers an English buyer's question.
   - **Discovery**: hreflang or indexing problems keep the local page out of search (`hreflang-audit`).
8. **Plan per market.** Three to five actions each, owners, and the re-check date. Report markets separately every month; add a rolled-up number only beside the per-market table, never instead of it.

## Output

```markdown
## AI visibility by market: <brand>, <date range>
Markets: <country/language list>. Engines: <per market>. Prompts: <n per market>, core set <n>. Runs: <n per market>.

### Markets side by side (core prompts)
| Market | Mention rate | Share of voice | Avg position | Top competitor | Sentiment (pos/neg) | Prompts with answers |

### Per market: <country/language>
- Most-cited domains: <local / global, with counts>
- Your cited pages: <URL, language>
- Diagnosis: <cause from step 7, with evidence>
- Actions: <3–5, owner, date>

### Setup
| Market | Topic | Countries | Engines | Prompts | Schedule | Reviewed by |
```

## Quality checks

- Each market is a country plus a language, with its own topic and country setting.
- Prompts were written or reviewed by someone fluent in the language; unreviewed sets are labelled.
- Cross-market comparisons use the core prompts only, with prompt counts shown.
- Every number names its country filter, topic, engines and date range.
- No market is judged on fewer than two runs.
- Nothing was loaded or run without the user's approval of the run count.

## Common mistakes

- **Machine-translating the English prompt set.** It measures how engines answer translated questions, not how locals ask.
- **One global number.** A strong US share hides a missing presence in Germany. Report markets separately.
- **Language without country.** Spanish prompts run from the US tell you little about Spain or Mexico.
- **Global competitors only.** In many markets the local leader is a company the head office has never benchmarked.
- **Assuming an engine exists everywhere.** Some AI features aren't offered in every country or language; check before paying for runs.
- **Fixing with translation alone.** If local sources and local facts are the problem, a translated page won't change the answers.

## Related skills

- `ai-visibility-report`: the full report for one market.
- `ai-question-research`: native-language question research per market.
- `ai-prompt-set-builder`: build and label each market's tracked prompts.
- `hreflang-audit`: make sure engines find the right language version.
- `transcreation`: adapt the pages each market needs.
