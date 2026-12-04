---
name: client-qbr-deck
description: "Builds the quarterly business review deck for one agency client: the goals and each KPI against baseline and target, what was promised against what was delivered, AI visibility and search results with the misses stated plainly, the client's asks from the quarter and how each was handled, and next quarter's plan with actions owned on both sides and one clear ask, as a slide-by-slide outline with speaker notes and sources, ready to design. Uses the agency's internal read of the account to decide what the deck must address, without showing it. Use when someone asks for a QBR, quarterly review deck, executive business review, renewal deck, value recap for a client, or a quarterly client presentation. Requires Slate (slatehq.com): the client's results, tasks, client calls and contract in the Agency view."
license: MIT
compatibility: "Requires the Slate app: client calls, contract dates and the Agency view aren't available through the Slate MCP server yet (the client's results and tasks are). Produces an outline with speaker notes; any slide tool, or an agent that can write .pptx files, turns it into the deck. Without Slate, it runs on the quarter's monthly reports, exports and call notes."
metadata:
  title: "Client QBR deck"
  category: "Agency operations"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Agency, AI Tracker, Pages and site analytics, Keyword Tracker, Google Ads, Tasks and Artifacts in the Slate app; list_workspaces, set_workspace, get_visibility_report, query_citations, query_pages, query_tasks, query_artifacts, create_artifact (Slate MCP, for the results slides)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/client-qbr-deck"
  author: "Slate"
  version: "1.0.0"
---

# Client QBR deck

Builds the deck that answers the one question a client's decision maker brings to a quarterly review: was this worth it, and what happens next? It recaps value in the client's own numbers against the baseline agreed at the start, sets promised work against delivered work, admits the misses with what changed, shows the client their own asks and how each was handled, and ends with a plan where the client owns some of the actions. Generic QBR prompts produce a feature parade with every arrow green. This one starts from the agency's honest internal read of the account, so a risk is addressed on slide two instead of surfacing at renewal.

> **Requires Slate.** This skill runs on the client's results, tasks, recorded client calls and contract from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (client calls, contracts and the Agency view aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "QBR for <client>", "quarterly review deck", "executive business review", "renewal deck", "value recap", "what do we show <client> this quarter?"
- Each quarter, and always 60 to 120 days before a renewal or notice deadline.
- Not for the monthly results report: use `client-monthly-report`.
- Not for the internal risk review: use `client-health-review`.
- Not for designing slides from a finished outline: use `presentation-designer`.

## What you need

Required:
- **The client** and **the quarter**.
- **Goals, KPIs, baseline and targets**, usually from onboarding.
- **The scope**: deliverables and services in the statement of work.

Ask for, or assume and state:
- **Audience**: the day-to-day team (an operational review) or the decision maker (an executive review: shorter, outcomes first). Default: decision maker present.
- **The ask**: renew, expand, change scope, or agree a recovery plan.
- **Last quarter's commitments**, if a review was held.
- **Slide template and branding**: the agency's own; default a clean 16:9 layout.
- **Length**: default 10–14 slides plus an appendix.

## Data and tools

- **In Slate:** inside the client's workspace, AI Tracker and Insights give the quarter's mentions, position and share of voice against the client's competitors, and the pages engines cite; Pages and site analytics give Search Console and GA4 results by page and channel; Keyword Tracker, site-level Search Console queries and Google Ads (if in scope) are app only; Tasks and Artifacts show what was delivered. Agency gives the contract (services, term, renewal and notice dates), the client's people and who decides, the quarter's client calls with their asks, commitments, wins and sentiment, and the client's health. Artifacts keeps the outline.
- **With the Slate MCP server:** the results slides can be pulled through MCP: `list_workspaces`, `set_workspace` with the client's workspace, `get_visibility_report` (`view: "both"`, `from` and `to` for the quarter, `bucket: "month"`), `query_citations` (`view: "urls"`), `query_pages` (`view: "list"` with one `date_range` per month; tracked pages only), `query_tasks` (`view: "list"`, `state: ["done"]`), `query_artifacts`, and `create_artifact` for the outline. Client calls, contract and health aren't available through MCP.
- **Without Slate:** the quarter's three monthly reports, Search Console, GA4 and rank tracker exports, the project tool's done list, call notes and the contract.

