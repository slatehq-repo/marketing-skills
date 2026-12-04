---
name: seo-article-writer
description: "Writes a new SEO article from a keyword, topic or approved brief and delivers a publish-ready Markdown package: research of the live results page and AI answers, an outline approved before drafting, a draft written in parts and edited in a separate pass, every statistic sourced, internal links verified, a fact check, a final humanizer pass and measured checks (title and meta length, one H1, links live, no copied passages). Use when someone asks to write a blog post, SEO article, guide, listicle, what-is article, comparison or alternatives page for a keyword, or to turn a content brief into a draft."
license: MIT
compatibility: "Any AI agent with web search and the ability to read web pages. Keyword data (Semrush or Ahrefs) and the brand's voice rules improve the result; without them the package says what was missing."
metadata:
  title: "SEO article writer"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, keyword_research, web_research, query_pages, screenshot_page, create_artifact (Slate MCP); Brand Kit, Semrush, Web research, Live AI search, Pages, Screenshot and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/seo-article-writer"
  author: "Slate"
  version: "1.0.0"
---

# SEO article writer

Writes one new search article from a keyword or an approved brief and hands back a package an editor can approve: the article in Markdown, the metadata, a link map, the source behind every number, open flags and a QA record. Research comes before structure, the outline is approved before drafting starts, and drafting and editing are separate passes, so the piece answers the query in its first lines, carries one angle the ranking pages lack, and never states a figure it can't source. In [Slate](https://slatehq.com) it also reads your Brand Kit for voice, products and CTAs and pulls keyword data from Semrush, so the draft starts from your positioning and real search demand.

## When to use

- "Write a blog post about …", "SEO article for <keyword>", "turn this brief into a draft", "write a listicle / what-is article / X vs Y page / alternatives page".
- A brief exists and the team wants a draft that will survive editorial review the first time.
- Not for the brief alone: use `content-brief`.
- Not for updating a page that already exists: use `content-refresh`.
- Not for whitepapers, research reports or case studies: use `long-form-content`.
- Not for tutorials that walk through a product's screens: use `how-to-guide-writer`.
- Not for the pre-publish review of someone else's draft: use `editorial-qa`.

## What you need

Required:
- **The keyword or topic**, or an approved brief (which then owns the structure, angle and length).
- **The site** the article will live on.

Ask for, or derive and label:
- **Market, reader, format and length**: from the brief, or from research (step 3).
- **Product facts and limits**: what the product does today, what must not be claimed, and how many product mentions are acceptable (default: one or two outside a dedicated section).
- **First-party material**: data, customer stories with permission, expert quotes, screenshots. The draft is stronger with even one; without them it says so rather than inventing.
- **CTA text and destination, author and reviewer** (placeholders `[AUTHOR]` and `[REVIEWER]` when missing), **words to avoid**.

Ask in one message before research. A missing topic is the only reason to stop; everything else is derived and labelled.

## Data and tools

- **In Slate:** Brand Kit gives voice, products, audience, competitors and CTAs. Semrush gives volume, difficulty, related and question keywords and the top results for the market. Web research reads ranking pages, your sitemap and the sources behind statistics. Live AI search shows how ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini answer the main question and what they cite. Pages shows whether an existing page of yours already gets Search Console impressions for the keyword. Screenshot captures tool homepages for a "best tools" list. Artifacts holds the package.
- **With the Slate MCP server:** `get_brand_context`; `keyword_research` with `view: "overview"`, `view: "related"` (`keyword_type: "questions"`) and `view: "organic_results"`, `database` set to the market; `web_research` with `action: "scrape"` for pages, `action: "sitemap"` for your URLs, `action: "google_search"` (`query`, `locale`) for the results page and `action: "llm_search"` (`query`, `platforms`) for AI answers; `query_pages` with `view: "list"` and `search` for cannibalisation; `screenshot_page` with `screenshot_type: "aboveTheFold"`; `create_artifact` to save the package.
- **Without Slate:** the agent's web search and fetch for results, pages, sources and the sitemap; a Semrush or Ahrefs export for volumes; the brand's voice guide pasted in. Without keyword data, write "volume not available"; without a sitemap, use a site search and say so.

## Procedure

