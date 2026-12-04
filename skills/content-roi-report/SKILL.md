---
name: content-roi-report
description: "Shows which content drives signups, demos and pipeline, not just traffic: GA4 key events counted by the page each session started on, split by channel, key events per 100 sessions with sample-size guards, pages sorted into engines, audience builders, hidden converters and laggards, roll-ups by pillar, format and buying stage, cost per key event when costs are known, and CRM pipeline where it is connected, ending with what to do more of, fix or stop. Use when someone asks for content ROI, which blog posts drive signups or demos, whether content is working, content attribution, which articles bring customers, or what to double down on. Requires Slate (slatehq.com): GA4 key events per landing page with Search Console data; HubSpot pipeline in the Slate app."
license: MIT
compatibility: "Needs GA4 with key events (conversions) set up, joined to pages, and Search Console. Built into Slate (app or MCP server; HubSpot deals and pipeline in the app only). Without Slate, the same method runs on a GA4 landing-page export with key events, a Search Console export and a CRM export, joined by URL by hand."
metadata:
  title: "Content ROI report"
  category: "Content strategy"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_pages, web_research, create_artifact (Slate MCP); Pages and site analytics, HubSpot sync, Sheets and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/content-roi-report"
  author: "Slate"
  version: "1.0.0"
---

# Content ROI report

Answers "is our content working?" in business terms: which pages start the sessions that end in a signup, a demo request or a purchase, which topics and formats do that best, and which pages bring readers who never convert. It separates organic content from pages that live on ad spend, refuses to rank pages on a handful of sessions, states its attribution model in plain words, and adds pipeline from the CRM when it is connected. The report ends with decisions: what to make more of, what to fix and what to stop.

> **Requires Slate.** This skill runs on GA4 key events (signups, demos, purchases) counted per landing page, with Search Console data, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client. CRM deals and pipeline from HubSpot run inside the Slate app only.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Is our content working?", "which blog posts drive signups", "content ROI", "which articles bring demos", "what content should we double down on", "prove the blog is worth it", "content attribution for the board".
- A quarterly content review, a budget discussion, or before cutting or expanding a content program.
- Not for search performance alone (clicks, positions, rank movement): use `seo-performance-report`.
- Not for multi-touch attribution across every channel: use `attribution-analysis`.
- Not for keep, update or delete decisions on every page: use `content-audit`.
- Not for visits and signups from AI assistants specifically: use `ai-referral-traffic-report`.

## What you need

Required:
- **The site**, with GA4 key events set up for the actions that matter, and Search Console connected.
- **Which key events count**: name them exactly (for example `sign_up`, `demo_request`). Report micro-conversions (newsletter signup, download) separately from the ones tied to revenue.

Ask for, or assume and state:
- **What counts as content**: URL patterns (`/blog/`, `/guides/`, `/resources/`) versus product, pricing and landing pages.
- **Window**: default the last full quarter against the one before; 6 months when volumes are low.
- **Page tags**: pillar, format and buying stage per page, if a content map exists; otherwise infer from URL and title and label the inference.
- **Costs** (optional): hours or fees per piece, for cost per key event.
- **Sales cycle length**: long cycles mean entry-session attribution undercounts content; the report must say so.

## Data and tools

- **In Slate:** Pages and site analytics give, per page, Search Console clicks and GA4 sessions and key events, by channel, for any window. Key events are counted by the landing page of the session they happened in: a demo booked on the demo page in a session that started on a blog post counts for the blog post. HubSpot sync (app only) gives contacts, companies, deals and pipeline to connect content to revenue. Sheets holds the page-level table.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, `date_range` `{start, end}` (run once per window), `sort` `{field: "key_events.<event_name>", direction: "desc"}`, and `filters.key_events` such as `{"demo_request": {"min": 1}}` to list only converting pages. Add `filters.channel_group: ["Organic Search"]` to see organic content performance, then repeat for other channel groups to find pages that depend on paid traffic. The output names the synced key events and lists up to 40 rows per call; page through with `page` `{limit: 40, offset}`. `view: "timeseries"` with a `page_id` shows when a page started converting. `web_research` with `action: "sitemap"` lists content URLs that tracking may not cover. `create_artifact` stores the report. CRM data isn't available through MCP: use the Slate app, or ask for a CRM export.
- **Without Slate:** a GA4 exploration with landing page, session default channel group, sessions and key event counts by event name; a Search Console Performance export by page; and a CRM export of contacts and deals with each contact's first page seen and original source (HubSpot stores both). Join by normalised URL.

## Procedure