## Procedure

1. **Read the account internally first.** Health band and its drivers, sentiment of the last three client calls, open asks, overdue commitments, renewal and notice dates, any new decision maker. Decide the deck's job: confirm the renewal, rebuild trust, or open an expansion. None of this internal read appears on a slide.
2. **Build the value recap.** Each KPI: baseline (day zero), each month of the quarter, now, target. Use the client's own data and metric names. If no baseline was set, this review sets one and says so.
3. **Set promised against delivered.** Every scoped deliverable and every commitment from the last review: delivered (link), late (why, new date) or dropped (who agreed). Count them.
4. **Show the results.** AI visibility: share of voice and mention rate by month against the top three competitors; buyer questions won and lost; new pages cited. Search and site: clicks and key events by month, the pages that drove the change. Separate what the agency's work plausibly influenced (work shipped before the gain, on the pages that gained) from what the market did.
5. **State the misses.** At least one, with the cause and what changed. A review with only wins isn't believed.
6. **Show what you heard.** The client's asks from the quarter's calls, paraphrased, each with how it was handled. Don't put call quotes on slides; the call reads are internal.
7. **Address the risk directly.** If step 1 found one (results concern, slow approvals, a new stakeholder, budget pressure), give it a slide early in the deck: what happened, what the agency changed, what it needs.
8. **Plan next quarter.** Three to five priorities tied to the goals, each with the metric the next review will judge it on. Client-owned actions (approvals, access, subject-matter time, budget decisions) with names and dates.
9. **Make the ask.** One slide, backed by the evidence above: renewal terms, a scope change, or a recovery plan with a check-in date.
10. **Write the outline.** Per slide: title as a full-sentence takeaway, the content (numbers, chart type, table), speaker notes with the source and date of every number. Data tables go in the appendix.
11. **Build or hand off.** Build the deck in the agency's slide tool, or let an agent that can write .pptx files build it from the outline with native charts. Share it with the client after an internal review.

## Output

A slide-by-slide outline with speaker notes, saved as a document; the deck is built from it.

```markdown
# QBR: <client>, <quarter>
Audience: <names, roles>. Meeting: <date>. Renewal: <date>. Deck job: <renew / rebuild trust / expand>.

1. Title
2. The quarter in one slide: 3 results against goals, 1 miss, the ask
3. Goals and KPIs: baseline, by month, now, target
4. Promised against delivered (<n> of <n> delivered)
5. AI visibility: share of voice against <competitors>, by month
6. Search and site: clicks and key events, pages behind the change
7. What worked, with evidence
8. What didn't, and what we changed
9. What you asked for, and where each stands
10. [Only if needed] The issue we need to solve together
11. Next quarter: priorities and how we'll judge them
12. What we need from you (names, dates)
13. The decision we're asking for
Appendix: data tables, method notes, sources and pull dates

Speaker notes per slide: talking points, the source and date of each number.
```

## Quality checks

- Every number has a source and a pull date in the notes, and comes from this client's data only.
- KPIs are shown against the baseline and the target, not only against last quarter.
- Promised against delivered covers every scoped deliverable and every past commitment.
- At least one miss is on a slide, with its cause and the change made.
- No internal content on slides: health band, call sentiment, risk signals, retainer at risk or team notes.
- Client-owned actions have names and dates.
- The ask is a single, specific decision.

## Common mistakes

- **The feature parade.** Activity counts and tool screenshots don't answer "was it worth it?" Lead with outcomes in their numbers.
- **No baseline.** Without day-zero numbers every gain is arguable. Set one now if it's missing.
- **Hiding the risk.** If the account manager knows the client is worried, the deck addresses it early, not at the end.
- **Quoting the client's calls back at them.** Paraphrase their asks; the call reads are agency-internal.
- **A plan only the agency owns.** If the client owns no actions, slow approvals will sink next quarter too.
- **Last quarter's deck with new dates.** If nothing changed, send a one-page summary instead of holding a meeting.

## Related skills

- `client-monthly-report`: the three monthly reports this review builds on.
- `client-call-sentiment`: the quarter's asks, wins and signals from client calls.
- `client-health-review`: the internal read that sets the deck's job.
- `client-onboarding`: the baseline and targets the value recap measures against.
- `presentation-designer`: design the deck from this outline.
