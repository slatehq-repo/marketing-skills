---
name: glossary-pages
description: "Builds a glossary of category terms at scale: picks the terms worth a page from search demand and the words buyers actually use, writes every entry to one tested template row by row, links each entry to related terms and product pages, and publishes the set as CMS drafts. Use when someone asks for a glossary, a 'what is' hub, definition pages, an industry dictionary, glossary SEO, or wants to own the category's vocabulary in search and AI answers. Requires Slate (slatehq.com): Sheets with workflow columns, Workflows, keyword data and CMS publishing."
license: MIT
compatibility: "Requires Slate: Sheets and Workflows write the entries row by row, Semrush data sizes each term, web research reads the results for each term, and Publishing sends drafts to WordPress, Webflow or Sanity. Works in the Slate app or through the Slate MCP server."
metadata:
  title: "Glossary pages"
  category: "SEO: local, ecommerce and programmatic"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_brand_context, keyword_research, web_research, create_sheet, edit_sheet_rows, import_csv_to_sheet, manage_sheet_columns, save_workflow, publish_workflow, execute_sheet, get_sheet_execution_state, get_sheet_rows, publish_wordpress_post, publish_webflow_item, publish_sanity_document, query_pages (Slate MCP); Brand Kit, Semrush, Web research, Sheets, Workflows and Publishing in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/glossary-pages"
  author: "Slate"
  version: "1.0.0"
---

# Glossary pages

Builds a glossary that earns its place: a set of term pages where each entry answers "what is X" better than a dictionary, shows how the term works in the reader's job, and links to the next useful page. Terms are chosen from search demand and from the words buyers and the product actually use, every entry is written from one template that was tested on ten rows first, and the whole set is interlinked before anything is published. A generic attempt produces fifty thin definitions with no links and no reason to exist; this produces a hub that search engines and AI answers can cite.

> **Requires Slate.** This skill runs on Sheets with workflow columns, Workflows, Semrush keyword data and CMS publishing from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Build us a glossary", "we need 'what is' pages", "definitions hub", "a dictionary of industry terms", "glossary SEO", "we want to own the category vocabulary", "AI answers define our terms using competitors' pages".
- A new category or product with its own vocabulary, or an existing glossary that is thin, unlinked or out of date.
- Not for one long explainer on a big topic: use `seo-article-writer`.
- Not for templated pages built from another dataset (locations, integrations, use cases): use `programmatic-seo`, `integration-pages-at-scale` or `location-landing-pages`.
- Not for publishing pages that are already written: use `bulk-content-publishing`.

## What you need

Required:
- **The site and what it sells**, in a sentence, and the **market** (country and language).
- **The CMS** the glossary will live in (WordPress, Webflow, Sanity or other) and the URL pattern, for example `/glossary/<term>`.

Ask for, or assume and state:
- **Size of the first wave**: default 40–80 terms. A first wave over 150 rarely gets a proper review.
- **Term sources**: product docs, the app's own labels, sales and support vocabulary, an existing glossary. If none are given, use the site, competitors' glossaries and question keywords (step 2).
- **Style rules**: voice, words to avoid, how to name the product. Default: the Brand Kit.
- **Reviewer**: who checks facts, formulas and product claims before publishing. Required before step 9.

## Data and tools

- **In Slate:** Brand Kit gives products, audience, competitors and voice. Semrush and Ahrefs give volume, difficulty and question keywords for each term. Web research reads the results page for a term, competitors' glossaries and the site's sitemap. Sheets holds one row per term and runs a published workflow on each row; Workflows holds the entry writer. Publishing sends entries to WordPress, Webflow or Sanity (Strapi in the app) as drafts. Search Console page data shows how entries perform after launch.
- **With the Slate MCP server:** `get_brand_context` for the brand. `keyword_research` with `view: "overview"` (and `database` for the market) for volume and difficulty, `view: "related"` with `keyword_type: "questions"` for the questions people ask about a term, and `view: "organic_results"` for who ranks. `web_research` with `action: "sitemap"`, the competitor's `sitemap_url` and `include_string: "glossary"` to list its entries, `action: "google_search"` to read a term's results, `action: "scrape"` to read a page. Build the sheet with `create_sheet` (columns in one call), seed rows with `edit_sheet_rows` (`mode: "add"`) or `import_csv_to_sheet`. Save the writer with `save_workflow`, then `publish_workflow`: sheets run only published workflows. Add the writer column with `manage_sheet_columns` (`action: "add"`, `kind: "workflow"`, `config_json` holding the `workflow_id` and every input bound to a column). Run with `execute_sheet` (`scope: "column"`, `selectionMode: "first_rows"`, `rowLimit: 10` for the pilot, then `"remaining_rows"`; `"failed_rows"` for retries), watch `get_sheet_execution_state`, read results with `get_sheet_rows`. Publish with `publish_webflow_item` (`action: "createPage"` into the glossary collection, `is_draft: true`), `publish_sanity_document` (`action: "createDocument"` with the glossary `document_type`) or `publish_wordpress_post` (`action: "createPost"`, `post_status: "draft"`, `categories` set to the glossary category; it writes standard posts, not pages or custom post types). After launch, `query_pages` with `view: "list"` and `search: "/glossary/"`. Keyword pulls and sheet runs use workspace credits.
- **Without Slate:** a spreadsheet and your agent can write about 20–30 entries one by one. Past that you are rebuilding the pipeline: a keyword API for every term, a script that sends each row through the template, a link pass, and the CMS API for drafts. Without keyword data, choose terms by relevance only and label demand "not measured".

