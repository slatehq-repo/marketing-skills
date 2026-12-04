---
name: integration-pages-at-scale
description: "Builds one page per integration (or per use case) from a Sheet: an integration list verified by the product team, tiers that decide which integrations deserve a full page, a workflow that fills each row from your docs and the partner's listing, a template that answers 'does it connect, what syncs, how do I set it up' first, CMS drafts in batches, an integrations hub, and upkeep when integrations change. Use when someone asks for integration pages, an integrations directory, app marketplace pages on our site, '[partner] integration' pages, use case pages at scale, or pages for every connector. Requires Slate (slatehq.com): Sheets, Workflows and CMS publishing."
license: MIT
compatibility: "Requires Slate (app or MCP server): Sheets for the integration list, Workflows to research and draft each row, web research to read docs and partner listings, Semrush keyword data, and publishing to WordPress, Webflow, Sanity or Slate CMS. The integration facts themselves come from your product team."
metadata:
  title: "Integration pages at scale"
  category: "SEO: local, ecommerce and programmatic"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "create_sheet, import_csv_to_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows, save_workflow, publish_workflow, web_research, keyword_research, get_brand_context, publish_webflow_item, publish_sanity_document, publish_wordpress_post, cms_template, query_pages (Slate MCP); Sheets, Workflows, Web research, Publishing and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/integration-pages-at-scale"
  author: "Slate"
  version: "1.0.0"
---

# Integration pages at scale

Turns your integration list into a set of pages people find when they search "<partner> integration" or ask an AI assistant whether you connect to a tool they already use. Each page answers the buyer's three questions in its opening lines (does it connect, what moves between the two tools, what it takes to set up), then shows two to four jobs the pair does together. The facts come from your docs and product team, never from a model's guess; integrations without enough real detail get a card on the hub instead of a thin page of their own. The same Sheet-and-template method covers use-case pages ("<product> for <role or industry>") when each row has real proof.

> **Requires Slate.** This skill runs on Sheets, Workflows, web research and CMS publishing (WordPress, Webflow, Sanity or Slate CMS), with Semrush keyword data, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Integration pages for all our integrations", "build an integrations directory", "[partner] integration pages", "pages for every connector", "use case pages at scale", "our integrations page is just a logo wall".
- When you have 15 or more live integrations (or use cases with proof) and documentation for them.
- Not for listing your app in partners' marketplaces: use `marketplace-listings`.
- Not for a handful of hand-written use-case or industry pages: use `use-case-pages`.
- Not for joint campaigns with one partner: use `co-marketing-plan`.
- Not for other page patterns: use `programmatic-seo`.

## What you need

Required:
- **The integration list from the product team**: name, status (native and live, beta, partner-built, through an automation platform or API only) and the docs URL for each. Never build pages from a guessed list.
- **Where pages live**: the CMS, the collection or post type, and the URL pattern (for example `/integrations/<partner>`).

Ask for, or assume and state:
- **Partner logo use**: most partner programmes allow logos under their brand rules; confirm who checks.
- **Use cases**: if building use-case pages, the list of roles, industries or jobs, each with proof (a customer, a workflow, the features involved).
- **Support questions**: common tickets about each integration, if the support team can export them.
- **Owner**: who updates pages when an integration changes or retires.

## Data and tools

- **In Slate:** Brand Kit holds product facts and positioning. Web research reads your docs pages and each partner's own listing or marketplace page. Semrush keyword data sizes "<partner> integration" and related searches. Live AI search shows how ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini answer "does <you> integrate with <partner>". Sheets hold the list and run a published workflow on every row; Publishing sends drafts to the CMS; Search Console data on Pages tracks the set after launch.
- **With the Slate MCP server:**
  - `get_brand_context`; `web_research` with `action: "sitemap"` (`include_string` such as `/integrations/` or `/docs/`) to list existing integration and docs pages; `action: "scrape"` with `extract_mode: "json"` and a `prompt` naming the fields (objects synced, direction, triggers, actions, setup steps, plan required) on each docs page and partner listing; `action: "llm_search"` for live answers to "does <you> integrate with <partner>".
  - `keyword_research` with `view: "overview"` for "<partner> integration", "<you> <partner>" and "<partner> <your category>"; `view: "organic_results"` to see who ranks.
  - Sheets and workflows: `create_sheet`, `import_csv_to_sheet`, `get_sheet`, `edit_sheet_rows`, `get_sheet_rows`; `save_workflow` (`create_new: true`), `run_workflow` with `test_mode: true` on one row, `publish_workflow`; `manage_sheet_columns` to add a `kind: "workflow"` column; `execute_sheet` (`scope: "column"`, `selectionMode: "first_rows"`, `rowLimit: 5`, then `"remaining_rows"`, `"failed_rows"` for retries).
  - Publishing: `query_webflow` then `publish_webflow_item` (`is_draft: true`), `query_sanity` then `publish_sanity_document`, `publish_wordpress_post` (`post_status: "draft"`, standard posts only) or `cms_template` (`action: "instantiate"`) on Slate CMS; read or ask for each target, never guess.
  - Tracking: `query_pages` (`view: "list"`, `search: "/integrations/"`, `date_range`).
