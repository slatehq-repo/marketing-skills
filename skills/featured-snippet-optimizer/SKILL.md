---
name: featured-snippet-optimizer
description: "Finds the searches where Google shows a featured snippet and your page already ranks on page one, reads which format wins there (paragraph, list or table) and why the current holder has it, and rewrites the matching section of your page to take it: a question heading in the searcher's words, a self-contained answer of the right shape and length, and the detail below. Use when someone asks to win featured snippets, position zero or the answer box, says a competitor holds the snippet for a query they rank for, wants a section formatted for the snippet, or lost a snippet they used to hold. Needs keyword ranking data with SERP features: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs keyword rankings with SERP-feature data (which results pages show a featured snippet and which URL holds it). Built into Slate (app or MCP server); otherwise Semrush or Ahrefs through their API or MCP server. Web search is enough to optimise a single known query."
metadata:
  title: "Featured snippet optimizer"
  category: "SEO: on-page and content optimisation"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "competitor_research, keyword_research, web_research, query_pages (Slate MCP); Semrush, Search Console page data and Web research in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/featured-snippet-optimizer"
  author: "Slate"
  version: "1.0.0"
---

# Featured snippet optimizer

Targets the featured snippets you can realistically win: searches where a snippet shows and your page already ranks on page one. For each, it reads the snippet's format and length, works out why the current holder gets it, and rewrites one section of your page so it answers the question better in that shape: a heading that matches the question, an answer that stands alone, and the detail underneath that earns the click. Snippets you can't win yet are listed with what has to happen first.

> **Needs live data.** Which searches show a featured snippet, which page holds it and where you rank don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server; both can filter your rankings to keywords with a featured snippet.

## When to use

- "Win featured snippets", "get position zero", "get the answer box", "a competitor has the snippet and we rank third", "format this section for the snippet", "we lost our featured snippet".
- Informational and comparison content: definitions, how-tos, lists, comparisons, costs, specs.
- Not for planning question content from scratch: use `question-keyword-mining`.
- Not for being cited in AI Overviews and AI answers: use `aeo-page-optimizer`.
- Not for structured data: use `schema-markup-generator`.
- Not for pages that rank beyond page one: use `content-gap-vs-top-results` or `onpage-seo-audit` first.

## What you need

Required:
- **The site** and **target country** (snippets differ by country and language).

Ask for, or assume and state:
- **Scope**: a list of queries or pages, or "find the opportunities". Default: find them, top 20 by volume.
- **Topics to avoid**: queries the business doesn't want to answer (competitor brand terms, regulated advice).
- **Subject experts** for YMYL topics (health, finance, legal): snippets there need qualified, sourced answers.

## Data and tools

- **In Slate:** Semrush shows your organic keywords with positions and SERP features, so you can filter to keywords where a featured snippet appears and see whether you hold it. Pages and site analytics show each page's Search Console clicks and position. Web research reads the results page and the snippet holder's page.
- **With the Slate MCP server:** `competitor_research` with `view: "organic_keywords"`, your domain and a `limit` (for example 100) lists your keywords with position, volume and ranking URL; `keyword_research` with `view: "organic_results"` for a candidate keyword returns the top results with Semrush's SERP-feature labels, which show whether a featured snippet appears and which result holds it; `keyword_research` with `view: "related"` and `keyword_type: "questions"` finds question variants; `web_research` with `action: "google_search"` reads the live results and People Also Ask (it doesn't return the snippet box itself, so take the holder from Semrush's labels or a manual search); `web_research` with `action: "scrape"` reads the holder's passage and your page; `query_pages` gives page-level clicks and position. Each Semrush-backed call uses credits: check SERP features for the top 20–30 candidates, not every keyword.
- **Without Slate:** Semrush Organic Research (Positions, filtered by SERP features: featured snippet) or Ahrefs Organic keywords with the SERP features filter; read each snippet with a manual search from the target country in a private window.

## Procedure

1. **Build the candidate list**: keywords where a featured snippet appears and you rank in positions 1–10, with enough volume to matter and an informational or comparison intent. Add snippets you held and lost (a position or traffic drop on a snippet query).
2. **Record each snippet**: format (paragraph, numbered list, bulleted list, table, video), length (words or number of items shown), the question it answers, the holder's URL, your ranking URL and position.
3. **Decide go or skip.**
   - Skip if you rank beyond 10: win page one first.
   - Skip video snippets unless you have or will make the video.
   - Skip brand and navigational queries, and YMYL questions you can't answer with a qualified, sourced author.
   - Weigh the gain: Google usually doesn't list the snippet page again among the page-one results, so taking a snippet from position 1 changes little. The gain is largest from positions 2–5.
   - Prioritise by volume × gap: high-volume queries where you rank 2–5 first.
