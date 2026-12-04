---
name: marketing-plan
description: "Builds a quarterly or annual marketing plan that starts from the revenue goal and works back: the wins, pipeline or orders needed, what existing programs will deliver and the gap, a chosen strategy with the routes rejected, 3–8 programs each with an owner, budget, target and kill rule, a quarter-by-quarter roadmap and a review cadence. Use when someone asks for a marketing plan, an annual or quarterly plan, next year's marketing strategy, a growth plan, a board-ready plan tied to revenue, or how marketing will hit a revenue target."
license: MIT
compatibility: "Any AI agent. Works from the user's numbers: revenue goal, funnel conversion rates, budget and team. CRM, analytics and ad exports make the baseline exact; without them the plan runs on labelled assumptions."
metadata:
  title: "Marketing plan"
  category: "Marketing strategy and planning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, query_pages, get_visibility_report, mind_read, mind_grep, create_artifact, save_task (Slate MCP); Brand Kit, HubSpot sync, Google Ads, Pages and site analytics, AI Tracker, Brain, Artifacts and Tasks in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/marketing-plan"
  author: "Slate"
  version: "1.0.0"
---

# Marketing plan

Turns a revenue goal into a plan people can run and a finance lead can check. It works back from the goal to the wins, opportunities, leads or orders needed each quarter, subtracts what current programs already deliver, and plans only the gap: a chosen strategy, a short list of programs with owners, budgets, targets and the rule for cutting each one, a roadmap and a review rhythm. Generic plans list every channel and promise growth; this one shows its arithmetic, names what it won't do, and says what evidence would change it. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write our marketing plan for next year", "Q3 marketing plan", "how do we get to <revenue> with marketing", "growth plan for the board", "I'm the new head of marketing and need a plan", "turn this goal into a plan".
- Sales-led B2B, product-led SaaS, ecommerce and local businesses; the funnel math changes, the method doesn't.
- Not for a single campaign: use `integrated-campaign-plan`.
- Not for splitting a budget across channels on its own: use `channel-mix-planner`.
- Not for the goal tree and team OKRs on their own: use `marketing-okrs-kpis`.
- Not for a product launch: use `launch-plan`; for entering a new market with a new product, `gtm-plan`.

## What you need

Required:
- **The revenue goal** for the period, and which part marketing is accountable for (new customers, expansion, all revenue).
- **Business model** and how customers buy: sales-led with deal sizes, self-serve with plans, online orders, local bookings.
- **Period**: a quarter or a year.
- **Budget** (a number or a range) and **team**: people, their hours on marketing, agencies and contractors.

Ask for, or assume and state:
- **Baseline for the last 4 quarters by source**: leads, qualified leads, opportunities, wins, average deal or order value, conversion between stages, sales cycle length, spend by channel. If a rate is missing, use the company's own nearest figure; if none exists, use a labelled planning assumption and a task to measure it in month one.
- **What was tried** and how it did; fixed dates (launches, events, price changes); constraints (regions, compliance, brand rules); last year's plan.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience, products and competitors. HubSpot sync gives deals and pipeline by source and stage. Google Ads gives paid search spend and conversions. Pages and site analytics give GA4 traffic and key events by channel, and Search Console performance. AI Tracker gives the brand's share of voice in AI answers over time. Brain holds past decisions and what was tried. Artifacts keeps the plan; Tasks assigns the first quarter's actions.
- **With the Slate MCP server:** `get_brand_context` for the brand. `query_pages` with `view: "list"`, `date_range` `{preset: "365d"}` and `filters.channel_group` (for example `["Organic Search"]`) returns GA4 sessions and key events per page for that channel; sum the pages for a channel total. `get_visibility_report` with `view: "trends"` and `bucket: "month"` for AI share of voice. `mind_grep` and `mind_read` for earlier plans and decisions. `create_artifact` to save the plan; `save_task` (with `title`, `brief`, `dueAt`, `assignee`) for each first-quarter action. CRM pipeline and Google Ads data aren't available through MCP; use the Slate app or exports.
- **Without Slate:** a CRM report of deals by source and stage for the last four quarters, the GA4 channel report, ad platform exports and the finance plan. With none of these, the plan still works on labelled assumptions; say which numbers to replace first.

## Procedure

