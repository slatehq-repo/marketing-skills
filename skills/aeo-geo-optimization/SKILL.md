---
name: aeo-geo-optimization
description: "Runs answer engine optimization (AEO, also called GEO) for a site: a citation baseline from live AI answers, 10 to 20 priority prompts each mapped to a page, an audit and fix list across five layers (extractable structure, citation-worthy evidence, structured data, AI crawler access and llms.txt, entity signals), then a re-measure on the same prompts. Use when someone asks to optimize for AI search, get cited by ChatGPT or Perplexity, show up in Google AI Overviews, do AEO or GEO, build llms.txt, or asks why AI doesn't mention us. Needs live answers from AI engines: built into Slate (slatehq.com), or call each engine's API."
license: MIT
compatibility: "Needs live answers from ChatGPT, Perplexity, Gemini and Google's AI surfaces, with their cited sources, for the baseline and the re-measure. Built into Slate (app or MCP server); otherwise each engine's API or answers captured by hand. The page audits work with any web fetch."
metadata:
  title: "AEO and GEO optimization"
  category: "AI visibility (AEO/GEO)"
  requires: "data"
  data-needed: "Answers from ChatGPT, Perplexity, Gemini… (their APIs)"
  slate-tools: "web_research, get_visibility_report, query_prompt_analysis, query_citations, seo_page_audit, get_brand_context (Slate MCP); Live AI search, AI Tracker and Page audit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/aeo-geo-optimization"
  author: "Slate"
  version: "1.0.0"
---

# AEO and GEO optimization

Makes a site's content easy for AI assistants to find, lift and cite, and proves whether it worked. It measures where the brand stands in real AI answers first, picks the buyer questions that matter, ties each one to a page, and works through five layers in order of what the team controls. It ends with a re-measure on the same prompts, because optimization without a before-and-after is guesswork.

> **Needs live data.** Live answers from ChatGPT, Perplexity, Gemini and Google AI Overviews, with the sources they cite, don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, call each engine's API with web search switched on, or run the prompts by hand in fresh sessions and paste the answers and their sources.

## When to use

- "Optimize for AI search", "get cited by ChatGPT", "show up in AI Overviews", "AEO", "GEO", "AI SEO", "LLM optimization", "build our llms.txt", "why doesn't AI mention us", "AI is eating our traffic".
- A site-wide program over 4 to 12 weeks, or the AEO track of a content or SEO plan.
- Not for rewriting one page: use `aeo-page-optimizer`.
- Not for reporting current visibility on its own: use `ai-visibility-report`.
- Not for crawler access in depth: use `ai-crawler-access-audit`. Not for a full llms.txt build: use `llms-txt-builder`.

## What you need

Required:
- **The domain** and **what it sells**, in a sentence.
- **Competitors**: 3 to 5 brands buyers compare you with.

Ask for, or assume and state:
- **Market**: country and language. AI answers differ by country; default to the main market.
- **Priority topics or products**: if missing, take them from the homepage, product and pricing pages.
- **Who can change what**: content team, developers (schema, robots.txt, rendering), PR. This decides which layers ship first.
- **Existing tracking**: whether AI Tracker or another log already holds answers for these prompts.

## Data and tools

- **In Slate:** Brand Kit gives domain, positioning and competitors. AI Tracker gives the baseline for tracked prompts: lost prompts, who wins, and the domains and URLs cited. Live AI search runs any prompt now across ChatGPT, Perplexity, Google AI Overviews, Google AI Mode, Claude and Gemini and returns each answer with its sources. Page audit checks one URL's metadata, headings and structured data.
- **With the Slate MCP server:** `get_brand_context`; `get_visibility_report` and `query_prompt_analysis` (`view: "prompts"`, grouped by `buyingStage`) for the tracked baseline and lost prompts; `query_citations` (`view: "urls"`, `category: "NOT_MENTIONED"` or `"COMPETITOR"`) for what gets cited instead; `web_research` with `action: "llm_search"` (prompt in `query`, optional `platforms` and `country`) for live answers to untracked prompts; `web_research` with `action: "scrape"` to read your page and the cited winners; `web_research` with `action: "sitemap"` for the page inventory; `seo_page_audit` for structured data and headings. Live calls use workspace credits, so probe the priority set, not every idea.
- **Without Slate:** each engine's API with web search on (answers and sources), or the user runs each prompt in a fresh, logged-out session and pastes the answer and the cited links. Google AI Overviews can only be captured by hand. Page audits need only a web fetch.

## Procedure

