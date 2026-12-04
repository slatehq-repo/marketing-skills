---
name: budget-pacing-monitor
description: "Checks Google Ads spend against the monthly plan every day: month-to-date spend, run rate, projected month-end spend per campaign and for the account, the daily budget needed to land on plan, and whether an underspending campaign can absorb more at all. Alerts the owner only when a campaign drifts out of its band, stops spending or spikes, early enough to correct before month end. Use when someone asks about budget pacing, overspend or underspend, whether we will hit our ad budget, a month-end spend projection or daily ad spend alerts. Requires Slate (slatehq.com): Google Ads spend and budgets from a connected account, with Schedules and Signals for the daily run."
license: MIT
compatibility: "Needs a Google Ads account connected in the Slate app; the daily run and alerts use Schedules and Signals. Not available through the Slate MCP server yet. Without Slate, a daily Google Ads export (cost by campaign and day, with daily budgets) and a reminder or cron job give the same check."
metadata:
  title: "Budget pacing monitor"
  category: "Paid media"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Google Ads, Schedules and Signals in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/budget-pacing-monitor"
  author: "Slate"
  version: "1.0.0"
---

# Budget pacing monitor

Answers the question a budget owner asks every morning: will each campaign, and the account, land on this month's plan? It projects month-end spend from the recent run rate, works out the daily budget each campaign needs from today, and separates the campaign that's capped by its budget (more money will spend) from the one held back by rank or demand (more money will sit idle). It runs daily and speaks only when something is off, so the owner hears about a drift on day 10, not on day 30.

