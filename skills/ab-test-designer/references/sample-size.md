# Sample size and run time

All numbers here are for a two-sided test at 95% confidence (α = 0.05) and 80% power, the usual defaults. Show the inputs and the result in the plan so anyone can check them.

## Conversion rates (yes or no per user)

Per variant:

n = (z_α + z_β)² × [p1(1 − p1) + p2(1 − p2)] ÷ (p2 − p1)²

- p1 = baseline rate (for example 0.04 for 4%).
- p2 = p1 × (1 + MDE), where MDE is the relative lift (0.15 for 15%).
- z_α = 1.96 (95%, two-sided), z_β = 0.84 (80% power), so (z_α + z_β)² ≈ 7.84.
- For 90% power use z_β = 1.28; the sample grows by about a third.

### Worked example

Baseline 4% demo-form conversion, MDE 15% relative (4.0% → 4.6%), 1,500 users a day reach the page, two variants split 50/50.

- p1 = 0.04, p2 = 0.046, p2 − p1 = 0.006.
- p1(1 − p1) = 0.0384; p2(1 − p2) = 0.043884; sum = 0.082284.
- n = 7.84 × 0.082284 ÷ 0.000036 ≈ 17,900 users per variant.
- Total = 35,800 users ÷ 1,500 a day ≈ 24 days → round up to 28 days (four full weeks).

### Lookup table: users per variant

Computed with the formula above (95% confidence, 80% power, two variants). Rows are baseline rates, columns relative MDE.

| Baseline | 5% | 10% | 20% | 30% |
|---|---|---|---|---|
| 1% | 637,000 | 163,000 | 42,700 | 19,800 |
| 2% | 315,000 | 80,700 | 21,100 | 9,800 |
| 3% | 208,000 | 53,200 | 13,900 | 6,450 |
| 5% | 122,000 | 31,200 | 8,160 | 3,780 |
| 10% | 57,800 | 14,700 | 3,840 | 1,770 |
| 20% | 25,600 | 6,510 | 1,680 | 770 |

Rule of thumb from the same formula: at low baselines you need about 16 ÷ (MDE²) conversions per variant in the control: roughly 1,600 for a 10% lift, 400 for 20%, 180 for 30%.

## What the traffic can detect

Turn it round when traffic is fixed. With n users per variant available in four weeks:

MDE (absolute) ≈ 2.8 × √(2 × p1 × (1 − p1) ÷ n), and relative MDE = that ÷ p1.

Example: 1,500 users a day for 28 days, two variants, gives 21,000 per variant. With p1 = 0.04: 2.8 × √(2 × 0.04 × 0.96 ÷ 21,000) ≈ 0.0054, so about 0.54 points, or 13% relative. If the change can't plausibly move the metric by 13%, the test can't detect what it will do.

## Adjustments

**More than two variants.** Each variant is compared with control, so split α across the comparisons (Bonferroni: α ÷ number of comparisons). Multiply n per variant by about 1.21 for two variants plus control, and 1.33 for three plus control. Total traffic grows with the number of arms too, so a four-arm test needs roughly 2.7 times the users of a two-arm test.

**Uneven splits.** A 90/10 split to limit risk needs about 2.8 times the total users of a 50/50 split for the same MDE; 80/20 needs about 1.6 times. Use uneven splits only when the risk is real, and ramp up to 50/50 once the variant is confirmed to work technically.

**Revenue and other averages.** For revenue per visitor or order value, use:

n = 2 × 7.84 × σ² ÷ δ²

where σ is the standard deviation of the metric per user and δ is the absolute difference you want to detect. Revenue per visitor is usually very skewed (most visitors spend nothing, a few spend a lot), so σ is large and samples are big. Example: mean revenue per visitor $2.00, σ $12, detect $0.20 (10%): n ≈ 2 × 7.84 × 144 ÷ 0.04 ≈ 56,500 per variant. Get σ from user-level data; don't guess it. Capping extreme values (for example at the 99th percentile) before the test, and saying so in the plan, makes these tests feasible.

**Per-session or per-page-view metrics.** If you randomise users but measure clicks per page view, views from the same user are correlated and the simple formula overstates precision. Prefer a per-user metric, or ask the testing tool how it handles it.

## Run time rules

1. Days = (n per variant × number of variants) ÷ users per day at the test point.
2. Round up to whole weeks; minimum two weeks.
3. Maximum about six weeks. Longer tests suffer from cookie deletion (users re-randomised), seasonality and other site changes.
4. If the run time is too long, in this order: test a bolder change; run it where traffic is higher; choose a primary metric closer to the change; drop variants; accept a larger MDE and say so.

## Tools that don't use a fixed sample

Sequential tests (always-valid p-values or confidence sequences) allow looking at any time, at the cost of a larger sample for the same power. Bayesian tools report "probability to beat control" and expected loss rather than p-values. Both are fine; write the tool's own stopping rule into the plan and don't translate its numbers into a fixed-sample p-value.
