---
name: offpage-authority
description: "Audits a backlink profile and turns it into a link-earning plan: referring-domain quality, link velocity, anchor mix, toxic-link risk and whether a disavow is warranted, lost links to reclaim, sites that link to competitors but not you, and the linkable assets to build, sequenced into a 90-day plan. Use when someone asks for a backlink audit, off-page SEO, a link building strategy, why domain authority is flat, toxic links or a disavow, lost links, or how to grow referring domains. Needs backlink data: built into the Slate app (slatehq.com), or connect Ahrefs or Semrush."
license: MIT
compatibility: "Needs backlinks, referring domains and domain rating for your site and 2-4 competitors. Built into the Slate app (Ahrefs and Semrush); the Slate MCP server adds domain authority and traffic but not link lists. Otherwise Ahrefs or Semrush through their API, MCP server or CSV exports."
metadata:
  title: "Off-page authority"
  category: "SEO: links and authority"
  requires: "data"
  data-needed: "Semrush or Ahrefs (paid API or MCP)"
  slate-tools: "competitor_research, web_research, get_brand_context, import_csv_to_sheet, create_artifact (Slate MCP); Ahrefs and Semrush backlinks, referring domains, broken backlinks and domain rating in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/offpage-authority"
  author: "Slate"
  version: "1.0.0"
---

# Off-page authority

Reads a site's backlink profile against its competitors, says plainly whether links are what's holding rankings back, and turns the answer into a 90-day plan: lost links to recover first, sites to approach next, and the one asset worth building so outreach offers something instead of begging for it. Quality is judged over volume throughout: 200 editorial links from sites in your category can outweigh 10,000 directory and comment links, and a disavow is the exception, not the default.

> **Needs live data.** Backlinks, referring domains and domain rating don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in the Slate app, where Ahrefs and Semrush link data is built in, or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`) for domain authority and traffic (link lists aren't in the MCP server yet). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, connect Ahrefs or Semrush through their API or MCP server, or export their backlink reports and paste them.

## When to use

- "Audit our backlinks", "off-page SEO plan", "link building strategy", "why is our domain authority flat", "do we have toxic links", "should we disavow", "we lost a lot of links", "how do we get more referring domains".
- After a ranking drop that might be link-related, before a link-building budget is set, or during due diligence on a site you might buy.
- Not for the full list of sites that link to competitors but not you: use `link-gap-analysis`.
- Not for fixing your own broken internal links and redirecting dead pages: use `broken-link-fixer`.
- Not for on-site problems (indexing, intent, thin pages): use `technical-seo-audit` or `onpage-seo-audit`.

## What you need

Required:
- **Your domain** and the **pages that need to rank** (3–5 URLs). Links go to pages; a homepage link rarely lifts a pricing or feature page.
- **The goal**: rank specific pages, build category authority, recover from a drop, scope a disavow, or due diligence. The goal changes the plan.

Ask for, or assume and state:
- **Competitors**: 2–4 sites that rank for your target topics (search competitors, not only sales rivals). If missing, take the domains that appear most often in the top 10 for the target pages' main keywords.
- **Window**: default the last 12–24 months.
- **History**: past link vendors, paid placements, link swaps, a manual action in Search Console. This decides whether toxic-link triage is needed at all.
- **Capacity**: hours a week for outreach and whether anyone can build an asset (data study, tool, template).

## Data and tools

- **In Slate:** Ahrefs and Semrush in the Slate app give domain rating, backlinks (with anchor text and link type), referring domains, broken backlinks and history for your domain and each competitor; ask Cowork for each pull. Brand Kit holds the domain, competitors and positioning, so don't ask for what it already has. Web research reads linking pages to check context.
- **With the Slate MCP server:** link lists aren't available through MCP yet; use the Slate app for backlinks, referring domains and broken backlinks. Through MCP: `get_brand_context` for the domain and competitor set; `competitor_research` with `view: "overview"` for each domain's authority score and organic traffic (the benchmark row); `keyword_research` with `view: "organic_results"` to see who ranks for a target page's keyword; `web_research` with `action: "scrape"` to read a linking or competitor page; `import_csv_to_sheet` to load a pasted backlink export for sorting; `create_artifact` for the report.
- **Without Slate:** Ahrefs or Semrush through their API, MCP server or CSV exports (referring domains, backlinks, anchors, broken backlinks, lost links). Search Console's Links report is free and shows top linking sites, top linked pages and anchor text for your own site: use it to triangulate before any disavow. With web search alone you can plan tactics but not audit a profile; say so.

## Procedure

1. **Charter.** Write down in five lines: domain, target pages, goal, window, competitors. Confirm anything inferred in one message before pulling paid data.
2. **Check that links are the bottleneck.** For each target page, compare its linking domains with the 3–5 pages that outrank it for its main keyword.
   - They have several times your linking domains, from relevant sites: an authority gap. Links will help.
   - Similar link counts and they still win: a content, intent or freshness gap. Send the page to `onpage-seo-audit` or `content-gap-vs-top-results` first.
   - They rank with few links: low competition. Better content and internal links will likely do it.
   Point internal links from your strongest pages to each target page before chasing external ones.
3. **Baseline against competitors.** For your site and each competitor: domain rating, referring domains, new and lost referring domains per month over the window (where history isn't available, compare totals at the start and end of the window and say month-by-month velocity wasn't measured), and organic traffic. Domain rating is relative: report it next to competitors, never as a verdict on its own.
4. **Assess the five dimensions** in `references/backlink-audit.md`: referring-domain quality, link velocity, anchor mix, link types, competitive gap. Flag:
   - Branded and bare-URL anchors under half of the profile, or exact-match keyword anchors above about 10% (check first whether the brand name is itself a keyword).
   - Any month with more than three times the window's median new referring domains: find the cause.
   - Lost referring domains above 5% a month for three months.
   - One domain sending more than 10% of all backlinks (usually a sitewide footer or blogroll link).
   - Clusters of linking domains with no organic traffic.
5. **Toxic triage only when the disavow bar is met:** a manual action for unnatural links, a link-scheme cleanup, a clear negative-SEO attack that coincides with a ranking loss, or due diligence. Otherwise write "No disavow recommended" with the reason and move on. When it is met, follow the triage rounds and removal-before-disavow steps in the reference.
6. **Build the reclamation list** before any new outreach. Sort into: links to your URLs that now return 404 (fix with a 301 to the closest live page, no outreach needed), editorial links that were removed while the linking page still exists (one polite note), and mentions without a link (hand to `unlinked-mentions`). Order by linking-domain authority and relevance.
7. **Build the gap shortlist.** Domains that link to two or more competitors and not to you, top 20–30, each with the type of page that links (list article, resource page, partner page, news, guest article) and the route to a link. For the full list, run `link-gap-analysis`.
8. **Find the link magnets.** Group your backlinks and each competitor's by target URL: the pages with the most linking domains show which formats earn links in this market (data, tools, templates, glossaries). Score 3–5 asset candidates with the scorecard in `references/link-earning.md`; pick one to build.
9. **Choose the strategy mix** from the four strategies in `references/link-earning.md`, sized to the site's stage and the capacity from the inputs. A young site leans on partners, listings, reclamation and one owned asset; an established brand can carry data-led PR.
10. **Write the 90-day plan:** weeks 1–2 reclamation and redirects; weeks 2–4 partner pages and the easiest gap targets; weeks 3–8 build the chosen asset; weeks 6–12 promote it and work the gap list. Each line names the target page it serves. Draft outreach for the user to approve; never send it.

## Output

A report plus working lists (CSV or a Sheet when the user wants one).

```markdown
## Off-page authority: <domain>, <date>
Goal: <goal>. Window: <months>. Data: <Ahrefs/Semrush via Slate app / export>, pulled <date>.

