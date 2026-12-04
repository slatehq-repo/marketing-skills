---
name: comparison-pages-at-scale
description: "Builds a set of '[You] vs [Competitor]' and '[Competitor] alternatives' pages from one researched template: a competitor Sheet that holds every sourced, dated fact once, a research workflow per competitor, a page Sheet with one row per page, generation from the template, human verification of every claim, CMS drafts in batches and a re-verification cadence. Use when someone asks for comparison pages at scale, vs pages for all competitors, alternatives pages, competitor landing pages, or to win searches from buyers leaving a competitor. Requires Slate (slatehq.com): Sheets, Workflows, web research and CMS publishing."
license: MIT
compatibility: "Requires Slate (app or MCP server): Sheets for competitor facts and pages, Workflows for research and drafting, web research to read competitors' pricing and docs, Semrush keyword data, and publishing to WordPress, Webflow, Sanity or Slate CMS. Review-site data (G2, Capterra, Trustpilot) isn't in Slate: paste review themes or skip them."
metadata:
  title: "Comparison pages at scale"
  category: "SEO: local, ecommerce and programmatic"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "create_sheet, import_csv_to_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows, save_workflow, publish_workflow, web_research, keyword_research, query_prompt_analysis, get_brand_context, publish_webflow_item, publish_sanity_document, publish_wordpress_post, cms_template (Slate MCP); Sheets, Workflows, Web research, Live AI search, Publishing and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/comparison-pages-at-scale"
  author: "Slate"
  version: "1.0.0"
---

# Comparison pages at scale

Builds the full set of comparison pages (one "[You] vs [Competitor]" and one "[Competitor] alternatives" page per competitor that people search for) from a single template and a single source of truth. Every fact about a competitor lives once, with its source URL and check date, in a competitor Sheet; pages are generated from it, so a price change is fixed in one cell and flows to every page. Each page leads with an honest verdict, including where the competitor is the better pick, because buyers and AI engines both distrust pages where you win every row. Nothing about a competitor is published that a reviewer hasn't checked against the competitor's own site.

> **Requires Slate.** This skill runs on Sheets, Workflows, web research and CMS publishing (WordPress, Webflow, Sanity or Slate CMS), with Semrush keyword data, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Comparison pages for all our competitors", "vs pages at scale", "alternatives pages", "competitor landing pages", "we want to rank for [competitor] alternatives", "update all our comparison pages".
- When you have five or more competitors with search demand, or existing comparison pages that have drifted out of date.
- Not for one comparison or alternatives page: use `alternatives-page-builder`.
- Not for sales battlecards: use `battlecard-builder`.
- Not for mining competitors' reviews in depth: use `competitor-review-mining`.
- Not for other page patterns: use `programmatic-seo`.

## What you need

Required:
- **Your product's facts**: plans and prices, limits, key features, integrations, who it's for and who it isn't for. Brand Kit holds most of it.
- **Competitors**: the 5–20 names buyers compare you with. Sales and win-loss notes beat guesses.
- **Where pages live**: the CMS, the collection or post type, and the URL patterns (for example `/vs/<competitor>` and `/alternatives/<competitor>`).

Ask for, or assume and state:
- **Existing comparison pages**: consolidate into the new set; never publish two pages for the same query.
- **Review themes**: if you have G2, Capterra or Trustpilot exports, paste them; otherwise the switching reasons come from forums, docs and your sales team.
- **Legal reviewer**: comparative claims about named companies need a check before going live. Ask who.
- **Re-verification owner**: who re-checks prices and features each quarter.

## Data and tools

- **In Slate:** Brand Kit gives your product facts and competitor list. Semrush keyword data sizes each "[competitor] alternatives" and "vs" search. Web research reads each competitor's pricing page, features, docs and changelog. Research (app only) finds Reddit threads where people discuss leaving a competitor. Live AI search and AI Tracker show how ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini answer comparison and alternatives prompts today. Sheets hold competitors and pages; Workflows research and draft per row; Publishing sends drafts to the CMS. Review-site data isn't available in Slate.
- **With the Slate MCP server:**
  - `get_brand_context` for your facts and competitors; `keyword_research` with `view: "overview"` for each query variant and `view: "organic_results"` to see which pages rank; `query_prompt_analysis` (`view: "prompts"`, `questionType: ["COMPARE", "ALTERNATIVES"]`) for tracked comparison prompts; `web_research` with `action: "llm_search"` to read live answers.
  - Research: `web_research` with `action: "scrape"` and `extract_mode: "json"` plus a `prompt` naming the fields to extract, on each competitor's pricing, features and docs pages; `action: "google_search"` for `site:reddit.com "<competitor>" (switched OR alternative)` and changelog pages.
  - Sheets and workflows: `create_sheet`, `import_csv_to_sheet`, `get_sheet`, `edit_sheet_rows`, `get_sheet_rows`; `save_workflow` (`create_new: true`), `run_workflow` with `test_mode: true` on one row, `publish_workflow`; `manage_sheet_columns` to add a `kind: "workflow"` column; `execute_sheet` (`scope: "column"`, `selectionMode: "first_rows"`, `rowLimit: 3`, then `"remaining_rows"`).
  - Publishing: `query_webflow` then `publish_webflow_item` (`is_draft: true`), `query_sanity` then `publish_sanity_document`, `publish_wordpress_post` (`post_status: "draft"`, standard posts only), or `cms_template` (`action: "instantiate"`) on Slate CMS. Read or ask for every connection and collection; never guess.
