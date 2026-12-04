---
name: marketing-okrs-kpis
description: "Builds the goals and measures a marketing team runs on: one north-star metric that tracks the value customers get and leads revenue, a driver tree that breaks it into input metrics, one owner per driver, quarterly objectives with 2–4 key results set from each metric's baseline, guardrail metrics that must not get worse, a KPI dictionary with exact formulas and sources, and the review cadence. Use when someone asks for marketing OKRs, marketing KPIs, a north star metric, a metric tree, quarterly goals per team, what marketing should measure, or a scorecard."
license: MIT
compatibility: "Any AI agent. Works from the company goal and the team structure; baselines from the user's analytics, CRM and ad exports make the targets real. A BI tool or spreadsheet holds the scorecard."
metadata:
  title: "Marketing OKRs and KPIs"
  category: "Marketing strategy and planning"
  requires: "none"
  data-needed: "None"
  slate-tools: "query_pages, get_visibility_report, keyword_research, mind_grep, mind_read, create_artifact (Slate MCP); Dashboards, Pages and site analytics, HubSpot sync, Google Ads, AI Tracker, Brain and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/marketing-okrs-kpis"
  author: "Slate"
  version: "1.0.0"
---

# Marketing OKRs and KPIs

Gives a marketing team one number to steer by and a clear line from each team's quarterly goals to that number. It picks a north-star metric, breaks it into the drivers that produce it, gives every driver one owner, sets quarterly key results from real baselines rather than wishes, adds guardrails so a team can't hit its number by hurting another, and writes down exactly how each metric is calculated. Generic attempts produce a list of 30 KPIs nobody owns; this produces a tree of 10–15 metrics where every team can see how its work moves the company goal.

## When to use

- "Set marketing OKRs for Q3", "what KPIs should marketing track", "define our north star metric", "build a metric tree", "quarterly goals for each marketing team", "our scorecard is a mess", "what should the board see from marketing".
- Annual or quarterly planning, a new marketing leader, a reorganised team, or a scorecard that no longer predicts revenue.
- Not for the full plan of programs and budget: use `marketing-plan`.
- Not for building the dashboard itself: use `marketing-dashboard`.
- Not for the tracking set-up behind the metrics: use `tracking-plan`.
- Not for explaining why a metric moved: use `metric-change-explainer`.

## What you need

Required:
- **The company goal** for the year (revenue, customers, growth rate) and the **business model**.
- **The marketing teams** and what each does (for example content and SEO, demand gen, product marketing, lifecycle, brand).

Ask for, or assume and state:
- **Baselines for the last 4 quarters** for the metrics that make up the tree: traffic, sign-ups or leads, conversion rates, pipeline, customers, spend. Missing ones become measurement tasks.
- **Current OKRs or scorecard**, and what went wrong with them.
- **Ambition style**: committed goals (expected to be hit) or aspirational ones (70% is good). Default: committed for revenue-linked results, aspirational for one stretch result per team.

## Data and tools

- **In Slate:** Dashboards build a recurring view of the tree from connected data. Pages and site analytics give GA4 and Search Console baselines by page and channel; HubSpot sync gives pipeline and deals; Google Ads gives paid search results; AI Tracker gives share of voice in AI answers; Brain holds earlier goals and how they went; Artifacts keeps the OKR document.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, `date_range` `{preset: "365d"}` and `filters.channel_group` for GA4 sessions and key events by channel (sum the pages for totals). `get_visibility_report` with `view: "trends"` and `bucket: "month"` for a share-of-voice baseline. `keyword_research` with `view: "overview"` on the brand name for branded search volume. `mind_grep` and `mind_read` for last quarter's goals. `create_artifact` to save the result. Dashboards, CRM and Google Ads data aren't available through MCP; use the Slate app or exports.
- **Without Slate:** exports from GA4, Search Console, the CRM and ad platforms; a spreadsheet or BI tool for the scorecard.

## Procedure

