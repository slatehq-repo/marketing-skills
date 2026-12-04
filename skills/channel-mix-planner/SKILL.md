---
name: channel-mix-planner
description: "Splits a marketing budget across channels from what each channel has returned and what the goal needs: puts every channel, paid and unpaid, on one outcome and one fully loaded cost, estimates where more spend still pays and where it has stopped paying, funds each kept channel's minimum workable budget, then moves money toward the best return at the margin within caps, with a test budget and a reserve. Delivers the recommended split, the same split at 20% less and 20% more, and the rules for the next change. Use when someone asks how to split the marketing budget, for a channel mix or media mix plan, budget allocation across channels, where to put extra money, what to cut, or whether a channel is saturated."
license: MIT
compatibility: "Any AI agent that can do arithmetic on a table. Needs the user's spend and results by channel for 6–12 months (ad platform, CRM or analytics exports); without history it produces a test-led starting split, labelled as such."
metadata:
  title: "Channel mix planner"
  category: "Marketing strategy and planning"
  requires: "none"
  data-needed: "None"
  slate-tools: "query_pages, import_csv_to_sheet, get_sheet_rows, create_artifact (Slate MCP); Google Ads, HubSpot sync, Pages and site analytics, Sheets and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/channel-mix-planner"
  author: "Slate"
  version: "1.0.0"
---

# Channel mix planner

Decides how much each channel gets, from evidence. Every channel (paid search, paid social, content and SEO, email, events, partners, outbound) is put on the same outcome and the same fully loaded cost, so a webinar program and a search campaign can be compared. Then the question changes from "which channel is best on average" to "where does the next euro or dollar do the most", because a channel's average return hides whether it has room to grow. The split funds minimum workable budgets first, moves money toward the best return at the margin in capped steps, and keeps a test budget and a reserve. Generic advice gives a percentage per channel from a blog post; this gives a split the user's own numbers support, and says how sure it is.

## When to use

- "How should we split next quarter's budget", "channel mix", "media mix plan", "budget allocation", "we got 30% more budget: where does it go", "we have to cut 20%: what goes first", "is LinkedIn saturated", "should we move money from paid to content".
- Quarterly or annual planning, a budget change, or a channel whose cost per result keeps rising.
- Not for pacing spend within a month: use `budget-pacing-monitor`.
- Not for structure and bids inside one ad platform: use `google-ads-audit` or `linkedin-ads-plan`.
- Not for proving whether a channel causes results at all: use `incrementality-test`.
- Not for the whole plan around the budget: use `marketing-plan`.

## What you need

Required:
- **The goal metric**: the one outcome every channel is judged on (opportunities, pipeline value, new customers, revenue, orders). One metric, not one per channel.
- **Total budget** for the period, and which parts are fixed (salaries, contracts, tools).
- **History per channel, per month, for 6–12 months**: spend (media plus agency, tools and people time), and outcomes from one source that doesn't double count (CRM or analytics, not each platform's own conversion count).

Ask for, or assume and state:
- **Target cost per outcome** or the value of an outcome (from margin or lifetime value).
- **Constraints**: contracts, events already booked, a channel leadership insists on, headcount.
- **Saturation signals** for paid channels: impression share lost to budget, frequency, audience size.
- **Sales cycle**, so outcomes are matched to the spend that produced them.

## Data and tools

- **In Slate:** Google Ads gives spend, conversions and impression share lost to budget for paid search. HubSpot sync gives pipeline and revenue by source, the deduplicated outcome to judge channels on. Pages and site analytics give GA4 key events by channel. Sheets holds the model so the team can change inputs and see the split move; Artifacts keeps the recommendation.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, `date_range` `{preset: "365d"}` and `filters.channel_group` (for example `["Paid Search"]`, `["Organic Search"]`) returns GA4 key events per page for that channel; sum the pages for each channel's total. Load platform and CRM exports into a sheet with `import_csv_to_sheet` and read them back with `get_sheet_rows`. Save the result with `create_artifact`. Google Ads and CRM data aren't available through MCP; use the Slate app or exports.
- **Without Slate:** ad platform exports, the CRM's opportunities or revenue by source, the GA4 channel report, finance's cost lines for people and tools, and a spreadsheet. Formulas and a sheet layout are in `references/allocation-math.md`.

## Procedure

