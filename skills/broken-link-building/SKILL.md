---
name: broken-link-building
description: "Finds dead pages that other sites still link to (on competitors' sites or anywhere in your niche), checks what each page used to say, decides whether you have or can build a better replacement, and drafts short outreach that tells each linking site about the broken link and offers your page. Use when someone asks for broken link building, dead link outreach, replacing competitors' 404 pages, finding broken backlinks on other sites, or resource page link building. Needs backlink data: built into the Slate app (slatehq.com), or connect Ahrefs or Semrush."
license: MIT
compatibility: "Needs broken-backlink data for competitor domains (links pointing at their 404 pages) and the linking pages. Built into the Slate app (Ahrefs and Semrush); the Slate MCP server can read pages and authority but not link lists. Otherwise Ahrefs or Semrush through their API, MCP server or CSV exports. Without backlink data, a resource-page method with web search still works on a smaller scale."
metadata:
  title: "Broken link building"
  category: "SEO: links and authority"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "web_research, competitor_research, get_brand_context, import_csv_to_sheet, save_task (Slate MCP); Ahrefs and Semrush broken backlinks and backlinks in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/broken-link-building"
  author: "Slate"
  version: "1.0.0"
---

# Broken link building

Finds pages that have died while other sites still link to them, and gives those sites a reason to link to you instead: you tell them about the broken link (a fix they need) and offer a page that does the job the dead one did. The best opportunities are dead pages with many linking sites, because one replacement page then serves dozens of prospects. The skill checks what each dead page actually contained before matching it, so the offer is a real replacement and not a loosely related page.

> **Needs live data.** Broken backlinks and the pages that link to them don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in the Slate app, where Ahrefs and Semrush link data is built in, or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`) to read pages and check authority (link lists aren't in the MCP server yet). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Ahrefs or Semrush through their API or MCP server, or export their broken-backlink reports.

## When to use

- "Broken link building", "find dead links we could replace", "competitors' 404 pages with backlinks", "resource page link building", "dead link outreach".
- When you have (or can build) solid resources on topics other sites already link to: guides, statistics pages, tools, templates.
- Not for your own dead pages that have backlinks (redirect them): use `broken-link-fixer`.
- Not for sites linking to competitors' live pages: use `link-gap-analysis`.
- Not for deciding which new asset to build from scratch: use `linkable-asset-ideas`.

## What you need

Required:
- **Your domain** and the topics you can credibly cover.
- **Where to look**: 2–5 competitor or niche domains (sites in your space that publish a lot and have closed, moved or pruned content), or a topic for the resource-page method.

Ask for, or assume and state:
- **Your linkable pages**: existing guides, data, tools or templates that could serve as replacements. If missing, scan your sitemap.
- **Build capacity**: can you write or update a page to fit a strong opportunity? Default: yes, for the top 3.
- **Minimum linking domains per dead page**: default 5; 3 for a niche B2B market.

## Data and tools

- **In Slate:** Ahrefs and Semrush in the Slate app list broken backlinks for any domain: links pointing at its pages that now return 404 or similar, with the linking page, anchor and the linking site's rating. Run it on competitor domains, not just your own. Web research reads the linking pages and searches for resource pages.
- **With the Slate MCP server:** broken-backlink lists aren't available through MCP yet; pull them in the Slate app or paste an export. Then: `import_csv_to_sheet` to group rows by dead URL; `web_research` with `action: "scrape"` to read each linking page and confirm the link is still there, and to read the Wayback Machine copy of the dead page; `action: "google_search"` for resource pages (`"<topic>" inurl:resources`, `"<topic>" "useful links"`); `action: "sitemap"` to list your own candidate replacement pages; `competitor_research` with `view: "overview"` for a linking domain's authority and traffic; `save_task` to schedule follow-ups.
- **Without Slate:** Ahrefs (broken backlinks report on the competitor domain, or Best by links filtered to 404) or Semrush backlink exports. Check a URL's status with the agent's web fetch or a browser, and old content at web.archive.org. Without any backlink data, use the resource-page method in step 2b.

## Procedure

1. **Pick the domains.** Competitors and niche publishers with large, older content libraries lose the most pages. Confirm the list, minimum linking domains and your replacement pages in one message.
2. **Find dead pages with links.**
   - **a. From backlink data:** pull broken backlinks for each domain. Group by dead target URL and count distinct linking domains. Keep dead URLs at or above the minimum.
   - **b. From resource pages (no backlink data needed):** search for resource and links pages on your topic, read each one, and test its outbound links. Keep links that return 404, 410, a dead domain, or a redirect to an unrelated homepage. This finds fewer, but each one is confirmed on the page.
3. **Confirm the page is really dead.** A server error or timeout today may be temporary: retest after 24 hours. A redirect to a relevant live page is not dead; skip it.
4. **See what it used to be.** Read the last archived copy: the topic, the format (guide, stats page, tool, template), the date and the specific facts or sections linkers relied on. Read 3–5 linking pages to see what they cite it for ("source for this statistic", "template for X").
5. **Match a replacement.** For each dead page decide:
   - **Ready**: you have a page that covers what linkers cited it for. Note any small update (a missing section, a current date).
   - **Build**: no page yet, but the topic fits your expertise and 10 or more domains link to the dead page. Write or update a page that covers the same job, better and current.
   - **Skip**: off-topic for you, a news item tied to its moment, or a tool you can't reproduce.
   Never offer a page that only shares keywords with the dead one.
6. **Qualify the linking pages.** Keep pages that are live, still contain the broken link, sit on sites with real traffic and editorial standards, and are maintained (updated in the last two years, or with comments or a named owner). Drop scraper copies, forum posts, and pages with hundreds of outbound links.
7. **Find the person.** The page's author or the site's editor from the byline, about page or contact page. Mark a guessed address as unverified; don't send to it without checking.
8. **Draft the outreach** (for the user to approve and send):
   - Subject naming their page, not your brand.
   - First, the fix: which link is broken and where on their page (the section or anchor text).
   - Then one replacement option: your URL and one line on why it fits what they cited.
   - Under 120 words, no flattery, one follow-up after 7–10 days, then stop.
9. **Track** each row: dead URL, linking page, contact, sent date, follow-up date, outcome, live link check. Review reply and win rates after the first 30 sends; if they're low, the replacements don't fit well enough.

## Output

```markdown
## Broken link building: <domains or topic>, <date>
Data: <Ahrefs/Semrush via Slate app / export / resource-page search>, pulled <date>.