## Procedure

1. **Ground the job.** Read the Brand Kit or ask: what the product does, for whom, the three to five problems it solves. Check whether a glossary exists (sitemap). Write the URL pattern, the CMS fields an entry needs and the reviewer's name.
2. **Collect 150–400 candidate terms.** From the product (feature names, metrics it reports, settings), the buyer's job (concepts, methods, regulations, standards), sales and support vocabulary, competitors' glossaries (their sitemaps), and question keywords ("what is …", "… meaning", "… vs …", "how to calculate …"). One row per term; merge synonyms into one row with aliases.
3. **Size and filter.** Pull volume and difficulty for each term and its main question form. Score relevance 0–3 (3: the product measures, does or fixes it; 2: part of the buyer's daily job; 1: general industry term; 0: unrelated). Keep a term when relevance is 2–3, or relevance is 1 and volume is above the median of your list. Keep low-volume terms that other entries need to link to. Drop competitor brand names and terms only a dictionary needs.
4. **Decide the format per term.** Read the top results for the larger terms. If the top five are long guides (1,500 words or more, many sections), mark the term "article" and hand it to `seo-article-writer`: a 400-word entry will not compete. If they are dictionaries and short definitions, it is a glossary entry.
5. **Group into families** of 5–15 terms (for example "pricing metrics", "compliance terms"). Families drive the index page and the related-term links.
6. **Write and approve the template.** One template for every entry, in `references/entry-template.md`: answer-first definition of 40–60 words, why it matters, an example, formula if it is a metric, common confusions, how the product relates (only when true), 3–6 related terms, two or three real questions, title and meta. Write three entries by hand from it and get the reviewer's yes before building anything.
7. **Build the sheet and the writer.** Columns: term, aliases, slug, family, volume, KD, questions, related terms, product page, notes from the results page, entry (workflow output), check (workflow output), status. Seed every row before running anything. The writer workflow reads the term's top results, drafts to the template and returns the fields as JSON; a second workflow column checks each entry against the checker rules in the reference.
8. **Pilot ten rows, then scale.** Run the first ten. Read every one against the quality checks. Fix the template or the prompt, never single rows, and rerun the ten. Before the full run, state the arithmetic (rows × workflow runs) and get a yes. Retry only failed rows.
9. **Interlink the set.** Each entry links to 3–6 related entries (same family first), one product or feature page when it fits, and the index. Link the first mention only. Every slug in a link must exist in the set or on the site; no entry may have zero links in. Build the index: A–Z plus by family, each term with its one-line definition.
10. **Review and publish in batches.** The reviewer checks facts, formulas and product claims; anything unverified comes out. Publish 20–30 entries at a time as drafts in the CMS; a person sets them live. Add the glossary to the sitemap.
11. **Measure and prune.** After 8–12 weeks, read each entry's impressions and clicks. Entries at positions 5–20 get a better example or more questions answered. Entries with no impressions after four months are merged into a related entry with a redirect, or removed from the sitemap if they exist only for linking.

## Output

The sheet (one row per term, all columns filled), the published drafts, and a short report:

```markdown
## Glossary: <site>, <market>, <date>
Wave: <n> terms in <n> families. Data: Semrush via Slate, pulled <date>.

### Terms
| Term | Family | Volume | KD | Relevance | Format (entry/article) | Status |

### Link map
| Entry | Links out (terms) | Links in (count) | Product page |

### Run log
Pilot: <10 rows, faults found, what changed>. Full run: <succeeded / failed / retried>.

### Next
Articles handed off: <terms>. Review owner: <name>. Re-check date: <date>.
```

## Quality checks

- Every volume and difficulty number names its source and pull date; terms with no data say "not measured".
- Every entry opens with a definition a reader could quote on its own, in 60 words or fewer.
- No entry claims a product feature the Brand Kit or the product docs don't confirm.
- Formulas were checked by the reviewer; units and examples add up.
- Every entry has at least three links out and at least one link in; no link points to a missing slug.
- Two entries never define the same thing: aliases are merged.
- The pilot was reviewed before the full run, and the full run's failures were retried or listed.

## Common mistakes

- **Choosing terms by volume alone.** "Marketing" has volume and no buyer; "pipeline coverage ratio" has less and leads to a demo.
- **One-line definitions.** They lose to dictionaries. Add the example, the confusion people have and how it shows up in the job.
- **A product pitch in every entry.** Mention the product only where it measures or solves the term, in one or two sentences.
- **Fixing rows by hand.** If ten rows share a fault, the template or prompt is wrong. Fix it there and rerun.
- **Publishing without links.** Unlinked entries are orphans; the index and related-term links are what make a glossary rank as a set.
- **Writing articles as entries.** When the results page is full of long guides, a short entry won't compete: plan an article.

## Related skills

- `programmatic-seo`: templated pages from other datasets, with the same pilot-first method.
- `keyword-research`: the wider keyword plan the glossary sits in.
- `topic-cluster-map`: where the glossary families link into pillar pages.
- `internal-linking-optimizer`: link the glossary into existing articles and product pages.
- `schema-markup-generator`: structured data for the entries and the index.
- `bulk-content-publishing`: publish large approved batches to the CMS.
- `editorial-qa`: a deeper review pass on entries before they go live.
