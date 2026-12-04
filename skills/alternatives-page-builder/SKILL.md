---
name: alternatives-page-builder
description: "Writes an honest '[Competitor] alternatives' or '[You] vs [Competitor]' page: picks the format the search calls for, opens with a short verdict that says when the competitor is the better pick, compares on the reasons buyers actually switch, shows like-for-like pricing at real team sizes and covers migration. Every competitor fact is sourced and dated, and a claims review checks that nothing on the page could be read as false or disparaging advertising. Use when someone asks for a vs page, an alternatives page, a comparison page, 'X vs Y' content, a page for people leaving a competitor, or to audit existing comparison pages for outdated or risky claims."
license: MIT
compatibility: "Any AI agent. Web search and page fetch are needed to check competitor facts on the day of writing. Keyword volumes for the target searches are optional and come from an SEO data tool."
metadata:
  title: "Alternatives page builder"
  category: "Competitive and market intelligence"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, keyword_research (Slate MCP); Brand Kit, Web research, Live AI search, Semrush and Publishing in the Slate app"
  homepage: "https://slatehq.com/skills/alternatives-page-builder"
  author: "Slate"
  version: "1.0.0"
---

# Alternatives page builder

Builds a comparison page that buyers trust and that search engines and AI answers can quote: it says when the competitor is the better choice, compares on the reasons people actually switch, shows pricing for real team sizes and explains how to move over. Every statement about the competitor carries a source and a check date, and the page goes through a claims review before publishing, because a comparison page is a public statement about another company and that company will read it. Honest pages also convert better: the reader is comparing and will check. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning and pricing.

## When to use

- "Write a <competitor> alternatives page", "<us> vs <competitor> page", "a comparison page", "a page for people leaving <competitor>", "best <competitor> alternatives", "audit our vs pages".
- When people search a rival's name with "alternative" or "vs", or sales keeps meeting a rival.
- Not for dozens of comparison pages from one template: use `comparison-pages-at-scale`.
- Not for an internal sales document: use `battlecard-builder`.
- Not for choosing which bottom-funnel searches to target: use `bottom-funnel-keywords`.

## What you need

Required:
- **The competitor**: one per page, or two for an "A vs B" page.
- **Your product facts**: positioning, pricing, the 3–5 reasons customers pick you, honest weaknesses, migration support. From Brand Kit or the user.

Ask for, or assume and state:
- **Format**: decided in step 1 if not given.
- **Switching evidence**: why customers moved from the rival (call notes, win notes, reviews) and quotes you may publish.
- **Your site's conventions**: CMS, URL pattern, existing comparison pages to match.
- **Market and currency** for pricing.
- **Legal review**: whether your company requires it for comparative claims.

## Data and tools

- **In Slate:** Brand Kit gives your positioning, pricing, differentiators and competitors. Web research reads the competitor's pricing page, docs, changelog and terms on the day of writing, plus the current results page for the target search. Semrush gives volume and difficulty for "<competitor> alternatives" and "<you> vs <competitor>". Live AI search shows what ChatGPT, Perplexity, Gemini and others answer to "alternatives to <competitor>" and which pages they cite. Publishing sends the approved draft to WordPress, Webflow or Sanity.
- **With the Slate MCP server:** `get_brand_context` for your side. `web_research` with `action: "scrape"` for the competitor's pricing, docs and changelog; `action: "google_search"` for the target query's current results; `action: "llm_search"` with "what are the best alternatives to <competitor>". `keyword_research` with `view: "overview"` for volume and difficulty and `view: "organic_results"` for the pages ranking now.
- **Without Slate:** the agent's web search and fetch for competitor facts and the results page. Semrush or Ahrefs for volumes, or skip volumes and choose the format from the results page alone.

## Procedure

1. **Pick the format from the search.** Look at the results page for the target query; `references/page-outlines.md` has an outline per format:
   - "<competitor> alternatives" with list-style results: a plural page with 4–7 real options, yours placed where it honestly ranks for the reader the page targets.
   - "<competitor> alternative" from people leaving: a singular page built on switching reasons and migration.
   - "<you> vs <competitor>": a head-to-head page.
   - "<A> vs <B>" for two rivals: compare both fairly, and introduce yourself as a third option only for readers you fit.
   If you lose to the competitor on most reasons buyers switch, don't publish a page that says otherwise: narrow it to an audience where you win, or skip it.
