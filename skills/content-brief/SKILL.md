---
name: content-brief
description: "Writes a writer-ready content brief for one article: the target query and supporting keywords, search intent and format read from the live results page, the reader, one committed angle, an outline with word budgets and answer-first sections, entities to cover with placement, internal and external links, claim boundaries, FAQ questions and metadata, plus a short research record showing where every value came from. Use when someone asks for a content brief, an SEO brief, an article outline before drafting, to brief a writer or an AI writer, or says their briefs keep producing generic drafts."
license: MIT
compatibility: "Any AI agent with web search and the ability to read web pages. Keyword volume and difficulty (Semrush or Ahrefs) are optional; without them the brief says volume is not available."
metadata:
  title: "Content brief"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, keyword_research, web_research, query_pages, create_artifact (Slate MCP); Brand Kit, Semrush, Web research, Live AI search, Pages and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/content-brief"
  author: "Slate"
  version: "1.0.0"
---

# Content brief

Turns a keyword or topic into a one-to-two-page brief that a writer, human or AI, can absorb in five minutes and draft from for a day. The format, length and outline come from the pages that rank now rather than from habit, the angle is one sentence the ranking pages don't already say, and every link, source and product claim is checked before it reaches the writer. A short research record follows, so an editor can see where each value came from. In [Slate](https://slatehq.com) it also reads your Brand Kit and pulls keyword data from Semrush, so you don't have to paste your positioning or export volumes.

## When to use

- "Write a content brief for …", "brief the writer", "outline this post before we draft it", "SEO brief", "brief our AI writer", "briefs for these ten keywords".
- Briefs keep producing generic, off-intent or wrong-length drafts, or an existing page needs a rework brief.
- Not for choosing which topics to cover this quarter: use `topic-cluster-map` or `content-strategy`.
- Not for writing the article: use `seo-article-writer`, which takes this brief as its input.
- Not for a deep read of one results page on its own: use `serp-landscape-analysis`.
- Not for whitepapers, research reports or case studies: use `long-form-content`.

## What you need

Required:
- **The target keyword or topic.** A URL or working title also works; derive the keyword from it and say so.
- **The site** the article will live on.

Ask for, or derive and label as derived:
- **Market**: country and language. Default: the site's main country and language.
- **Reader**: a role and a level ("in-house SEO lead at a 50-person SaaS company", not "marketers"). Default: the ideal customer from brand context, narrowed by who the ranking pages write for.
- **Content type and funnel stage**: from the results page (step 3) unless supplied.
- **Length**: if supplied, keep it and show the measured benchmark beside it.
- **CTA and destination, competitors, pages that must be linked, topics to avoid, restricted claims.**

Ask everything in one message before research. Block only on a question whose answer would change the whole brief; otherwise derive and label.

## Data and tools

- **In Slate:** Brand Kit gives the audience, voice, products, competitors and CTAs. Semrush gives volume, difficulty, related and question keywords and the top organic results for the market. Web research reads each ranking page and lists your sitemap. Live AI search shows how ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini answer the main question and which sources they cite. Pages shows whether one of your pages already gets Search Console impressions on the topic. Artifacts keeps the brief for the writer.
- **With the Slate MCP server:** `get_brand_context`; `keyword_research` with `view: "overview"` (volume, difficulty), `view: "related"` with `keyword_type: "questions"` or `"related"`, and `view: "organic_results"`, each with `database` set to the market; `web_research` with `action: "scrape"` for each ranking page and `action: "sitemap"` (`sitemap_url`, `include_string`) for your own URLs; `web_research` with `action: "llm_search"` (`query`, `platforms`) for live AI answers; `query_pages` with `view: "list"` and `search` for existing pages on the topic; `create_artifact` to save the brief.
- **Without Slate:** the agent's web search for the results page, People Also Ask and related searches; web fetch for the ranking pages and your sitemap; a Semrush or Ahrefs export for volume and difficulty if you have one. Without keyword data, write "volume not available" in the brief. Never estimate a volume.

## Procedure

