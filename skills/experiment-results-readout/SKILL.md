---
name: experiment-results-readout
description: "Reads a finished A/B test honestly and turns it into a decision: checks validity first (sample ratio mismatch, tracking in both arms, planned sample and whole weeks, peeking, overlapping changes), then reports the effect with its confidence interval and p-value, compares it with the effect worth acting on, checks guardrails and novelty decay, treats segment differences only as hypotheses for the next test, and decides ship, iterate, stop, inconclusive or invalid. Use when someone asks whether a test won, if a result is significant, whether to ship the variant, how to read an A/B test, why results look different by device or segment, or for a test write-up for the team."
license: MIT
compatibility: "Any AI agent. Needs per-arm users and conversions (or per-user values for revenue metrics), the dates and the original plan; the agent computes the statistics from the formulas or checks the testing tool's output."
metadata:
  title: "Experiment results readout"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "import_csv_to_sheet, get_sheet_rows, edit_sheet_rows, query_pages (Slate MCP); Sheets and Pages and site analytics in the Slate app"
  homepage: "https://slatehq.com/skills/experiment-results-readout"
  author: "Slate"
  version: "1.0.0"
---

# Experiment results readout

Turns a finished test into a decision the team can defend. It checks that the test is valid before looking at who won, reports the effect as a range rather than a single hopeful number, asks whether that range is big enough to matter, checks that nothing that matters got worse, and says "inconclusive" when that is the truth. Dashboards that announce a winner skip most of these steps; the result is shipped "wins" that never show up in the business numbers.

## When to use

- "Did the test win?", "is this significant?", "should we ship variant B?", "read this A/B test", "the result is different on mobile, what does that mean?", "write up the experiment for the team", "the test was flat, now what?".
- Website, product, pricing-page, onboarding and email-landing tests with random assignment.
- Not for planning a test: use `ab-test-designer`. Not for a metric that moved without a test: use `metric-change-explainer`.
- Not for channel holdout or geo tests: use `incrementality-test`.

## What you need

Required:
- **Per arm**: users (or the randomised unit) and conversions on the primary metric; for revenue metrics, per-user values or the mean and standard deviation per arm.
- **Dates**: start and end, and the planned split.

Ask for, or assume and state:
- **The plan**: hypothesis, primary metric, MDE, planned sample and read date, guardrails. Without a plan, say so: the readout is weaker, and the primary metric must be the one the team named before seeing results.
- **Guardrail results** per arm.
- **Daily or weekly results per arm**, for novelty checks.
- **The testing tool's own output** and its method (fixed sample, sequential, Bayesian).
- **Incidents**: bugs, releases, campaigns, outages during the test.
- **Segment cuts** named in the plan, and any others the team wants to look at (they will be treated as hypotheses).

## Data and tools

- **In Slate:** Sheets hold the results export and the team's test log, so the readout and past tests live together. Pages and site analytics give GA4 sessions and key events per page by day, useful to check that traffic and conversions were normal during the test; they don't split by test arm, so the per-arm numbers come from the testing tool.
- **With the Slate MCP server:** `import_csv_to_sheet` for the testing tool's export, `get_sheet_rows` to read it, `edit_sheet_rows` to log the decision; `query_pages` with `view: "timeseries"`, the page's `page_id` and `start` and `end` set to the test dates to look for anomalies.
- **Without Slate:** the testing tool's export, and a spreadsheet or the agent's own calculation using the formulas in `references/stats.md`.

## Procedure

1. **Echo the data.** Restate per arm: units, conversions, rate, dates and split. Check the per-arm figures add up to the totals and that units match the plan (users, not sessions). Stop and ask if they don't.
2. **Check validity before results.** Any failure makes the verdict "invalid" and no lift is reported as a finding:
   - **Sample ratio mismatch (SRM):** chi-square test of observed users per arm against the planned split. p below 0.001 means the split broke (redirect losses, bot filtering, a bug in one arm). Find the cause; don't analyse around it.
   - **Tracking parity:** the primary metric and guardrails fired in both arms all the way through.
   - **Sample and duration:** the planned sample was reached and the test ran whole weeks. If it was stopped early because it looked significant, label the result "stopped early" and treat a win as unconfirmed.
   - **Contamination:** no variant edits, split changes, overlapping tests or major releases mid-test.
