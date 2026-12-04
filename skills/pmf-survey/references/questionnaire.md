# PMF questionnaire, invitation and margin table

Read this for steps 2–4 of the procedure.

## Questionnaire

Keep this order. Q1 comes first so later questions can't colour it. Replace `<product>` with the name users know.

1. **How would you feel if you could no longer use <product>?** (single choice)
   - Very disappointed
   - Somewhat disappointed
   - Not disappointed
   - I no longer use <product>
2. **What type of person do you think would get the most out of <product>?** (open text)
3. **What is the main benefit you get from <product>?** (open text)
4. **How could we make <product> better for you?** (open text)
5. **If <product> were no longer available, what would you use instead?** (open text; optional)
6. **Segment questions** (only if the answers can't be joined from account data): role, company size, main use case. Single choice with "Other".

Don't add a rating scale, NPS or feature list to this survey; run those separately so this one stays short and comparable over time.

## Invitation (email)

```
Subject: One question about <product> (2 minutes)

Hi <first name>,

I'm <name>, <role> at <company>. You've been using <product> recently, and I'd like
to know how it's working for you. It's four short questions, about two minutes.

<link>

Your answers <are anonymous / are linked to your account so we can see which
kinds of teams get the most from <product>>. We use them only to decide what to
build next. <Incentive, if any, with its terms.>

Thank you,
<name>
```

In-product version: one line ("Got 2 minutes? Tell us how <product> is working for you") with a link, shown only to eligible users, once, with a dismiss option.

One reminder after 3–5 days to people who haven't answered. No further reminders.

## Margin of error near 40%

Approximate 95% margin for a "very disappointed" share around 40%, by number of answers in the group:

| Answers | Margin (±, percentage points) |
|---|---|
| 30 | 17 |
| 50 | 14 |
| 100 | 10 |
| 200 | 7 |
| 400 | 5 |

Formula: 1.96 × √(p × (1 − p) ÷ n). For very small groups (under 30) report the count rather than a percentage.

## Coding the open answers

1. Read 30–50 answers of the very disappointed group and draft 5–10 themes for the main benefit, each with a one-line definition.
2. Code every answer to one primary theme (add a secondary only when an answer clearly has two). Record "unclear" rather than forcing a fit.
3. Count themes per segment. Pick one short verbatim quote per theme, with personal details removed.
4. Repeat for the improvement answers of the somewhat disappointed users who share the top main-benefit themes.
5. If a second person codes a sample of 20 answers and agrees on most, the theme definitions are clear enough; otherwise tighten them.