1. **Fix the definitions** in one message: the key events that count, the content URL patterns, the windows, and the cost basis if any. Confirm event names against the names the data actually reports.
2. **Pull per page, per window**: sessions and key events for all channels and for Organic Search alone; Search Console clicks. Exclude pages published in the last 30 days (publish dates from the CMS or the page itself) from rankings, since they are still ramping; list them separately.
3. **Separate content from campaign pages.** A page whose sessions are mostly paid is an ad landing page; report it in its own table, not as a content win.
4. **Compute rates with guards.** Use key events per 100 sessions (events, not converted sessions, since one session can fire an event twice). Show a rate only for pages with at least 100 sessions in the window; below that show counts. Don't rank a page on fewer than 5 key events. Key events attributed by landing page add up across pages; sessions and users per page do not make a site total, so quote site totals from GA4 itself.
5. **Sort pages into four groups**, using the content set's own medians for sessions and for key events per 100 sessions:
   - **Engines**: above median on both. Study what they share (topic, stage, format, call to action) and make more of it.
   - **Audience builders**: high sessions, low conversion. Check intent and the call to action: a problem-stage reader needs a next step, not a demo button.
   - **Hidden converters**: low sessions, high conversion. Give them more traffic: internal links from engines and audience builders, search work, distribution.
   - **Laggards**: low on both. Send them to `content-audit` rather than judging them here.
6. **Roll up** by pillar, format and buying stage: each group's share of content sessions next to its share of content key events. A pillar with 40% of sessions and 5% of key events is an audience builder or a mismatch with the product.
7. **Add pipeline where available.** In the Slate app or from a CRM export: contacts whose first page seen or first conversion was on a content page, their deals, stages and amounts, by pillar. State the share of contacts that could be matched. Never fill gaps with estimates.
8. **Add cost where given.** Cost per key event = production cost ÷ key events over the piece's life so far. Label it to-date; evergreen pieces keep earning.
9. **Write the decisions.** Three to six moves: make more of (the engines' patterns), fix (calls to action on audience builders, links to hidden converters), stop (formats or pillars with consistent zero key events and no strategic role), and measurement fixes (missing key events, untracked pages, broken UTMs).

## Output

A report (artifact or document) and the page table (CSV or sheet).

```markdown
## Content ROI: <site>, <window> vs <previous window>
Key events counted: <names>. Content = <URL patterns>. Attribution: key events credited to the page that started the session (entry session). Long journeys that return later through other channels are not credited to content: this undercounts content in a <length> sales cycle.

### Headline
<One sentence: the main finding.>

### Content totals
| Metric | This window | Previous | Change |
| Content-entry key events: <event> | | | |
| Organic share of content sessions | | | |

### Engines (top 10 by key events)
| Page | Organic sessions | Key events | Per 100 sessions | Pillar | Stage | Format |
### Audience builders / Hidden converters / Campaign pages
### By pillar, format and stage
| Group | Share of content sessions | Share of content key events | Pipeline (if available) |
### Decisions
1. … 2. … 3. …
### Caveats
Pages under 100 sessions shown as counts only. CRM match rate: <n>% (or "CRM not connected").
```

## Quality checks

- Every key event is named exactly; micro-conversions are reported separately.
- The attribution model is stated in plain words, with what it misses.
- No rate is shown for a page under 100 sessions; no page is ranked on fewer than 5 key events.
- Paid-dependent pages are separated from organic content.
- No site total is built by adding page sessions or users.
- Pipeline and revenue figures come only from CRM data, with the match rate; nothing is estimated.
- Windows and data sources are named, with pull dates.

## Common mistakes

- **Pageviews as ROI.** Traffic without key events is an audience, not a return. Report both, rank on key events.
- **Crediting ad landing pages to content.** A page that converts on paid traffic is a campaign asset.
- **Ranking on tiny samples.** Two demos from 18 sessions is not an 11% conversion rate worth acting on.
- **Hiding the attribution model.** Entry-session credit undercounts content in long B2B cycles; say so instead of overclaiming or underclaiming.
- **Cutting audience builders by reflex.** Problem-stage content that feeds later conversions needs a better next step before it is judged.
- **Making up revenue.** If the CRM isn't connected, the report stops at key events and says so.

## Related skills

- `content-audit`: decisions for the laggards and every other page.
- `attribution-analysis`: first and last touch across all channels.
- `tracking-plan`: set up the key events this report depends on.
- `cta-optimizer`: fix calls to action on audience builders.
- `internal-linking-optimizer`: send traffic to hidden converters.
- `content-strategy`: move capacity toward the pillars and formats that convert.
- `seo-performance-report`: the search side of the same pages.
