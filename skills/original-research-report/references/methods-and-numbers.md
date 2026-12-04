# Methods and numbers for original research

The arithmetic and the templates behind `original-research-report`. Everything here is standard method, not data: compute your own figures from your own dataset.

## Sample size and margin of error

For a percentage from a simple random sample, the margin of error at 95% confidence is at most `1.96 × √(0.25 / n)` (the worst case, at 50%):

| n | Margin (±, percentage points) |
|---:|---:|
| 50 | 13.9 |
| 100 | 9.8 |
| 200 | 6.9 |
| 300 | 5.7 |
| 400 | 4.9 |
| 1,000 | 3.1 |

How to use it:
- Plan the sample for the smallest group you want to report, not the total. A 600-person survey split into six roles gives about 100 per role, so each role's figures carry about ±10 points.
- Opt-in samples (your newsletter list, social followers, most online panels) aren't random, so they have no true margin of error. Either say "the margin for a random sample of this size would be ±X points; this sample is opt-in, so treat it as approximate", or report no margin and describe the sample plainly.
- Weighting (adjusting the sample to match a known population mix) widens the real margin. Say which variables you weighted on and the source of the targets.

## Minimum group sizes

| Group size | What to do |
|---|---|
| Under 30 | Don't report percentages. Quote counts only if needed ("4 of 22 said…"), or merge groups. |
| 30–99 | Report, labelled directional. |
| 100+ | Report normally, with n. |

For product data, also set a privacy floor: no reported group smaller than the agreed minimum number of companies (10 is a common floor), so no customer can be identified.

## Is the difference real? (two percentages)

For group 1 with share p1 of n1 people and group 2 with p2 of n2:

1. Pooled share: `p = (p1·n1 + p2·n2) / (n1 + n2)`
2. Standard error: `SE = √( p·(1 − p)·(1/n1 + 1/n2) )`
3. `z = (p1 − p2) / SE`

If |z| is 1.96 or more, the difference is significant at 95%. Otherwise write "similar" or "no clear difference". If you run many comparisons, expect about one in twenty to pass by chance: report only the planned comparisons as findings and label the rest exploratory.

## Cleaning rules (log each with its count)

- Duplicates (same respondent ID, email or identical answer pattern with the same timestamp).
- Out of population (fails a screening question, wrong country, wrong role).
- Speeders: completion time under a third of the median.
- Straight-liners: identical answers across a grid of 8 or more statements.
- Failed attention checks.
- Product data: test and internal accounts, accounts active for less than the minimum period you defined.

## Survey question checks (before fieldwork)

- One idea per question; no "and" joining two things to rate.
- Neutral wording: no adjectives that suggest the answer, no "don't you agree".
- Answer options that don't overlap and cover every case, including "none", "don't know" and "other (please specify)".
- Balanced scales (as many negative points as positive), with the same direction throughout.
- Randomise option order for lists where order could bias the answer.
- Screen respondents at the start; put sensitive and demographic questions at the end.

## Wording numbers

Rules:
- "About" a fraction only within 2 points of it: "about a third" for 31–35%, "about a quarter" for 23–27%.
- "Nearly" only within 3 points below: "nearly half" for 47–49%.
- "Most" and "a majority" only above 50%.
- Otherwise count in tens: 38% is "more than a third" or "nearly four in ten", 42% is "more than four in ten".
- In headlines, prefer the exact figure: "38% of marketers…" can't be misread.

Use whole percentages. Totals may not add to 100 because of rounding or multiple answers: say so under the chart.

## Methodology section template

```markdown
## Methodology
<Company> surveyed <n> <population> between <start date> and <end date>. Respondents were recruited through <channel> and <incentive, if any>. We removed <x> responses (<rules and counts>), leaving <n> in the analysis. <Weighting statement, or "Results are unweighted.">
<Margin statement: "For a random sample of this size the margin of error would be ±X points at 95% confidence; this sample is opt-in, so figures are approximate.">
Percentages are rounded and may not add to 100. Groups under 30 are not reported.
<Company> sells <products> in this category and paid for this research.
Questions and full results: <link to appendix or download>.
```

## Stat box template

```markdown
## Stats you can cite
- <Number>% of <population> <finding>. (Source: <Company>, <Report name>, <year>, <URL>)
- <…>
Please link to this page when you use these figures.
```

Each line must make sense on its own when copied without the surrounding paragraph: name the population and keep the base clear.
