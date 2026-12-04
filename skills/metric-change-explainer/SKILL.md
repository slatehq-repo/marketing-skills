---
name: metric-change-explainer
description: "Explains why a marketing metric moved: states the change exactly, checks it is real (tracking, lag, calendar) and bigger than normal variation, splits it into its parts (signups = sessions × conversion rate, cost per lead = cost per click ÷ conversion rate), finds the segments carrying it, separates mix from rate, and tests each likely cause against what it would predict elsewhere, ending with the supported cause, the ones ruled out and what is still open. Use when someone asks why signups dropped, why conversions or cost per lead changed, why AI visibility fell, what happened to a number this week, or to explain a spike before a meeting. Requires Slate (slatehq.com): Search Console, GA4 and AI visibility data; Google Ads in the Slate app."
license: MIT
compatibility: "Needs the metric's history and its breakdowns. Built into Slate (app or MCP server); Google Ads data and Search Console queries in the Slate app only. Without Slate, the same method runs on exports from GA4, Search Console, the ad platform and the CRM."
metadata:
  title: "Metric change explainer"
  category: "Analytics and reporting"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_pages, get_visibility_report, query_citations, query_sentiment (Slate MCP); Pages and site analytics, AI Tracker, Google Ads and HubSpot sync in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/metric-change-explainer"
  author: "Slate"
  version: "1.0.0"
---

# Metric change explainer

Turns "why did this number move?" into an answer that holds up in a meeting. It pins down exactly what changed, rules out broken tracking, late data and calendar effects, checks the move is bigger than the metric's normal swing, breaks the metric into its parts to see which part moved, finds the segments carrying the change, and then tests each plausible cause by what else it would have to show. It names a cause only when the evidence fits it and the alternatives are ruled out; otherwise it says what is most likely and what would confirm it.

> **Requires Slate.** This skill runs on your Search Console, GA4 and AI visibility data from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client. Google Ads data and Search Console queries run inside the Slate app only.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Why did signups drop last week?", "why is cost per lead up?", "what happened to demo requests?", "why did our AI share of voice fall?", "explain this spike", "is this drop real?".
- Before a leadership meeting where a number moved, or when a weekly report flags a change.
- Not for organic search traffic drops: use `traffic-drop-diagnosis`, which carries the search-specific checks.
- Not for routine reporting: use `weekly-marketing-report`.
- Not for proving a channel causes results: use `incrementality-test`.

## What you need

Required:
- **The metric and its definition** (which event, which system), and **the two windows**: the period that looks wrong and what it is compared with.

Ask for, or assume and state:
- **What the team already suspects**, so it gets tested, not assumed.
- **The change log**: releases, tracking or tag changes, campaigns launched or paused, budget and bid changes, pricing or form changes, with dates.
- **The source of record** for outcomes (CRM or database), to check GA4 and ad platforms against.
- Default windows: the latest full week against the average of the four before it, or the latest 28 days against the 28 before.

## Data and tools

- **In Slate:** Pages and site analytics gives Search Console and GA4 by page and by day, with key events split by channel and source/medium, plus site-level totals and Search Console queries; AI Tracker gives mention rate, share of voice, citations and sentiment by platform and over time; Google Ads gives spend, clicks, conversions, search terms and auction insights; HubSpot sync gives leads and deals for the source of record.
- **With the Slate MCP server:** `query_pages` with `view: "list"` for each window (with `filters.channel_group` or `filters.source_medium` to locate the change) and `view: "timeseries"` with a `page_id` to see the day it broke; `get_visibility_report` with `view: "trends"`, `bucket: "day"` or `"week"` and `platforms` to split by engine; `query_citations` with `view: "domains"` for which sources engines switched to; `query_sentiment` with `view: "by_brand"` for sentiment shifts. Google Ads, Search Console queries and CRM data aren't available through MCP: use the Slate app or exports.
- **Without Slate:** exports from GA4 (by day, channel, device, landing page), Search Console, the ad platform (by campaign and day, with change history) and the CRM, for both windows and the same period last year.

## Procedure