1. **Fix the outcome and the costs.** One goal metric from one deduplicated source. For each channel, the fully loaded monthly cost: media, agency, tools and the share of people's time. Unpaid channels are not free; content and SEO carry writers, editors and tools.
2. **Build the history table.** One row per channel per month: cost, outcome, and volume signals. If the platforms' own conversions add up to more than about 1.2 times the CRM or analytics total, they overlap; use the deduplicated total. For long sales cycles, judge on an earlier stage (opportunities or hand-raisers) or shift outcomes back by the cycle.
3. **Compute the average return.** Cost per outcome and outcome per unit of spend, per channel, for the last two quarters and the full period. Note trends.
4. **Estimate the return at the margin.** Where a channel has 12 or more periods and its spend varied by at least 20% between low and high periods, fit a diminishing-returns curve (outcome = a × spend^b) and read the marginal return at current spend (average return × b). Where it hasn't, classify headroom from signals: impression share lost to budget above 10% means room to grow; cost per outcome rising when spend rose means saturation; social frequency climbing past about 3–4 a week means a tired audience. Mark each channel: room to grow, near capacity, saturated, or unknown. Method in the reference.
5. **Sort channels into tiers.** Proven: two or more quarters within target cost per outcome. Promising: early signal on small volume. Test: new. Cut candidate: above target cost for two quarters with no improving trend.
6. **Set minimum workable budgets.** Below a certain spend a channel can't produce enough results to learn from or for the platform's bidding to work: as a default, enough to buy 30–50 of the event it optimises for in the test window, and check each ad platform's current guidance on learning-phase volume. A channel that can't be funded to its minimum is merged, moved to a cheaper event, or left out this period.
7. **Allocate.** In order: fixed commitments; minimums for the proven and chosen channels; then the rest in steps of about 5% of the budget, each step to the channel with the best marginal return, until the marginal returns are within about 15% of each other or a cap binds. Keep 10–20% for promising and test channels and about 10% in reserve. Caps: no channel's budget moves more than 20–25% in one cycle; no channel above half the total unless the user accepts the risk.
8. **Project the result.** Outcomes at the new split from the curves (or from average returns cut by 10–20% for added spend where no curve exists), as low, expected and high. Compare with the goal; if it falls short, show the budget that would close it.
9. **Run the scenarios.** The same method at 20% less (cuts come from the lowest marginal return first, never below a kept channel's minimum) and 20% more (added money goes to the channels with room to grow, then to tests).
10. **Write the rules for the next shift.** Hold each change for 2–4 weeks for paid channels and a full quarter for content, SEO and brand before judging it; re-run the plan monthly for paid and quarterly overall; release the reserve at the mid-period review to the channel beating its target.

## Output

```markdown
## Channel mix: <company>, <period>, budget <amount>
Goal metric: <metric> from <source>. Data: <months>, <sources>. Confidence: <high / medium / low and why>.

### Channels today
| Channel | Monthly cost (loaded) | Outcomes | Cost per outcome | Trend | Marginal return | Headroom | Tier |

### Recommended split
| Channel | Current | Recommended | Change | Why | Minimum | Cap |
| Tests | | | | | | |
| Reserve | | | | | | |

### Projection
| | Low | Expected | High | Goal |

### Scenarios
| Channel | −20% budget | Current plan | +20% budget |

### Rules for the next change
Hold periods, re-run dates, reserve release, triggers.
```

## Quality checks

- One outcome metric from one deduplicated source; platform-reported conversions are not summed.
- Every channel carries its full cost, including people and tools.
- Marginal returns come from a fitted curve with enough data, or the channel is labelled with a signal-based class.
- Every kept channel is funded at or above its minimum; caps were applied.
- The split sums to the budget, and the projection is shown as a range.
- Assumptions (lags, haircuts, minimums) are written down where the reader can change them.

## Common mistakes

- **Allocating by average return.** The channel with the best average may be saturated; the next unit of money goes where the margin is best.
- **Trusting each platform's conversions.** Platforms each claim the same customer; the totals overlap.
- **Treating unpaid channels as free.** Content, SEO and events cost people's time; leave it out and they always look best.
- **Big jumps.** Doubling a channel overnight breaks its bidding and hides what the extra money did.
- **Funding everything a little.** Channels below their minimum produce noise, not learning.
- **Judging brand and content on last month.** They pay back over quarters; give them a longer hold period.

## Related skills

- `marketing-plan`: the plan this budget serves.
- `demand-gen-strategy`: the capture and create programs being funded.
- `incrementality-test`: whether a channel causes results, not just collects them.
- `attribution-analysis`: how outcomes are credited to channels.
- `budget-pacing-monitor`: keep each channel on its monthly budget.
- `marketing-forecast`: forecast results at the chosen split.
