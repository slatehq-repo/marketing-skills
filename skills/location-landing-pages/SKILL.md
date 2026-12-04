---
name: location-landing-pages
description: "Plans and writes city, region and service-area pages that each say something true and specific about the business in that place: decides which locations earn a page and which fold into one areas-we-serve hub, writes each page from real local proof, sets the markup and links, and checks the set for near-duplicates before anything ships. Use when someone asks for location pages, city pages, service-area pages, a page for every town we serve, local landing pages, 'near me' pages, region or country pages, or wants to fix city pages that are all the same."
license: MIT
compatibility: "Any AI agent. Web search and page fetching help check who wins each location's results; keyword data (Semrush, Ahrefs) and Search Console exports are optional and sharpen which locations get a page."
metadata:
  title: "Location landing pages"
  category: "SEO: local, ecommerce and programmatic"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, keyword_research, web_research, query_pages, create_sheet, manage_sheet_columns, execute_sheet (Slate MCP); Brand Kit, Semrush, Web research, Search Console page data, Sheets and Publishing in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/location-landing-pages"
  author: "Slate"
  version: "1.0.0"
---

# Location landing pages

Builds location pages that help someone in that place decide, instead of doorway pages with the town name swapped. Each location must pass three tests before it gets a page: the business really serves it, people there search for the service, and there is local proof to write about. Locations that fail go on one honest areas-we-serve hub. Each page that qualifies is specified before it is written, written from its proof, and checked against its siblings for shared text before publishing. Google's spam policies name city pages that funnel to one place as doorway abuse; this skill is how to have location pages without being that. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your services and voice.

## When to use

- "Create location pages", "city pages for every town we serve", "service-area pages", "local landing pages", "near me pages", "our city pages are all the same", "pages for each office", "country pages for our SaaS".
- Service-area businesses (trades, cleaning, care), multi-location businesses (clinics, gyms, branches), and B2B companies with real regional differences (offices, local compliance, local pricing, local customers).
- Not for fixing the Business Profile, citations or reviews: use `local-seo-audit`.
- Not for hundreds of pages generated from a dataset with no local proof per page: use `programmatic-seo`, and expect it to recommend fewer pages.
- Not for language versions of the same page: use `hreflang-audit` and `transcreation`.

## What you need

Required:
- **The business and its services**, and its **base** (address or office locations).
- **The candidate locations**: towns, districts, regions or countries.

Ask for, or assume and state:
- **Job or customer records by location** for the last 12 months (counts by service). The strongest proof there is.
- **Reviews and case studies that name a place.**
- **Honest coverage**: drive time or response time from the base to each location; which services are offered where.
- **Existing location pages** and their Search Console clicks, if any.
- **The CMS** and its URL rules. Default pattern: `/areas/<town>` or `/<service>/<town>` for service-by-town pages.

If job records aren't available, the plan can still be made, but pages without proof are held back and listed as "needs proof".

## Data and tools