1. **Frame it.** The company goal, the model, the teams, the period. Ask for missing baselines in one message.
2. **Choose the north star.** Test candidates against five questions: does it go up when customers get value; does it lead revenue by weeks or months; does it move often enough to read monthly; can marketing (with sales or product) move it; is it hard to inflate without real progress? Typical picks: sales-led B2B, qualified pipeline created (value); product-led, new accounts reaching the activation event; ecommerce, new customers who buy a second time within 90 days; local services, booked jobs. Pick one; reject the others in one line each.
3. **Build the driver tree.** Write the north star as a product or sum of drivers, and break each down until every leaf is something one team controls. Example for qualified pipeline: opportunities × average value; opportunities = hand-raisers × hand-raiser-to-opportunity rate (+ outbound and partner opportunities); hand-raisers = visits to high-intent pages × conversion rate; visits = search + paid + direct + referral. Three or four levels, 10–15 metrics. Mark each metric as output (a result) or input (an action the team takes).
4. **Fill baselines.** Last four quarters per metric, with source. Missing baselines get a task and a date; no target is set on a metric without one.
5. **Give each driver one owner.** One team owns each metric; others may contribute. If two teams claim the same metric, split it (for example organic versus paid visits) or pick one.
6. **Write team OKRs.** Per team per quarter: one objective in plain words tied to its driver, 2–4 key results. Each result is an output metric with baseline, target and date ("demo-page conversion from 2.1% to 2.8% by 30 September"). At most one input result per objective ("publish 12 comparison pages"), and only when the output can't move within the quarter. Label each result committed or aspirational.
7. **Set targets from evidence.** Start from the trend (last four quarters), add the expected effect of the planned work with its assumption written down, and check that the team targets roll up to the north-star target. If they don't, show the gap rather than inflating a team's number.
8. **Add guardrails.** For each key result, the metric that must not get worse while chasing it: lead quality (opportunity rate) next to lead volume, cost per customer next to spend, unsubscribes next to email volume, rankings of existing pages next to new content. Give each a threshold.
9. **Write the KPI dictionary.** For every metric: name, definition, formula, source system, owner, cadence and the red, amber and green bands. Standard definitions are in `references/kpi-dictionary.md`; adapt them, don't reinvent them.
10. **Set the cadence.** Weekly 15-minute check of inputs per team; monthly scorecard review of outputs and guardrails; quarterly scoring (0 to 1.0 per result, with one line on why) and reset.
11. **Specify the scorecard.** One page: north star trend; drivers with targets; each team's results in red, amber or green; guardrails. Build it in the dashboard or spreadsheet the team already opens.

## Output

```markdown
## Marketing OKRs and KPIs: <company>, <quarter or year>
North star: <metric>, baseline <n>, target <n> by <date>. Why this one; rejected options.

### Driver tree
<North star>
├── <Driver> (owner, output)
│   ├── <Driver> (owner, output)
│   └── <Input> (owner, input)
└── …

### Team OKRs
#### <Team>
Objective: …
| Key result | Baseline | Target | Date | Committed / aspirational | Guardrail (threshold) |

### Roll-up check
Team targets combined → <north star target>. Gap: <n> and how it will be closed or accepted.

### KPI dictionary
| Metric | Definition | Formula | Source | Owner | Cadence | Red / amber / green |

### Cadence
Weekly, monthly, quarterly: who, what, decisions.
```

## Quality checks

- One north star, with the reasons it beat the alternatives.
- Every metric in the tree has exactly one owner, a baseline with its source, and a formula.
- Team targets roll up to the north-star target, or the gap is shown.
- Every key result is a measurable outcome with a date; input results are the exception and labelled.
- Every key result has a guardrail.
- No target was set on a metric without a baseline.

## Common mistakes

- **Choosing traffic or leads as the north star.** Both can rise while revenue falls; pick a metric closer to value.
- **Thirty KPIs.** If everything is tracked, nothing is steered. Keep the tree to 10–15 metrics.
- **Activities as key results.** "Launch the newsletter" is a task; "1,500 subscribers with a 40% open rate" is a result.
- **Targets from ambition alone.** A target without a baseline and a reason is a guess that the team will learn to ignore.
- **Shared ownership.** Two owners means none; split the metric or choose.
- **Changing definitions mid-quarter.** Write the formula once in the dictionary and keep it until the next reset.

## Related skills

- `marketing-plan`: the programs and budget that these goals measure.
- `marketing-dashboard`: build the scorecard view.
- `tracking-plan`: the events and fields the metrics depend on.
- `weekly-marketing-report`: the weekly read-out against the tree.
- `metric-change-explainer`: when a metric moves and nobody knows why.
- `funnel-analysis`: find which driver is the constraint.
