---
name: link-gap-analysis
description: "Finds the sites that link to two or more of your competitors but not to you, removes the noise, reads why each one links (list article, resource page, partner page, news, guest article) and sorts them by authority, relevance and how many competitors they already link to, with the route to a link for each. Use when someone asks for a link gap, backlink gap, link intersect, who links to competitors but not us, competitor backlink opportunities or a link prospect list. Needs referring-domain data: built into the Slate app (slatehq.com), or connect Ahrefs or Semrush."
license: MIT
compatibility: "Needs referring domains for your site and 2-4 competitors, plus domain rating. Built into the Slate app (Ahrefs and Semrush); the Slate MCP server adds authority and traffic per domain but not link lists. Otherwise Ahrefs Link Intersect or Semrush Backlink Gap through their API, MCP server or CSV exports."
metadata:
  title: "Link gap analysis"
  category: "SEO: links and authority"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "competitor_research, web_research, get_brand_context, query_citations, import_csv_to_sheet (Slate MCP); Ahrefs and Semrush referring domains, backlinks and domain rating in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/link-gap-analysis"
  author: "Slate"
  version: "1.0.0"
---

# Link gap analysis

Compares who links to you with who links to 2–4 competitors and returns the sites that link to them and not to you. The overlap is the signal: a site that links to three of your competitors has already shown it covers your category and links out to products like yours, which makes it a far better prospect than a high-authority site that linked to one rival once. Every prospect gets a reason it links, the page where the link sits and a route to earning one, so the list goes straight to outreach instead of becoming another export.

> **Needs live data.** Referring domains and domain rating don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in the Slate app, where Ahrefs and Semrush link data is built in, or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`) for authority and traffic per domain (link lists aren't in the MCP server yet). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, use Ahrefs Link Intersect or Semrush Backlink Gap through their API, MCP server or a CSV export.

## When to use

- "Link gap", "backlink gap", "link intersect", "who links to our competitors but not us", "competitor backlink opportunities", "build a link prospect list".
- Before an outreach push, a quarterly link-building review, or when a competitor overtakes you on pages where content looks equal.
- Not for a health check of your own profile (anchors, toxic links, lost links): use `offpage-authority`.
- Not for keywords competitors rank for and you don't: use `keyword-gap-analysis`.
- Not for the pages AI engines cite where you're absent: use `ai-citation-gap-finder`.

## What you need

Required:
- **Your domain** and what you sell, in a sentence.
- **Competitors**: 2–4 domains. Prefer sites that rank for your topics; a rival with almost no links gives an empty gap. If missing, take the domains that appear most in the top 10 for your main keywords.

Ask for, or assume and state:
- **Page-level targets**: the 1–3 pages you most need to rank. A page-level gap (links to the pages outranking yours) is often more useful than the domain-level one.
- **Minimum domain rating**: default 20; raise to 40 for health, finance and legal topics.
- **Exclusions**: sites you won't work with (competitor-owned, paid-link sellers, adult or gambling).

## Data and tools

- **In Slate:** Ahrefs and Semrush in the Slate app give referring domains, backlinks (with the linking URL and anchor) and domain rating for each domain or URL; ask Cowork to pull referring domains for your site and each competitor and join them. Lists are capped (Ahrefs returns up to 1,000 rows per pull), so a large profile is a sample. Brand Kit holds your competitors.
- **With the Slate MCP server:** link lists aren't available through MCP yet; pull them in the Slate app or paste an export. Then: `import_csv_to_sheet` to load each export into one Sheet for joining; `competitor_research` with `view: "overview"` for each shortlisted prospect's authority score and organic traffic; `web_research` with `action: "scrape"` to read the linking page and classify it; `query_citations` with `view: "domains"` to mark prospects that AI engines also cite for your tracked prompts; `get_brand_context` for the competitor set.
- **Without Slate:** Ahrefs Link Intersect or Semrush Backlink Gap do the join for you; otherwise export referring domains per domain (same tool for every domain, since ratings from different vendors aren't comparable) and join them in a spreadsheet.

## Procedure

1. **Confirm the set.** Domains, competitors, minimum rating, exclusions and whether you also want the page-level gap. Confirm in one message before pulling data.
2. **Pull referring domains** for your site and each competitor from the same source, same date. For a page-level gap, pull backlinks to the 3–5 URLs outranking each target page and count distinct linking domains.
3. **Normalise.** Reduce every row to the root domain (strip `www.`), but keep platform subdomains (a blog on a hosting platform) as their own rows. Remove duplicates.
4. **Join and count.** One row per linking domain: which competitors it links to, whether it links to you, its domain rating, and one example linking URL per competitor. Keep rows that link to at least one competitor and not to you. Mark **strong** for two or more competitors.
5. **Remove noise.** Drop: domains below the minimum rating; social networks, link shorteners, web archives and scraper or stats sites ("site worth", "whois"); domains with no organic traffic; spam patterns (unrelated languages, casino or pharma outbound links, pages listing hundreds of links); competitor-owned sites; anything in the exclusions. Record how many you dropped per reason.
6. **Check "not linking to you".** Because lists are capped, a domain missing from your list may still link to you. For the shortlist, search the site for your brand and domain (`site:<prospect> "<your brand>"`) before calling it a gap.
7. **Read why they link.** For the top 50 strong rows, open the example linking page and classify it:
   - **List or comparison article** ("best X tools"): ask for an honest evaluation.
   - **Resource or tools page**: offer the one asset that fits the list.
   - **Partner, integration or customer page**: a business route, not editorial outreach.
   - **Guest or contributed article**: the site takes contributors; see `guest-post-pitching`.
   - **News or data citation**: they cite research; a data story fits (`digital-pr-data-story`).
   - **Review platform or directory**: create or complete the listing.
   - **Dead page or broken link**: see `broken-link-building`.
8. **Score** each strong row 1–3 on four factors and add them up:
   - **Overlap**: 2 competitors = 2, 3 or more = 3.
   - **Relevance**: same topic and audience = 3, adjacent = 2, general = 1.
   - **Authority and traffic**: relative to the set (top third = 3).
   - **Route**: you have an asset, a relationship or a listing that fits = 3, needs new content = 2, no obvious route = 1.
   10–12: work this month. 7–9: next. Under 7: backlog.
9. **Write the angle** for the top 20: one sentence on what you'd offer this site and which of your pages the link should point to.

## Output

```markdown
## Link gap: <your domain> vs <competitors>, <date>
Data: <Ahrefs/Semrush via Slate app / export>, pulled <date>. Lists capped at <n> rows per domain: treat totals as samples.
Kept <n> of <n> linking domains (<n> below DR <x>, <n> spam or scraper, <n> already link to you, <n> excluded).

