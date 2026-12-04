# Forecast methods and backtest

Read this for steps 4, 6 and 8 of the procedure. All numbers in the examples are illustrative, chosen to be easy to follow, not benchmarks.

## Baseline methods

### Run rate (under 12 months of history)

`forecast(month) = average of the last 3 complete months`

No seasonality. Use the wide default range (±15% next quarter, ±25% beyond) and say the history is short.

### Seasonal naive with growth (12–23 months)

`forecast(month) = value(same month last year) × growth`

`growth = sum(last 3 complete months) ÷ sum(same 3 months a year earlier)`

Example: the last three months total 30,000 sessions; the same three months a year earlier totalled 25,000. Growth = 1.2. Last year's March had 9,000 sessions, so this March's P50 = 10,800.

Fade the growth for later quarters: for quarter 3 and 4 of the horizon, use `1 + (growth − 1) × 0.5` unless there is a reason the growth continues (a channel still ramping, a funded plan).

### Seasonal index with trend (24 months or more)

1. For each past year, `index(month) = value(month) ÷ average monthly value of that year`.
2. Average each month's index across the years.
3. `deseasonalised(month) = value(month) ÷ index(month)` for the last 12 months.
4. Trend: the average month-on-month change of the deseasonalised series over the last 6–12 months (or fit a straight line to it).
5. `forecast(month) = (last deseasonalised level + trend × months ahead) × index(month)`.

If the indices of different years disagree a lot (one year's December index is 0.7 and the next 1.1), the seasonality is unstable: use the wider range.

## Paid channels from spend

`leads = planned spend ÷ cost per lead`

- Cost per lead: the trailing 3 months, per channel.
- Extra spend above recent levels (more than 20% higher): price the extra part at 1.2–1.5× today's cost per lead, labelled as an assumption. Example: recent spend 10,000 a month at 100 per lead gives 100 leads. Planned spend 15,000: the first 10,000 still gives 100 leads; the extra 5,000 at 130 per lead gives about 38. P50 = 138 leads, not 150.
- Cuts work the other way: the first spend removed is usually the least efficient, so leads fall less than spend.

## Funnel with lag

| Stage | Formula | Where the rate comes from |
|---|---|---|
| Leads | sessions × visit-to-lead rate | GA4 key events ÷ sessions, trailing 6 months, by channel |
| Opportunities | leads (month m − lag) × lead-to-opportunity rate | CRM cohorts at least `lag + 30` days old |
| Pipeline | opportunities × average opportunity value | CRM, trailing 6–12 months |

Lag: the median days from lead created to opportunity created, rounded to whole months. If the 80th percentile is much longer than the median, spread each month's leads over two or three months instead of one.

## Backtest

1. Pick a cut-off six months ago.
2. Using only data before the cut-off, run the same method for the six months after it.
3. For each horizon h (1 to 6 months ahead), compute the absolute percentage error: `|forecast − actual| ÷ actual`.
4. Look at the errors by horizon. Use the 80th percentile of the absolute errors (or the largest, with only a few points) at each horizon as the range half-width: `P10 = P50 × (1 − e)`, `P90 = P50 × (1 + e)`.
5. Check the sign of the errors. If the method was too high in five of six months, it is biased: adjust or say so.

Repeat with a cut-off 12 months ago when the history allows; more test points give a better range.

Funnel stages: the error at each stage adds up. As a rough rule, widen the pipeline range by the lead range plus the error of the conversion rate (the spread of the monthly lead-to-opportunity rate over the last 6–12 months).

## Verdict rules

| Target position | Verdict |
|---|---|
| Target ≤ P10 | Very likely |
| P10 < target ≤ P50 | Likely |
| P50 < target ≤ P90 | At risk: depends on adjustments landing |
| Target > P90 | Off track without a change |

Gap to close = target − P50. Express it as the input that would close it at today's rates: extra leads, extra sessions at the current visit-to-lead rate, or extra spend at the marginal cost per lead.

## Monthly tracking

| Month | P10 | P50 | P90 | Actual | Actual ÷ P50 | Inside range? |

Three months in a row outside the range, or the same side of P50 for four, means the method or an assumption is wrong: re-forecast and record why.