4. **Read why the holder wins.** Usually: a heading that matches the question, the answer directly under it, the right length and format, plain definitional wording, and a page that is otherwise strong for the query. Note what their answer leaves out or gets wrong.
5. **Pick the section on your page** that answers the question. If none does, add one high on the page (first third), not in a tab, accordion or image. If the question is a different topic from the page, it may need its own page; flag it rather than forcing it in.
6. **Write the snippet block** in the format the results page uses, with the templates in `references/snippet-blocks.md`:
   - **Paragraph**: a question heading in the searcher's words, then a 40–60 word answer that opens by restating the subject ("<Term> is…") and makes sense on its own.
   - **List**: a heading naming the task or set, a one-line lead-in, then a real HTML `<ol>` (steps, ranked items) or `<ul>`, 4–8 short items, each step starting with a verb. If the process has more steps, keep them all; Google shows the first few and a "more items" link.
   - **Table**: a real HTML `<table>` with a header row, 2–5 columns and up to about 10 rows, the compared items as rows, the deciding attributes as columns.
   Then the detail below the block: why, exceptions, examples, your product's angle.
7. **Check nothing blocks it.** A `nosnippet` or low `max-snippet` robots setting, or `data-nosnippet` on the section, prevents the snippet. Confirm the answer is in the server HTML, not loaded by script.
8. **Keep facts consistent.** The same number or definition everywhere on the page; dated sources for statistics.
9. **Measure.** After recrawl (days to a few weeks), search the query again from the target country and record who holds the snippet. Compare the page's clicks and CTR over 28 days with the 28 days before.

## Output

```markdown
## Featured snippet plan: <site>, <country>, <date>
Data: <Semrush / Ahrefs / Slate>, pulled <date>; results checked <date>.

| Query | Volume | Your URL | Your position | Snippet format (length) | Holder | Go / skip | Reason |

### Rewrites (one per "go" query)
**Query:** <query> | **Page:** <URL> | **Section:** <existing heading or "new, after <heading>">
Current: <quoted current text, or "none">
Proposed:
## <question heading>
<40–60 word answer / list / table>
<detail paragraph>
Why this should win: <one line comparing with the holder>

### Not yet (and what comes first)
- <query>: you rank <n>; improve the page first (content-gap-vs-top-results).

### Measure
Check from <country> on <date>; baseline clicks and CTR for <dates>.
```

## Quality checks

- Every candidate has a confirmed snippet, from SERP-feature data or a dated manual search in the target country.
- Your position and the holder are stated with source and date.
- Each block matches the format the results page shows, at a similar length.
- Paragraph answers stand alone (no "as mentioned above", no "in this article").
- Lists and tables are real HTML lists and tables, not styled paragraphs or images.
- Facts in the answer are true, current and consistent with the rest of the page.
- Skipped queries say why and what would change the decision.

## Common mistakes

- **Chasing snippets you can't win.** Pages beyond position 10 rarely get the snippet; fix the ranking first.
- **Wrong format.** A paragraph where Google shows a list doesn't get picked, however good it is.
- **Answers that need context.** "It depends, as discussed" can't be lifted out; lead with the answer.
- **Hiding the answer** in an accordion, a tab, an image or below a long introduction.
- **Optimising from position 1.** Taking the snippet often replaces your page-one listing rather than adding to it.
- **Expecting FAQ markup to do it.** Snippets come from visible content; schema doesn't win them.
- **Ignoring AI Overviews.** Where an AI Overview sits above the snippet, the same clear answer helps both; check the page with `aeo-page-optimizer`.

## Related skills

- `question-keyword-mining`: find the questions worth answering.
- `serp-landscape-analysis`: read a results page and its features in depth.
- `aeo-page-optimizer`: make the same answers citable by AI engines.
- `onpage-seo-audit`: fix the page around the snippet block.
- `content-gap-vs-top-results`: when you rank too low to compete for the snippet.
- `page-fix-publisher`: publish the approved section changes.
