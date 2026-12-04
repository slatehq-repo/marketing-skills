---
name: monthly-business-review
description: "Writes the monthly marketing business review: value shipped with a receipt for every item, KPIs against the targets as they were set, honest commentary per KPI, wins only where a measurement backs them, misses stated up front, last month's bets scored, and next month's bets as numbered proposals that can be approved one by one. Use when someone asks for a monthly business review, an MBR, a month-end marketing review for leadership, a board or a client, what marketing delivered this month, or a monthly report with wins and misses. Requires Slate (slatehq.com): AI visibility, Search Console and GA4 data, tasks and documents; Google Ads, CRM pipeline and Dashboards in the Slate app."
license: MIT
compatibility: "Needs the month's KPI data and a record of work shipped. Built into Slate (app or MCP server); Google Ads, CRM pipeline, site-level analytics and Dashboards in the Slate app only. Without Slate, the same method runs on exports from each tool plus a list of shipped work with links."
metadata:
  title: "Monthly business review"
  category: "Analytics and reporting"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_visibility_report, query_pages, query_tasks, query_artifacts, mind_read, mind_grep, create_artifact (Slate MCP); Dashboards, site analytics, Google Ads, HubSpot sync and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/monthly-business-review"
  author: "Slate"
  version: "1.0.0"
---

# Monthly business review

Writes the review a marketing lead hands to leadership or a client at the start of each month: what was shipped, with a link for every item; how each KPI did against the target as it was set, with one honest sentence each; which wins a measurement actually backs; what missed and why, stated first rather than buried; whether last month's bets happened and what they produced; and next month's bets as numbered proposals someone can approve one by one. Two to three pages, the same shape every month, readable without the analyst in the room.

> **Requires Slate.** This skill runs on your AI visibility, Search Console and GA4 data, tasks and documents from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client. Google Ads, CRM pipeline, site-level analytics and Dashboards run inside the Slate app only.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Monthly business review", "MBR", "month-end marketing review", "what did marketing deliver this month", "monthly report for the board / client", "wins and misses for the month".
- The first week of each month, a quarterly business review built from three monthly ones, or a client reporting cycle.
- Not for the short weekly update: use `weekly-marketing-report`.
- Not for a client deck with agency-specific sections: use `client-monthly-report`.
- Not for setting the KPIs and targets in the first place: use `marketing-okrs-kpis`.

## What you need

Required:
- **The KPIs and their targets as agreed**, with the date they were set. If a target changed during the quarter, both versions and the reason.
- **The month**: calendar month with exact dates.

Ask for, or assume and state:
- **Last month's review**, to score the bets it proposed. Without it, say "first review: no bets to score".
- **Work shipped**: tasks closed, pages published, campaigns launched, tests run, each with a link or ID. Default: gather from tasks and documents, then confirm.
- **Audience**: internal leadership, board or client. Default: internal leadership.
- **Seasonality**: for seasonal metrics, also compare with the same month last year.

## Data and tools

- **In Slate:** site analytics gives site-wide Search Console and GA4 totals against the previous period (GA4 for rolling windows such as the last 30 days, so state the exact dates); Pages gives per-page results and key events; AI Tracker gives mention rate, share of voice and citations; Google Ads gives spend and conversions; HubSpot sync gives leads, deals and pipeline; Dashboards holds the KPI views the team already uses; Tasks and Artifacts hold what was shipped; Brain holds past decisions and last month's bets.
- **With the Slate MCP server:** `get_visibility_report` with `view: "both"`, `bucket: "month"` and `from`/`to` for AI visibility; `query_pages` with `view: "list"` and a `date_range` per month for page results and key events (tracked pages only; never add page sessions into a site total); `query_tasks` for work closed in the month; `query_artifacts` for documents and reports delivered; `mind_read` and `mind_grep` for last month's review, targets and decisions; `create_artifact` to save the review. Google Ads, CRM pipeline, site totals and Dashboards aren't available through MCP: use the Slate app or ask for exports.
- **Without Slate:** exports from Search Console, GA4, the ad platforms and the CRM for the month and the comparison periods, the project tool's list of closed work, and last month's review. There is no comparable source for AI visibility.

## Procedure

