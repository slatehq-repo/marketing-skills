---
name: client-monthly-report
description: "Writes the monthly results report an agency sends one client: each agreed KPI against target, last month and the baseline, AI visibility and share of voice against the client's own competitors, organic search and conversions from the client's own data, the work delivered against the plan with links, what didn't work and what changes, and next month's plan including what the client owes, built from that client's workspace only and written in the client's language. Use when someone asks for a client report, a monthly client update, the monthly SEO or AEO report for a client, a white-label report, or what we did for a client this month. Requires Slate (slatehq.com): the client's AI visibility, Search Console, GA4 and task data."
license: MIT
compatibility: "Requires Slate (app or MCP server) with the client's own workspace. AI visibility, page-level Search Console and GA4, tasks and artifacts work through MCP by switching to the client's workspace; Search Console queries, rank tracking, Google Ads and Dashboards are in the Slate app only. Without Slate, it runs on exports, with no comparable AI visibility source."
metadata:
  title: "Client monthly report"
  category: "Agency operations"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "list_workspaces, set_workspace, get_brand_context, get_visibility_report, query_citations, query_sentiment, query_pages, query_tasks, query_artifacts, create_artifact (Slate MCP); AI Tracker, Pages and site analytics, Keyword Tracker, Google Ads, Tasks, Dashboards, Agency and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/client-monthly-report"
  author: "Slate"
  version: "1.0.0"
---

# Client monthly report

Produces the report a client reads in five minutes and trusts: did we hit the goals, what moved and why, what the agency shipped, what didn't work, and what happens next month. Every number comes from the client's own workspace with its source and pull date, every explanation points to evidence, and misses are stated before they're asked about. Generic report prompts produce a page of green arrows and claimed credit; this skill compares against the targets that were agreed, calls small moves "steady", and never borrows a number from another client.

> **Requires Slate.** This skill runs on each client's AI visibility, Search Console, GA4 and task data from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Monthly report for <client>", "client update for November", "what did we do for <client> this month", "the SEO and AI visibility report for the client", "white-label report".
- Once a month per client, a few working days after month end so the data has settled.
- Not for the agency's internal read of the relationship: use `client-health-review`.
- Not for the quarterly review meeting: use `client-qbr-deck`.
- Not for a brand's own internal monthly review: use `monthly-business-review`.
- Not for comparing clients with each other: use `multi-client-benchmark`.

## What you need

Required:
- **The client** (its workspace) and **the month**.
- **The agreed KPIs and targets**, usually from onboarding or the scope. With no targets, report against last month and the baseline, and write "no target agreed".

Ask for, or assume and state:
- **Comparison**: previous month (default), plus the same month last year where the business is seasonal and the data exists.
- **Reader**: the day-to-day marketing contact (default), with a short summary on top a decision maker can read alone.
- **Known events**: launches, site changes, client-side changes, search engine updates.
- **Last month's plan and open asks**, so the report answers them.
- **Branding**: the agency's name and style; the report doesn't need to mention the tools.

## Data and tools

- **In Slate:** all from the client's own workspace. AI Tracker and Insights give mentions, average position and share of voice by competitor with the trend; AI Tracker also shows cited pages and the sentiment of answers. Pages and site analytics give Search Console clicks and impressions and GA4 sessions and key events per page and by channel. Search Console queries, Keyword Tracker ranks, Google Ads and Dashboards are app only. Tasks and Artifacts show what was delivered. Agency holds last month's asks and commitments from client calls: use them to make sure the report answers them, but keep the internal read (health, sentiment, retainer) out of the report. Artifacts keeps the draft.
- **With the Slate MCP server:** `list_workspaces`, then `set_workspace` with the client's workspace; check the name before reading. `get_brand_context` for the domain and competitors. `get_visibility_report` with `view: "both"`, `from` and `to` for the month and `bucket: "week"`; call it again for the previous month to get each competitor's change. `query_citations` (`view: "urls"` or `"domains"`, same dates) for the pages engines cite; `query_sentiment` (`view: "summary"`). `query_pages` with `view: "list"` and a `date_range` (`start`, `end`) for each month; it covers tracked pages only, so never add page sessions into a site total. `query_tasks` with `view: "list"` and `state: ["done"]` for work completed, and `query_artifacts` for documents delivered. `create_artifact` saves the draft. Search Console queries, Keyword Tracker, Google Ads, Dashboards and the Agency view aren't available through MCP: use the Slate app or ask for exports.
- **Without Slate:** Search Console and GA4 exports for both months, the rank tracker's export, the ad platform's report and the project tool's list of completed work. For AI visibility there is no comparable source; at most, run the same prompts by hand each month and label it a manual sample.

