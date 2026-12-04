# Sizing a paid social test

Read this at step 5. The numbers in the examples are illustrative; use the account's own baseline.

## The quick rule

To detect a relative lift `r` in a conversion rate (for example 0.2 for a 20% lift) with the usual settings (5% false-positive rate, 80% power), the control cell needs about:

**conversions per cell ≈ 16 ÷ r²**

| Smallest lift worth acting on | Conversions needed per cell (about) |
|---|---|
| 10% | 1,600 |
| 20% | 400 |
| 30% | 180 |
| 50% | 64 |
| 100% (double) | 16 |

This holds for low rates (under about 10%), which covers almost every paid social conversion rate. Halving the lift you want to detect quadruples the sample. Most accounts can only detect big differences within a month, which is why concept-level tests beat cosmetic ones.

## The full formula

Units per cell (clicks or impressions):

**n ≈ 16 × p × (1 − p) ÷ d²**

- `p` = the baseline rate per unit: conversions per click, or conversions per impression.
- `d` = the smallest absolute difference worth acting on (challenger rate minus baseline rate).
- 16 is 2 × (1.96 + 0.84)², rounded: a two-sided 5% test with 80% power.

Choose the unit by what the variable changes:
- The variable changes only what happens after the click (offer, landing page, form): use conversions per click.
- The variable changes the ad itself (concept, hook, format, visual): it moves CTR and conversion rate together, so use conversions per impression.

## Worked examples (illustrative)

**Per click.** Baseline 5% of clicks convert (`p` = 0.05). Lift worth acting on: to 6% (`d` = 0.01, a 20% lift).
n ≈ 16 × 0.05 × 0.95 ÷ 0.0001 = 7,600 clicks per cell, about 380 conversions in the control.
At an example CPC of 2.00, that is about 15,200 per cell and 30,400 for two cells.
Settle for detecting a 50% lift instead (to 7.5%, `d` = 0.025): n ≈ 1,216 clicks per cell, about 61 conversions.

**Per impression.** Baseline 1 conversion per 1,000 impressions (`p` = 0.001). Lift worth acting on: 50% (to 0.0015, `d` = 0.0005).
n ≈ 16 × 0.001 × 0.999 ÷ 0.00000025 ≈ 64,000 impressions per cell, about 64 conversions.
At an example CPM of 10.00, that is about 640 per cell.

## From sample to budget and days

- Budget per cell = n × cost per unit (CPC for clicks; CPM ÷ 1,000 for impressions).
- Total = budget per cell × number of cells.
- Days = total ÷ daily testing budget.
- If days come out above 28: test a bigger difference, cut cells, move to a proxy metric higher in the funnel (same formula with the proxy's rate), or label the test directional.

## Rules that keep reads honest

- **Floor.** Below about 30 conversions per cell, only call clear losers through the stop-loss, never winners.
- **Several challengers.** Each extra challenger raises the chance of a false winner. With more than two challengers against one control, demand a bigger difference, or divide the 5% false-positive rate by the number of challengers.
- **Conversion lag.** Count conversions only once the attribution window has closed for the last test day, or stop spend and wait out the window before reading.
- **Same settings.** Every cell uses the same attribution setting, optimisation event, placements and schedule, except the variable under test.
- **Duration.** At least 7 days for a full weekly cycle; aim for 14; stop at 28, when fatigue and seasonality start to blur the result.
- **One read.** Decide on the planned read date. Looking daily and stopping at the first good-looking day inflates false winners.
