---
name: incrementality-test
description: "Plans a holdout or geo test that shows what a channel or campaign really adds, beyond what it gets credit for: the question and the decision rule written before launch, the right design (pause, geo split, audience holdout or budget step), a check that the test can detect the effect the platform claims, length, guardrails, the cost of running it, and how to read and act on the result. Use when someone asks whether ads are incremental, whether branded search or retargeting is worth paying for, to plan a geo test, holdout, lift test or pause test, or what the business would lose if a channel were switched off. Needs Google Ads and GA4 data: Slate (slatehq.com) includes both, or use Google Ads and GA4 directly."
license: MIT
compatibility: "Needs 8–12 weeks of daily or weekly spend and outcome history: Google Ads (Slate app), GA4 (Slate app or MCP server) and the CRM or database count of the outcome. Without Slate, Google Ads, GA4 and CRM exports. A spreadsheet or code runs the power check."
metadata:
  title: "Incrementality test"
  category: "Analytics and reporting"
  requires: "data"
  data-needed: "Google Ads access; GA4 access"
  slate-tools: "query_pages (Slate MCP); Google Ads, Pages and site analytics, HubSpot sync and Sheets in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/incrementality-test"
  author: "Slate"
  version: "1.0.0"
---

# Incrementality test

Plans the test that answers "what would we lose if we turned this off?", which no attribution report can. It writes down the question and what the team will do with each possible answer before anything changes, picks a design the business can afford, and checks in advance whether the test can see an effect of the size the ad platform claims. A test that can't detect the claimed effect is redesigned or not run. The plan ends with the readout format, so the result is read the way it was agreed, not the way someone hopes.

> **Needs live data.** Weeks of Google Ads spend, GA4 sessions and key events and your own count of signups or orders don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate (Google Ads and CRM data are in the app) or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`) for the GA4 side. New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, export daily spend and conversions from Google Ads, sessions and key events from GA4, and the outcome from the CRM or database.

## When to use

- "Are our ads incremental?", "is branded search worth paying for?", "does retargeting actually work?", "plan a geo test", "holdout test", "lift test", "what happens if we pause LinkedIn?".
- Before a big budget decision, when attribution and the platform disagree, or when a channel takes credit for conversions that look like they'd happen anyway.
- Not for comparing two ad or page versions: use `ab-test-designer`.
- Not for crediting channels from tracking data: use `attribution-analysis`.
- Not for a paid social creative test plan: use `paid-social-test-plan`.

## What you need

Required:
- **The channel or campaign** to test and **what the platform claims** for it (conversions per week).
- **The outcome of record**: signups in the database, CRM leads, orders, booked calls. Not the platform's own conversions.
- **History**: 8–12 weeks of weekly outcome counts and spend, plus the same weeks last year if seasonal.

Ask for, or assume and state:
- **Where customers are**: countries, states or cities, to see whether a geo split is possible.
- **What the team will accept losing** during the test (conversions or revenue).
- **Sales cycle length**: for B2B, pipeline lags the test by weeks.
- **Constraints**: markets that can't be paused, contracts, launches in the period.

## Data and tools

- **In Slate:** Google Ads gives daily spend, clicks, conversions, search terms and auction insights, and makes approved changes such as pausing and resuming campaigns or changing budgets; location targeting for a geo split is set in Google Ads itself. Pages and site analytics gives GA4 sessions and key events by channel and landing page; HubSpot sync gives leads and deals as the outcome of record. Sheets holds the plan and the weekly readout.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, a `date_range` per week and `filters.channel_group` (for example `["Paid Search"]` and `["Organic Search"]`) gives key events by channel for the guardrails, such as organic picking up what paid used to capture. Google Ads and CRM data aren't available through MCP: use the Slate app or exports.
- **Without Slate:** Google Ads (with its own experiments and, where the account qualifies, conversion lift studies), GA4, and a CRM or database export of the outcome by day and region.

## Procedure

1. **Write the question and the decision rule first.** "If pausing branded search in the test regions for 4 weeks lowers signups by less than X a week, we cut brand spend by Y; if more, we keep it." Name who decides, and get their sign-off before launch.
2. **Choose the outcome and guardrails.** Primary: the outcome of record. Guardrails: organic branded clicks, direct traffic, other channels' key events, revenue per order. Guardrails show where demand went.
3. **Pick the design** (detail and set-up in `references/designs-and-power.md`):
   - **Geo holdout:** switch the channel off (or on) in a matched set of regions and compare with the rest. Best when targeting by location works and there are enough regions.
   - **Pause (on/off):** switch off everywhere and compare with the weeks before and the same weeks last year. Cheapest and weakest, because nothing runs alongside as a control.
   - **Audience holdout or platform lift study:** the platform withholds ads from a random group. Clean, but it needs volume and trusts the platform's measurement.
   - **Budget step:** cut or raise spend 30–50% for a few weeks to see the marginal effect, when a full pause is too costly.
4. **Check the test can see the effect.** From the history, take the weekly outcome's average and its week-to-week standard deviation. The smallest weekly drop a test of k weeks can detect (80% power, 5% significance) is about 2.8 × standard deviation × √(2 ÷ k). If the platform's claimed conversions per week are below that, the test can't settle it: lengthen it, widen the test area, choose a higher-volume outcome, or don't run it.
5. **Set the length and calendar.** Whole weeks, at least 4, avoiding holidays, launches and price changes. Add a post-period for lagged outcomes: B2B pipeline is read 30–90 days after the test ends. Freeze other changes in the test area and log any that happen.
6. **Price the test.** Expected loss if the platform is right = claimed conversions per week × weeks × share of the market in the test. Show it to the decision owner before launch.
7. **Plan contamination controls.** People crossing between test and control regions, national campaigns, other channels changing budget during the test, and branded search absorbing paused brand ads (that is part of the answer: measure total branded clicks, paid plus organic).
8. **Launch with a record.** The exact time each change was made, what was changed, and who approved it.
9. **Read the result as agreed.** Lift = outcome in the test area − its expected value without the change (from the control regions, or from the pre-period adjusted by last year for a pause). Give the interval, incremental conversions, incremental cost per conversion (spend ÷ incremental conversions) against the platform's cost per conversion, and the verdict under the pre-written rule: clear effect, no detectable effect (state the smallest detectable effect), or inconclusive.
10. **Act and schedule the recheck.** Apply the decision. Results drift as markets and competitors change: retest in 6–12 months.

## Output

```markdown
## Incrementality test plan: <channel / campaign>, prepared <date>

