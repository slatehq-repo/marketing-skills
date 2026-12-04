# Loop model: formulas and a worked example

Read this for steps 4 and 5 of the procedure.

## Formulas

- **Invites per user per cycle (i)**: shares or invites sent in the cycle ÷ users in the cohort. Include users who sent none.
- **Conversion (c)**: activated new users ÷ shares or invites sent. Break it into steps so each can be improved: c = (seen ÷ sent) × (signed up ÷ seen) × (activated ÷ signed up).
- **K = i × c**: activated new users each user brings in one cycle.
- **Cycle time (t)**: median days from a sender's signup to their invitees' signups.
- **Amplification** with K below 1: each user acquired through other channels brings 1 + K + K² + … = 1 ÷ (1 − K) users in total, over many cycles.
- **Users after n cycles** from one seeded user: 1 + K + K² + … + Kⁿ. A short cycle reaches the full amplification sooner.
- **Decay**: invites per user usually fall as a cohort ages. Measure i at, for example, days 7, 30 and 90 of each cohort rather than once.

With K above 1 each cohort brings a larger one, until the reachable audience runs out; treat any K above 1 with suspicion until it holds across several cohorts.

## Worked example (made-up numbers)

Example only. Two loops in the same product, measured on one month's cohort of 1,000 activated users.

**Shared-output loop** (users share reports with clients):
- 300 of 1,000 users share at least once; 900 shares in total, so i = 0.9
- Seen 60%, sign up after seeing 10%, activated after signup 50%: c = 0.6 × 0.1 × 0.5 = 0.03
- K = 0.9 × 0.03 = 0.027; amplification 1 ÷ (1 − 0.027) ≈ 1.03, about 3% more users

**Collaboration loop** (users invite teammates to a workspace):
- 2.0 invites per new account, so i = 2.0
- Accepted 50%, activated after accepting 60%: c = 0.5 × 0.6 = 0.30
- K = 2.0 × 0.30 = 0.6; amplification 1 ÷ (1 − 0.6) = 2.5

Reading: the shared-output loop barely adds users, however popular sharing feels; the collaboration loop multiplies every acquired account by 2.5. Fix the collaboration loop first.

**Cycle time matters.** With K = 0.6:
- a 7-day cycle reaches about 1 + 0.6 + 0.36 + … over eight cycles ≈ 2.48 users per seeded user within 60 days;
- a 60-day cycle reaches 1 + 0.6 = 1.6 in the same 60 days.

**Sensitivity.** Because K is a product, raising any single step by 20% (relative) raises K by 20%. In the collaboration example, lifting invites per account from 2.0 to 2.4 gives K = 0.72 and amplification ≈ 3.6, the same as lifting acceptance from 50% to 60%. Choose the step that is cheaper to move and has more room.

## Sheet layout

| Cohort month | Users | Senders | Sends | i | Seen | Signups | Activated | c | K | Median cycle days | Amplification |

One row per cohort, recalculated monthly. Mark any column filled from an assumption, and replace it with measured data as soon as events exist.
