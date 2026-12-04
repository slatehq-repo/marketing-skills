---
name: client-health-review
description: "Reviews which agency clients are at risk and why: reads each client's health band and the drivers behind it across relationship, delivery and results, the account manager's own read, overdue and waiting-on-client work, sentiment and risk signals on recent client calls, and renewal and notice dates, then ranks the clients that need attention by retainer at risk and names one move per client with dated evidence. Use when someone asks which clients need attention, who is at risk of churning, for a portfolio or book-of-business review, the Monday client check, renewals coming up, or why a client is red. Requires Slate (slatehq.com): the Agency view with client health, client calls and tasks."
license: MIT
compatibility: "Requires the Agency view in the Slate app (client health, client calls, contracts, tasks across client workspaces); it isn't available through the Slate MCP server yet. Without Slate, the same method runs on a spreadsheet with one row per client, filled from the project tool, call notes and reports."
metadata:
  title: "Client health review"
  category: "Agency operations"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Agency, Tasks, AI Tracker, Pages and site analytics, Schedules and Signals in the Slate app; list_workspaces, set_workspace, query_tasks, get_visibility_report, query_pages (Slate MCP, one client at a time)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/client-health-review"
  author: "Slate"
  version: "1.0.0"
---

# Client health review

Answers the Monday question for an agency: which clients need attention this week, why, and what to do about each. It reads every client's health and the evidence behind it, separates what the agency controls (a delivery slip) from what it doesn't (a new CMO, a budget cut), and ranks the shortlist by the money at stake and the days to renewal. A generic "how are our clients doing?" answer repeats whoever complained last; this one counts signals, cites the call, task or metric behind each claim, and says plainly which clients it couldn't read.