1. **State the change exactly.** Metric, definition, windows, value then and now, absolute and percentage change, source. For example (illustrative numbers): "Demo requests: 100 → 75 (−25%), last full week vs the 4-week average, GA4 `generate_lead`". Writing it down often shows the windows are unequal or the definition changed.
2. **Check it is real.**
   - *Data:* same definition and counting in both windows; no tag, consent or tracking change; the connector is healthy; the latest days are complete (Search Console runs 2–3 days behind, GA4 24–48 hours, ad conversions keep arriving for days).
   - *Second source:* does an independent count show the same move? GA4 signups against the database, ad clicks against GA4 paid sessions, Search Console clicks against GA4 organic sessions. If only one source moved, suspect that source.
   - *Noise:* compare the change with the last 8 comparable periods. Inside their range, it is normal variation: say so and stop.
   - *Calendar:* holidays, weekday mix, month-end, the same period last year.
3. **Break the metric into parts.** Write its identity and measure each part's change: signups = sessions × conversion rate; clicks = impressions × CTR; cost per lead = cost per click ÷ conversion rate; pipeline = leads × lead-to-opportunity rate × deal size; AI mentions = answers × mention rate. The part with the largest share of the change is the driver (for a product, a part's share = ln(part's ratio) ÷ ln(total ratio)).
4. **Find where it lives.** Before drilling, write the 3–5 breakdowns you will check (channel, landing page, device, campaign, country, platform, branded or not). For each segment, contribution = change in its count, or (rate now − rate then) × current volume for a rate. Keep segments carrying 10% or more of the change; stop drilling where one segment carries 50% or more. Checking dozens of slices will always find one that moved: don't.
5. **Separate mix from rate.** Recompute the metric with last period's rates at this period's mix. If mix explains 30% or more of the change, the story is "the traffic changed", not "conversion got worse".
6. **List candidate causes** from the change log and the usual suspects: tracking, calendar or seasonality, your own changes (site, content, prices, budgets, bids, targeting), platform changes (search updates, AI answer changes, ad auction pressure), competitors, demand.
7. **Test each cause by its predictions.** Write what each would also have to show, then check:
   - Tracking break: a step change on one day across all channels; the backend count unchanged.
   - Demand drop: branded search impressions down; all channels down together.
   - Lost rankings or citations: organic or AI-referred traffic only, specific pages or prompts, around a known date.
   - Auction pressure: cost per click up with impression share down; competitors' share up.
   - Landing page or form problem: conversion rate down across all channels on one page.
   - A paused campaign or cut budget: the drop sits in that campaign's traffic from that day.
   Mark each supported, ruled out or can't tell, with the evidence.
8. **Conclude with the right strength.** "Caused by" only when the evidence fits and the alternatives are ruled out; "most likely" when one fits best; "unexplained" when none fits, with what would settle it. Add the action, and what to watch next week to confirm.

## Output

```markdown
## Why <metric> moved: <then> → <now> (<change>), <window> vs <comparison>
Source: <system>. Second source: <system> shows <same / different>.

<3-sentence answer: the cause and its strength, the driver part, the action>

### Is it real?
Data checks: <...>. Normal range for this metric: <...>. Calendar: <...>.

### Which part moved
| Part | Then | Now | Change | Share of change |

### Where it moved
| Segment | Then | Now | Contribution | Share |
Mix vs rate: <mix explains n%>

### Causes tested
| Cause | Would predict | What the data shows | Verdict |

### Action and what to watch
```

## Quality checks

- The change is stated with definition, windows, values and source.
- Data health, lag, a second source, normal variation and calendar were checked before any cause.
- The metric was split into parts and the driver part named.
- Breakdowns were chosen before drilling, with the 10% and 50% rules applied.
- Every cause has a prediction and a verdict; timing alone is never "caused by".
- The conclusion's wording matches the strength of the evidence.

## Common mistakes

- **Explaining noise.** A 12% weekly swing in a metric that swings 15% every week needs no cause.
- **Trusting one source.** If GA4 signups fell and the database didn't, the story is tracking, not demand.
- **Blaming the last change made.** Timing fits many causes; test what each would predict.
- **Drilling until something moves.** With enough slices, one always does. Pick the breakdowns first.
- **Missing the mix shift.** More low-intent traffic lowers the conversion rate even when nothing broke.
- **Reading incomplete days.** The last 2–3 days fill in later in Search Console and ad platforms.

## Related skills

- `traffic-drop-diagnosis`: the same discipline for organic search traffic, with search-specific causes.
- `weekly-marketing-report`: where most of these questions start.
- `funnel-analysis`: when the change sits in one step of the path to conversion.
- `ai-competitor-visibility-teardown`: when a competitor's AI visibility jump is the cause.
- `tracking-plan`: when the cause turns out to be tracking.
