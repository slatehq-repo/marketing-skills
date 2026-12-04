# Activation: export spec, formulas and a worked example

Read this for steps 4–7 of the procedure.

## Export spec

One row per user (or per account for team products). Ask the analytics owner for this shape, or for an event-level export (user or account ID, event name, timestamp, signup date) that the agent aggregates.

| Column | Example value | Notes |
|---|---|---|
| `id` | u_123 | User or account ID |
| `signup_date` | a date | Only cohorts whose outcome window has fully passed |
| `plan`, `channel`, `company_size`, `role` | Pro, paid search, 11–50, marketer | Segment fields for the segment check |
| `<action>_d1`, `<action>_d3`, `<action>_d7`, `<action>_d14` | 0, 1, 3, 4 | Count of the action from signup to day 1, 3, 7, 14 (cumulative) |
| `active_days_d7` | 3 | Days with any core activity in the first 7 days: the engagement baseline |
| `retained` | 1 or 0 | The outcome, by the written definition |

For accounts, decide how user actions roll up: "any user did it", "the owner did it" or "at least K users did it". These are different candidates; test them separately.

## The 2×2 per action

| | Retained | Not retained |
|---|---|---|
| Did the action | a | b |
| Didn't | c | d |

- Coverage = (a + b) ÷ total
- Retention if did = a ÷ (a + b); retention if didn't = c ÷ (c + d)
- Did it → retained = a ÷ (a + b) (how reliable the action is as a sign)
- Retained → did it = a ÷ (a + c) (how much of retention it accounts for)
- Churned → didn't = d ÷ (b + d)
- Balanced score = (retained → did it + churned → didn't) ÷ 2. A rule that tells you nothing scores 50%.

Don't rank by "share of all users classified correctly": when most users churn, the rule "nobody activates" already looks accurate.

## Worked example (made-up numbers)

Example only: 2,000 signups, 610 retained (30.5%). Candidate: "shared a report".

At least once in 7 days: a = 330, b = 270, c = 280, d = 1,120.
- Coverage: 600 ÷ 2,000 = 30%
- Retention if did: 330 ÷ 600 = 55%; if didn't: 280 ÷ 1,400 = 20%
- Retained → did it: 330 ÷ 610 = 54%
- Churned → didn't: 1,120 ÷ 1,390 = 81%
- Balanced score: (54% + 81%) ÷ 2 = 67%

Sweep (same made-up cohort):

| N times | D days | Doers | Did it → retained | Retained → did it | Churned → didn't | Balanced |
|---|---|---|---|---|---|---|
| 1 | 3 | 450 | 51% | 38% | 84% | 61% |
| 1 | 7 | 600 | 55% | 54% | 81% | 67% |
| 2 | 7 | 420 | 65% | 45% | 89% | 67% |
| 3 | 7 | 300 | 70% | 34% | 94% | 64% |
| 1 | 14 | 750 | 51% | 62% | 73% | 68% |

Reading: "1 time in 14 days" scores a little higher than "1 time in 7 days", but a 7-day rule lets onboarding act a week sooner for almost the same separation, so the candidate is "shares a report at least once within 7 days". "3 times" is a more reliable sign but covers only a third of retained users, so it suits a later "habit" stage, not activation.

Then compare with the baseline: if "active on 3 or more of the first 7 days" reaches a similar balanced score, sharing a report may only be a marker of engaged users; test it before building onboarding around it.

## Pitfalls

- **Unfinished outcomes.** Users who signed up too recently to have passed the retention window must be excluded, not counted as churned.
- **Actions that are retention in disguise.** "Came back on a second day" is early retention. It can be a useful milestone, but it isn't a value moment to design onboarding around.
- **Mixed segments.** An action can look strong overall only because one channel both does it more and retains better. Check the 2×2 within each large segment.
- **Small cells.** With fewer than about 100 users in a group, a retention rate can be off by 10 points or more; widen the cohort or merge segments.
- **Tracking breaks.** A renamed event or a new onboarding step mid-cohort creates false differences; split the cohort at the change.
- **Internal and test accounts.** They often do everything and never "churn"; remove them first.