1. **Freeze the frame.** Write the month's exact dates, the comparison (previous month; same month last year for seasonal metrics), the quarter-to-date window and the KPI list. The KPI list is last month's list: any KPI added, dropped or redefined is named with the reason. Targets are shown as originally set; a changed target appears with both values and the date it changed.
2. **Collect the receipts.** For every item of work shipped, a link or ID: the published URL, the document, the task, the campaign ID. "Shipped" means live or handed over, not "in progress". An item without a receipt goes in as "unverified" or comes out.
3. **Fill the KPI table from one source per KPI.** Use the source of record agreed for each KPI and don't re-derive it from a different tool. If two sources disagree, show the source of record and note the gap; don't quietly swap. A number you couldn't get is written as missing, never estimated.
4. **Set each KPI's status by pace.** Pace = quarter-to-date actual ÷ (quarter target × share of the quarter elapsed), or against the seasonal plan if there is one. On track: 95% or more. At risk: 80–95%. Off track: under 80%. "Not trackable" when the KPI as written has no data, and say what would make it trackable. Add one plain sentence per KPI: what happened and what is being done.
5. **Claim wins only with a measurement.** A win needs one of: a test result, a before-and-after on the same window length with nothing else changed, or a direct count in the system of record (deals closed from a named campaign in the CRM). Otherwise write "coincided with". Three to five wins at most, biggest first.
6. **State misses plainly.** Every off-track KPI and every stalled piece of work, with what is known about why, labelled observed or suspected, and what changes next month. An off-track headline KPI goes in the summary.
7. **Score last month's bets.** For each: done or not done, result (measured, too early with the date it can be read, or no effect), and keep, change or drop.
8. **Propose next month's bets.** Three to five, numbered, each with: what, the evidence for it, the KPI it should move and by how much (a range, labelled as an estimate), the cost or effort, the owner and the date the result can be read. Each can be approved on its own.
9. **List decisions and asks.** What needs leadership's or the client's yes, each with a link.
10. **Write the summary last, put it first.** Three to five sentences: the month against target, the biggest win, the biggest miss, the bet with most at stake. Keep the whole review to two or three pages; cut commentary before cutting receipts.

## Output

Use the template below; keep the section order every month.

```markdown
# Marketing review: <month>, <dates>
Prepared <date> from <sources>. Compared with <previous month>; <same month last year> where seasonal.

## Summary
<3–5 sentences, misses included>

## Value shipped
| Item | Type | Link / ID | Date live |

## KPIs
| KPI | Target (set <date>) | This month | Last month | QTD vs target | Status | Source |
<one sentence per KPI>

## Wins (measured)
- <win>: <number, window, source>; evidence: <test / before-after / system count>

## Misses
- <KPI or work>: <what happened>; why (observed / suspected): <...>; change: <...>

## Last month's bets
| # | Bet | Done? | Result | Keep / change / drop |

## Next month's bets (approve individually)
1. <bet>: evidence <...>; moves <KPI> by <range, estimate>; cost <...>; owner <...>; read on <date>

## Decisions and asks
## Sources and method
Windows, sources of record per KPI, what was missing, definitions changed.
```

## Quality checks

- Every shipped item has a link or ID, or is marked unverified.
- Every KPI number names its source; none is estimated or recomputed from another tool.
- Targets appear as set, with any change dated and explained.
- Every win names its evidence; correlation is written as "coincided with".
- Off-track KPIs appear in the summary.
- Last month's bets are all scored, none silently dropped.
- Each next bet has an owner, an expected effect labelled as an estimate, and a read date.

## Common mistakes

- **Moving the goalposts.** Swapping a missed KPI for a better-looking one, or quoting the revised target as if it were the original. Show both.
- **Claiming credit by timing.** Organic signups rose the month a campaign ran; that is not proof the campaign caused it.
- **Burying the miss.** A missed pipeline target in paragraph six reads as hiding it. Put it in the summary.
- **Forgetting last month's promises.** Bets that are never scored become noise. Score every one.
- **Activity as value.** "Published 12 posts" is output; pair it with what it produced or say it's too early to tell.
- **Ten pages.** Leadership reads one. Put the detail in the appendix.

## Related skills

- `weekly-marketing-report`: the weekly read-out the monthly review builds on.
- `marketing-dashboard`: the live KPI views behind the table.
- `metric-change-explainer`: explain a KPI that moved before writing its sentence.
- `marketing-forecast`: the range for next month's and next quarter's numbers.
- `client-monthly-report`: the agency version for a client.
- `marketing-okrs-kpis`: reset KPIs and targets at the quarter boundary.
