# Question guide

## Question types

| Type | Use when | Watch out for |
|---|---|---|
| Screener | Only some people should answer | Don't reveal the "right" answer ("Do you manage a team of 5+ marketers?" invites yes). Ask the fact: "How many people are in your marketing team?" |
| Single choice | One answer is true (role, plan, main reason) | Options must cover everything once. Add "Other (please specify)". |
| Multiple choice | Several can be true (tools used, channels) | Report as % of respondents, not % of picks. Cap picks ("up to 3") when you need priority. |
| Rating scale | Strength of a feeling or judgement (satisfaction, ease, importance) | Label every point. Five points by default; keep standard scales as published. |
| Ranking | Forced priority among 3–6 items | Hard work on phones and above six items. Use "pick your top 3" instead for longer lists. |
| Number | Counts, amounts, time | Give a unit and a sensible range. For sensitive amounts, use bands. |
| Banded number | Ranges are enough (company size, spend) | Start at 0, no gaps or overlaps, cover the top end ("500 or more"). Break at round numbers people think in. |
| Open text | You need reasons or words, or you can't list the answers yet | One or two per survey, optional. Each costs effort and coding time. |
| Matrix (grid) | Several items share the same options | Only when every row takes the same scale. People straight-line long grids; keep them under six rows. |

## Wording: before and after

| Problem | Before | After |
|---|---|---|
| Two questions in one | "How satisfied are you with our speed and support?" | Two questions: one about speed, one about support. |
| Leading | "How much has <product> improved your reporting?" | "Has your reporting changed since you started using <product>?" then "How?" |
| Hypothetical | "Would you use a mobile app?" | "In the last 30 days, did you need to check <x> away from your desk?" |
| Vague time | "How often do you publish content?" | "How many articles did your team publish in the last 30 days?" |
| Jargon | "How valuable is our AEO module?" | "How useful is the part of <product> that shows how AI assistants describe your brand?" |
| Absolute | "Do you always review reports before meetings?" | "Before your last three meetings, how many times did you review the report?" |
| Negative | "Is the setup not difficult?" | "How easy or difficult was setup?" |
| Unbalanced scale | Excellent / Very good / Good / Fair | Very good / Good / Neither / Poor / Very poor |
| Overlapping bands | 1–10 / 10–50 / 50–100 | 1–9 / 10–49 / 50–99 / 100 or more |
| Missing opt-out | Main reason you chose us: (list) | Add "Other (please specify)" and "Don't remember" |

## Standard measures (keep the wording)

- **NPS**: "How likely are you to recommend <product> to a friend or colleague?" 0–10, labelled "Not at all likely" and "Extremely likely". Follow with "What is the main reason for your score?" (open, optional).
- **CSAT**: "How satisfied are you with <interaction or product>?" Very satisfied / Satisfied / Neither / Dissatisfied / Very dissatisfied.
- **Customer effort**: "How easy or difficult was it to <task>?" Very easy / Easy / Neither / Difficult / Very difficult.
- **Product-market fit**: use the `pmf-survey` skill.
- **Importance and satisfaction for a job**: "When <job step>, how important is it that you can <outcome>?" and "How satisfied are you today with your ability to <outcome>?", both five points with "Not applicable".

Ask a standard measure the same way every time; comparisons over time depend on it.

## Labelled five-point scales

- Satisfaction: Very satisfied, Satisfied, Neither satisfied nor dissatisfied, Dissatisfied, Very dissatisfied.
- Ease: Very easy, Easy, Neither easy nor difficult, Difficult, Very difficult.
- Importance: Extremely important, Very important, Moderately important, Slightly important, Not important.
- Frequency (when exact counts are impossible): Every day, A few times a week, About once a week, A few times a month, Less often, Never.
- Likelihood: Very likely, Likely, Neither likely nor unlikely, Unlikely, Very unlikely.

## How many answers

For a percentage near 50% from a large population, at 95% confidence:

| Precision wanted | Answers needed |
|---|---|
| ±10 points | about 96 |
| ±7 points | about 196 |
| ±5 points | about 384 |
| ±3 points | about 1,067 |

The figure applies per group you want to compare. A difference between two groups of 100 answers each needs to be well over 10 points before it means much. Small populations (a customer base of 300) need fewer answers for the same precision, but low response rates bring a bigger risk: the people who answer may differ from those who don't. Report who was asked, how many answered, and who the survey could not reach.

## Data quality checks to build in

- One attention check in surveys longer than ten questions ("For this row, select 'Rarely'"), only for bought panels, never for your own customers.
- Record completion time; flag anything under a third of the median.
- Look for identical answers down every row of a grid.
- Keep open answers optional so people don't type filler to get past them.
