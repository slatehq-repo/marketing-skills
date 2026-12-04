---
name: ai-competitor-visibility-teardown
description: "Explains why one competitor wins AI answers: where it leads (prompts, buying stages, platforms), the pages of its own that AI engines cite and what those pages do, the third-party pages and threads that name it and not you, and how engines frame it, ending with which moves to match, counter or skip. Use when someone asks why ChatGPT recommends a competitor, how a competitor shows up in AI answers, what a rival does for AEO or GEO, or why a competitor's AI share of voice jumped. Requires Slate (slatehq.com): AI Tracker data on competitor mentions and citations."
license: MIT
compatibility: "Requires AI Tracker data from Slate (app or MCP server) for the competitor's share of voice, prompts and cited pages; web fetch reads those pages. Semrush data through Slate adds the competitor's search footprint. Nothing outside Slate gives the citation history."
metadata:
  title: "AI competitor visibility teardown"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_visibility_report, query_prompt_analysis, query_citations, query_sentiment, web_research, seo_page_audit, competitor_research, get_brand_context (Slate MCP); AI Tracker, Web research and Semrush in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-competitor-visibility-teardown"
  author: "Slate"
  version: "1.0.0"
---

# AI competitor visibility teardown

When one competitor keeps getting named first, the reason is usually visible: a comparison page engines quote, a strong review-site presence, a run of listicles that all include it, or a phrase every engine repeats. This teardown finds where the competitor wins in tracked AI answers, reads the pages the engines cite for it, maps the third-party pages that carry it, and sorts what it does into moves to match, moves to counter and moves to skip.

> **Requires Slate.** This skill runs on AI Tracker data (competitor share of voice, the prompts it wins, and the pages AI engines cite for it) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Why does ChatGPT recommend <competitor>", "how does <competitor> win AI answers", "what is <competitor> doing for AEO", "<competitor>'s AI share of voice jumped".
- After an `ai-visibility-report` or weekly alert names one competitor as the winner.
- Not for every cited page where you're absent: use `ai-citation-gap-finder`.
- Not for a competitor's website positioning, offer and pricing: use `competitor-teardown`.
- Not for a competitor's Google rankings: use `competitor-seo-analysis`.

## What you need

Required:
- **One competitor**, tracked in AI Tracker (a competitor in Brand Kit) with its domain.
- **AI Tracker data** for the window.

Ask for, or assume and state:
- **Window**: default 90 days.
- **Scope**: all prompts, or the topic or stage where the competitor hurts most.
- **What prompted the question**: a lost deal, a weekly alert, a board question. It tells you which prompts to start with.

## Data and tools