## Procedure

1. **Lock the client and the period.** Calendar month, the comparison month, the pull date. One client per report: never pull another client's numbers, not even as "context".
2. **Read the goals.** List each KPI with its baseline, target and target date. Work out the pace: where the KPI should be by now for the target to be met.
3. **Pull every KPI.** This month, last month, the baseline, the target, the source and the pull date. A source that failed is "not available this month", never zero.
4. **Judge each KPI.** Ahead, on pace or behind against the pace from step 2. Describe moves under 10% month on month (under 3 points for share of voice on a set of fewer than 50 prompts) as "steady", unless the same direction has held for three months.
5. **Explain only with evidence.** A move gets a cause only when something supports it: a shipped deliverable whose date fits, a page that gained or lost clicks, a competitor newly cited, a known event. Otherwise write "we're checking <what>". Never claim a lift that started before the work shipped.
6. **List the work delivered.** From completed tasks and delivered documents, grouped by deliverable in the scope, with links. Put last month's plan next to it: delivered, moved (new date and reason), or dropped (who agreed).
7. **State what didn't work.** Every KPI behind pace, in plain words, with the cause if known and the change for next month. Put it before the next-month plan, not at the end.
8. **Plan next month.** Three to five items, each tied to a KPI. List what the client owes (approvals, access, content, reviews) with names and dates.
9. **Write the summary last.** Three to five sentences: the result against the main goal, the biggest move and its cause, one miss, and the one decision needed from the client.
10. **Edit for the reader.** Their words (leads, demo requests, sales), not tool terms; explain "share of voice" once. No adjectives that grade results; let the numbers do it. Check the report contains nothing internal: no health band, call sentiment, retainer or notes. Save it as a draft; a person reviews and sends it.

## Output

A report of one to three pages, plus an appendix of data tables if the client wants it.

```markdown
# <Client>: monthly report, <month>
Prepared by <agency>, <date>. Data pulled <date>; compared with <month>.

## Summary
3-5 sentences.

## Goals and KPIs
| KPI | This month | Last month | Baseline | Target (by) | Status | Source |

## AI visibility
Share of voice and mention rate against <competitors>, trend by week.
Pages engines cite most; changes since last month.

## Search and site
Clicks, impressions, key events by channel; pages that gained and lost most, with the reason.

## Work delivered
| Deliverable | Planned | Status | Link |

## What didn't work and what changes

## Next month
| Item | KPI it serves | Owner | Due |
What we need from you: <item, person, date>.
```

## Quality checks

- Every number came from the client's own workspace or a named export, with a pull date.
- No other client's data, name or result appears anywhere.
- Each KPI is judged against its target pace, not only against last month.
- Every cause has evidence; unexplained moves say what is being checked.
- Planned versus delivered is complete, including moved and dropped items.
- At least the KPIs behind pace are covered in "What didn't work".
- No internal content (health, call reads, retainer, team notes) is in the report.
- Tracked-page totals are labelled as such and not presented as site totals.

## Common mistakes

- **Activity instead of results.** "Published 8 articles" is a delivery line, not an outcome. Lead with the KPIs.
- **Claiming credit for the market.** A seasonal lift or a competitor's outage is not the agency's win; say what drove it.
- **Hiding the miss on page four.** Clients find it anyway. State it early with the fix.
- **Reading noise as trend.** Small AI prompt sets swing from run to run; call small moves steady.
- **Changing the yardstick.** Comparing with a different period, competitor set or prompt set each month makes trends meaningless.
- **Tool jargon.** Translate CTR, impressions and positions into what the client cares about.

## Related skills

- `client-onboarding`: where the baseline and targets this report measures against come from.
- `client-qbr-deck`: three monthly reports become the quarterly review.
- `client-health-review`: the internal view of the same client.
- `ai-visibility-report`: a deeper AI visibility analysis when one month needs it.
- `seo-performance-report`: a deeper organic search report.
