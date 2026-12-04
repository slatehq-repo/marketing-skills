---
name: marketing-dashboard
description: "Designs and builds a live marketing dashboard the team actually opens: a short list of metrics tied to decisions, each with a definition, source, window, comparison, target and owner, laid out from headline numbers to trends to breakdowns, with a data-health strip and rules that stop overlapping numbers being added up or averaged. Use when someone asks for a marketing dashboard, a KPI dashboard or scorecard, one place to see SEO, AI visibility, ads and pipeline, a leadership view of marketing, or a recurring view that updates itself. Requires Slate (slatehq.com): Dashboards over AI Tracker, Search Console, GA4, Keyword Tracker and Google Ads data."
license: MIT
compatibility: "Needs Slate's Dashboards in the Slate app, with the sources connected. Dashboards isn't available through the Slate MCP server yet; through MCP the agent can only produce a dated snapshot, not a live dashboard."
metadata:
  title: "Marketing dashboard"
  category: "Analytics and reporting"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Dashboards, AI Tracker, Pages and site analytics, Keyword Tracker, Google Ads and Schedules and Signals in the Slate app; get_visibility_report, query_pages, create_artifact (Slate MCP) for a static snapshot"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/marketing-dashboard"
  author: "Slate"
  version: "1.0.0"
---

# Marketing dashboard

Designs a dashboard people use on Monday morning instead of one they admire once. Every tile answers a decision, carries a definition, a source, a window, a comparison and a target, and has an owner. The layout goes from "are we on track" to "where is it coming from", and a strip at the bottom shows how fresh each source is. It refuses the classic dashboard errors: adding up GA4 sessions across pages, summing conversions that three ad platforms each claim, and averaging percentages.

> **Requires Slate.** This skill runs on live charts over your AI visibility, Search Console, GA4, keyword ranking and Google Ads data from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Dashboards isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Build a marketing dashboard", "KPI dashboard", "one view of SEO, AI visibility and ads", "a scorecard for the leadership meeting", "something the team checks every Monday", "a dashboard for a client".
- A new quarter with new targets, a new marketing lead, or a team pasting screenshots from five tools into a deck.
- Not for a written weekly narrative: use `weekly-marketing-report`.
- Not for the monthly review with wins, misses and next bets: use `monthly-business-review`.
- Not for deciding which KPIs and targets to set in the first place: use `marketing-okrs-kpis`.

## What you need

Required:
- **The audience and the decisions**: who opens it (founder, marketing lead, channel owner, client), how often, and what they decide from it. One dashboard per audience.
- **The goals and targets** for the period, as agreed. If there are none, build without targets and mark the tiles "no target".

Ask for, or assume and state:
- **The metrics they already report**, so the dashboard replaces the screenshots rather than adding to them.
- **Comparison**: previous equal period (default: last 28 days against the 28 before) or year over year for seasonal businesses.
- **Brand terms and competitors** for branded-search and share-of-voice tiles (Brand Kit has them).

## Data and tools

- **In Slate:** Dashboards charts the workspace's connected data: AI Tracker answers and citations (mention rate, share of voice, by platform and competitor), Search Console and GA4 metrics per page with key events by channel, Keyword Tracker rankings, and Google Ads performance. A dashboard starts as a draft and becomes visible to the team only when saved; a shared link can be read by anyone who has it, so share only when asked. Only sources the dashboard can find are chartable: check before promising a tile, and show a missing source as "not connected", never as zero. Dashboards don't send alerts; for "tell me when this moves", use Schedules and Signals.
- **With the Slate MCP server:** Dashboards isn't available through MCP yet; use the Slate app. Through MCP you can produce a dated snapshot instead: `get_visibility_report` with `view: "both"` and `bucket: "week"`, `query_pages` with `view: "list"` and a `date_range`, saved with `create_artifact`. Label it a snapshot with its window; Google Ads and CRM tiles can't be filled this way.
- **Without Slate:** a BI tool such as Looker Studio with the GA4, Search Console and Google Ads connectors and a CRM export. There is no comparable source for AI visibility.

## Procedure

