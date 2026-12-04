---
name: site-architecture-planner
description: "Plans the structure of a site or a section: which pages exist, which topics earn their own URL, the URL pattern for each page type, the page hierarchy, header and footer navigation, breadcrumbs, hub pages and the redirects a restructure needs. Delivers a page tree, a URL map and a navigation spec a developer can build from. Use when someone asks for site architecture, information architecture, URL structure, how to organise a blog, docs or resources section, what goes in the main menu, a page plan for a new site, or a restructure of an existing one."
license: MIT
compatibility: "Any AI agent. Reading the current site and its sitemap needs web fetch; keyword data (Semrush, Ahrefs) and Search Console exports are optional and sharpen which pages to create or keep."
metadata:
  title: "Site architecture planner"
  category: "SEO: technical"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_pages, keyword_research (Slate MCP); Brand Kit, Web research and Search Console page data in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/site-architecture-planner"
  author: "Slate"
  version: "1.0.0"
---

# Site architecture planner

Designs how a site or section is organised: the pages it needs, the URL of each, how deep each sits, how people and crawlers reach it, and what happens to the URLs that change. The result is a page tree, a URL map and a navigation spec that a developer can build and an SEO lead can defend. Unlike a generic sitemap sketch, it decides which topics earn their own URL by intent (one page per distinct search need, never one per keyword), protects the URLs that already carry traffic and links, and works within the CMS's URL rules. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your products, audiences and competitors.

## When to use

- "Plan our site architecture", "information architecture", "what should our URL structure be", "how should we organise the blog / docs / resources", "what goes in the main menu", "page plan for the new site", "we're restructuring the product pages", "we're adding a second product / audience / language".
- Before a new site or redesign is built, or when a section has grown into a flat pile of pages nobody can navigate.
- Not for crawl and index faults on a live site: use `technical-seo-audit`.
- Not for adding links inside existing content: use `internal-linking-optimizer`.
- Not for deciding topics from keyword data: use `topic-cluster-map` first, then plan where the clusters live here.
- Not for executing a URL move: once this plan changes URLs, run `site-migration-seo-plan`.

## What you need

Required:
- **The site or section** in scope, and **what the business sells to whom**, in a sentence.
- **New build or restructure.** For a restructure, the current URL list (the sitemap is enough).