- **Without Slate:** not without rebuilding the pipeline: a spreadsheet for facts and pages, the agent's web fetch for research, a keyword tool, scripts or manual drafting, and the CMS's import. The evidence rules below apply either way.

## Procedure

1. **Size demand.** For each competitor, pull volume for "<competitor> alternatives", "<competitor> alternative", "<you> vs <competitor>", "<competitor> vs <you>" and "<competitor> pricing". Build a vs page where either vs query has demand or sales say buyers compare you; an alternatives page where the alternatives query has demand. Skip competitors with neither; mention them on other pages. Third-party pairs ("<A> vs <B>", you as neither) only where you can be neutral and have the data.
2. **Build the competitor Sheet**, one row per competitor, with the columns in `references/competitor-data-and-templates.md`: positioning, best-for, plans and prices with source URL and check date, limits, key features, integrations, where they win, switching triggers with evidence, migration path, last verified, verifier.
3. **Research each competitor with a workflow** bound to the competitor Sheet: read the pricing, features, docs and changelog pages and return each field with its source URL. Missing means blank, never a guess. Pilot on 3 rows, then run the rest.
4. **Verify by hand.** A reviewer checks every filled cell against its source and marks it verified with the date. Apply the claim rules in the reference: "not listed on their pricing page (as of <date>)" unless their docs confirm a feature is missing; facts, not motives; at least three real "where they win" items per competitor. A competitor without them doesn't get a page yet.
5. **Build the page Sheet**, one row per page: type (vs, alternatives, pair), competitor or competitors, primary keyword, slug, title, the 4–7 tools listed on an alternatives page and your honest position, status, QC notes. Computed columns hold pricing maths at the team sizes that matter (for example 1, 5 and 25 seats), using both products' published prices.
6. **Generate drafts** with a workflow column on the page Sheet, using the templates in the reference: verdict in the first 50 words (when they win, when you win), a sourced comparison table, pricing maths, switching triggers, migration steps, where they're the better choice, FAQ in buyers' words, one call to action that matches the page. The writing step uses only verified cells.
7. **Pilot 3 pages** (one per type). Check: every competitor claim traces to a verified cell; the verdict is fair; two vs pages read differently on substance, not just names; no competitor logos or screenshots of their product. Then legal review. Fix the template before generating the rest.
8. **Publish drafts in batches** of 5–10, confirm the field mapping, and go live only with explicit approval. Link the set from a comparison hub, your pricing page and relevant feature pages; set one canonical for reversed pairs.
9. **Keep it true.** Re-verify prices and plans quarterly and whenever a competitor changes pricing (`competitor-pricing-tracker` can flag it); fix the competitor row, regenerate affected pages, and update the visible "last checked" date. Track impressions, clicks and conversions per page, and how AI engines answer the comparison prompts.

## Output

```markdown
## Comparison pages: <brand>, <date>
Competitors researched <n>; pages planned <n> (vs <n>, alternatives <n>, pairs <n>); skipped <n> (why).

### Demand
| Competitor | alternatives vol. | you-vs vol. | vs-you vol. | Pages to build |

### Competitor Sheet status
| Competitor | Fields verified | Last verified | Verifier | Where they win (count) | Ready |

### Pilot review
| Page | Claims checked | Unsourced claims | Verdict fair | Distinct from other vs pages | Legal | Pass/fail |

### Rollout
Batches · hub and internal links · canonicals · re-verification owner and cadence · measures
```

## Quality checks

- Every competitor claim on every page has a source URL and a check date in the competitor Sheet, and a reviewer marked it verified.
- Absence is written as "not listed (as of date)" unless the competitor's docs confirm it.
- Every page has a "where they're the better choice" section with real items.
- Pricing maths uses published prices only, with the check date shown under the table.
- No competitor logos, product screenshots or quotes from their customers without permission.
- Legal reviewed the template and pilot pages before anything went live.
- One page per query; reversed pairs have a single canonical.

## Common mistakes

- **Winning every row.** A table of ticks for you and crosses for them convinces nobody and gets quoted back at you.
- **Facts stored in pages, not in one Sheet.** Prices change; pages written once drift apart and stay wrong.
- **Guessing from memory.** A model's idea of a competitor's pricing is usually out of date; read their page today.
- **Pages for every name.** Competitors nobody searches for or compares you with get a line on the alternatives pages, not their own page.
- **The same page with names swapped.** Each vs page needs that competitor's specific switching reasons and trade-offs.
- **Publishing without a re-check plan.** A wrong price on a comparison page costs trust faster than any ranking gain.

## Related skills

- `alternatives-page-builder`: one comparison or alternatives page, written by hand.
- `competitor-review-mining`: switching reasons from competitors' reviews.
- `competitor-pricing-tracker`: alerts when a competitor's pricing changes.
- `bottom-funnel-keywords`: the alternatives, vs and pricing searches worth targeting.
- `programmatic-seo`: the general method for template pages at scale.
- `battlecard-builder`: the sales version of the same research.