- **In Slate:** Brand Kit gives services, audience and voice. Semrush gives search demand for "[service] [location]" phrases. Web research reads the pages that win each location's results and the town's own pages (permits, local rules). Search Console page data shows what existing location pages earn. Sheets holds one row per location with its proof and can draft sections row by row; Publishing sends drafts to WordPress, Webflow or Sanity.
- **With the Slate MCP server:** `get_brand_context`; `keyword_research` with `view: "overview"` and `database` for each phrase's volume, and `view: "organic_results"` for who ranks; `web_research` with `action: "google_search"` and `locale`, and `action: "scrape"` for a local authority page or a competitor's town page; `query_pages` with `view: "list"` and `search` set to the location folder for existing pages' clicks and impressions. For 20 or more locations, use `create_sheet`, `manage_sheet_columns` and `execute_sheet` to draft per row, piloting the first ten.
- **Without Slate:** a keyword tool for demand (or Google's autocomplete and "people also ask" for a rough signal, labelled as such), web search and fetch for the results and local sources, a Search Console Performance export by page, and a spreadsheet.

## Procedure

1. **List the candidates** with the base, the services and the honest coverage for each.
2. **Qualify each location.** It gets its own page only when all three hold:
   - **Served**: the business works there now, within its real drive or response time.
   - **Demand**: people search for the service with that location, or search "near me" from there. Check volume for "[service] [location]"; for small towns with no measurable volume, use the business's own enquiries from there.
   - **Proof**: at least two of: jobs or customers there (counts by service); reviews naming the place; a case study; photos from local work; staff based there; a local condition that changes the work (permits, building age, climate, a local rule or rebate) from a source you can link; a local price difference.
   Write the result per location: qualified, or hub-only with what would earn a page ("five more jobs and one review naming it").
3. **Plan the set.** One hub listing every served location with one true line each. Pages only for qualified locations. Service pages stay the parents; a service-by-location page (`/boiler-repair/leeds`) needs proof for that exact pair. One page per search: the homepage and a location page must not both target "[service] [town]".
4. **Specify each page before writing.** URL, the question it answers first ("Who can repair a boiler in Leeds today?"), its proof, how it differs from its siblings, who wins the results now, the call to action. The "differs because" line is the doorway test: if it can't be filled with something true, the location goes back to the hub.
5. **Write from the proof.** Sections in `references/page-anatomy.md`: answer first; the work done there; what's different about this place; proof; coverage and response; pricing structure; real questions; contact. Any paragraph that would read the same on another town's page, or another trade's site, gets cut or replaced with substance about the work.
6. **Set the markup.** One business entity for the company. A physical location page carries a `LocalBusiness` with that location's real address; a service-area page uses `areaServed` on the service and never an invented address. No star ratings marked up from your own reviews; nothing in the markup that the page doesn't show. Examples in the reference.
7. **Link the set.** Each location page links to the services done there and to the hub; service pages link to the locations where the work happens; nearby location pages link to each other only when it helps someone choose. Every page is reachable within three clicks.
8. **Check for duplicates.** Compare every pair of pages with the location names masked. If more than about 30% of sentences are shared, fix the template or the proof behind it, not one page by hand. Then the read test: open two pages at random; would someone who read the first learn something new on the second? If not, merge them.
9. **Publish in waves.** The hub and the strongest 3–5 pages first; more when those are indexed and showing impressions.
10. **Measure and prune.** After 60–90 days indexed, a page with no impressions gets more proof, a merge into the hub, or a redirect to the nearest real page. For existing copied pages: rebuild the ones that still earn clicks, redirect the ones that earn nothing, in one hop, and update links and the sitemap.

## Output

```markdown
## Location pages: <business>, <date>

### Qualification
| Location | Served (time from base) | Demand (volume or enquiries) | Proof items | Verdict | What would earn a page |

### The set
| URL | Create / improve / redirect | Question it answers first | Differs from siblings because |

### Page drafts
<per page: copy, title, meta description, JSON-LD>

### Duplicate check
| Page pair | Shared sentences (names masked) | Result |

### Launch and review
Wave 1: <pages>. Review date: <date>. Prune rule: no impressions after 90 days → <action>.
```

## Quality checks

- Every page has at least two proof items, each traceable to records, a dated review, a linked source or the owner's confirmation.
- No page claims a response time, price or guarantee the owner hasn't confirmed.
- No pair of pages shares more than about 30% of sentences once names are masked.
- Markup matches what the page shows; no invented addresses; no self-served review stars.
- Every page has links in and out, and appears on the hub.
- Hub-only locations are listed with the reason, so nothing is dropped silently.

## Common mistakes

- **One page per town on the map.** Pages for places the business doesn't really serve are doorway pages by definition.
- **Swapping the town name in one template.** Search engines see the shared text; readers see nothing new.
- **Filler about the call or booking process.** "What to expect when you call" reads safe and says nothing. Write about the work.
- **Local trivia.** Population, founding year and landmarks don't change the job; cut them.
- **Multiplying services by towns** because the template makes it easy. Each pair needs its own proof.
- **Leaving dead pages up.** Pages with no impressions after months dilute the ones that work; merge or redirect them.

## Related skills

- `local-seo-audit`: the Business Profile and citations that go with these pages.
- `local-competitor-map`: which areas are winnable before choosing pages.
- `programmatic-seo`: large page sets from structured data, with the same quality gates.
- `schema-markup-generator`: the LocalBusiness and Service markup.
- `internal-linking-optimizer`: link the set into the rest of the site.
- `site-architecture-planner`: where the hub and pages sit in the site.
