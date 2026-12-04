---
name: competitor-seo-analysis
description: "Compares a site with its search competitors on five angles (results-page overlap, content, backlinks, technical posture and brand strength) and ends with a gap table: each gap sized, backed by evidence pulled in the run, with the effort to close it and the move to make. Use when someone asks why a competitor outranks them, for a competitive SEO analysis, a content or backlink gap, who is winning the results pages, how to beat a competitor in Google, or an SEO benchmark against competitors. Needs domain, ranking and backlink data: built into Slate (slatehq.com), or connect Semrush or Ahrefs."
license: MIT
compatibility: "Needs domain authority, organic traffic, ranking and backlink data. Built into Slate (domain and keyword data in the app or MCP server; backlinks and full keyword gaps in the app); otherwise Semrush or Ahrefs through their API or MCP server. Web search alone gives a directional read without numbers."
metadata:
  title: "Competitor SEO analysis"
  category: "Competitive and market intelligence"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "competitor_research, keyword_research, web_research, seo_page_audit, get_brand_context (Slate MCP); Semrush, Ahrefs, Web research, Page audit and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/competitor-seo-analysis"
  author: "Slate"
  version: "1.0.0"
---

# Competitor SEO analysis

Finds out why specific competitors win the search results you want, and what it would take to close the gap. Competitors rarely win on the size of their blog: one wins with a set of comparison pages, another with three times your referring domains, a third because people search for its name. This skill builds a data card for you and each competitor, reads the results pages and the pages that win them, and ends with a gap table where every row has a size, evidence pulled in this run, the effort to close it and the move to make.

> **Needs live data.** Domain authority, organic traffic estimates, keyword rankings and backlink counts don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Semrush or Ahrefs through their API or MCP server.

## When to use

- "Why does <competitor> outrank us", "competitive SEO analysis", "content gap", "backlink gap", "who is winning the results pages for <topic>", "benchmark our SEO against competitors", "how do we beat <competitor> in Google".
- Before an SEO strategy or content plan, when "what are competitors doing" is implied.
- Not for the full list of keywords competitors rank for and you don't: use `keyword-gap-analysis`.
- Not for links alone: use `link-gap-analysis`.
- Not for a competitor's positioning, pricing and funnel: use `competitor-teardown`.
- Not for how AI engines rank a competitor: use `ai-competitor-visibility-teardown`.
- Not for a sudden traffic drop, even when a competitor is the suspect: use `traffic-drop-diagnosis`.

## What you need

Required:
- **Your domain** and the **market** (country). The country sets the keyword database; say which one you used.
- **The question**: a full benchmark, or one question ("why do they beat us on pricing searches"). A narrow question runs only the angles that answer it.

Ask for, or assume and state:
- **Competitors**: 3–5 domains. Start from Brand Kit or the user's list, then check them against the results pages (step 2).
- **Priority keywords**: 10–30 searches that matter commercially. If missing, take your top keywords by traffic plus the category's head terms.
- **Positioning and ICP**, so off-ICP gaps get marked skip instead of recommended.
- **Brand names** (yours and theirs) with variants and misspellings, to split branded from non-branded traffic.

## Data and tools

- **In Slate:** Brand Kit gives the domain, ICP, positioning and competitor set. Semrush and Ahrefs give authority, estimated organic traffic and traffic value, top pages, organic keywords, the keyword gap between domains, and backlinks and referring domains (gap and backlinks are in the app only). Web research reads results pages and competitor pages; Page audit checks a winning page's metadata, headings and structured data. If AI Tracker is set up, it shows how AI engines rank the same competitors.
- **With the Slate MCP server:** `get_brand_context` for the brand and competitors. `competitor_research` with `view: "overview"` (authority, traffic, keyword counts) for every domain, and `view: "organic_keywords"` with `limit` (for example 100) and `database` (the country) for each domain's top keywords, sorted by traffic. `keyword_research` with `view: "overview"` for volume and difficulty (run it on each brand name too, as a brand-demand signal) and `view: "organic_results"` for who ranks on a keyword. `web_research` with `action: "google_search"` to see a live results page and `action: "scrape"` to read a winning page. `seo_page_audit` on a winning URL. The keyword gap and backlinks aren't available through MCP: compare the top-keyword lists for a partial gap, and get links in the Slate app. Each Semrush-backed call uses workspace credits, so pull each domain once and reuse it.
- **Without Slate:** Semrush or Ahrefs through their API or MCP server for every metric, including backlinks and the full keyword gap. With web search alone you can check results-page overlap on a hand-picked keyword list and read the winning pages, but not traffic, authority or links: label the result directional and never estimate the numbers.

## Procedure