- **Without Slate:** not without rebuilding the pipeline: a spreadsheet of integrations, the agent's web fetch to read docs, a keyword tool, manual or scripted drafting and the CMS's import. The tiers and template still apply.

## Procedure

1. **Get the true list.** Import the product team's list into a Sheet. Drop anything planned or retired. Mark status per row.
2. **Size demand.** Pull volume for each row's main queries. Most will be small; that's expected. Also weigh partner popularity among your buyers, sales requests and AI prompts, because these pages serve evaluators and marketplace visitors as much as search.
3. **Fill each row** with a research workflow bound to the Sheet: read your docs page and the partner's listing and return the fields in `references/row-schema-and-template.md` (objects synced, direction, frequency, triggers and actions, setup steps and time, plan required, limits), each with its source. Missing stays blank. Pilot on 5 rows, then run the rest.
4. **Have the product team verify** every row: a named person marks it verified with a date. Wrong integration facts break trust and create support tickets.
5. **Tier the rows:**
   - **Full page**: native or partner-built, live, with at least three pair-specific sections' worth of data (what syncs, 2–4 jobs, setup steps).
   - **Hub card only**: live but thin on detail. Promote it to a page once the docs fill in.
   - **Grouped page**: integrations available only through an automation platform or the API share one page per platform ("Connect <you> with <n> apps through <platform>"), never one page each.
   - Use-case rows get a page only with a proof field (a customer, a workflow, the features used).
6. **Write the jobs.** For each full-page row, list 2–4 things the pair does together as trigger and result ("when a deal closes in <partner>, <you> creates the onboarding project"). Draw them from docs, customer stories and support tickets; never invent capabilities.
7. **Generate drafts** with a workflow column using the template in the reference: the answer first, the jobs, a "what syncs" table, setup steps, requirements and limits, FAQ, related integrations, one call to action. The writing step uses only verified fields.
8. **Pilot 5 pages** (three full pages from different categories, one grouped page, one use case). Read each next to two siblings: if they differ only in the partner name, add pair-specific detail or move the row to a hub card. Check every fact against the docs.
9. **Publish** drafts in batches, confirm the field mapping, go live only with explicit approval. Build the hub: categories, search, every live integration as a card, each page linking back to the hub, its category and 3–5 related integrations, and to its docs page.
10. **Close the loop with partners.** Ask each partner to list you in their marketplace or directory and link to your page (see `marketplace-listings`).
11. **Keep it current.** When an integration changes, update the row and regenerate; when one retires, redirect its page to the category with a note. Review the set quarterly with the product team; track impressions, clicks and sign-ups per page.

## Output

```markdown
## Integration pages: <product>, <date>
Rows <n>: full pages <n>, hub cards <n>, grouped pages <n>, use cases <n>, dropped <n> (planned or retired).

### Integration Sheet status
| Integration | Status | Category | Demand (main query, vol.) | Fields filled | Verified by, date | Tier |

### Pilot review
| Page | Facts checked against docs | Pair-specific sections | Distinct from siblings | Pass/fail | Note |

### Hub and linking
Hub URL · categories · related-integration rule · docs links

### Rollout and upkeep
Batches · partner listing requests · change and retirement process · owner · measures
```

## Quality checks

- Every row came from the product team's list and was verified by a named person with a date.
- Every capability, sync direction and plan requirement on a page matches the docs; none was inferred.
- No page exists for a planned, retired or API-only integration.
- Every full page has at least three sections specific to that pair.
- Partner logos are used under the partner's brand rules.
- Nothing went live without explicit approval; every CMS target was read or confirmed.

## Common mistakes

- **Logo-wall pages.** A page with a logo, a name and "Connect <you> and <partner>" is thin and ranks for nothing.
- **A page per automation-platform app.** Thousands of near-identical "connect via <platform>" pages read as doorway pages; group them.
- **Inventing capabilities.** A model will happily describe a two-way sync that doesn't exist; use only verified fields.
- **Forgetting retired integrations.** A live page for a dead integration sends buyers into support tickets.
- **No hub.** Integration pages reachable only through the sitemap rarely rank; the hub and related links carry them.
- **Skipping the partner.** Their marketplace link and traffic often beat what search sends.

## Related skills

- `programmatic-seo`: the general method and quality controls for template pages.
- `marketplace-listings`: your listings in partners' marketplaces.
- `use-case-pages`: hand-written pages per role, industry or use case.
- `comparison-pages-at-scale`: vs and alternatives pages from the same kind of pipeline.
- `co-marketing-plan`: joint campaigns with a key partner.
- `schema-markup-generator`: structured data for the hub and pages.
