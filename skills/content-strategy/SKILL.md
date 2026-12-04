---
name: content-strategy
description: "Builds a content strategy a team can run: editorial positioning, three to five pillars that each pass an audience-need, credibility and winnability test, a small set of formats, a cadence sized to real capacity, a production workflow, business metrics and the first six weeks of a calendar. Use when someone asks for a content strategy, a content plan, an editorial strategy, content pillars, what the blog should cover, how often to publish, or wants to start or relaunch a content program."
license: MIT
compatibility: "Any AI agent. Web search helps to read competitors' content. Keyword volume and ranking data (Semrush or Ahrefs) is optional: it turns pillar demand from judged to measured."
metadata:
  title: "Content strategy"
  category: "Content strategy"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, competitor_research, keyword_research, web_research, query_pages, create_artifact (Slate MCP); Brand Kit, Semrush, Ahrefs, Web research, Pages and site analytics and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/content-strategy"
  author: "Slate"
  version: "1.0.0"
---

# Content strategy

Decides what a content program publishes, for whom, why the brand can win there and how much the team can ship, then turns those choices into a calendar the team works from next week. The deliverable is a strategy document and a seeded calendar, not a list of blog ideas: every pillar is backed by audience need, brand credibility and a realistic chance to win, and the cadence comes from the hours the team actually has. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Build our content strategy", "what should our blog be about", "content pillars", "editorial strategy", "content plan for next quarter", "how often should we publish", "we're relaunching the blog".
- A team about to produce content with no plan, or one that publishes steadily and sees nothing compound.
- Not for a single piece: use `content-brief`.
- Not for a dated calendar when the strategy already exists: use `editorial-calendar-builder`.
- Not for structuring one topic into a hub: use `pillar-content-architecture`.
- Not for deciding what to do with existing pages: use `content-audit`.

## What you need

Required:
- **What the business sells and to whom**, in two sentences.
- **The goal content serves**: pipeline (demos, signups, sales), authority in a category, adoption and retention, or audience growth. One primary goal, a second at most.
- **Capacity**: who writes, edits and approves, hours a week each, and any freelance budget. If unknown, plan for one writer at about 8 hours a week and say so.

Ask for, or assume and state:
- **Content competitors**: 3–5 sites that show up where your buyers look. If missing, take the sites that recur in the results for 3–5 core searches.
- **What exists today**: how many pieces, which few perform, which channels already run (newsletter, LinkedIn, podcast).
- **Experts**: who inside the company knows the subject and how many hours a month they can give.
- **Constraints**: regulated claims, legal review, languages, brand rules.
- **Horizon**: default two quarters, reviewed quarterly.

## Data and tools

- **In Slate:** Brand Kit gives positioning, ICP, products, competitors and voice, so start there and ask only for the goal and capacity. Semrush and Ahrefs show what the site already ranks for, which topics competitors own and the demand behind candidate sub-topics. Web research reads competitors' blogs and resource sections. Pages and site analytics show which existing pages bring traffic and GA4 key events. Artifacts keeps the strategy document.
- **With the Slate MCP server:** `get_brand_context` for the brand. `competitor_research` with `view: "organic_keywords"` on your domain and 2–3 competitor domains for what each already ranks for, and `view: "overview"` for their authority and traffic. `keyword_research` with `view: "overview"` for a pillar's head terms and `view: "related"` with `keyword_type: "questions"` for sub-topics. `web_research` with `action: "sitemap"` and `include_string: "/blog"` lists what a competitor publishes. `query_pages` with `view: "list"` gives your own pages' clicks and key events. `create_artifact` with `title` and `content_text` stores the document. Semrush-backed calls use workspace credits, so check demand for pillar candidates, not for every idea.
- **Without Slate:** ask for the brand context or a product marketing context file, use web search to read competitors' content, and connect Semrush or Ahrefs for demand. Without keyword data, judge demand from results pages, customer questions and community threads, and mark each sub-topic's demand "not measured".

## Procedure

