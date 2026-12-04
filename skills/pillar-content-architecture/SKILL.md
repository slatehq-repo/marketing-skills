---
name: pillar-content-architecture
description: "Designs a pillar-and-cluster hub for one topic: tests whether the topic deserves a pillar, sources 10–12 cluster pieces from search demand, competitors' outlines and customer questions, specifies every internal link and anchor, and outlines the pillar page with its summary, answer paragraphs and FAQ, delivered as a cluster map and an architecture plan. Use when someone asks for a pillar page, a content hub, hub and spoke, topical authority on a topic, why good posts on a topic don't rank, or how to turn scattered posts into a hub. Needs keyword volume and results-page data: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs keyword volume, difficulty and the top results for each keyword. Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server. Web search alone can read results pages and outlines but can't measure demand."
metadata:
  title: "Pillar content architecture"
  category: "Content strategy"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "keyword_research, competitor_research, web_research, query_pages, create_artifact (Slate MCP); Semrush, Ahrefs, Web research and Pages and site analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/pillar-content-architecture"
  author: "Slate"
  version: "1.0.0"
---

# Pillar content architecture

Designs a content hub that earns topical authority: which topic gets a pillar page, which facets get their own cluster pieces, how every piece links to the others and what the pillar page contains. The deliverable is a cluster map the team writes and audits against, plus a pillar outline, so the hub is built as a structure rather than accumulated one post at a time. Search engines and AI answer engines both read the link graph: twelve linked pieces on one topic signal depth, twelve unlinked posts signal scattered coverage.

> **Needs live data.** Keyword volume, difficulty and the pages that rank for each facet don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server.

## When to use

- "Plan a pillar page on …", "build a content hub", "hub and spoke for …", "we want to own this topic", "topic cluster for …", "our posts on X are good but nothing ranks", "turn these 15 posts into a hub".
- Deciding whether a topic deserves a pillar, a single long guide or a cluster piece under a broader pillar.
- Not for grouping a large keyword list into pages across the whole site: use `topic-cluster-map`.
- Not for the site's URL structure and navigation: use `site-architecture-planner`.
- Not for fixing internal links across existing pages in general: use `internal-linking-optimizer`.
- Not for writing the pillar or cluster pieces: use `content-brief`, then `long-form-content` or `seo-article-writer`.

## What you need

Required:
- **The candidate topic** (or two or three to choose between) and **the site** the hub will live on.
- **Market**: country and language. Default to the main customer market and say so.

Ask for, or assume and state:
- **Existing pieces on the topic**: URLs. Refactoring them into a hub beats starting over.
- **Customer questions** on the topic from sales calls, support tickets or onboarding. If none are given, mark that source as missing; don't invent questions.
- **Owner**: the named person who will maintain the hub for years. "The marketing team" is not an owner.
- **Capacity**: pieces a month the team can produce for this hub.

## Data and tools

- **In Slate:** Semrush and Ahrefs give volume, difficulty, keyword and question ideas, the pages that rank for each term and each ranking domain's authority (Ahrefs domain rating and backlinks are in the app only). Web research reads the top-ranking pages so their outlines can be mined. Pages and site analytics show which of your existing pages on the topic already get clicks.
- **With the Slate MCP server:** `keyword_research` with `view: "overview"` for volume and difficulty of the pillar term and each facet; `view: "related"` with `keyword_type: "related"` or `"questions"` and a `limit` for facet ideas; `view: "organic_results"` for who ranks now. `competitor_research` with `view: "overview"` on each ranking domain gives Semrush authority and traffic to judge feasibility, and `view: "organic_keywords"` on your own domain shows which facets you already rank for. `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` such as "List every H2 and H3 heading in order" mines a competitor's outline; `action: "google_search"` reads the live results page. `query_pages` with `view: "list"` and `search` set to the topic word lists your existing pages with clicks. `create_artifact` stores the plan. Each Semrush-backed call uses workspace credits: pull overview data in batches and don't re-pull a keyword.
- **Without Slate:** Semrush or Ahrefs through their API or MCP server for every number; the agent's web fetch for outlines. With web search alone you can mine outlines and questions but not volume or difficulty: label demand "not measured" and don't commit to a pillar on that basis.

## Procedure

1. **Confirm the scope.** Topic, site, market, existing URLs, owner. Ask for what's missing in one message.
2. **Test the topic against five criteria.** All five must hold; one hard failure stops the pillar.
   - **Demand**: combined monthly volume across the likely cluster of roughly 1,000 or more usually justifies a pillar; under about 500, make it a cluster piece under a broader pillar. High-value niches justify pillars at lower volume because each visit is worth more.
   - **Facets**: you can list 8–15 genuinely distinct facets. Twelve variants of "what is X" is one facet.
   - **Commercial path**: you can trace a reader from the pillar to something the business sells in one or two steps.
   - **Feasibility**: compare the authority of the domains in the top 10 with yours. If every result comes from domains far stronger than yours, pivot to a narrower variant ("X for [segment]") where the incumbents are beatable.
   - **Commitment**: a named owner and an annual refresh. A pillar nobody maintains ranks for a year and then decays.
   If a criterion fails, say which one and propose the pivot instead of pushing the pillar.
