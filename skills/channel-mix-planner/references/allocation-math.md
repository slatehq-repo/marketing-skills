# Allocation math

## Sheet layout

One tab per step, so anyone can change an input and see the split move.

1. **History**: channel, month, media spend, agency, tools, people time (cost), loaded cost (sum), outcome (from the deduplicated source), platform-reported outcome (for the overlap check), volume signals (impression share lost to budget, frequency, reach).
2. **Channel summary**: channel, months of data, total loaded cost, total outcomes, cost per outcome (last 2 quarters and full period), spend range (min and max month), curve fitted (yes or no), b, marginal return, headroom class, tier, minimum, cap.
3. **Allocation**: fixed commitments, minimums, step allocation log, tests, reserve, final split.
4. **Scenarios**: −20%, plan, +20%.

## Overlap check

Overlap ratio = sum of platform-reported conversions ÷ deduplicated conversions (CRM or analytics) for the same period. Above about 1.2, the platforms are counting the same customers; judge on the deduplicated number.

## Lag

For outcomes that arrive after the spend (B2B pipeline, high-consideration purchases), either judge on an earlier stage that arrives within the month (hand-raisers, qualified leads) or pair each month's outcomes with the spend from one sales cycle earlier.

## Diminishing-returns curve

Model: outcome = a × spend^b, with 0 < b < 1 meaning each extra unit of spend returns less than the last.

Fit, per channel:
1. Take periods with spend above zero (weeks for paid channels with enough volume, months otherwise). Need 12 or more, with the highest spend at least 20% above the lowest.
2. Take the natural log of spend and of outcome for each period (drop periods with zero outcomes, or add a small constant and say so).
3. Run an ordinary least squares regression of ln(outcome) on ln(spend). The slope is b; the intercept is ln(a).
4. Check the fit: if b is above 1 or below 0, or the fit explains very little (R² under about 0.3), don't use the curve; classify the channel by signals instead.

Marginal return at current spend S: the extra outcome from one more unit of spend = a × b × S^(b−1) = (average return at S) × b.

Projected outcome at a new spend S′: a × S′^b. Don't project far beyond the highest spend seen; past about 1.5 times the maximum, treat the projection as a guess.

Seasonality and other changes (a price change, a new landing page, a sales hire) bend the curve; note them and, where possible, compare like periods.

## Headroom from signals (no curve)

| Signal | Reading | Class |
|---|---|---|
| Search impression share lost to budget | Above 10% | Room to grow |
| Search impression share lost to rank | High, with budget loss low | Fix quality or bids before adding money |
| Cost per outcome when spend rose last time | Rose more than spend did | Near capacity or saturated |
| Social frequency per person | Climbing past about 3–4 a week with falling click rates | Saturated audience |
| Audience or list size | Already reached most of it in the period | Near capacity |
| Organic channels | Output-limited (people, content) rather than money-limited | Grows with capacity, not budget |

## Step allocation

1. Budget left after fixed commitments and minimums = R.
2. Step size = about 5% of the total budget.
3. Give one step to the channel with the highest marginal return that is below its cap; recompute its marginal return at the new spend (curve channels) or move it down one class after two steps (signal channels).
4. Repeat until R is spent on proven channels, the marginal returns are within about 15% of each other, or every channel hits a cap.
5. Then set aside the test budget (10–20% of the total) and the reserve (about 10%), taking them from the last steps allocated.

## Worked example (illustrative round numbers, not benchmarks)

Two channels, monthly. Paid search: 10,000 spend, 50 opportunities, so 200 per opportunity; fitted b = 0.5, so the marginal return is 0.5 × 50 ÷ 10,000 = 0.0025 opportunities per unit, or 400 per extra opportunity. Webinars: 6,000 loaded cost, 20 opportunities, 300 per opportunity; signal class "room to grow" (registrations limited by promotion, not by audience), treated as b about 0.8, so about 375 per extra opportunity. Paid search looks better on average (200 against 300) but the next unit of money does slightly better in webinars (375 against 400). The first extra step goes to webinars; after it, recompute and compare again.

## Scenarios

- **−20%**: remove steps in reverse order of marginal return; never cut a kept channel below its minimum; if a channel must go below its minimum, drop it whole and say so.
- **+20%**: add steps to channels with room to grow first, then raise the test budget; don't push any channel past 1.5 times its highest historical spend in one cycle.
