---
name: competitor-weekly-digest
description: "Writes one short weekly note on what each competitor shipped, said and spent: new and removed pages from their sitemaps, pricing and homepage changes, changelog entries, blog posts and press, news on funding, partnerships and leadership, their AI share-of-voice change and, if you run Google Ads, their presence in your auctions. Every change is compared with last week's saved snapshot, rated material, notable or noise by fixed rules, and given a one-line so-what with an owner; an alert goes out only when something material needs action before next week. Use when someone asks for a weekly competitor digest, competitor monitoring, competitive intel updates, what competitors shipped this week, competitor alerts, or to track competitor launches and pricing changes. Requires Slate (slatehq.com): web research, Brand Kit, saved snapshots, and Schedules and Signals for the weekly run."
license: MIT
compatibility: "Requires Slate: web research, Brand Kit and Artifacts (app or MCP server) for the reads and last week's snapshot; Schedules and Signals in the Slate app for the weekly run and alerts. AI Tracker and Google Ads add the AI and paid lines when set up. Ad libraries, social posts and job boards are not in Slate yet."
metadata:
  title: "Competitor weekly digest"
  category: "Competitive and market intelligence"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_brand_context, web_research, get_visibility_report, create_artifact, query_artifacts, update_artifact (Slate MCP); Web research, Brand Kit, AI Tracker, Google Ads, Artifacts, Schedules and Signals in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/competitor-weekly-digest"
  author: "Slate"
  version: "1.0.0"
---

# Competitor weekly digest

A Monday note that answers one question per competitor: did anything change this week that we should act on? It reads each competitor's own sources (sitemap, pricing page, homepage, changelog, blog, newsroom) and the news, compares them with last week's saved snapshot, and sorts every change into what they shipped, said and spent. Each item is rated material, notable or noise by fixed rules, so a quiet week takes one line per competitor, and the owner gets an alert only when a material change needs action before next Monday.

> **Requires Slate.** This skill runs on web research of competitors' sites, changelogs, blogs and news, your Brand Kit's competitor list and last week's saved snapshot from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Weekly competitor digest", "monitor our competitors", "what did competitors ship this week?", "competitor alerts", "tell me when a competitor changes pricing", "set up competitive intel".
- Every week once the watchlist is agreed. The first run takes the baseline.
- Not for a one-off deep read of one competitor: use `competitor-teardown`.
- Not for pricing and packaging history over months: use `competitor-pricing-tracker`.
- Not for AI share of voice on its own: use `ai-share-of-voice-weekly`.
- Not for press coverage of your own brand: use `pr-monitoring`.

## What you need

Required:
- **Competitors**: three to six. Default to Brand Kit's list.

