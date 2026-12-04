---
name: weekly-marketing-report
description: "Writes one weekly marketing report across SEO, AI visibility, paid search and pipeline: last full week against the week before and the four-week average, every number with its source and window, only the changes that clear normal weekly noise, the likely driver labelled as confirmed or suspected, unsettled data flagged, and three to five actions with owners for next week. Use when someone asks for a weekly marketing report, a Monday update, a weekly KPI summary for the team or founder, what happened in marketing last week, or a recurring weekly digest. Requires Slate (slatehq.com): Search Console, GA4, AI visibility, Google Ads and CRM data in one workspace."
license: MIT
compatibility: "Needs Slate in the Slate app: Search Console and GA4 (site analytics and Pages), AI Tracker, Keyword Tracker, Google Ads and HubSpot sync. Through the Slate MCP server only the SEO-page and AI visibility sections can be filled; Google Ads and pipeline need the app or pasted exports."
metadata:
  title: "Weekly marketing report"
  category: "Analytics and reporting"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Site analytics, Pages, AI Tracker, Keyword Tracker, Google Ads, HubSpot sync and Schedules in the Slate app; get_visibility_report, query_citations, query_pages, create_artifact (Slate MCP) for the SEO and AI sections"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/weekly-marketing-report"
  author: "Slate"
  version: "1.0.0"
---

# Weekly marketing report

One page every Monday that says what happened in marketing last week: organic search, AI visibility, paid search and pipeline, each against the week before and the four-week average. It reports only the changes bigger than the normal weekly swing, says for each one what is known and what is only suspected, flags data that hasn't settled yet, and ends with next week's actions and owners. A founder can read it in two minutes and forward it without edits.

> **Requires Slate.** This skill runs on Search Console, GA4, AI visibility, Google Ads and CRM pipeline data from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Google Ads and CRM data aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Weekly marketing report", "Monday update", "what happened in marketing last week", "weekly KPI summary for the founder", "send me a weekly digest", "weekly numbers for the team meeting".
- A recurring report for a team or client, or the first one after a launch or a budget change.
- Not for the monthly review with targets, wins, misses and next bets: use `monthly-business-review`.
- Not for a deep SEO report: use `seo-performance-report`.
- Not for AI share of voice alone: use `ai-share-of-voice-weekly`.
- Not for explaining one big move in depth: use `metric-change-explainer`.

## What you need

Required:
- **The sections that apply**: SEO, AI visibility, paid search, pipeline. Drop any channel the team doesn't run.
- **The week definition**: Monday to Sunday in the account's time zone, unless the team uses another.

Ask for, or assume and state:
- **The 6–10 numbers that matter** and their targets. Default: organic clicks, organic key events, AI mention rate and share of voice, paid spend, paid conversions and cost per conversion, new leads, pipeline created.
- **Brand terms** to split branded from non-branded search; **competitors** for share of voice (Brand Kit has both).
- **Known events last week**: releases, launches, campaigns started or paused, site changes. Ask once; check the change history where it exists.
- **Audience**: team (more detail) or founder or client (headline first). Default: founder.

## Data and tools

- **In Slate:** site analytics gives site-wide Search Console and GA4 totals against the previous period, and Search Console queries; Pages gives Search Console and GA4 per page, with sessions and key events split by channel; Keyword Tracker gives rank movement for tracked keywords; AI Tracker gives mention rate, share of voice, position and citations by platform and competitor; Google Ads gives spend, clicks, conversions, cost per conversion, search terms and auction insights; HubSpot sync gives contacts, deals and pipeline. Schedules runs the report every Monday.
- **With the Slate MCP server:** only part of the report. `get_visibility_report` with `view: "both"`, `bucket: "week"` and `from`/`to` for the AI section; `query_citations` with `view: "summary"` for new cited domains; `query_pages` with `view: "list"`, a `date_range` per week and `sort: {field: "gsc.clicks"}` for page movers (tracked pages only, never added up into a site total); `create_artifact` to store the report. Google Ads and CRM data aren't available through MCP: mark those sections "not included" or ask for exports.
- **Without Slate:** Search Console and GA4 exports, a Google Ads report and a CRM export for the two weeks. There is no comparable source for AI visibility; leave that section out and say so.

## Procedure