> **Requires Slate.** This skill runs on client health, client calls and tasks across your client workspaces from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (the Agency view isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Which clients need attention this week?", "who's at risk?", "portfolio review", "book-of-business review", "renewals in the next 90 days", "why is <client> red?", "prep me for the leadership meeting on accounts".
- A weekly routine before the account team's meeting, or a monthly review for the agency owner.
- Not for reading one client's calls in depth: use `client-call-sentiment`.
- Not for comparing results across clients: use `multi-client-benchmark`.
- Not for the report the client sees: use `client-monthly-report`.

## What you need

Required:
- **Scope**: every client the person can see (default), only their own clients, or a named list.

Ask for, or assume and state:
- **Signal window**: the last 30 days for calls, tasks and notes (default); renewals and notice deadlines in the next 90 days.
- **Expected contact cadence**: default a call or note every two weeks per client; some clients are monthly.
- **The account manager's view** on any client where they disagree with the computed band.

Money is visible only to the people allowed to see it. If retainers are hidden, rank without them and say so; don't ask the person to find the figures.

## Data and tools

- **In Slate:** Agency lists the clients in the person's scope with each one's health band (Healthy, Watch, At risk, or not enough data), the score's drivers by pillar (relationship, delivery, results) with the evidence behind each, the account manager's own read and its reason where set, a 12-week trend, renewal and notice dates, open, overdue and waiting-on-client tasks, the team's notes, and each recorded client call's read (sentiment, risk signals with a short quote, commitments both ways). Retainer and retainer at risk show only to the org owner and the client's account manager or account director. Inside each client's workspace, Tasks, AI Tracker and Pages and site analytics hold the detail behind a delivery or results driver. Schedules and Signals can rerun the review every Monday.
- **With the Slate MCP server:** client health, client calls, contracts and renewals aren't available through MCP yet; use the Slate app. MCP can only check the detail behind one driver, one client at a time: `list_workspaces`, `set_workspace`, then `query_tasks` (`view: "list"`, `due: "overdue"` or `state: ["blocked"]`), `get_visibility_report` (`view: "trends"`) or `query_pages` (`view: "list"`).
- **Without Slate:** one spreadsheet row per client: retainer, renewal and notice dates, last contact date, sentiment of the last three calls, risk signals heard, overdue tasks (agency side), tasks waiting on the client with their age, main KPI against target. Fill it weekly from the project tool, call notes and reports. The method below is the same.

## Procedure

1. **List the scope.** Pull every client in scope with its band. Count them. Name any client you couldn't read and why ("not in your clients"); never fill a gap from memory.
2. **Shortlist.** Keep clients that are At risk; Watch with a renewal or notice deadline inside 90 days; down a band since last week; marked concerned or at risk by their account manager; or with no call or note for twice their expected cadence. More than 10: keep the top 10 by retainer at risk (or band, then days to renewal) and say how many more there are.
3. **Read each shortlisted client.** Record, each with a date and a link:
   - band, score and its top two drivers with their evidence;
   - the account manager's read and reason; it overrides the computed band, so show both;
   - delivery: overdue agency tasks (count, oldest), failed or stalled work;
   - waiting on the client: count and the oldest item's age;
   - the last three client calls: date, sentiment, risk signals with their short quotes, commitments the agency owes that are past due;
   - people: a new decision maker, someone leaving, the decision maker missing from recent calls;
   - results: the metric behind any results driver, against its target;
   - dates: renewal, notice deadline, next meeting.
4. **Name the primary cause.** One of: delivery slip, results concern, relationship (new stakeholder, sponsor gone quiet, approvals stalling), commercial (budget pressure, payment issue), competitive (another agency, an RFP, moving in-house or to AI), scope friction. Two independent signals pointing the same way make it "confirmed"; one makes it "possible". Write which.
5. **Choose one move per client.** Match the move to the cause: a delivery slip gets a recovery date and an owner; a results concern gets an explanation with evidence and a revised plan; a new stakeholder gets a fresh introduction and a short value recap; budget pressure gets options at lower scope before the client proposes cutting; an RFP or data-export request goes to the account director the same day. Each move has an owner, a date and the evidence that will show it worked.
6. **Keep it internal.** Changes inside a client's workspace (task status, new tasks) are proposals for the person to approve, never made silently. Nothing from this review goes into a client workspace or a client-facing document.
7. **Rank and total.** Rank by retainer at risk where visible, otherwise by band and then days to renewal; say which. Give the portfolio count by band, renewals inside 90 days, and the retainer at risk with the clients it leaves out.
8. **Add the watch list and the gaps.** Healthy clients with one warning sign (a first negative call, a first overdue item), and clients with "not enough data", no recorded calls, or a band that rests on one pillar only.

## Decision rules

Defaults; adjust to the agency's own cadence and service mix.

| Signal | Treat as |
|---|---|
| Renewal or notice deadline in 90 days and band below Healthy | Top of the list |
| A request for data exports, account ownership or admin access | Urgent: possible switch |
| Another agency, an RFP or an in-house hire mentioned on a call | Urgent: competitive |
| Decision maker absent from the last three calls, or leaving | Relationship risk |
| Two of the last three calls neutral or negative after positive ones | Relationship risk |
| Waiting on the client for more than 14 days | Approval drag, not a delivery slip |
| Three or more overdue agency tasks, or the oldest over 14 days | Delivery slip |
| Main KPI behind target two months running | Results concern |

## Output

An internal note for the account team, never sent to clients.

```markdown
## Client health review: <scope>, <date>
Clients in scope: <n>. Read: <n>. Not readable: <names and reason>.
Ranked by: <retainer at risk / band, then days to renewal>.

### Needs attention
| Client | Band (account manager's read) | Trend | Cause (confirmed/possible) | Evidence, dated | Renewal | Move | Owner | By |

### Watch
- <client>: <one signal>, <date>, <link>.

### Portfolio
Healthy <n> · Watch <n> · At risk <n> · Not enough data <n>.
Renewals in 90 days: <n>. Retainer at risk: <amount> (excludes <n> clients you can't see).

### The three moves that matter most this week
1. ...

### Gaps
```

## Quality checks

- Every cause cites at least one dated item: a call with its quote, a task, a note or a metric.
- Counts and totals were computed from the data, and each total says how many clients it covers.
- Clients outside the person's scope or with hidden retainers are named as such, not skipped silently.
- The account manager's read and the computed band are both shown where they differ.
- Each move has one owner and one date.
- Quotes keep their redactions; no names, emails or phone numbers were restored.
- Nothing in the note was written to a client workspace.

## Common mistakes

- **Ranking by gut.** The loudest client isn't the riskiest. Rank by money at stake and days to renewal.
- **Treating waiting-on-client as a delivery failure.** Late approvals are a relationship signal; fix them with the client, not the team.
- **One negative call becomes a crisis.** Compare like with like: an escalation call runs negative by design.
- **Fixing symptoms.** A results concern raised by a new CMO is a stakeholder problem first.
- **Silent gaps.** A review that drops the clients it couldn't read looks healthier than the portfolio is.
- **Leaking the review.** Health bands, call reads and retainers are agency-internal and never reach the client.

## Related skills

- `client-call-sentiment`: what one client's calls say, in depth.
- `client-qbr-deck`: the review meeting for a client up for renewal.
- `client-monthly-report`: the results the client sees each month.
- `multi-client-benchmark`: compare AI visibility and search results across clients.
- `scheduled-routines`: run this review every Monday and report only what changed.
