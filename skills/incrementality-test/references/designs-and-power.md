# Test designs and the power check

Read this for steps 3, 4 and 9 of the procedure. Numbers in examples are illustrative, chosen to be easy to follow.

## Choosing a design

| Design | When it fits | Strength | Main risk |
|---|---|---|---|
| Geo holdout | Location targeting works for the channel; customers spread over 10 or more comparable regions | A control runs at the same time | Regions that don't track each other; people crossing between regions |
| Pause (on/off) | One market, high and steady volume, little seasonality | Simple, no set-up | No concurrent control: anything else that changes looks like lift |
| Audience holdout / platform lift study | Large paid social or video budgets; the account qualifies for the platform's study | Randomised by the platform | Minimum volumes; you rely on the platform's own measurement |
| Budget step | A full pause costs too much; you want the effect of the next or last 30–50% of spend | Shows marginal return, which drives budget decisions | Smaller effect, so it needs more volume or time |

## Matching regions for a geo holdout

1. List regions (countries, states, metro areas) with weekly outcome counts for 8–12 weeks.
2. Drop regions with fewer than about 5 outcomes a week; they add noise. Group small ones into larger units if needed.
3. Split into test and control so both groups have similar volume and similar weekly patterns. Sort regions by volume and alternate assignments, then check the fit.
4. Check the fit: the test group's weekly series against the control group's over the pre-period. Correlation of 0.8 or more and a stable ratio between them is workable. Below that, try other splits or use more history.
5. Prefer test regions that are a minority of volume (20–40%), so the cost of the test stays low.
6. Keep national campaigns, TV, PR and email the same in both groups during the test.

Expected value without the change in the test group = control group's value in the test period × (test ÷ control ratio in the pre-period).

## Power check (detectable effect)

For a comparison of k test weeks against k comparison weeks (or test against control over k weeks), with weekly standard deviation σ of the outcome:

`smallest detectable weekly change ≈ 2.8 × σ × √(2 ÷ k)`

2.8 comes from 80% power and 5% two-sided significance. For a geo test, σ is the standard deviation of the weekly difference between the test series and its expected value in the pre-period, which is usually smaller than the raw σ when regions are well matched; that is why matching matters.

Example: signups average 100 a week with σ = 12.
- k = 4: 2.8 × 12 × √0.5 ≈ 24 signups a week, a 24% drop.
- k = 8: 2.8 × 12 × √0.25 ≈ 17 a week.
If the platform claims the channel brings 15 signups a week, even 8 weeks can't reliably see it. Options: a geo design with a well-matched control (smaller σ), a longer test, a higher-volume outcome (key events instead of closed deals), or accept that the question can't be settled at this volume.

## Reading the result

| Item | How |
|---|---|
| Lift | Actual in test − expected without the change |
| Interval | Lift ± 2 × σ × √(2 ÷ k) as a rough 95% band; a bootstrap over weeks gives a better one |
| Incremental conversions | Lift × test weeks |
| Incremental cost per conversion | Spend withheld (or added) ÷ incremental conversions |
| Platform-claimed cost per conversion | Spend ÷ platform conversions, same period |
| Ratio | Incremental ÷ platform-claimed conversions: how much of the claim is real |

Verdicts:
- **Clear effect:** the interval excludes zero. Apply the decision rule.
- **No detectable effect:** the interval includes zero and the test could detect the claimed effect. The channel adds less than claimed; apply the rule.
- **Inconclusive:** the interval includes zero but the test could not detect the claimed effect, or contamination was found. No decision from this test; say what a better test needs.

When reporting a lift for planning, use the lower half of the interval rather than the point estimate; one test is one sample.

## Pause test without a control

Expected value without the change = average of the pre-period weeks × (last year's test-period weeks ÷ last year's pre-period weeks). Read weekdays and weekends separately if the outcome differs a lot between them. Treat the result as weaker evidence than a geo test and say so.