1. **Frame the question.** Write down the domain, market, question, competitor candidates and priority keywords. Pick the angles: a full benchmark runs all five; "why do they outrank us on X" runs results-page overlap, content, then links; "they're suddenly growing" runs the data cards and their top pages first.
2. **Confirm the search competitors.** Pull the top 10 for each priority keyword and count how often each domain appears. A business rival that rarely appears is not your search competitor for these terms; a publisher, directory or marketplace in 5 or more of the results is, even if you never meet it in a sale. Keep 3–5 domains and note which are business rivals and which are search-only. If the results are mixed, show the candidates with their counts and ask before spending more credits.
3. **Build a data card** for you and each competitor: authority, estimated organic traffic, organic keyword count, top 5 pages by traffic, top keywords, branded share, referring domains. Branded share is the traffic from keywords containing the brand name divided by the total, from the keywords pulled; above about 40% the competitor wins on brand demand, which content alone won't beat. Write "not returned" for any metric a tool doesn't give; never fill it in. Template: `references/data-card-and-gap-table.md`.
4. **Results-page overlap.** For each priority keyword record your position, each competitor's, the page type that wins (guide, list, comparison, tool, product page) and the results features (AI Overview, featured snippet, video, forum threads). Count: both in the top 10, they rank and you don't, you rank and they don't. For every loss write the likely reason: page type, depth, links, freshness or brand.
5. **Content gap.** Take each competitor's ranking keywords and remove brand terms, off-ICP topics and searches under the volume floor (50 a month by default; lower in niche B2B). Mark each keyword: pure gap (2 or more competitors in the top 10, you not ranking), weak coverage (you at 11–50) or shared. Cluster by intent: one cluster, one page. Through MCP this uses each domain's top keywords only, so call the gap partial.
6. **Authority.** Compare referring domains and authority with the median of the set. List domains that link to two or more competitors and not to you, and the pages they link to. The competitors' most-linked pages show which assets earn links in this niche (original data, calculators, templates, comparisons). App or Semrush/Ahrefs only.
7. **Read the winners.** For the 5–10 most valuable lost keywords, open the results page and the winning page. Note what earns the position: a specific asset, depth, last-updated date, internal links to commercial pages, structured data. Don't declare a gap until you have looked at the results page that shows it.
8. **Technical and brand, directional.** Spot-check the winning pages for indexability, canonicals and structured data, and compare branded search volume across the set. A wide brand-demand gap calls for PR, partnerships and entity work, not more articles.
9. **Write the gap table.** One row per gap: the gap (specific), its size (volume at stake, keyword count or referring-domain difference), the evidence from this run, the effort (pages and weeks, or links and quarters) and the move, tied to your positioning. Score and order rows with the method in the reference. Add a skip list (off-ICP, platform-owned or forum-dominated results pages) and a defend list (where you lead and who is closing in).

## Output

A report, with the full keyword tables as CSV or a sheet when asked.

```markdown
## Competitor SEO analysis: <domain> vs <competitors>, <country>, <date>
Data: <source>, pulled <date>. Angles run: <list>. Gap coverage: <full / partial (top keywords only)>.

### Summary
Biggest gap to close: … Biggest strength to defend: … First three moves: …

### Data cards
| Metric | You | <comp 1> | <comp 2> | <comp 3> |

### Who wins the results pages
| Keyword | Volume | You | <comp 1> | <comp 2> | Winning page type | Likely reason |

### Findings by angle
- <angle>: <finding, with the keywords, URLs or counts behind it>

### Gap table
| Gap | Size | Evidence | Effort / time | Move | Score |

### Skip (and why)
### Defend
```

Keep the summary under 150 words and each angle to 3–6 findings.

## Quality checks

- Every metric names its source and pull date; anything missing says "not returned".
- The competitor set is justified by results-page counts, not assumed.
- Every gap row has a size and evidence pulled in this run.
- No row says "more content" or "build links"; each names the page, asset or link targets.
- Brand terms are excluded from the gaps; a partial gap is labelled partial.
- Off-ICP gaps are in the skip list with a reason, not quietly dropped.
- Claims about AI answers come from AI Tracker data, or are left out.
- Any traffic projection is labelled a scenario with its assumptions (see the reference).

## Common mistakes

- **Studying business rivals instead of search competitors.** The sites that hold the results pages are the ones to learn from.
- **"Publish more" as the finding.** Competitors win with specific pages, links and brand demand. Name the lever.
- **Ignoring brand.** A competitor with most of its traffic on branded searches can't be caught with articles.
- **Reading traffic estimates as real traffic.** They are modelled. Compare domains with each other, not with your analytics.
- **Copying the winning page.** Beat it with something it lacks: data, a tool, a sharper angle for your ICP.
- **Running it once.** Rerun quarterly, after a competitor's big launch and after a core update.

## Related skills

- `keyword-gap-analysis`: the full keyword list competitors win and you don't.
- `link-gap-analysis`: the link side in depth, with outreach targets.
- `serp-landscape-analysis`: one results page in depth before committing to a gap.
- `ai-competitor-visibility-teardown`: the same competitors in AI answers.
- `competitor-teardown`: their positioning, pricing and funnel.
- `topic-cluster-map`: turn the gap clusters into a site plan.