1. **Check what the site already has.** Search the sitemap and the site for the keyword and two variants, and read the title, H1 and opening of every match (a related-looking URL proves nothing). Choose a route and record the evidence: new page, improve <URL>, merge, or don't write.
2. **Validate the keyword.** Pull volume and difficulty when available. Pull 15–25 related and question keywords and keep the 5–12 that share the primary's intent: they show largely the same results (3 or more shared URLs in the top 10) or the same page type. Stop and propose a narrower variant when the query is navigational for another brand, has no plausible buyer, or is held by sites far stronger than this one (name them). Missing metrics are "not available", never zero.
3. **Read the results page.** Classify each of the top 8–10 results as direct competitor (sells in your category), relevant reference (same reader) or out of scope (another reader, forums, dictionaries, aggregators), and tag its page type: guide, list, comparison, tool, product page, video. When the wording suggests one intent and the results show another format, follow the results. Note the AI Overview, People Also Ask and other features. Fewer than two competitors or references means the query may belong to another kind of content.
4. **Read the pages that matter.** Read 3–5 competitor and reference pages in full and record main-content word count, H2s, tables, FAQ, date, original data, and what each gets wrong or skips. A page that fails to load or comes back cut off is excluded and listed, never counted as zero words.
5. **Tier the entities.** List the named tools, methods, standards, metrics and people across those pages: covered by most is required, by some is standard, by one or two is a gap entity and a chance to stand out. Give each required and gap entity a placement and a depth, not only a name. Rules and a worked example: `references/research-rules.md`.
6. **Set the length.** Average the included pages once and record the formula. The target covers the table-stakes sections plus the angle; above the top of the range needs a reason, and shorter is right when the intent is served. A supplied length wins, with the benchmark beside it.
7. **Check AI answers.** Run the main question and one conversational version through the AI engines you can reach; note what they say, cite and miss. These are signals for the angle and the FAQ, never sources of fact.
8. **Commit to one angle.** One sentence: what this piece says, shows or proves that the ranking pages don't, drawn from a gap entity, first-party data, the brand's point of view or an evidenced disagreement with the consensus. "More comprehensive" is not an angle. If none exists, say so and name the input that would create one (customer data, an expert interview, a test).
9. **Build the outline.** H2s in the order the reader's questions arrive: the direct answer first, the angle where it earns attention, the product only where it solves that section's problem. Each H2 gets what to cover, the evidence, the format, a word budget, and a 40–60 word answer-first paragraph under question headings. Budgets add up to the target; a section has no H3s or at least two.
10. **Plan links and sources.** 3–6 internal links to confirmed URLs, each with a 2–6 word anchor, section and reason; 1–3 existing pages that should link to the new one; 3–5 external sources, primary where possible, each tied to one claim. A direct competitor is never a source.
11. **Set the claim boundaries.** What the piece may say about the product (confirmed on its pages or in brand context), what it must not say, and what needs confirming, with the person to ask.
12. **Finish the fields.** Five FAQ questions, each Observed (exact wording seen somewhere, named) or Derived. Metadata with character counts: title up to 60, meta description up to 155, H1, slug, schema type. Writer notes: voice, words to avoid, the CTA, and success measures for 30, 60 and 90 days.
13. **Audit and hand off.** Run the failure list in `references/brief-template.md`, cut any field that wouldn't change what the writer does, and ask the writer to restate the reader, format, length and success measures before drafting.

For a batch, share the brand context but keep each topic's research and numbers separate; list unfinished topics rather than thinning the research.

## Output

Part 1 is the brief (one to two pages). Part 2 is the research record and is never longer than Part 1. Field-by-field guidance: `references/brief-template.md`.

```markdown
# Content brief: <working title>
Route: <new | improve <URL> | merge> · Market: <country, language> · Researched: <date>

## 1. At a glance
Primary keyword · volume and KD (<source>, <date> or "not available") · supporting keywords
Content type · funnel stage · reader · target length (benchmark <avg>, range <min–max>) · angle

## 2. Angle and scope        what this piece owns; what it leaves to other pages
## 3. Outline                H2 | what to cover | evidence | format | words
## 4. Entities               required / standard / gap, each with placement and depth
## 5. FAQ                    5 questions, each Observed or Derived
## 6. Internal links         anchor | URL | section | reason; pages to update after publish
## 7. External sources       source | URL | the claim it supports
## 8. Metadata               title (n chars) · meta (n chars) · H1 · slug · schema type
## 9. Claim boundaries       confirmed | must not say | needs confirming (owner)
## 10. Writer notes          voice · avoid · CTA · success measures at 30/60/90 days

# Part 2: Research record
Inputs (supplied or derived, with evidence) · existing-page check · results table
(position, URL, page type, class, included or excluded and why) · length calculation ·
keyword list with source and date · AI answer notes · failed reads and missing data
```

## Quality checks

- The format matches the dominant format on the results page, or the deviation is explained.
- One angle, in one sentence, and it isn't "more comprehensive".
- Every number has a source and a date; missing metrics say "not available"; length comes from included pages only.
- Every internal URL was confirmed live; every external source was opened and supports its claim.
- Each required and gap entity has a placement and a depth; product statements sit inside the claim boundaries.
- Title 60 characters or fewer, meta description 155 or fewer, with counts shown; Part 2 is shorter than Part 1.

## Common mistakes

- **Copying the top result's outline.** The results set the format and the table stakes; the outline follows the reader's questions and the angle.
- **A word count from habit.** Briefing 2,500 words for a results page of 900-word answers wastes the writer's day and the reader's time.
- **Mention lists instead of placement.** A writer told "cover attribution windows" mentions them once in passing. Say where and how deep.
- **Skipping the site check.** Briefing a topic you already have a page for creates two pages that compete for one query.
- **Unlabelled guesses.** A derived FAQ question passed off as observed, or a volume from memory, makes the brief look stronger than its evidence.

## Related skills

- `keyword-research`: choose the keyword before briefing it.
- `serp-landscape-analysis`: read one results page in depth when the format is unclear.
- `seo-article-writer`: draft the article from this brief.
- `how-to-guide-writer`: when the brief turns out to be a step-by-step tutorial.
- `long-form-content`: whitepapers, reports and flagship guides.
- `keyword-cannibalization-check`: when the site check finds several pages on the topic.
- `content-gap-vs-top-results`: when the route is "improve an existing page".
