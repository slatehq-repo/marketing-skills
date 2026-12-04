---
name: content-gap-vs-top-results
description: "Compares one page with the pages ranking in the top ten for its query and lists the subtopics, questions, entities and formats they cover that the page misses, weighted by how many of the ranking pages cover each one, plus where the page is thin and where it is already ahead. Ends with a section-by-section change list and suggested headings, written in your words, not copied outlines. Use when someone asks why a competitor outranks them, what their page is missing, for a SERP gap or content gap analysis on one page, how to make a page more complete, or what a refresh should add."
license: MIT
compatibility: "Any AI agent with web search and the ability to read web pages. Keyword data (Semrush or Ahrefs) for question variants is optional."
metadata:
  title: "Content gap vs top results"
  category: "SEO: on-page and content optimisation"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, keyword_research, get_brand_context (Slate MCP); Web research, Semrush and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/content-gap-vs-top-results"
  author: "Slate"
  version: "1.0.0"
---

# Content gap vs top results

Reads the pages that rank in the top ten for a query, maps what each one covers, and compares that map with your page. The result separates gaps that matter (covered by most of the ranking pages, so searchers expect them) from one-off extras and noise, shows where your page is thin and where it is already ahead, and turns that into a change list for your existing outline. It checks the page type first, because when Google ranks a different kind of page, no amount of added sections closes the gap. In [Slate](https://slatehq.com) it also reads your Brand Kit, so additions include where your product genuinely fits.

## When to use

- "Why does <competitor> outrank us for <query>?", "what is our page missing?", "compare our page with the top results", "SERP gap", "content gap for this page", "make this page more comprehensive", "what should the refresh add?".
- Before refreshing a page, or when a page sits at positions 4–20 and won't move.
- Not for keywords competitors rank for across their whole site: use `keyword-gap-analysis`.
- Not for comparing whole sites (content, links, brand): use `competitor-seo-analysis`.
- Not for briefing a new page: use `content-brief`.
- Not for reading the results page itself (features, intent, difficulty): use `serp-landscape-analysis`.
- Not for titles, tags and links: use `onpage-seo-audit`.

## What you need

Required:
- **Your page**: URL, or the draft text.
- **The query** it should rank for, and the **market** (country and language). Results differ by country.

Ask for, or assume and state:
- **Competitor URLs** to include even if they aren't in the top ten. Default: the top ten only.
- **Audience and stage**: who the page is for and what they want to do next.
- **Limits**: things the page can't include (public pricing, competitor names, medical advice).

## Data and tools

- **In Slate:** Web research returns the Google results for the query (organic results, People Also Ask, related searches) and reads each page. Semrush supplies question and related keywords for the query and the top-ranking pages. Brand Kit supplies products, use cases and positioning.
- **With the Slate MCP server:** `web_research` with `action: "google_search"`, `query`, `locale` and `num_results: 10` for the results, People Also Ask and related searches; `web_research` with `action: "scrape"` for each page, either `extract_mode: "markdown"` to read it in full or `extract_mode: "json"` with a `prompt` asking for the outline, questions answered, entities, formats and dates (a ready prompt is in `references/coverage-matrix.md`); `keyword_research` with `view: "related"` and `keyword_type: "questions"` for question variants, and `view: "organic_results"` for Semrush's view of the top pages; `get_brand_context` for products and positioning. About 12 research calls per page analysed.
- **Without Slate:** the agent's web search and web fetch. Read the top ten from the target country. Keyword tools are optional; People Also Ask and related searches cover most question variants.

## Procedure

1. **Get the results.** Search the query in the target market. Record the top ten organic URLs with position and title, the People Also Ask questions and the related searches.
2. **Check page type first.** Label each result: guide, list, comparison, product or category page, tool, template, forum thread, video. If seven or more of the ten are a different type from your page, the gap is the format, not the content. Report that as the main finding; analyse only the comparable pages, or stop if there are none.
3. **Pick the comparable set**: the 5–8 results of the same type as yours (plus any competitor URLs the user named). Keep forum threads and videos aside as a source of questions, not as a coverage benchmark.
4. **Extract the same fields from every comparable page and from yours**: the H2 and H3 outline; the subtopics covered; questions answered; entities named (products, tools, standards, concepts, roles, metrics); formats (tables, numbered steps, templates, calculators, examples, screenshots, original data, video); rough length and number of examples; published or updated date.
5. **Normalise subtopics.** Merge different wordings of the same idea ("cost", "pricing", "how much it costs") into one row. Name each row in plain words.
6. **Build the coverage matrix**: one row per subtopic, one column per page, marking covered (a section or a real paragraph), mentioned (a sentence) or absent. Template in `references/coverage-matrix.md`.
7. **Weight each gap by coverage share** across the comparable pages:
   - **Expected** (60% or more cover it): searchers expect it. Add it.
   - **Common** (30–59%): add it if it serves the reader's task on your page.
   - **Rare** (under 30%): a differentiator if you have something specific to say, otherwise noise. Don't add it for completeness.
   - **Open question**: a People Also Ask or related query that no comparable page answers well. A chance to be the best answer.
8. **Mark where yours is thin** (covered with a sentence where others give a section) and **where it's ahead** (subtopics, data or examples only you have). Keep and strengthen what's ahead; never cut it to look like the others.
9. **Write the change list in your outline's order.** For each change: add a section, deepen a section, add a format, answer a question, or update facts. Give a suggested H2 or H3 in your own words, the point it must make, the evidence it needs (your data, a product screenshot, a customer example, a source) and a rough length. Mark which changes need input from the team.
10. **Sanity-check against the reader.** Every addition must help the person searching this query do what they came to do. Treat the median length of comparable pages as a guide, not a target.

## Output

```markdown
## Content gap: <your URL> for "<query>" (<country>), <date>
Results read: <date>. Comparable pages: <n> of 10 (<types>). Your page type: <type>.
Main finding: <one sentence, e.g. "Format matches; the page lacks the 3 subtopics most rankers cover and has no comparison table.">

### Coverage matrix
| Subtopic | Share | You | #1 | #2 | #3 | #4 | #5 |
| <subtopic> | 5/6 | absent | covered | covered | mentioned | covered | covered |

### Gaps to close
| Priority | Change | Suggested heading | Must cover | Evidence needed | Length |
| Expected | Add section | <H2> | <points> | <source / screenshot / data> | ~<n> words |

### Where you're thin
- <section>: one sentence vs a full section on <n> of <n> pages.

### Where you're ahead (keep)
- <subtopic, data or example only you have>

### Open questions to answer
- <question from People Also Ask or related searches>
```

## Quality checks

- The query, market and date of the results are stated, with the URLs read.
- Page type was checked before content gaps; a format mismatch is reported first.
- Every gap shows its coverage share and which pages cover it.
- Suggested headings are written fresh; no competitor's outline or wording is reproduced.
- Strengths of your page are listed and protected.
- Each change says what evidence it needs; nothing asks the writer to invent data or claims.
- Metrics from keyword tools (if used) carry source and date; otherwise none are shown.

## Common mistakes

- **Copying the top result's outline.** Matching the structure of one page doesn't make yours better; cover what searchers need and add what only you can.
- **Adding every subtopic anyone mentions.** Rare subtopics bloat the page and blur its focus.
- **Ignoring page type.** A guide can't close a gap against a results page full of tools.
- **Counting words instead of coverage.** Length follows from what needs answering.
- **Mixing in forum threads and videos** as coverage benchmarks. Use them for questions only.
- **Cutting what makes your page different** so it looks like the rest.

## Related skills

- `serp-landscape-analysis`: read the results page in depth before deciding on format.
- `content-refresh`: decide which pages deserve this analysis first.
- `onpage-seo-audit`: titles, headings, links and schema once the content is right.
- `content-brief`: turn the change list into a brief for a writer.
- `featured-snippet-optimizer`: shape one answer for the snippet once the page ranks on page one.
- `eeat-audit`: when the pages above you win on authors and evidence, not coverage.
- `keyword-gap-analysis`: topics competitors rank for that you have no page for.