3. **Source facets from at least three methods.** Keyword expansion (each facet needs its own search intent; variants that share the pillar's intent become sections of the pillar, not clusters). Question mining (question keywords and the questions the results page shows). Competitor outlines (scrape the top 3–5 pages and group their headings: sections that appear in 3 or more are facets the topic requires; sections only one competitor has are differentiation candidates). Customer questions (questions customers ask that no competitor answers are your strongest facets).
4. **Shape the cluster.** 10–12 pieces is the target (8–15 the range). Tag each by angle: definition, how-to, comparison, examples, mistakes, costs, alternatives, best-of, use cases, segment variants, advanced. Twelve pieces need at least six distinct angles. List 3–5 target keywords per piece; if two pieces share more than 30% of them, merge them. Existing pages that cover a facet become refactors (add the links), not new pieces.
5. **Specify the link graph** using the rules in `references/hub-design.md`: the pillar links to every cluster piece once, in the section that maps to it; every cluster piece links up to the pillar twice (in its first 200 words and in its closing); 0–3 sideways links where the reader needs them; varied, descriptive anchors.
6. **Plan the URLs.** The pillar at its own topic path, cluster pieces beneath it, short slugs without dates. For an existing hub under a generic blog path, move it only when the hub's value justifies the redirects and the temporary dip.
7. **Outline the pillar page.** Scope line with author and last-updated date; a 150–250 word summary right after it that stands on its own (the passage AI engines quote most); a table of contents; 12–20 H2 sections, each opening with a 40–60 word direct answer, then development and the link to its cluster piece; 3–5 concrete use cases; an FAQ built from real customer questions; a closing that routes readers to cluster pieces by need. Calibrate length to the top three results, not to a word quota.
8. **Sequence and assign.** Default: pillar first, then 1–2 cluster pieces a week. Alternatives: pillar plus the first five clusters together (stronger launch, higher upfront cost), or three clusters first to test the topic for 8–12 weeks. Name the owner, set the annual refresh, then check the plan against the failure patterns in the reference.

## Output

An architecture plan (artifact or document) and the cluster map (CSV or sheet).

```markdown
## Pillar architecture: <topic>, <site>, <market>, <date>
Data: <Semrush/Ahrefs/Slate>, pulled <date>. Owner: <name>. Refresh: <month each year>.

### Topic case
| Criterion | Evidence | Pass / pivot |

### Cluster map
| Role (pillar / cluster / refactor) | Working title | Primary keyword | Volume | KD | Intent | Angle | URL slug | Links up | Links down | Sideways | Anchors | Wave | Status |

### Link rules
### Pillar outline
Summary spec, H2 list with answer-paragraph spec and cluster link per section, use cases, FAQ, closing routes.
### Sequencing
Wave 1: … Wave 2: … Wave 3: …
```

## Quality checks

- The topic passes all five criteria, or the plan names the failed one and the pivot.
- Every volume and difficulty figure names its source and pull date; nothing is estimated.
- 10–12 cluster rows (8–15 at most), at least six angles, no pair over 30% keyword overlap.
- Every cluster row lists its two links up to the pillar and the anchor text for each.
- Existing pages on the topic appear as refactors, not duplicated as new pieces.
- The pillar outline has the summary block, an answer paragraph under every H2 and an FAQ from real questions, or says which source of questions is missing.
- An owner and a refresh month are named.

## Common mistakes

- **Calling a long article a pillar.** Length doesn't make a pillar; the cluster linking up to it does.
- **Launching the pillar and never building the cluster.** A half-built hub signals nothing. Commit to the waves or don't start.
- **Twelve ways of saying "what is X".** Facets need different angles and different intents.
- **Links only one way.** A pillar that links down but receives no links from its clusters is just a long page.
- **Fighting giants on the head term.** A narrower variant you can win beats position 40 on the broad one.

## Related skills

- `topic-cluster-map`: cluster a full keyword list across the site before picking which topics get pillars.
- `keyword-research`: find and size the topics worth a hub.
- `content-brief`: brief each cluster piece from the map.
- `long-form-content`: write the pillar page.
- `internal-linking-optimizer`: audit and repair the hub's links after launch.
- `content-strategy`: decide which three to five pillars the program owns.
- `aeo-page-optimizer`: tighten the pillar's summary and answer paragraphs for AI citation.