1. **Fix the windows.** Last full week against the week before, plus the average of the four weeks before it. Same days in every source. Note what hasn't settled: Search Console runs 2–3 days behind (if the report runs Monday, its weekend is incomplete: mark it provisional or report Search Console for the week before last), GA4 needs 24–48 hours, and ad conversions keep arriving for days after the click.
2. **Check data health first.** Every source connected and fresh; AI Tracker answer counts within 30% of the previous week; no tracking or tag change that week. Any failure is the first line of the report, because it changes how every number below it reads.
3. **Pull each section.**
   - SEO: site clicks, impressions and CTR (whole property, not added from pages); organic key events (GA4 Organic Search channel, added across landing pages); branded against non-branded clicks; the three pages that gained and lost most clicks; tracked keywords that moved 3 or more positions.
   - AI visibility: mention rate and share of voice against the main competitors, by platform; prompts newly won or lost; new domains cited.
   - Paid search: spend against plan, clicks, conversions, cost per conversion; the campaign behind any big change; changes the team made in the account.
   - Pipeline: new leads and deals created (by source where the CRM records it), pipeline value created, deals moved to closed.
4. **Decide what is news.** A change is reported when it is at least 10% and outside the range of the last four weekly values, or crosses a target. Counts under 20 are "too few to read". Two or more weeks in the same direction become a trend line. Everything else goes in the table only.
5. **Explain each news item in one line**: what moved, where (page, campaign, platform), and the status of the explanation: **confirmed** (a cause you can point to: a paused campaign, a page that lost its ranking, a tracking break), **suspected** (fits the timing, not proven) or **unknown**. Write "coincided with" for timing alone. Never add a cause the data doesn't show.
6. **Keep numbers whole.** Don't add GA4 sessions across pages, or conversions claimed by several ad platforms; compute rates from totals, not by averaging. Pipeline numbers come from the CRM, not from ad platforms.
7. **Write the actions.** Three to five, each with an owner and the number it should move. Carry over last week's actions with their status.
8. **Write the summary last, put it first.** Three sentences: the overall picture against target, the biggest move and its status, the one thing that needs a decision.
9. **Deliver and schedule.** Under 400 words plus the tables, saved where the team reads it. For a recurring report, set a Monday schedule and keep the same format every week.

## Output

```markdown
## Marketing week <Mon date>–<Sun date> (vs previous week; 4-week average)

<3-sentence summary>

Data notes: <unsettled sources, missing sections, health issues>

### Numbers
| Metric | Last week | Previous week | 4-wk avg | Change | Target | Source |

### What moved
- <metric>: <change> at <where>. <confirmed / suspected / unknown>: <evidence>.

### SEO | AI visibility | Paid search | Pipeline
Two to four lines each, with a small table where useful.

### Next week
| Action | Owner | Metric it moves | Status of last week's version |
```

## Quality checks

- Every number names its source and window; windows match across sources.
- Unsettled data is labelled provisional.
- No page-level sessions or platform-claimed conversions were added up.
- Every "why" is labelled confirmed, suspected or unknown.
- Small counts (under 20) are not interpreted.
- Missing sections are named, not silently dropped.
- The summary leads with bad news if there is any.

## Common mistakes

- **Reporting every number with commentary.** Readers stop at line five. Report what moved beyond noise; leave the rest in the table.
- **Reading Monday's unsettled data as a drop.** Search Console and ad conversions fill in later. Flag it.
- **Narrating causes from timing.** "Traffic rose because of the new post" needs the post's own numbers. Otherwise say "coincided with".
- **Platform conversions as pipeline.** Google Ads, LinkedIn and Meta each claim the same lead. The CRM counts it once.
- **Changing the format each week.** A fixed layout makes changes visible at a glance.
- **Comparing a holiday week with a normal one** without saying so.

## Related skills

- `monthly-business-review`: the monthly view with targets, wins, misses and next bets.
- `marketing-dashboard`: the live view behind these numbers.
- `ai-share-of-voice-weekly`: the AI visibility section on its own, with alert rules.
- `seo-performance-report`: the full SEO read when search needs more than four lines.
- `metric-change-explainer`: when one move needs a proper explanation.
- `ppc-weekly-report`: the paid search detail for the ads team.