### Dead pages worth replacing
| Dead URL | Linking domains | What it was (format, topic, last seen) | What linkers cite it for | Your replacement | Status (ready/build/skip) |

### Outreach list (top <n>)
| Linking page | Domain (DR) | Contact (verified?) | Dead link location | Replacement URL | Draft |

### Pages to build or update
- <page>: <what it must cover>, serves <n> linking domains

### Skipped
- <dead URL>: <reason>
```

Each draft sits under its row, ready for approval.

## Quality checks

- Every dead URL was confirmed dead on a second check, not only from the backlink report.
- Every replacement covers what the linkers cited the dead page for, checked against the archived copy.
- Every linking page in the outreach list still contains the broken link today.
- Linking-domain counts have a source and pull date.
- No message offers payment or asks for specific anchor text.

## Common mistakes

- **Offering a near miss.** "You linked to a dead email benchmark study; here's our email marketing homepage" gets ignored. Match the job, not the keyword.
- **Chasing dead pages with two links.** The effort is in the replacement; spend it where 20 sites link.
- **Leading with your page.** The broken link is the reason to write; the replacement is a suggestion.
- **Skipping the archive.** Without seeing the dead page you can't tell what linkers valued.
- **Mass-sending one template.** Editors compare notes and spam filters catch clones; vary every message by the page it's about.
- **Forgetting your own dead pages.** Before working others' 404s, redirect yours (`broken-link-fixer`); it's faster.

## Related skills

- `broken-link-fixer`: your own dead URLs and broken internal links.
- `link-gap-analysis`: sites that link to competitors' live pages.
- `linkable-asset-ideas`: what to build when no replacement exists.
- `offpage-authority`: where broken link building fits in the overall link plan.
- `content-brief`: brief a writer on a replacement page.