Question: <...>
Decision rule (signed off by <name>, <date>): <if ... then ...>
Design: <geo holdout / pause / audience holdout / budget step>
Test and control: <regions or groups, how matched>
Primary outcome: <metric, system of record>. Guardrails: <...>
Detectable effect: <n per week> at <k> weeks; platform claims <n per week> → <can / can't detect>
Dates: <start> to <end>; post-period read on <date>
Expected cost if the platform is right: <...>
Change freeze and log: <...>

### Readout (after the test)
| Metric | Test | Expected without change | Lift | Interval |
Incremental cost per conversion: <...> vs platform-reported <...>
Verdict under the rule: <...>. Recheck on <date>.
```

## Quality checks

- The decision rule and owner were written before launch.
- The outcome comes from the CRM or database, not the platform.
- The detectable-effect check was done, and the test can see the claimed effect.
- Length is whole weeks, at least 4, clear of holidays and launches, with a post-period for lagged outcomes.
- The expected cost was shown to the owner.
- "No detectable effect" is reported with the smallest effect the test could have seen.

## Common mistakes

- **Running a test too small to answer.** If the claimed effect is below the detectable effect, a null result means nothing.
- **Platform conversions as the outcome.** The platform measuring its own lift is the claim, not the evidence.
- **Deciding the rule afterwards.** A result can always be read as a win once you see it.
- **Pausing in a busy or odd week.** Seasonality looks like lift. Use whole, ordinary weeks and last year's pattern.
- **Ignoring where demand went.** Pausing brand ads moves clicks to organic results; count both.
- **Calling it after one week.** Early looks swing; read at the planned end.

## Related skills

- `attribution-analysis`: what tracking credits each channel with, before testing what it causes.
- `ab-test-designer`: tests between two versions of a page or ad.
- `google-ads-audit`: tidy the account before testing it.
- `channel-mix-planner`: reallocate budget once the result is in.
- `paid-organic-overlap`: whether paid search takes clicks organic would have won.
