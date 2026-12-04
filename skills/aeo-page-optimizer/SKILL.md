---
name: aeo-page-optimizer
description: "Makes one page answerable and citable by AI assistants: picks the prompts it should win, writes answer-first passages, adds the criteria and entities AI answers use, shapes comparison tables, a real FAQ and schema, and adds the evidence that earns citations, delivered as rewrite blocks plus JSON-LD. Use when someone asks to optimize a page for ChatGPT, Perplexity or Google AI Overviews, make a page AI-friendly, get a page cited by AI, add answer blocks or FAQ schema, or rewrite a page for AEO or GEO."
license: MIT
compatibility: "Any AI agent. Web fetch and web search help; live AI answers for the target prompts sharpen the result but are optional, and the user can paste them."
metadata:
  title: "AEO page optimizer"
  category: "AI visibility (AEO/GEO)"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, screenshot_page, seo_page_audit, get_brand_context, query_citations (Slate MCP); Live AI search, Screenshot, Page audit and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/aeo-page-optimizer"
  author: "Slate"
  version: "1.0.0"
---

# AEO page optimizer

Rewrites one page so AI assistants can lift a clean answer from it and have a reason to cite it. Instead of generic "add an FAQ" advice, it starts from the questions the page should win and from the words AI answers actually use to explain and rank options, then checks the page passage by passage and hands back the exact blocks to change, the FAQ and the JSON-LD. Assistants quote passages, not pages, so every fix is a passage. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Optimize this page for ChatGPT", "make this page AI-friendly", "get this page cited in AI Overviews", "add answer blocks", "add FAQ schema for AI", "AEO rewrite", "why does AI quote their page and not ours".
- A product, comparison, alternatives, pricing, use-case or guide page that should appear in AI answers for known questions.
- A new draft before it ships.
- Not for a site-wide program with a baseline and re-measure: use `aeo-geo-optimization`.
- Not for classic on-page SEO (titles, internal links, keyword placement): use `onpage-seo-audit`.
- Not for winning third-party pages: use `third-party-citation-outreach`.

## What you need

Required:
- **The page**: a URL, or the draft text.
- **What the business sells** and who buys it, in a sentence (or Brand Kit).

Ask for, or assume and state:
- **Target prompts**: 3 to 8 questions the page should be cited for. If missing, derive them from the page's topic, the People Also Ask box, and the words buyers use; confirm before rewriting.
- **Current AI answers** for those prompts: pasted text and cited links, or live answers if the agent can get them. Optional, but they show what the engines expect.
- **Facts you can use**: prices, limits, numbers, customer results, author. Never invent them; leave a marked placeholder.
- **Constraints**: brand voice, legal claims to avoid, CMS limits on schema.

## Data and tools