### Verdict
Are links the bottleneck? <yes/partly/no> for each target page, one line each.

### Benchmark
| Domain | Domain rating | Referring domains | New / lost per month (avg) | Organic traffic (est.) |

### Profile health
| Dimension | Finding | Flag (ok / watch / act) | Evidence |
Disavow: <not recommended, because … / recommended for <n> domains, because …>

### Reclaim first
| Lost or broken link | Linking domain (DR) | Your URL | Why lost | Fix |

### Gap targets (top 20)
| Domain | DR | Links to (competitors) | Linking page type | Route | Angle |

### Asset to build
<asset, score, target linkers, target page it will pass authority to>

### 90-day plan
| Weeks | Action | Target page | Output | Owner |
```

## Quality checks

- Every count, rating and date comes from a named source with a pull date; nothing is estimated from memory.
- Capped lists (for example the top 1,000 referring domains) are labelled as samples, never presented as totals.
- Domain rating appears only beside competitors' ratings.
- A disavow is recommended only when the bar is met, and the reason is written down.
- Every gap target has a reason it would plausibly link to you, not just a metric.
- Reclamation comes before cold outreach in the plan.
- Each plan line names the page it is meant to help.

## Common mistakes

- **Disavowing by default.** Search engines ignore most junk links on their own; disavowing good links costs rankings. The default answer is no.
- **Counting instead of judging.** A rise from 300 to 600 referring domains means little if the new ones are directories and scraper sites.
- **Treating domain rating as quality.** A DR-30 site in your niche can be worth more than a DR-80 general news site.
- **Anchor panic.** High exact-match anchors are normal when the brand name contains the keyword; read the context before flagging.
- **Building links to the homepage** while the commercial page that needs authority gets none.
- **Outreach before there's anything to link to.** Fix the page or build the asset first; a thin site converts no outreach.
- **Buying followed links.** Paid placements must carry `rel="sponsored"` or `rel="nofollow"`; anything else breaks Google's spam policy and risks a manual action.

## Related skills

- `link-gap-analysis`: the full list of sites linking to competitors and not you.
- `broken-link-fixer`: redirect your dead URLs and fix broken internal links.
- `unlinked-mentions`: turn existing brand mentions into links.
- `broken-link-building`: replace dead pages that competitors' links point to.
- `linkable-asset-ideas`: a deeper list of assets worth building.
- `digital-pr-data-story`: a data study journalists will cite.
- `guest-post-pitching`: bylines on publications your buyers read.
- `competitor-seo-analysis`: links alongside content and rankings, competitor by competitor.