1. **Frame the goal.** Write the target, the period, marketing's share and the constraints in five lines. Confirm anything inferred in one message, together with every other question.
2. **Lay out the baseline.** Volumes and conversion rates at each stage for the last four quarters, by source; fully loaded cost per customer by channel (spend plus people, tools and agencies); cycle length. Mark every missing figure.
3. **Work back the funnel.** Revenue ÷ average deal or order value = wins; ÷ win rate = opportunities; and so on up to leads or sessions. Shift by the sales cycle: pipeline that must close in Q2 is created in Q1 or earlier. Run low, expected and high cases with the range of each rate. Worksheet in `references/plan-template.md`.
4. **Find the gap.** Project what current programs deliver at their recent run rate (the baseline). The plan's job is the difference between the goal and the baseline. If the expected case can't close the gap with the budget, say so now and show what more budget, more time or a smaller goal each buys; the user picks.
5. **Choose the strategy.** Write 2–3 different routes (for example "own high-intent search", "account-based outbound with events", "product-led activation"). Compare them on fit with how the audience buys, evidence it works for this company, time to effect within the period, cost and team capacity. Pick one, write its strongest counterargument, and one line on why each other route lost.
6. **Pick the programs.** 3–5 per quarter, 4–8 for a year. Each gets a program card: goal and target (with the funnel math behind it), how it works, audience, owner, budget, leading indicator, first read date, and the rule to cut or scale it. Programs that existed before keep their card, updated.
7. **Set the budget.** About 70% on proven programs, 20% on promising ones, 10% on experiments; hold 10% in reserve, released at the mid-period review to whatever is beating its target. Check the cost per customer each program implies against what a customer is worth (payback or lifetime value) and against each channel's minimum workable spend.
8. **Check capacity.** Hours each program needs against hours the team has. Cut, sequence or outsource until it fits; a plan that needs 140% of the team fails quietly.
9. **Build the roadmap.** Annual: quarter by quarter, with the first 90 days by month. Quarterly: by week or fortnight. Every line has an owner and a date.
10. **Set measurement and cadence.** One outcome per program plus its leading indicator; a weekly leading-indicator check, a monthly program review, a quarterly re-plan. Attribution: CRM source plus a "how did you hear about us" field, read side by side.
11. **Write the decision rules.** Cut or rework a program when its leading indicator is under half its target at the read date; scale when it is above target and its cost per customer is within limit; re-forecast when the expected case moves by more than 15%.
12. **Write it up** with a 150–250 word summary first: the goal, the gap, the strategy, the three biggest moves, the main risk and the next action.

## Output

```markdown
# Marketing plan: <company>, <period>
## Summary (150–250 words)
## Goal and gap
| | Low | Expected | High |
| Wins needed | | | |
| Baseline delivers | | | |
| Gap to plan for | | | |
## Strategy
Chosen route, why, strongest counterargument. Rejected routes, one line each.
## Programs
| Program | Target | Owner | Budget | Leading indicator | Read date | Cut / scale rule |
## Budget
| Line | Proven / promising / experiment / reserve | Amount | Share |
## Roadmap
| Quarter or month | Program | Milestone | Owner |
## Measurement and cadence
## Assumptions to replace
| Assumption | Used value | How and when we'll measure it |
```

Full template, with a worked example in round numbers: `references/plan-template.md`.

## Quality checks

- Every target traces back through the funnel math to the revenue goal; the program targets add up to the gap.
- Every rate is marked as own history, user-stated or planning assumption.
- Budget lines sum to the budget; team hours fit the team.
- Every program has an owner, a read date and a cut or scale rule.
- The plan names at least one thing it chose not to do, and why.
- Pipeline timing respects the sales cycle.

## Common mistakes

- **Planning the whole goal instead of the gap.** Current programs already produce part of it; plan the difference.
- **Ignoring the sales cycle.** A six-month cycle means next year's first half is mostly decided by this year's pipeline.
- **A program for every channel.** Spreading a small team over nine channels produces nine weak results.
- **Targets without a mechanism.** "Grow LinkedIn" is not a program; name the action, the audience and the number.
- **No rule for stopping.** Without a cut rule, every program lives all year whether it works or not.
- **Invented benchmark rates presented as facts.** Label assumptions and replace them with real figures in month one.

## Related skills

- `marketing-okrs-kpis`: turn the plan into a goal tree and team OKRs.
- `channel-mix-planner`: the detailed budget split across channels.
- `demand-gen-strategy`: the programs that create and capture B2B pipeline.
- `integrated-campaign-plan`: plan each big campaign in the roadmap.
- `marketing-ideas`: options to fill the experimental 10%.
- `marketing-forecast`: a forecast to check the plan against.