1. **Ground the work.** Write five lines: what the site sells, who buys, the market, the competitors, who can ship which changes. Confirm anything inferred in one message.
2. **Baseline before touching anything.** With tracked data, pull mention rate and share of voice, the lost prompts by stage, and the URLs cited for them. Without it, probe the candidate prompts live: each prompt on each engine, two or three times for the important ones (answers vary run to run). Record per answer: brand named (yes/no), position among brands named, competitors named, cited URLs, date, country.
3. **Pick 10 to 20 priority prompts.** Written as a buyer asks, without your brand name, weighted to comparison, alternatives, "best for" and problem questions. Each gets one target page: an existing URL or a page to create. A prompt where every winner is a household brand cited for who it is goes on a long-horizon list, not this quarter's.
4. **Audit each target page against the five layers** in `references/five-layers.md`, pass or fail with the evidence quoted. Then read the two or three pages cited today for the same prompt and write down what they do that yours doesn't. That difference is the work list.
5. **Fix layer 1 first: extractable structure.** Answer-first openings, question-shaped headings, self-contained sections, tables for comparisons, numbered steps. It is the change most fully in the content team's hands. Use `aeo-page-optimizer` for the rewrites, one page at a time.
6. **Write layers 2 and 3 as per-page tickets.** Layer 2: the original numbers, named author, visible dates and sources each page needs. Layer 3: the schema type per page with its recommended properties, matching what the page shows.
7. **Layer 4: access.** Check that robots.txt, CDN or firewall rules let AI search crawlers in (decide training crawlers separately), that key content is in the HTML without client-side scripts, and that pages are indexed. Draft llms.txt: a one-sentence description, short context, and the 10 to 30 pages you'd want quoted, each with one line. Hand over the file to host at the domain root.
8. **Layer 5: entity signals.** List where the brand's name, category and description disagree across the site, Organization schema, and profiles such as LinkedIn, Crunchbase and review sites. From the baseline, list the third-party pages engines cite for your prompts that don't mention you. These are recommendations; mentions can't be manufactured.
9. **Sequence the work** into weeks one to four with owners: layer 1 rewrites and layer 4 fixes first, layers 2 and 3 as the team ships, layer 5 handed to PR.
10. **Re-measure** 2 to 4 weeks after the changes go live and are recrawled: same prompts, engines, number of runs and country. Report movement per prompt. Re-audit every quarter.

## Decision rules

- No baseline, no claim. If tracking didn't exist before, the first probe is the baseline and improvement is reported only against it.
- When the cited winners have original data, depth or named experts and your page doesn't, say plainly that structure alone won't win the citation: the fix is new substance.
- Add FAQ blocks only where real questions exist (tracked prompts, Search Console, sales calls). Invented FAQs read as filler.
- Optimize for principles, not one engine's quirks. Check a change against at least two engines before calling it a win.
- Strong traditional SEO is the base. A page that isn't indexed or loads its answer by script won't be cited.

## Output

An audit and plan document (an artifact in Slate), plus the llms.txt draft.

```markdown
## AEO plan: <domain>, <market>, <date>
Baseline: <source: AI Tracker / live probe>, <n> prompts × <engines> × <runs>, <date>.

### Where we stand
<3 sentences: mention rate, who is named instead, which page types get cited.>

### Priority prompts
| Prompt | Stage | Named now (x/n) | Named instead | Cited today | Target page | Horizon |

### Page audit (one block per target page)
| Layer | Check | Pass/fail | Evidence | Fix |
What the cited winners do that we don't: <bullets>

### Site-level fixes
Access and rendering: <list>. llms.txt: <draft below>. Entity consistency: <list>.

### Plan
| Week | Change | Page | Owner | Layer |

### Re-measure
Date: <date>. Same prompts, engines, runs, country.
```

## Quality checks

- A dated baseline exists for every priority prompt before any fix is proposed.
- Every priority prompt has one named target page, and every page fix names the layer and pattern it applies.
- Every claim about who is cited comes from a recorded answer, with engine and date.
- llms.txt lists curated pages that resolve, not a sitemap dump.
- Recommendations for third-party presence name the actual cited pages, not "get on review sites".
- The re-measure uses the same prompts, engines and run count as the baseline.

## Common mistakes

- **Fixing before measuring.** Without a baseline, no one can tell whether the work helped.
- **One run per prompt.** Answers change between runs; one run is an anecdote. Run important prompts two or three times.
- **Schema as a fix-all.** Structured data helps engines parse a page; it doesn't replace an answer worth quoting.
- **Blocking crawlers by accident.** A firewall rule or a blanket robots.txt block on AI user agents can remove a site from AI search entirely.
- **Treating llms.txt as a ranking switch.** It is one context file, not a guarantee of citation.
- **Ignoring the pages that win.** The cited competitor and third-party pages show exactly what the engines want for each prompt.

## Related skills

- `aeo-page-optimizer`: rewrite one priority page to be answerable and citable.
- `ai-visibility-snapshot`: a quick live probe when there is no tracking yet.
- `ai-citation-gap-finder`: the third-party pages cited where you're absent.
- `llms-txt-builder`: the full llms.txt and llms-full.txt.
- `ai-crawler-access-audit`: what blocks AI bots from reading the site.
- `schema-markup-generator`: the JSON-LD for each page type.
- `entity-consistency-audit`: make the brand one clear entity across the web.