> **Requires Slate.** This skill runs on Google Ads spend, daily budgets and pacing from [Slate](https://slatehq.com), the AI marketing platform, with Schedules and Signals for the daily check. It runs inside the Slate app (Google Ads data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Are we on pace?", "will we overspend this month?", "why are we underspending?", "month-end spend projection", "alert me if Google Ads spend goes off plan", "set up daily pacing alerts".
- Daily during the month, and in the last week of a month or flight when small changes matter most.
- Not for whether the spend is efficient: use `google-ads-audit` or `google-ads-opportunities`.
- Not for the weekly performance summary: use `ppc-weekly-report`.
- Not for planning next quarter's budget: use `marketing-forecast`.

## What you need

Required:
- **The Google Ads account**, connected in Slate.
- **The plan**: the monthly budget per campaign or for the account. If there's no plan, use Slate's envelope (the enabled campaigns' daily budgets over the month) and say that's the yardstick.

Ask for, or assume and state:
- **Hard or soft cap.** A hard cap (a client contract, a purchase order) can't be exceeded at all; a soft cap tolerates a small overshoot. Default: soft.
- **Shape**: even across the month (default), front-loaded, back-loaded, or weekday-heavy.
- **Planned events**: launches, pauses, promotions, budget changes still to come.
- **Bands**: default on pace at 90–110% of plan, watch at 80–90% or 110–120%, act outside that; for hard caps, act above 100%.
- **Who gets alerts**, and the target CPA or ROAS per campaign, so more budget isn't pushed into a campaign that's over target.

## Data and tools

- **In Slate:** Google Ads gives daily cost per campaign, daily budgets, campaign status and the account's currency, time zone and data-through date; its pacing view sets the month's envelope from the enabled campaigns' daily budgets and forecasts month end from the last 7 days' run rate. Performance by campaign gives CPA and ROAS for the efficiency check; change history shows recent budget changes. Schedules runs this check every morning; Signals sends the owner a short alert only when something material changed. After the owner approves it, Slate can change a campaign's daily budget or pause or resume a campaign, one change at a time.
- **With the Slate MCP server:** Google Ads data isn't available through MCP yet; use the Slate app.
- **Without Slate:** a daily export from Google Ads of cost by campaign and day, with daily budgets, plus a spreadsheet for the maths and a reminder or cron job to run it.

## Procedure

1. **Fix the yardstick first.** Record the plan per campaign and for the account, the cap type, the shape and planned events, before looking at spend. Shared budgets (one budget used by several campaigns) are paced together.
2. **Read complete days only.** Month-to-date cost per campaign through yesterday in the account's time zone; today is partial and is left out. Note the data-through date; if the data is more than 48 hours old, say so and don't alert on it.
3. **Do the maths per campaign and for the account:**
   - days elapsed and days remaining (calendar days in the month);
   - run rate = average daily cost over the last 7 complete days; if weekends run 25% or more below weekdays, use separate weekday and weekend rates;
   - projected month end = month-to-date + run rate × days remaining, adjusted for planned events;
   - pace = projected ÷ plan;
   - required daily budget = (plan − month-to-date) ÷ days remaining.
   A budget changed in the last 7 days distorts the run rate: use only the days since the change, and say so.
4. **Know Google's rules.** On a given day Google can spend up to twice a campaign's average daily budget; over a calendar month it charges no more than the average daily budget × 30.4 and credits anything above that. Changing a daily budget mid-month recalculates that limit for the rest of the month. So a soft plan can be overshot on single days without breaking the month, and a hard cap needs the daily budget set from the required daily figure, not from the original plan. If unsure whether these rules still hold, check Google's current Google Ads help.
5. **Classify each campaign:** on pace, ahead (spending too fast) or behind (too slow), using the bands. A campaign with spend in the last 7 days and none yesterday is "stopped": check status, disapprovals, billing and budget.
6. **Ask whether a behind campaign can absorb more.** If it loses impression share to budget, or spends 90% or more of its daily budget most days, it's budget-capped and more budget will spend. If it loses share to rank, or spends well under its daily budget, more budget won't move it: the limit is bids, Quality Score, targeting or demand, and that goes to `google-ads-audit`. Use impression share where the data has it; otherwise the spend-to-budget days.
7. **Check efficiency before adding money.** Over the last 30 mature days, is the campaign at or under its target CPA (or over its target ROAS)? Don't propose more budget for a campaign over target; propose moving the shortfall to an on-target campaign that is budget-capped, or accept the underspend.
8. **Propose the correction.** New daily budget = the required daily figure, rounded, changed by no more than 20% at a time unless a hard cap is about to break. For an account behind plan, list the on-target, budget-capped campaigns that can take the gap. For a campaign ahead on a hard cap, the required daily budget or a pause. Each proposal shows the current budget, the new budget, the projected landing and the reason.
9. **Alert only on what's material.** Send a Signal when: the account or a campaign moved outside the act band; a hard cap is projected over 100%; a campaign stopped; yesterday's spend was 2× or more the 7-day average; or a month-end landing will miss by more than the band with fewer than 7 days left. Otherwise log the numbers and stay silent.
10. **Change only on approval.** The schedule never changes budgets by itself. When the owner wants Slate to make a change, show it on its own and wait for an explicit yes; one change at a time. Budget changes are reversible by changing back; pausing is reversible by resuming. Report a change as done only when Slate shows Google accepted it, and re-check pacing the next morning.

## Output

The alert (only when material), three lines at most:

```text
<account>: projected <x>% of the <month> plan (<projected> vs <plan> <currency>), <n> days left.
Biggest mover: <campaign>, <ahead/behind/stopped>: required daily <x> vs current <y>.
Proposed: <change>. Approve it in Slate; nothing changes until you do.
```

The daily table:

```markdown
## Pacing: <account>, <month>, data through <date>
| Campaign | Plan | Month-to-date | Run rate | Projected | Pace % | Required daily | Current daily | Constraint | Status | Proposal |
| Account total | … |
Notes: shared budgets, recent budget changes, planned events applied.
```

## Quality checks

- Only complete days are used, in the account's time zone, with the data-through date stated.
- The plan and cap type are stated; if the envelope stood in for a plan, the output says so.
- Run rates after a budget change use only the days since the change.
- Every "raise budget" proposal passed the efficiency check and the can-it-absorb check.
- No proposal changes a budget by more than 20% at once, except to protect a hard cap.
- Alerts fire only on the listed conditions; quiet days produce no message.
- No budget or status changed without the owner's explicit approval for that change.

## Common mistakes

- **Projecting from the month's average.** A budget raised on day 12 makes the month-to-date average useless. Use the recent run rate.
- **Fixing underspend with budget.** If a campaign is limited by rank, extra budget never spends.
- **Pushing money into a losing campaign to hit the number.** Landing on budget isn't the goal if CPA doubles.
- **Panicking at a single high day.** Google can spend up to twice the daily budget on one day; look at the month.
- **Big swings in the last week.** A large change late in the month overshoots or starves; correct early and in steps.
- **Alerting every day.** A daily message nobody reads hides the one that matters.

## Related skills

- `google-ads-opportunities`: the weekly sweep that also flags budget-capped winners and budgets on losers.
- `google-ads-audit`: when a campaign can't absorb budget because of rank or relevance.
- `ppc-weekly-report`: the weekly summary of spend, conversions and CPA.
- `marketing-forecast`: next month's or next quarter's plan.
- `google-ads-campaign-builder`: budgets for a new campaign before it has a run rate.