- **In Slate:** Brand Kit gives positioning, products and competitors. Live AI search runs each target prompt across ChatGPT, Perplexity, Google AI Overviews, Google AI Mode, Claude and Gemini and shows answers and sources. Screenshot captures the page as a reader sees it. Page audit lists headings, metadata and structured data. AI Tracker, if the prompts are tracked, shows which URLs are cited for them.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` (`extract_mode: "markdown"`) to read the page and the cited competing pages; `web_research` with `action: "llm_search"` (prompt in `query`) for live answers; `screenshot_page` with `screenshot_type: "aboveTheFold"`; `seo_page_audit` for headings and existing schema; `query_citations` with `view: "urls"` and `promptIds` if the prompts are tracked. Live calls use workspace credits.
- **Without Slate:** fetch the page and the top results with the agent's web tools. Ask the user to run the prompts in ChatGPT and Perplexity and paste the answers with their sources. Without any answers, use the top search results as a stand-in and say so.

## Procedure

1. **Read the page.** Note its type (product, comparison, guide, pricing, glossary), its main question, and what a reader should do next. Check the main text is in the HTML: if the answer only appears after scripts run, flag it first.
2. **Fix the target prompts.** 3 to 8, all with the same intent the page serves. Drop prompts that need a different page type (a "how to" prompt doesn't belong on a pricing page); list them for another page.
3. **Harvest what the answers use.** From current AI answers (or top results), write down: the criteria they rank or explain by ("per-seat pricing", "SOC 2", "best for small teams", "setup time"), the entities they name (competitors, category terms, standards, integrations), the answer shape (definition, list, steps, comparison), and the pages they cite. This vocabulary is what the page must cover.
4. **Score each prompt against the page.** For each: strong (a self-contained passage of 40 to 80 words answers it near the top of a section), buried (the answer exists but deep in a paragraph or split across sections), or missing.
5. **Check entity and criteria coverage.** Mark which harvested criteria the page addresses. Add the missing ones only where true for the product; when the product lacks something, say so plainly and say who it suits instead. Honest limits get quoted; vague claims don't.
6. **Write the answer passages.** For each buried or missing prompt: a question-shaped H2, then a passage of claim, qualifier and proof ("<Product> costs <price> per seat a month for teams up to <n>; larger teams move to <plan>. Annual billing cuts it by <x>%."). Use the patterns in `references/answer-passages.md`.
7. **Shape the comparison surface.** For "vs", "alternatives" and "best for" prompts, add a table: options as columns, the harvested criteria as rows, facts in cells, a dated source line under it. Name competitors fairly; a one-sided table reads as an ad and is quoted less.
8. **Add evidence.** At least three specific numbers with a source or date, a named author with a credential, visible published and updated dates, and anything only you can show (own data, screenshots, a customer result). Mark each fact you couldn't verify as `<needs source>`.
9. **Build the FAQ from real questions.** 3 to 6 questions not already covered by an H2, from tracked prompts, People Also Ask, sales or support. Each answer 40 to 80 words, self-contained. No FAQ is better than a padded one.
10. **Write the JSON-LD.** The type that matches the page (Article, Product or SoftwareApplication, FAQPage only for a visible FAQ, HowTo, ItemList), with recommended properties, and only values visible on the page.
11. **Plan the retest.** Same prompts, same engines, 2 to 4 weeks after the page is live and recrawled.

## Output

```markdown
## AEO rewrite: <URL>, <date>
Page type: <type>. Main question: <question>.
Answers read: <engines, date> or "top search results as a stand-in".

### Target prompts
| Prompt | Status now (strong / buried / missing) | Section that answers it |

### Criteria and entities the answers use
| Term | In the page? | Where to add |

### Rewrite blocks (in page order)
**Section:** <H2>
Current (first 30 words): "<text>"
New: <full passage>
Fixes: <prompt, criteria>

### Comparison table
<table, source line>

### FAQ
<3–6 Q&As>

### JSON-LD
<code block>

### Before publishing
<placeholders to fill, facts to verify, rendering fixes>
Retest: <prompts, engines, date>
```

## Quality checks

- Every target prompt has one passage that answers it alone, in the first two sentences of its section.
- Every added fact is true for the product, sourced or marked `<needs source>`; nothing is invented.
- Criteria and entities come from real answers or results, and the source of that list is stated.
- Schema values match visible text; FAQPage is used only for a visible FAQ.
- The rewrite keeps the page's URL, main intent and any section that already ranks.
- The page still reads well for a person; nothing is written only for machines.

## Common mistakes

- **Headings that say nothing.** "Overview" and "Features" tell neither reader nor engine what follows. Use the question.
- **Burying the answer.** Three sentences of preamble before the price or the definition means another page gets quoted.
- **Adjectives instead of facts.** "Powerful, flexible pricing" can't be quoted; "<price> per seat, billed monthly" can.
- **Copying competitors' claims.** Cover the same criteria with your own facts, including where you fall short.
- **FAQ stuffing.** Ten invented questions dilute the page and match no real prompt.
- **Schema the page doesn't back up.** Ratings, prices or Q&As in markup that aren't on the page are a liability.

## Related skills

- `aeo-geo-optimization`: the site-wide program this page belongs to, with baseline and re-measure.
- `ai-visibility-content-plan`: decide which pages to optimize or create first.
- `schema-markup-generator`: more complex JSON-LD for a page type.
- `featured-snippet-optimizer`: the same passage work aimed at Google's snippet box.
- `brand-facts-page`: a canonical facts page AI engines can quote.
- `onpage-seo-audit`: titles, meta, internal links and keyword placement.