1. **Resolve inputs and check for overlap.** Read the brand context and the brief if there is one. Search the site for the keyword and two variants and read any matching page's title, H1 and opening. If a page already targets the same intent, stop and offer three routes: a distinct angle, refresh that page, or merge.
2. **Choose the format.** In this order: the type the user named, the brief, the keyword pattern, the dominant page type in the results. When the keyword and the results disagree, follow the results for the same reader and say why. Formats, flows and checks: `references/format-modules.md`.
3. **Research before structure.** Skip what an approved brief already settled. Read the top 5–8 relevant results (headings, main-content words, tables, FAQ, dates, original data). Collect People Also Ask and question keywords. Run the main question through the AI engines you can reach. Read forum and review snippets for the words buyers use and the objections they raise; never quote or name individual users. Build a stats bank of 2–4 figures from primary sources, each with URL, publisher and date. List owned pages to link from the sitemap. Write the observations down (table-stakes headings, gaps, the reader's one-sentence job, the angle) before choosing a single heading.
4. **Outline, then wait.** Deliver title, H1, meta description, slug, the TL;DR plan, and each H2 with its purpose, points, evidence, format, word budget, links, CTA placement and any visual. Add the link map, the CTA plan and every input you derived, with the reason. Wait for approval. A user who says "just write it" with an approved brief has passed the gate; note it.
5. **Draft in parts.** Split at H2 boundaries into two to four parts. Draft each with the full outline, the research notes and the finished earlier parts in view, so the voice holds and nothing repeats. Answer the query in the first two or three sentences. Put a 40–60 word self-contained answer under every question heading. Keep sentences to 25 words or fewer and paragraphs to two to four sentences. Bring the product in only where it solves the problem the section describes. Writing, linking and on-page rules: `references/house-rules.md`.
6. **Flag instead of inventing.** `[VERIFY: claim]` for anything not yet sourced, `[NEEDS INPUT: what, from whom]` for missing first-party facts, `[BRIEF DEVIATION: reason]`, `[CANNIBALISATION RISK: URL]`, and `[VISUAL: type | what it shows | alt text]` for planned images. No edit removes a flag; only the person who resolves it does.
7. **Edit in a separate pass.** Re-read each part cold. Cut padding, repeated points and any paragraph that would fit a different company's blog. Make every heading's first sentence answer the heading. Place internal links at the first natural mention, about one per 200–300 words, with 2–6 word descriptive anchors, never in headings. Write the TL;DR last (4–6 bullets) and put it first. End with a specific next step, then the FAQ, whose answers don't repeat the body.
8. **Fact-check.** Re-open the source behind every figure and confirm the number, year, unit and population. Check product statements against the product's own pages. Record counts: verified, flagged, removed. For a claim-heavy piece, run `fact-checker` on the whole draft.
9. **Humanize, then measure.** Run `humanizer` on the prose (not on quotes, tables or code). Then run the measured checks in `references/house-rules.md`: one H1, no skipped heading levels, title 60 characters or fewer, meta 155 or fewer, keyword placement, sentence length, banned words, dashes, links returning 200, product mention count, and no run of eight or more words copied from any page you read. Record each as pass, fail or not run; "not run" never counts as pass.
10. **Package and label.** Assemble the package below. Label it "ready for editorial review" only when every measured check passed and no flag blocks publication; otherwise "draft: <what's missing>". Changes to one section after review rerun that section with full context and then the whole-article checks; a new angle or structure goes back to step 4.

## Output

One Markdown file: the article, then a separator, then the record an editor needs.

```markdown
---
title: <60 chars or fewer>        meta: <155 or fewer>        slug: <slug>
author: [AUTHOR]    reviewer: [REVIEWER]    updated: <date>
---
# <H1>
**TL;DR**
- <4–6 bullets>
<intro: the answer in the first 2–3 sentences>
## <H2 …>
…
## Frequently asked questions
### <question>
<self-contained answer>

---- END OF ARTICLE ----
1. Inputs and assumptions   provided / derived (reason) / default
2. Link map                 section | anchor | URL | status
3. Visual briefs            section | type | what it shows | source or "to create" | alt text
4. CTA plan                 section | text | destination
5. Open flags               flag | location | owner
6. Sources                  claim | source | URL | date
7. QA                       each check: pass / fail / not run, with location; fact-check counts
8. Measurement              primary + 3–5 secondary keywords, AI prompts to watch, checks at 30/60/90 days
```

## Quality checks

- The outline was approved, or the user waived the gate; deviations carry a `[BRIEF DEVIATION]` flag.
- The first two or three sentences answer the query; every question heading opens with a self-contained answer.
- Every statistic links to its original source with a date; no figure was rounded or estimated to fit.
- Every internal link points to a URL confirmed live; no invented URLs.
- Product statements match the product's own pages; mention count within the limit.
- No run of eight or more words matches a page read during research.
- The humanizer pass ran last and no flag was removed by an edit.
- The label matches the QA record.

## Common mistakes

- **Drafting before the outline is approved.** A structural change after drafting costs the whole draft.
- **Copying the top result's structure.** The results set the format; the reader's questions and the angle set the outline.
- **Writing and editing in one pass.** The draft pass adds, the edit pass cuts; mixed together, neither happens.
- **Statistics from roundups.** A "73% of marketers" figure quoted by ten blogs often traces to a vendor survey with a different question. Cite the original or cut it.
- **Placeholder links** like "[link to related post]". Use real URLs from the sitemap or leave the link out and say why.
- **Filling gaps with invented experience.** "We tested 40 tools" must be the team's real number. Ask, or write without it.

## Related skills

- `content-brief`: brief the article first when the topic is new or contested.
- `fact-checker`: verify every claim in a claim-heavy draft.
- `editorial-qa`: the pre-publish gate an editor runs on this package.
- `humanizer`: the final prose pass, built into step 9.
- `how-to-guide-writer`: tutorials with screenshots and tested steps.
- `content-to-cms-publisher`: publish the approved draft to the CMS.
- `content-refresh`: update an existing page instead of writing a new one.