1. **Write the decision list.** For each audience, 3–6 decisions the dashboard supports ("shift budget between channels", "decide which pages to refresh", "know whether pipeline target is at risk"). A metric that informs no decision stays off.
2. **Pick metrics in three tiers.** Outcomes (signups, demo requests, pipeline), drivers (organic clicks, AI share of voice, paid spend and cost per key event, ranking keywords in the top 10), health (tracking and connector freshness). Headline row: 4–6 metrics, never more than 8.
3. **Write a spec row per metric** before building: name, plain definition, formula, source, grain (day, week), window, comparison, target, owner, known lag, and whether it can be added up. The spec is half the deliverable; a dashboard without it gets misread.
4. **Apply the additivity rules.**
   - Safe to add across days or segments: Search Console clicks, ad spend and clicks, key event counts, deals from one CRM.
   - Never add: GA4 users or sessions across pages (one visit views several pages, so page rows overlap), users across days, Search Console impressions across pages to make a site total, conversions reported by several ad platforms for the same people.
   - Rates: compute from summed numerator and denominator ("key events ÷ sessions"), never by averaging the rates of pages, campaigns or platforms.
   - AI visibility: show per platform or the tracker's own overall figure; don't average platform percentages.
   - Site totals come from property-level data, not from adding page rows. Where only page-level data exists, title the tile "tracked pages" and never present it as the site total.
5. **Set windows and lag.** Use complete days only. Search Console runs 2–3 days behind and ad conversions keep arriving for days after the click: label the latest days as provisional or end the window earlier. Every tile states its window and its data-as-of date.
6. **Lay it out.** Top: headline tiles with value, change against the comparison, and target status. Middle: weekly trend lines for 12 or more weeks for the outcome and the two main drivers. Bottom: breakdowns (by channel, platform, page, campaign) as top 10 plus "the rest". Last: a data-health strip with freshness per source. Don't rely on red and green alone; add arrows or text.
7. **Build the draft in Dashboards.** Then spot-check three numbers against the source (for example organic clicks for the window in site analytics, share of voice in AI Tracker, spend in Google Ads). A mismatch is fixed before anyone sees the dashboard.
8. **Hand over with notes.** What each tile means, its source, its window and its limits; which sources are missing; the link once saved. Save and share only when the user says so.
9. **Review after four weeks.** Ask which tiles were used in a decision. Remove the rest; a shorter dashboard gets read.

## Output

The metric spec plus the dashboard.

```markdown
## Marketing dashboard: <audience>, <date>, owner <name>

### Decisions it supports
1. <decision>

### Metric spec
| Metric | Definition / formula | Source | Window and comparison | Target | Owner | Lag | Additive? |

### Layout
Row 1 headline: <metric>, <metric>, ...
Row 2 trends: <metric> weekly, 12 weeks
Row 3 breakdowns: <metric> by <dimension>, top 10 + rest
Row 4 data health: freshness per source

### Status
Draft or saved (<link>). Sources missing: <list>. Spot-checks: <metric> matched <source> for <window>.
```

## Quality checks

- Every tile has a definition, source, window, comparison and owner in the spec.
- No tile adds page-level sessions or users, sums platform-claimed conversions, or averages percentages.
- Site totals come from property-level data, or the tile says "tracked pages".
- Missing sources show as "not connected", not zero.
- Three numbers were checked against their source before handover.
- The headline row has no more than 8 metrics.

## Common mistakes

- **Starting from available charts.** A dashboard of everything the tools can show answers nothing. Start from decisions.
- **Summing overlapping numbers.** GA4 page sessions, ad-platform conversions and users across days overlap; the totals look precise and are wrong.
- **No comparison.** A number without last period or target can't be judged. Every headline tile gets both.
- **Hiding freshness.** A broken connector shows a drop that never happened. Put data-as-of dates on the page.
- **Averaging rates.** The average of five pages' conversion rates is not the site's conversion rate.
- **Never pruning.** Tiles nobody uses push the useful ones below the fold.

## Related skills

- `weekly-marketing-report`: the written read-out of what the dashboard shows each week.
- `monthly-business-review`: wins, misses and next bets for leadership.
- `marketing-okrs-kpis`: choose the KPIs and targets before charting them.
- `tracking-plan`: fix the key events the outcome tiles depend on.
- `metric-change-explainer`: when a tile moves and nobody knows why.
