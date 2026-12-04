---
name: use-case-pages
description: "Plans and writes use-case, role and industry pages that each earn their place: picks which pages to build from customer, deal and search evidence, sets one taxonomy and URL pattern, and writes each page around that audience's job, workflow, objections and proof from their own segment, with most of the copy specific to the page instead of a swapped name. Use when someone asks for use case pages, solutions pages, industry pages, pages per role or persona, '<product> for <industry>' pages, or wants to turn customer stories into segment pages."
license: MIT
compatibility: "Any AI agent. Web fetch helps to read the product's own pages and competitors' solutions pages; keyword data and the CRM sharpen the page choice but aren't required."
metadata:
  title: "Use case pages"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, keyword_research, web_research, query_pages, create_artifact (Slate MCP); Brand Kit, Calls, Knowledge Base, HubSpot sync and Pages and site analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/use-case-pages"
  author: "Slate"
  version: "1.0.0"
---

# Use case pages

Use case, role and industry pages answer the visitor's first question, "is this for someone like me?", with their own job, their own words and a customer who looks like them. Most solutions pages fail it: the same feature list with the industry name swapped in, a stock photo and no proof from that segment. This skill decides which pages deserve to exist (enough customers, a distinct workflow, proof you can show), keeps one clean taxonomy so pages don't compete with each other, and writes each page so that most of it could only belong on that page. In [Slate](https://slatehq.com) it also reads your Brand Kit for products, audiences and differentiators.

## When to use

- "Write use case pages", "solutions pages for our industries", "a page for each persona", "<product> for agencies / healthcare / finance teams", "turn our case studies into industry pages", "our solutions pages don't convert".
- After a new segment shows traction, before a vertical campaign, when sales asks for a page to send to one kind of buyer.
- Not for dozens or hundreds of templated pages from a dataset: use `programmatic-seo`.
- Not for one page per integration: use `integration-pages-at-scale`.
- Not for "<you> vs <competitor>" pages: use `comparison-pages-at-scale`.
- Not for a single campaign landing page: use `landing-page-copy`.

## What you need

Required:
- **The product** and its main capabilities.
- **Customer evidence by segment**: which industries, roles or jobs your customers come from, roughly how many in each, and the case studies, quotes or results you have for each.

Ask for, or assume and state:
- **Existing pages** on the site for any segment, with their URLs.
- **Call notes, reviews or interview transcripts** from each segment, for their words.
- **Logo and quote permissions**: which customers can be named.
- **Search demand** for "<category> for <segment>" and job-based terms, if keyword data is available.
- **The CTA per segment**: free trial, template, demo with industry data.

## Data and tools

- **In Slate:** Brand Kit gives products, audiences and differentiators. Calls (app only) finds what customers in a segment said, in their words. Knowledge Base (app only) holds case studies and interview notes. HubSpot sync (app only) shows customers and deals by industry. Semrush and Ahrefs give search demand and show which page types rank. Pages and site analytics show how existing solutions pages perform.
- **With the Slate MCP server:** `get_brand_context` for products, audiences and proof. `keyword_research` with `view: "overview"` for demand on "<category> for <segment>" terms, `view: "related"` for the job terms, and `view: "organic_results"` to see whether results are product pages or articles. `web_research` with `action: "scrape"` to read your current pages and competitors' solutions pages. `query_pages` with `view: "list"` and `search` (for example `"/solutions"`) for traffic and key events on existing pages. `create_artifact` to save drafts. Calls, Knowledge Base and CRM data aren't available through MCP; use the Slate app or paste them.
- **Without Slate:** a CRM export by industry and role, case studies and call notes pasted, and the agent's web fetch for pages. Keyword data is optional; without it, choose pages on customer evidence alone and say so.

## Procedure

1. **List the candidates** on three axes: *use cases* (jobs, such as "monthly reporting"), *roles* (such as "content leads"), *industries* (such as "B2B SaaS", "agencies"). Take them from customer counts, deal notes, product usage and what sales asks for, then add search terms if you have them.
2. **Score each candidate 0–2** on: revenue weight (share of customers or pipeline), proof (a named customer or result from that segment), a distinct story (different workflow, pains, integrations or rules), search demand, and sales need. Build a page when the total is 6 or more **and** proof and distinct story are each at least 1. Otherwise merge it into a broader page or add a section to an existing one, and say which.
3. **Fix the taxonomy.** One primary axis in the navigation; the other two cross-link. One URL pattern per axis, for example `/use-cases/<job>`, `/industries/<industry>`, `/roles/<role>`. Check for overlap: two pages answering the same visitor intent ("for marketers" and "marketing use case") become one.
4. **Research each page:** the job and its trigger, today's workaround and its cost, pains in the audience's words with sources, their vocabulary, the integrations or compliance rules they need, the objections they raise, the alternatives they consider, and the CTA that fits them.
5. **Write each page** in this order:
   - *Hero:* H1 with the outcome for this audience in their words; a subhead with how; the CTA; a visual of their workflow with realistic example data.
   - *Proof bar:* logos from this segment, only with permission.
   - *Problem:* 2–3 pains specific to them and what the workaround costs.
   - *How it works for them:* 3–4 steps showing their workflow, not a generic tour.
   - *Capabilities:* 3–6, each tied to one of their jobs.
   - *Customer story:* one customer from the segment, with a result and a quote.
   - *Integrations and requirements* they ask about.
   - *FAQ:* 3–6 of their real objections with direct answers.
   - *Closing CTA* and links to related use cases.
6. **Apply the uniqueness rule.** At least about 60% of each page's words must be specific to its audience. A page that only swaps the industry name is a doorway page: thin for search and unconvincing for buyers. Don't publish it.
7. **Handle missing proof honestly.** Without a customer from the segment, show the workflow with realistic example data and use proof from the closest segment, labelled as such; or wait until you have one. Never invent a logo, a quote or a metric.
8. **Set the search basics** per page: one primary term (with volume when known), a title of 60 characters or fewer, a meta description, internal links from the product pages, relevant blog posts and the matching case study, and FAQ markup only for FAQs visible on the page.
9. **Plan the measure:** key events per page (trial, demo request, template use) at 60 and 90 days against the site's average for product pages.

## Output

```markdown
## Use case pages: <product>, <date>

### Page set
| Page | Axis | URL | Revenue | Proof | Distinct | Search | Sales | Total | Decision |
Merged or deferred: <candidate → where it goes, why>.

### Page: <title>
Audience: <…>. Primary term: <…> (<volume, source / not checked>). CTA: <…>.
Title tag (<n> chars): <…>  Meta description: <…>

<H1>
<subhead>
[CTA]
Proof bar: <logos with permission>
## <Problem heading>
…
## How it works for <audience>
1. …
## <Capabilities heading>
…
## <Customer story heading>
<story, result, quote, source>
## Questions <audience> ask
…
Specific copy: <about n>% of the page.
Internal links in: <pages>. Out: <pages>.
```

## Quality checks

- Every built page passed the score with proof and distinct story of at least 1, and the decision is written down.
- Each page names a customer, result or quote from its own segment, or labels the proof as from a neighbouring one.
- No two pages target the same intent or primary term.
- At least about 60% of each page's copy is specific to its audience.
- Logos and named quotes have permission; every number has a source.
- The H1, title and CTA use the audience's words, checked against calls or reviews.

## Common mistakes

- **Find-and-replace pages.** "<Industry> teams love our dashboards" on twelve pages convinces nobody and reads as thin content to search engines. Write from each segment's workflow.
- **Pages for segments you don't serve well.** A page for an industry with no customers and missing features creates churn. Build where the proof is.
- **The global feature list on every page.** Show the four capabilities this audience uses, in their order.
- **Overlapping axes.** A role page and a use-case page for the same people split traffic and confuse navigation. Pick one.
- **Proof from the wrong segment, unlabelled.** A healthcare buyer notices a retail case study. Label it or find the right one.

## Related skills

- `case-study-writer`: the segment's customer story the page depends on.
- `icp-and-personas`: the roles and segments behind the taxonomy.
- `call-insights`: the customer language for each page.
- `landing-page-copy`: a single campaign page for one segment.
- `programmatic-seo`: many templated pages from a dataset.
- `integration-pages-at-scale`: one page per integration.
- `keyword-research`: search demand for the job and segment terms.