- **In Slate:** AI Tracker gives each brand's share of voice, mentions, average position and visibility, overall, by platform and per prompt; its citation views show which of the competitor's URLs are cited and which third-party pages are cited in answers that name it. Sentiment by brand shows how it's described. Web research reads the pages; Semrush shows its search footprint.
- **With the Slate MCP server:**
  - `get_visibility_report` with `view: "both"`: the entity table and trend (call it for the previous window too, since entity rows carry no change); repeat with `platforms` set to one platform at a time, and with `promptIds` (up to 10 per call) or a single `promptId` to see who is named on specific prompts.
  - `query_prompt_analysis` with `view: "prompts"` per stage for your mention rate per prompt (the competitor's wins are usually your losses); `view: "brands_named"` for how often each brand appears across answers.
  - `query_citations` with `view: "domain_urls"` and `domain` set to the competitor's domain for its cited pages; `view: "urls"` with `category: "NOT_MENTIONED"`, then `view: "responses"` with a `urlHash` to see which brands the citing answers named.
  - `query_sentiment` with `view: "by_brand"` for its framing; `web_research` with `action: "scrape"` and `seo_page_audit` for its pages; `web_research` with `action: "llm_search"` to read 3 to 5 key prompts live; `competitor_research` (`view: "overview"`, `"organic_keywords"`) for its search footprint (uses credits).
- **Without Slate:** no history of the competitor's mentions and citations. A manual sample of a few prompts can suggest patterns; label it a sample.

## Procedure

1. **Size the lead.** Competitor against you: share of voice, mention rate, average position and visibility, with change, over the window. Then per platform: where is the lead largest?
2. **Find where it wins.** Take your prompts with low mention rate in Consideration and Purchase, and check who is named on them, ten at a time. List the prompts where the competitor is named and you aren't, with stage and question type. Group them: comparison, alternatives, best-for, pricing, how-to.
3. **Read its cited pages.** List its URLs cited in the window by citation count. Read the top 5 to 10. For each: page type (comparison, alternatives, listicle, pricing, docs, integration, template, glossary, research), the prompts it's cited for, how it opens (answer first or not), tables, numbers with sources, dates, author, schema. Write down what repeats across them.
4. **Map its third-party support.** Take the not-mentioned pages cited most in the answers it wins, and check which brands those answers named. Read the top pages: are they listicles, review-site categories, directories, community threads, videos, news? Does the competitor appear first, with what description?
5. **Read its framing.** Its sentiment split and top keywords; then 3 to 5 live answers for its strongest prompts. Record the phrases engines use for it and the best-for framing.
6. **Check the search footprint** (optional). If its AI wins line up with strong Google rankings for the same topics, part of the lead is classic SEO; say so.
7. **Write its playbook** in 3 to 5 patterns, each with evidence: "Comparison pages for every rival, answer-first, updated quarterly: cited for 9 of the 14 prompts it wins."
8. **Sort the moves.** Match (you can do it as well or better, and buyers would benefit), counter (say something truer or more specific about the same question), skip (needs assets you can't have, or isn't worth it). Name the page, prompt or source for each.

## Decision rules

- Attribute a win to a page only when that page is cited in answers for that prompt. Co-occurrence is not cause.
- A pattern needs at least 3 examples (pages, prompts or sources). One example is a note.
- Treat platform-specific leads separately: what wins on Perplexity may not move Google AI Overviews.
- Don't copy claims or wording; compete on the question with your own facts.

## Output

```markdown
## Why <competitor> wins AI answers, <window>
Data: Slate AI Tracker (<n> prompts, <platforms>), pages read <date>.

### The lead
| Metric | <Competitor> | <Brand> | Gap |
Largest on: <platform>, <stage>, <question type>.

### Prompts it wins (and you don't)
| Prompt | Stage | Type | Its position | Its cited page |

### Its cited pages
| URL | Type | Prompts | Citations | What it does (structure, evidence, freshness) |

### Third-party support
| URL | Type | Citations | How it describes <competitor> | Names <brand>? |

### How engines frame it
<descriptors and best-for framing, quoted>

### Its playbook
1. <pattern, with evidence>

### Moves
| Move | Match / counter / skip | Prompt or source | Page to build or change | Effort |
```

## Quality checks

- Every pattern cites at least three pages, prompts or sources from the data.
- Every cited page listed was read, with its date.
- Prompt wins come from tracked answers, with the window stated; live reads are labelled as today's sample.
- Moves name a page, prompt or source, not "do more content".
- Nothing copies the competitor's wording or makes claims about it that its pages don't support.

## Common mistakes

- **Starting from their homepage.** Engines rarely cite it for buyer questions. Start from the pages actually cited.
- **Explaining with brand size alone.** "They're bigger" is sometimes true; the cited pages show what's within reach.
- **Ignoring third-party pages.** Shortlist answers often come from listicles and review sites, not the competitor's own content.
- **One platform, one conclusion.** Check the lead per platform before writing the playbook.
- **Copying every move.** Some patterns fit them and not you; skip those on purpose.

## Related skills

- `ai-citation-gap-finder`: every third-party page cited where you're absent.
- `third-party-citation-outreach`: get onto the pages that carry the competitor.
- `ai-visibility-content-plan`: turn the counter-moves into a page plan.
- `competitor-seo-analysis`: the competitor's Google rankings and content.
- `alternatives-page-builder`: build "<competitor> alternatives" and comparison pages.
- `ai-brand-narrative-audit`: how your own framing compares.