1. **Ground the brief.** Write five lines: what is sold, who buys, the primary goal, capacity in hours a week, the horizon. Confirm anything you inferred in one message that also carries every other question.
2. **Map where you stand.** Group what the site already ranks for or gets traffic from into 5–10 themes. For 3 competitors, list the themes their content owns (pages that rank, recurring series, flagship reports). Note themes where no credible source answers buyers' questions well.
3. **Write the editorial positioning.** Mission (one sentence); audience (the primary segment, plus who the content is not for); promise (what readers get here and nowhere else); and the distinction sentence: "We help [audience] [reach an outcome] by publishing [content type] that [unique angle], unlike [common alternatives] that [shortcoming]." If a named competitor could sign the sentence, it isn't finished. If the brand's own positioning is undefined, stop there and deliver the skeleton with positioning as the blocking question; don't invent one.
4. **Choose 3–5 pillars.** Candidates come from four directions: problems the product solves, what the audience must learn to succeed, themes with search or community demand, and gaps in competitors' coverage. Keep a candidate only if it stands on three legs, each with evidence: **audience need** (questions, searches, threads), **credibility** (product data, experts, customers, track record) and **winnability** (results pages you can compete on at your current authority). Fewer than 3 pillars is fragile; more than 5 and nobody remembers what you stand for. Search demand filters pillars; it doesn't choose them.
5. **Fill each pillar.** A one-sentence theme, 5–15 sub-topics with demand measured or marked "not measured", 1–2 cornerstone pieces (the definitive resource the pillar is known for) and the supporting formats.
6. **Pick 3–5 formats** the program returns to, matched to how the audience consumes (reads, watches, listens), to the pillars and to capacity. Give each a length range and its job: rank, get shared, convert, or help customers succeed.
7. **Size the cadence from capacity.** Throughput = writer hours a week ÷ hours per piece (example planning figures: 6–10 hours for a standard article, 20–40 for a cornerstone guide or original research). Plan to 70% of that number; the rest absorbs reviews, sick days and launches. Split slots roughly 70% planned pillar work, 20% flexible for timely topics, 10% updates to existing pages. When the requested cadence exceeds capacity, say so with the arithmetic.
8. **Set governance.** The workflow (idea, brief, draft, edit, review, publish, measure, update or retire) with an owner and a time per stage; the quality bar every piece meets; when to update (statistics older than 12 months, rankings sliding, product changes) and when to retire.
9. **Define measurement in business terms.** One primary metric tied to the goal (for example, signups from sessions that start on a content page), two or three secondary signals, targets where history allows, and the review rhythm: weekly calendar status, monthly performance, quarterly strategy review.
10. **Seed the calendar and close.** Fill the first 4–6 weeks, one row per piece, with the columns in `references/strategy-document.md`. Assemble the document on the skeleton in the same file and end with the open questions that block full operation (unnamed owners, unconfirmed budget).

## Output

A strategy document (artifact or file) on the skeleton in `references/strategy-document.md`, plus the seeded calendar as a table or CSV.

```markdown
## Content strategy: <brand>, <date>. Next review: <date>
### Positioning
Mission: … Audience: … Not for: … Promise: …
Distinction: "We help … by publishing … that …, unlike … that …"
### Pillars
| Pillar | Need (evidence) | Credibility (evidence) | Winnability (evidence) | Sub-topics (demand) | Cornerstone |
### Formats and cadence
| Format | Length | Job | Per month |
Capacity: <hours a week> → <pieces a month at 70%>. Split: 70 planned / 20 flex / 10 updates.
### Workflow and owners
### Measurement
Primary: … Target: … Reviews: weekly status, monthly performance, quarterly strategy.
### First six weeks
| Week | Working title | Pillar | Format | Stage | Owner | Publish date |
### Open questions
```

## Quality checks

- The distinction sentence is specific enough that a named competitor couldn't sign it.
- Each pillar's three legs cite evidence gathered in this session or are labelled as assumptions.
- No search volume, ranking or traffic figure appears without its source and pull date; unmeasured demand says "not measured".
- The cadence is at or below 70% of computed throughput, with the arithmetic shown.
- The primary metric is a business outcome with a target or a baseline date.
- Every calendar row has a pillar, a format, an owner and a date.

## Common mistakes

- **Pillars that are keywords.** A pillar is a territory the brand can be credible in, not a high-volume term.
- **Too many pillars.** Seven themes with two posts each build nothing. Cut to the three to five you can sustain.
- **Cadence from ambition.** Three posts a week from one part-time writer collapses within a month. Build from hours.
- **Copying the competitor's blog.** Their topics show the territory, not your angle; the distinction sentence decides the angle.
- **No flex or update slots.** A fully planned calendar leaves no room for news, launches or fixing pages that decay.
- **Measuring traffic only.** A strategy that can't say what success looks like can't be reviewed or defended.

## Related skills

- `editorial-calendar-builder`: turn the strategy into a dated calendar with owners in a Sheet.
- `pillar-content-architecture`: design the hub for one pillar.
- `funnel-content-map`: check coverage by persona and buying stage.
- `keyword-research`: measured demand for pillar sub-topics.
- `content-audit`: decide what to keep, update or cut before adding more.
- `thought-leadership-angles`: the points of view that make pillars distinct.
- `content-distribution`: how each piece reaches its audience.