Ask for, or assume and state:
- **Owner and destination**: who gets alerts, and where the note goes (chat, a saved document, the team's channel).
- **Run time**: default Monday 08:00 in the owner's timezone, covering the previous Monday to Sunday.
- **What counts as material for you**: the defaults in `references/watchlist-and-materiality.md`, adjusted to your core segment and product.
- **Sources per competitor**: the first run finds them; the user only confirms.

## Data and tools

- **In Slate:** Brand Kit gives competitors and your positioning. Web research lists each competitor's sitemap, reads their pricing page, homepage, changelog, blog and newsroom, and runs Google searches for news. AI Tracker shows each competitor's AI share of voice and its change against last week, if you track them. Google Ads (app only) shows auction insights: a competitor's impression share in your search auctions, week on week. Artifacts keep each week's snapshot and digest, so the next run compares against a record, not memory. Schedules (app only) runs the digest every week; Signals (app only) sends the owner a short alert only when something material changed. Ad libraries, social posts and job boards aren't in Slate yet; check them with `competitor-ad-intelligence`, `competitor-social-audit` and `competitor-hiring-signals` monthly.
- **With the Slate MCP server:**
  - `get_brand_context` for competitors.
  - `web_research` with `action: "sitemap"`, `sitemap_url`, and `limit` set high enough for the whole site (or `include_string` such as `/blog` for one folder); `action: "scrape"` with `extract_mode: "markdown"` for the pricing page and homepage, or `extract_mode: "json"` with a `prompt` such as "list each entry with its date, title and link" for changelogs, blogs and newsrooms; `action: "google_search"` with `query` set to the competitor's name plus words like launches, raises, acquires, partners, appoints.
  - `get_visibility_report` with `view: "summary"` and `from` and `to` set to the week, then to the week before, for each competitor's share of voice in both weeks side by side.
  - `query_artifacts` with `view: "repository"` and `q` to find last week's snapshot; `create_artifact` (or `update_artifact`) to save this week's snapshot and digest.
  - Schedules, Signals and Google Ads are in the app only.
- **Running it weekly without Slate's scheduler:** use your agent's own scheduled tasks or a cron job that starts the agent with this skill and the Slate MCP server connected. Alerts then go wherever that scheduler can post.
- **Without Slate:** the agent's web search and fetch can do the reads, but you rebuild the rest: a place to store each week's snapshot, a diff, a scheduler and an alert route.

## Procedure

1. **Build the watchlist (first run).** Per competitor: homepage, pricing page, product or features index, changelog or release notes, blog, newsroom, careers page, and sitemap (from `robots.txt` or `/sitemap.xml`). Add news search terms: the brand name, product names, and exclusions for name collisions. Save it.
2. **Take the baseline (first run).** Sitemap URL list; pricing page plans, prices, limits, free plan or trial; homepage headline, subheadline and main call to action; the five latest changelog entries, blog posts and press items with dates; open-role count. Save the snapshot. The first note says "baseline taken" and lists only items dated in the last seven days.
3. **Read the week.** Same sources, then compare with the saved snapshot:
   - **Sitemap**: new and removed URLs, grouped by folder. Watch for comparison or alternatives pages, new integrations, new product folders, customer stories and campaign landing pages.
   - **Pricing**: any change to plan names, prices, limits, trial or free plan, or a switch to "contact sales".
   - **Homepage**: changes to the headline, subheadline or main call to action.
   - **Changelog, blog, newsroom**: entries dated in the week.
   - **News**: results dated in the week; keep the original source, drop syndicated copies.
   - **Careers**: open roles up or down by 20% or more, or a new senior role.
   - **AI Tracker**: share-of-voice changes per competitor, if tracked.
   - **Auction insights**: impression share up or down 10 points or more, or a new competitor in your auctions, if Google Ads is connected.
4. **Sort** each change into **Shipped** (product, features, integrations, pricing and packaging), **Said** (homepage, content, press, comparison pages, public statements) or **Spent** (funding, acquisitions, hiring bursts, events, presence in your auctions, new campaign pages).
5. **Rate** each change material, notable or noise with the rules in the reference. Anything that names you or targets your core segment is at least notable.
6. **Verify material items** at the source: open the page, confirm the date and the exact wording, find the primary source for news, and keep a screenshot of pricing and homepage changes. Never report rumours.
7. **Write the so-what** for material and notable items: one line, an owner (sales, product, marketing, leadership) and an action (update the battlecard, brief sales, answer with a page, watch).
8. **Remove repeats.** Check last week's digest; an item appears again only if it changed again.
9. **Alert only when it matters.** If an item is material and someone should act before next week, send one short alert per item: what changed, the link, the suggested action. Otherwise no alert. Never more than three alerts in a week; if there are more, the digest itself is the alert.
10. **Save** the new snapshot and the digest for next week.

## Output

```markdown
## Competitor digest: week of <Monday date>
Checked: <competitors>. Sources read: <n>. Baseline from <date>.

### This week in one line
<the single most important change, or "No material changes.">

### Material
| Competitor | Shipped / said / spent | What changed | Source (date, link) | So what | Owner |

### By competitor
**<Competitor>**
- Shipped: <item, date, link> or "nothing new"
- Said: <item, date, link>
- Spent: <item, date, link>

### Watching
- <notable item to recheck next week, and why>

### Couldn't check
- <source, reason>
```

Keep it under 400 words in a normal week. Noise items stay out of the note; they live in the saved snapshot.

## Quality checks

- Every item has a link and a date inside the week covered.
- Every "changed" or "new" claim comes from a comparison with the saved snapshot, never from memory.
- Material ratings follow the reference rules, and every material item was verified at the source.
- Nothing from last week's digest is repeated unless it changed again.
- Sources that failed are listed under "Couldn't check", not silently skipped.
- Alerts went out only for material items, at most three.

## Common mistakes

- **Reporting everything.** A list of every blog post trains people to stop reading. Rate, then cut.
- **News only.** Most changes show up on the competitor's own site first: new pages in the sitemap, an edited pricing table. Read their pages before the press.
- **Missing quiet pricing edits.** Companies rarely announce a price rise. Compare the pricing page text every week.
- **Comparing with memory.** Without a saved snapshot, "new" is a guess. The first run is a baseline.
- **Counting copies.** One press release syndicated to twenty sites is one item.
- **Guessing spend.** Ad counts, traffic estimates and headcount don't show budgets. Report what was observed.

## Related skills

- `competitor-pricing-tracker`: a full history of competitors' pricing and packaging.
- `competitor-teardown`: a deep read when the digest flags a big move.
- `competitor-hiring-signals`: a monthly read of what their open roles reveal.
- `competitor-ad-intelligence`: their Meta and LinkedIn ads, checked monthly or quarterly.
- `battlecard-builder`: update sales cards after a material change.
- `scheduled-routines`: set up other weekly checks that report only when something changed.
