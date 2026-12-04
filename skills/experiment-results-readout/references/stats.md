# Statistics for a readout

Formulas for a two-arm test (control A, variant B). When the testing tool reports its own numbers, use these to check them, not to replace a different method (sequential or Bayesian) the tool uses by design.

## Conversion rates

- Rates: pA = cA ÷ nA, pB = cB ÷ nB (conversions ÷ users).
- Absolute difference: d = pB − pA. Relative difference: d ÷ pA.
- Standard error of the difference: SE = √(pA(1 − pA) ÷ nA + pB(1 − pB) ÷ nB).
- 95% confidence interval: d ± 1.96 × SE. For a relative interval, divide both ends by pA (an approximation that ignores the uncertainty in pA; fine for large samples).
- z = d ÷ SE; two-sided p-value = 2 × (1 − Φ(|z|)), where Φ is the standard normal distribution. |z| above 1.96 means p below 0.05; above 2.58, p below 0.01.

## Sample ratio mismatch (SRM)

For a planned 50/50 split with N = nA + nB, the expected users per arm is E = N ÷ 2.

χ² = (nA − E)² ÷ E + (nB − E)² ÷ E, with 1 degree of freedom. χ² above 10.83 means p below 0.001: treat the test as invalid. For other splits, E for each arm = N × its planned share.

Common causes: a redirect or slow script that loses users in one arm, bot filtering that treats arms differently, the variant crashing on some browsers, users who clear cookies landing in one arm more, or assignment happening after a step that the variant changes.

## Worked example (illustrative numbers, not a real test)

Plan: 50/50 split, primary metric demo-form conversion per user, MDE 15% relative, four full weeks.

| Arm | Users | Conversions | Rate |
|---|---|---|---|
| A (control) | 20,950 | 840 | 4.01% |
| B (variant) | 21,080 | 966 | 4.58% |

1. **SRM:** N = 42,030, E = 21,015. χ² = (65² + 65²) ÷ 21,015 ≈ 0.40, p ≈ 0.53. Pass.
2. **Effect:** d = 0.0458 − 0.0401 ≈ +0.0057 (+0.57 points); relative ≈ +14.3%.
3. **SE** ≈ 0.00198. **95% CI** for d: +0.0019 to +0.0096 (+0.19 to +0.96 points); relative ≈ +4.6% to +24%.
4. **z** ≈ 2.90, **p** ≈ 0.004.
5. **Practical size:** the whole interval is above zero, but the plausible range runs from 4.6% (well below the 15% MDE) to 24%, and the point estimate (14.3%) sits just under the MDE. Verdict: small win. Ship if the variant costs nothing to maintain and guardrails pass; report the expected impact using the whole range.

A failing case: the same plan with 20,500 users in A and 21,530 in B. χ² ≈ 25.2, p well below 0.001. Invalid: find out why B received about 1,000 more users before reading any conversion numbers.

## Averages (revenue per user, order value, sessions per user)

Use Welch's t-test with per-user values:

- Difference of means: d = meanB − meanA.
- SE = √(sA² ÷ nA + sB² ÷ nB), where s is the standard deviation per arm.
- 95% CI: d ± 1.96 × SE (for large samples); t = d ÷ SE.

Revenue is skewed: a few large orders can swing the mean. Check whether the result holds with the top 1% of values capped, and report both if they differ. Never compute revenue per user from totals alone; you need the spread.

## Several variants or several metrics

- Each extra comparison raises the chance of a false win. With k comparisons at 95% each, the chance of at least one false positive is 1 − 0.95^k: about 23% for 5, 40% for 10.
- For several variants against control, compare each p-value with 0.05 ÷ number of variants (Bonferroni), or use the tool's correction.
- Only the primary metric decides. Secondary metrics explain; guardrails block.

## Novelty and timing

Compute the relative difference separately for each week. As a rough guide:
- Week one far above later weeks, and later weeks flat: novelty. Use the later weeks as the estimate.
- Week one below later weeks: returning users adjusting (primacy). The later weeks are again the better estimate.
- Stable across weeks: no timing concern.
Weekly intervals are wide; look for a clear trend, not week-to-week noise.

## Segments

- Report only segments named in the plan as findings, and only with at least about 100 conversions per arm in the segment.
- A segment effect that differs from the overall effect needs a test of the difference itself, not two separate p-values ("significant on mobile, not on desktop" doesn't show they differ).
- Everything else becomes a hypothesis with its own future test.

## Tool outputs to read carefully

- **"Chance to beat control" (Bayesian):** not 1 − p. Report it with the tool's credible interval and decision rule.
- **Sequential "always valid" p-values or confidence sequences:** valid at any look, so early stopping by their rule is fine; don't apply fixed-sample formulas to them.
- **"Confidence 95%" badges:** check which method and which metric they refer to before quoting them.
