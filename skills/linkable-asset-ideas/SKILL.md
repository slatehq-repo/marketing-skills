---
name: linkable-asset-ideas
description: "Generates and ranks link-worthy assets for a site: statistics pages, original benchmarks, calculators, generators, checkers, templates, glossaries, frameworks and indexes, each tested against what already earns links in the niche, scored on link evidence, defensibility, effort and fit with the product, with a build-and-promotion spec for the top three. Use when someone asks for linkable asset ideas, link bait, content that earns backlinks, free tool ideas for SEO, what to build to get links, or why nobody links to our content."
license: MIT
compatibility: "Any AI agent with web search. Backlink data (Ahrefs or Semrush) shows which competitor pages actually earn links and makes the scoring stronger, but isn't required."
metadata:
  title: "Linkable asset ideas"
  category: "SEO: links and authority"
  requires: "none"
  data-needed: "None"
  slate-tools: "keyword_research, competitor_research, web_research, get_brand_context, create_artifact (Slate MCP); Ahrefs and Semrush backlinks, keyword data, Web research, Live AI search and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/linkable-asset-ideas"
  author: "Slate"
  version: "1.0.0"
---

# Linkable asset ideas

Finds the few things your site could publish that other sites would link to without being asked twice. It starts from evidence: which pages in your niche already earn links, what writers in your space keep needing (a number, a template, a quick calculation), and where the best current version is weak. Ideas that don't beat what exists, or that have no path to the pages you need to rank, are dropped. The output is a ranked shortlist with a spec for the top three, including who will link and how they'll hear about it. In [Slate](https://slatehq.com) it also reads your Brand Kit, so ideas start from your product and audience.

## When to use

- "Linkable asset ideas", "what can we build to earn links", "link bait ideas", "free tool ideas for SEO", "nobody links to our blog", "content that earns backlinks".
- Before a link-building push, when outreach keeps failing because there's nothing worth linking to.
- Not for planning one chosen free tool in depth (scope, gating, build): use `free-tool-strategy`.
- Not for designing a survey or data study: use `digital-pr-data-story`.
- Not for gated downloads that capture leads: use `lead-magnet-builder`.

## What you need

Required:
- **Your site** and what you sell, in a sentence.
- **The pages that need authority**: 2–5 product, category or pricing pages the asset should pass links to through internal links.

Ask for, or assume and state:
- **Capacity**: writer, designer and developer time available, in weeks. Default: one writer, limited developer time.
- **Unique inputs**: product data, customer base, experts, proprietary methods. These make ideas hard to copy.
- **Competitors**: 2–4 sites in your space. If missing, use the sites that rank for your main topics.
- **Upkeep owner**: who updates the asset next year.

## Data and tools

- **In Slate:** Ahrefs and Semrush in the Slate app list competitors' backlinks; group them by target URL to see which of their pages earn the most linking domains (their link magnets). Semrush keyword data shows demand for "<topic> statistics", "calculator", "template" and similar searches. Live AI search shows which sources ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini cite for statistics and how-to questions in your topic. Web research reads the current best versions. Brand Kit holds product, audience and competitors.
- **With the Slate MCP server:** `get_brand_context`; `keyword_research` with `view: "overview"` and `view: "related"` for demand on asset-type searches (`<topic> calculator`, `<topic> statistics`); `keyword_research` with `view: "organic_results"` to see what ranks for them; `competitor_research` with `view: "organic_keywords"` on a competitor's domain to spot tool, template and statistics pages among their top-traffic URLs; `web_research` with `action: "google_search"` and `action: "scrape"` to read the best existing versions, and `action: "llm_search"` to see which sources AI engines cite; `create_artifact` for the shortlist. Backlink lists aren't available through MCP yet; use the Slate app for link counts.
- **Without Slate:** web search for discovery and competition. For link counts, Ahrefs (Best by links) or Semrush (Indexed pages, sorted by referring domains) on competitor domains. Without backlink data, use citation evidence instead: search a well-known statistic in quotes and count which source the articles link to.

## Procedure

1. **Brief.** Product, audience, target pages, capacity, unique inputs. Confirm in one message.
2. **Find the link magnets.** For each competitor and 2–3 publishers in the niche, list the 10 pages with the most linking domains and note each one's format. With no backlink data, search asset-type queries for your topics and note which pages keep ranking and being cited. Write down the formats that recur: they show what this market links to.
3. **Collect the needs.** List 20 questions or tasks writers in your space hand readers off to: numbers they quote ("average cost of…"), tasks they explain ("how to calculate…"), documents readers need ("…template"). Sources: People also ask, AI answers, forum questions, your support tickets and sales calls if the user pastes them.
4. **Generate 10–15 candidates** across the formats in the table below. For each, write one line on what it is, who would link to it, and from what kind of page.
5. **Test each against the linkable properties.** It must be at least one of: the only place to get this, the best version, a time-saver writers can point to, authoritative (expert-made, transparent method), or the most current. Drop candidates that are none of these.
6. **Check the competition.** Find the best existing version of each surviving idea. Write what yours would do better: newer data, more depth, easier to use, a method shown, embeddable. If you can't name a clear improvement, drop it.
7. **Score** 1–5 on each factor and weight it:
   - **Link evidence** (30%): similar assets in this niche earned links.
   - **Defensibility** (20%): hard to copy within six months (your data, your experts).
   - **Effort** (20%): build and upkeep, lower is better.
   - **Product fit** (20%): a natural internal link to a target page; users of the asset are potential buyers.
   - **Search demand** (10%): people search for it directly (a bonus, not a requirement).
8. **Spec the top three**: concept; target linkers and 10 example sites or pages that linked to similar assets; page outline; data or content needed; build estimate; refresh cadence; internal links to target pages; launch and promotion plan; success measure (linking domains at 3, 6 and 12 months, set relative to what similar assets earned).

### Asset formats (for step 4)

| Format | Earns links when | Effort | Upkeep |
|---|---|---|---|
| Statistics page (curated, every number sourced) | Writers need citable numbers and current pages are stale | Low–medium | Quarterly |
| Original benchmark or study | You hold data nobody else has | High | Yearly |
| Calculator or estimator | A recurring decision involves numbers | Medium | Low |
| Generator | People need a first draft of something | Medium | Medium |
| Checker or grader | People want to evaluate their own work or site | High | Medium |
| Template, checklist or example library | A repeated task has a standard shape | Low | Low |
| Glossary | The category has jargon newcomers look up | Medium | Low |
| Framework or maturity model | A named way of thinking writers can reference | Low–medium | Low |
| Index or ranking | You can rank others neutrally and show the method | Medium–high | Yearly |
| Interactive map or visual | The data has a place or time story | High | Medium |
| Curated directory | The space is fragmented and hard to survey | Medium | Ongoing |

## Output

```markdown
## Linkable assets: <site>, <date>
Target pages: <…>. Capacity: <…>. Evidence source: <backlink data via … / search and citation evidence>.

### What earns links here
| Page (competitor or publisher) | Format | Linking domains (source, date) or citation evidence |

### Candidates
| Idea | Format | Who links (page type) | Linkable property | Best existing version | Our edge | Evidence | Defensibility | Effort | Fit | Demand | Score |

### Top 3 specs
#### 1. <idea>
Concept · Target linkers (10 examples) · Outline · Data needed · Build estimate · Refresh cadence · Internal links · Launch plan · Success measure

### Dropped (and why)
- <idea>: <reason>
```

## Quality checks

- Every "earns links" claim cites link counts with a source and date, or concrete citation evidence; none are guessed.
- Every candidate names a real linker type and the page it would link from.
- Every top-three idea names the best existing version and a specific improvement.
- Every top-three idea links internally to at least one target page.
- Upkeep has an owner and a cadence.

## Common mistakes

- **Ideas without linkers.** "An ultimate guide" with no named audience of writers earns nothing.
- **Copying the format, not the edge.** A twelfth "marketing statistics" page with the same recycled numbers won't displace the first eleven.
- **Off-topic link bait.** A viral asset unrelated to what you sell earns links that don't help the pages you need to rank.
- **Gating the asset.** Writers don't link to a form; keep the core value open.
- **Launching without promotion.** An asset nobody hears about earns no links; the promotion list is part of the spec.
- **No refresh plan.** Statistics and benchmarks lose links once they look dated.

## Related skills

- `free-tool-strategy`: plan and scope one chosen tool.
- `digital-pr-data-story`: design a study journalists cite.
- `broken-link-building`: assets that replace dead pages others link to.
- `offpage-authority`: where assets fit in the overall link plan.
- `lead-magnet-builder`: gated assets for lead capture.
- `glossary-pages`: a glossary at scale.