3. **Compute the effect.** Rates per arm, absolute and relative difference, 95% confidence interval for the difference, and the p-value (two-proportion z-test for conversion rates; Welch's t-test for averages such as revenue per user). If the tool uses a sequential or Bayesian method, report its numbers in its own terms and don't convert them. Formulas and a worked example: `references/stats.md`.
4. **Judge practical size, not just significance.** Compare the interval with zero and with the MDE (the smallest effect worth acting on):
   - **Clear win:** the whole interval is above zero and the point estimate is at or above the MDE.
   - **Small win:** the whole interval is above zero but the point estimate is below the MDE. Ship only if the change costs nothing to keep.
   - **Clear loss:** the whole interval is below zero.
   - **Flat:** the interval includes zero but rules out effects as large as the MDE. The change doesn't do what was hoped.
   - **Inconclusive:** the interval includes zero and also includes effects at or above the MDE (or harm of that size). The test couldn't tell; say so.
5. **Check guardrails.** Any guardrail worse than its threshold blocks shipping, whatever the primary metric says. Report each guardrail with its interval.
6. **Check novelty and timing.** Compare the effect week by week. An effect that shrinks steadily (strong in week one, fading after) suggests novelty; report the later weeks as the better estimate and plan a holdout or recheck. An effect that starts negative and recovers suggests returning users adjusting to the change. Changes seen mainly by returning users are the most prone to both.
7. **Treat segments as hypotheses.** Only segments named in the plan count as findings, and only with enough data (as a guide, at least 100 conversions per arm in the segment). Everything else goes to "hypotheses for the next test". With ten segments checked at 95% confidence, there is about a 40% chance that at least one looks significant by chance alone.
8. **Decide.** One of: **Ship** (clear win, guardrails fine), **Iterate** (promising direction, small win, or a learning that suggests a stronger variant: name the next test), **Stop** (clear loss or flat: keep control and record what was ruled out), **Inconclusive** (report the range and why; rerun only with a bolder change or more traffic, not by extending until it turns significant), **Invalid** (fix the cause and rerun).
9. **State the expected impact as a range.** Translate the interval into business terms ("between 20 and 110 extra demos a quarter at current traffic"), never the point estimate alone, and note that winners often shrink after launch.
10. **Log it.** Add the readout to the test log: hypothesis, dates, sample, result with interval, decision, and what the team learned.

## Output

```markdown
## Experiment readout: <name>, read on <date>
Plan: <link or "no written plan">. Primary metric: <definition>. MDE: <x%>. Dates: <start–end>, <n> full weeks.

### Validity
SRM: χ² <value>, p <value> → <pass / fail>. Tracking parity: <ok / issue>. Planned sample reached: <yes/no>. Stopped early: <no / yes, why>. Incidents: <none / list>.

### Result
| Arm | Users | Conversions | Rate | Abs. diff | Rel. diff | 95% CI (abs.) | p-value |

Practical size: <clear win / small win / clear loss / flat / inconclusive>, because <interval vs zero and MDE>.

### Guardrails
| Metric | Control | Variant | Diff (95% CI) | Threshold | Status |

### Novelty check
| Week | Rel. diff | Note |

### Decision: <Ship / Iterate / Stop / Inconclusive / Invalid>
<two or three sentences: why, the expected impact as a range, and the next step>

### Hypotheses for next tests (not findings)
- <segment or observation> → <proposed test>
```

## Quality checks

- Validity was checked and reported before any lift was mentioned.
- Every effect has a confidence interval; no result is reported as a bare percentage.
- The verdict compares the interval with the MDE, not only with zero.
- Guardrails are reported, each with a status against its threshold.
- Unplanned segments appear only under "hypotheses".
- "Inconclusive" is used when the interval can't separate a meaningful effect from none.
- The expected impact is stated as a range.

## Common mistakes

- **Reading the winner before checking the split.** A sample ratio mismatch makes every number after it unreliable.
- **"Significant" as the decision.** A significant 0.5% lift may not be worth the code that carries it; compare with the MDE.
- **Extending a flat test until it wins.** That is peeking by another name. Decide on the planned date.
- **Promoting a segment.** "It won on Android in Germany" found after the fact is a hypothesis, not a result.
- **Ignoring novelty.** A week-one spike that fades is not the long-run effect.
- **Calling inconclusive results losses.** "We couldn't tell" and "it doesn't work" are different findings; write the one the interval supports.

## Related skills

- `ab-test-designer`: plan the next test, or rerun this one properly.
- `growth-experiment-backlog`: add the follow-up hypotheses to the backlog.
- `metric-change-explainer`: when a metric moved outside a test.
- `page-cro-audit`: find stronger changes after a flat result.
- `incrementality-test`: measure a channel's true effect with a holdout.