### Strong gaps (link to 2+ competitors)
| Domain | DR | Organic traffic (est.) | Links to | Example linking page | Page type | Route | Angle | Score |

### Page-level gap (if requested)
| Your page | Its linking domains | Outranking page | Its linking domains | Domains linking to them, not you |

### Single-competitor gaps worth a look
| Domain | DR | Links to | Page type | Why it's here |

### What this means
3–5 sentences: the routes that dominate the gap (lists, partners, data citations), what to do first, what to ignore.
```

## Quality checks

- One data source and one pull date for every domain in the comparison; ratings from different vendors are never mixed.
- Capped lists are labelled as samples, and every shortlisted "not linking to you" was checked on the prospect's site.
- Every top-20 prospect has a page type, a route and an angle, not just a rating.
- Spam, scraper and competitor-owned domains are gone, with counts of what was dropped.
- No prospect is recommended for a paid followed link.

## Common mistakes

- **Sorting by domain rating alone.** A DR-85 news site that mentioned one rival once is a worse prospect than a DR-35 niche blog linking to all of them.
- **One competitor.** With a single rival the list is "who links to them", not a gap; use at least two.
- **Rivals that don't rank.** Business competitors with weak link profiles produce empty or irrelevant gaps.
- **Skipping the linking page.** The domain tells you little; the page tells you whether a link is winnable and how.
- **Same pitch for every row.** A partner page, a listicle and a news site need three different approaches.
- **Mixing data sources** for different domains.

## Related skills

- `offpage-authority`: the full profile audit and 90-day link plan.
- `broken-link-building`: gap rows where the competitor's linked page is dead.
- `guest-post-pitching`: gap sites that publish contributors.
- `digital-pr-data-story`: gap sites that cite research.
- `third-party-citation-outreach`: list articles and reviews that AI engines cite.
- `keyword-gap-analysis`: the ranking side of the same competitor comparison.