Ask for, or assume and state:
- **Audiences and offers**: products, plans, use cases, industries, integrations, locales. Default: what the homepage and pricing page show.
- **Pages that must keep their URL**: those with organic traffic or backlinks. If unknown, find them in step 2.
- **Platform rules**: fixed prefixes and slug rules in the CMS (Shopify's `/products/` and `/collections/`, a CMS collection's folder, a hosted blog's path). Default: no constraints, flagged as an assumption.
- **Growth plans** for the next 12 months (new product, new market). Structure for what's coming, not only what exists.
- **Optional**: keyword research or topic clusters, which decide what earns its own page.

## Data and tools

- **In Slate:** Brand Kit gives products, audiences and competitors. Web research reads the current navigation and lists sitemap URLs for your site and for competitors (how the category is usually organised). Search Console data on the Pages screen shows which pages carry clicks and must keep their URL. Semrush and Ahrefs give search demand for a candidate page when you want it.
- **With the Slate MCP server:** `get_brand_context` for the brand; `web_research` with `action: "sitemap"` (raise `limit` above the default 100 for real sites; `include_string` to list one section) and `action: "scrape"` with `extract_mode: "json"` and a `prompt` such as "list every header, footer and breadcrumb link with its label and URL"; `query_pages` with `view: "list"` sorted by `gsc.clicks` for the pages to protect; `keyword_research` with `view: "overview"` to check demand for a candidate page (uses credits).
- **Without Slate:** the agent's web fetch for the sitemap and navigation, a Search Console Performance export (Pages tab, last 12 months) for traffic, and a Semrush or Ahrefs export for backlinks and demand. Without keyword data, decide pages by intent and audience, and label demand as "not measured".

## Procedure

1. **Frame the job.** Write: scope, new or restructure, audiences, offers, platform rules, growth plans. Confirm inferences in one message.
2. **Inventory what exists** (restructure only). Group current URLs by type (product, solution, article, docs, legal). Mark pages with organic clicks in the last 12 months or external links: they keep their URL unless there is a strong reason, and every change needs a redirect.
3. **List the pages the business needs.** Core (home, product or features, pricing, about, contact, legal), then one page per real audience, use case or industry you sell to, integrations, comparisons, proof (customers, case studies), resources (blog, guides, docs, glossary, templates), company (careers, press). Tier each: build now, next quarter, later.
4. **Decide what earns its own URL.** A topic gets a page when it has its own intent (its search results show different pages from its neighbours') and either search demand or a sales or support need. Two topics with the same results share one page. Never one page per keyword variant.
5. **Set the hierarchy.** Core pages at one level (`/pricing`). Collections at two (`/integrations/slack`, `/customers/acme`). A third level only for large libraries (`/docs/api/authentication`). Nest a page under a parent only when the parent is a real page that lists its children. Aim for every important page within three clicks of the homepage; treat that as a guideline, not a law.
6. **Write the URL rules.** Lowercase, hyphens, short descriptive words; no dates in evergreen content, no IDs, no file extensions, one trailing-slash policy; plural folder names used consistently (`/integrations/`, `/templates/`); one folder per content type, not per tag (`/blog/<slug>`, with topic hubs as pages rather than nested folders); languages as folders (`/fr/`); no parameters on indexable pages. Respect the platform's fixed prefixes.
7. **Design the navigation.** Header: 5 to 7 top items in the customer's words, the main call to action on the right; a mega menu only when a menu has more than about 15 destinations. Footer: grouped columns (product, solutions, resources, company, legal). Breadcrumbs on every page two levels down, matching the URL path. Every menu item must be a crawlable `<a href>` link, and the mobile menu must contain the same links.
8. **Plan hubs and link rules.** Every collection gets an index page linking to all its children; each child links back to its parent and to 2 to 4 siblings; commercial pages get links from the articles that discuss their topic. Every new page launches with its hub listing plus at least three contextual links.
9. **Handle listings** (stores, directories, large blogs). Decide which filter combinations deserve indexable URLs (those people search for, such as "waterproof hiking boots"); keep the rest out of the index with noindex or by not linking crawlable URLs to them. Paginated pages each get their own URL and a self-referencing canonical.
10. **Map redirects** (restructure only). Every changed URL gets a 301 to its new URL in one hop. Pages removed with no equivalent return 410, or redirect to the closest relevant page, never all to the homepage. If more than about 50 URLs move, or the domain changes, hand the map to `site-migration-seo-plan`.
11. **Walk the tree.** Check click depth, look for parents with a single child (collapse them), two pages for one intent (merge them) and URLs that break the rules. Fix before handing over.

## Output

```markdown
## Site architecture: <site or section>, <date>
Scope: <new / restructure>. Assumptions: <platform rules, demand measured or not>.

### Page tree
/ (Home)
├── /product
│   ├── /product/<feature>
├── /solutions/<audience>
├── /pricing
├── /integrations  (hub)
│   └── /integrations/<tool>
└── /blog  (hub)
    └── /blog/<slug>

### URL map
| Page | URL | Type | Parent | Nav location | Priority | Status (new / keep / move / merge / remove) | Intent or target query |

### URL rules
- <the 6-8 rules from step 6, with this site's patterns>

### Navigation
Header: <items, in order, with URLs>. Footer: <columns and links>. Breadcrumbs: <templates that show them>.

### Linking rules
- <hub and sibling rules, launch rule for new pages>

### Redirect map (restructures)
| Old URL | New URL | Type (301 / 410) | Reason |

### Open questions
- <decisions the team must make>
```

A diagram (Mermaid `graph TD`) is optional when the user wants a visual.

## Quality checks

- Every important page is within three clicks of the homepage, or the plan says why not.
- No two URLs serve the same intent; every merge is listed.
- Every changed URL that had traffic or links has a 301 in the redirect map, one hop.
- Every URL follows the written rules and the platform's fixed prefixes.
- Navigation labels use the customer's words, and every menu item is a crawlable link.
- Demand claims cite a data source; where demand wasn't measured, the plan says so.

## Common mistakes

- **One page per keyword.** It creates thin pages that compete with each other. Plan by intent.
- **Deep folders for neat taxonomy.** `/resources/blog/marketing/seo/post` buries content; keep folders shallow and use hub pages for topics.
- **Changing URLs that already rank.** A tidier URL rarely beats lost links and history; keep it unless the gain is clear.
- **Menus built in JavaScript click handlers.** Crawlers follow `<a href>` links, not buttons.
- **Ignoring the CMS.** A plan the platform can't produce gets rebuilt by the developer, badly. Check fixed prefixes first.
- **Folders without a page.** If `/solutions/` exists in URLs, `/solutions` must be a real page, not a 404.

## Related skills

- `topic-cluster-map`: decide the topics and clusters before placing them.
- `pillar-content-architecture`: plan the pillar and supporting pages inside one section.
- `internal-linking-optimizer`: add the contextual links the plan calls for.
- `site-migration-seo-plan`: execute the redirects when many URLs move.
- `keyword-cannibalization-check`: find live pages that already compete for one intent.
- `technical-seo-audit`: check the built site against the plan.