2. **Collect switching reasons.** From your win notes and calls, reviews from the last 12 months (three or more independent mentions per reason) and community threads. Write each as a factual, checkable statement ("SSO is on the Enterprise plan only"), never an emotional one ("their support is awful").
3. **Verify competitor facts on the day of writing.** For each fact, their own pricing, docs or changelog page, with URL and check date. "Not listed" stays "not listed on their pricing page as of <date>". Write down at least three situations where the competitor is the better pick.
4. **Do the pricing math.** Monthly cost on annual billing at three sizes your buyers have (for example 1, 10 and 50 seats, or the product's real unit), on the plan each size is forced onto, including seat minimums and required add-ons. Same currency and billing period, sources and date under the table. Round nothing in anyone's favour.
5. **Write the page** from its outline. Open with a two-sentence verdict within the first 60 words: when the competitor is the better pick, then when you are. Then the comparison on the switching reasons (a table plus a short paragraph on why each matters), the pricing math, who should switch and who shouldn't, migration steps with real time and effort, proof from customers who switched, an FAQ in buyers' words, and one CTA matched to the reader ("Import from <competitor>").
6. **Make it quotable.** Write self-contained statements with numbers and dates. On plural pages give each alternative its own block (verdict, best for, trade-off, starting price) so no reader or AI engine attaches one tool's drawback to another. Show "Last checked <date>" near the top.
7. **Run the claims review** in `references/claims-review.md` on every sentence about a competitor, then on every claim about yourself. Fix or remove what fails, and flag the page for legal review where your company requires it.
8. **Set metadata and links.** A title of 60 characters or fewer containing the target phrase, a meta description, FAQ structured data if your site uses it, and links from your pricing page, a comparison hub and related comparisons. Use text, not competitor logos or screenshots of their product.
9. **Schedule the refresh.** Recheck competitor facts every quarter and whenever their pricing changes; update "Last checked" only after a real check.

## Output

The page as Markdown with frontmatter, a source table (each competitor statement, URL, check date), the claims review result (flagged sentence, issue, fix), the internal link plan and the refresh date.

```markdown
---
title: "<You> vs <Competitor>: <the main difference>"
description: "<140–160 characters saying when each is the better pick>"
slug: /compare/<you>-vs-<competitor>
target_query: "<query>"
checked: <date>
sources: [<URLs>]
---
# <You> vs <Competitor>: <the main difference>
Last checked <date>. Written by <You>, which makes one of the products compared.

**Verdict:** Choose <Competitor> if … Choose <You> if …

| What buyers compare | <Competitor> | <You> | Source |

## Pricing at <sizes> (annual billing, as of <date>)
## Where <Competitor> is the better choice
## Who should switch, and who shouldn't
## Moving from <Competitor>: <real time estimate>
## What customers who switched say
## FAQ
<one CTA>
```

## Quality checks

- The verdict says when the competitor is the better choice, within the first 60 words.
- At least three honest "better choice" situations for the competitor.
- Every competitor statement has a URL and check date in the source table.
- "Not listed" is never written as "doesn't have".
- Pricing compares like with like at realistic sizes, dated and sourced.
- Plural pages list real alternatives in self-contained blocks, and your position is earned.
- The claims review passed, and the page says who wrote it.
- No competitor logos, product screenshots or quotes taken out of context.

## Common mistakes

- **No verdict.** "Both are great, it depends on your needs" converts nobody.
- **Green ticks on your side only.** A one-sided checklist is neither quotable nor believable.
- **Absence claimed from silence.** A feature missing from their pricing page may sit in their docs.
- **Old prices.** The fastest way to lose the reader and to invite a complaint.
- **Ranking yourself first for readers you don't serve.** You win the click and lose the customer.
- **Publish and forget.** Competitor facts expire; set the refresh.

## Related skills

- `bottom-funnel-keywords`: find the vs and alternatives searches worth a page.
- `comparison-pages-at-scale`: many comparison pages from one template.
- `competitor-pricing-tracker`: keep the pricing table current.
- `battlecard-builder`: the internal sales version of the comparison.
- `schema-markup-generator`: structured data for the finished page.
- `ad-claims-compliance-check`: review comparative claims in ads that point to the page.
