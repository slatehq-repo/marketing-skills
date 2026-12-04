# Trial timelines

Default timelines by trial type. Days count from the trial start unless marked "end". Every email re-checks the user's segment and payment status at send time; anyone who has paid leaves at once. Onboarding emails run in parallel during the first days and own everything up to activation, so the conversion emails here start once the user has had time to reach value.

## 14-day trial, no card

| When | Activated | Engaged, not activated | Dormant |
|---|---|---|---|
| Day 7 | Value so far, from their usage; the plan that fits | The one step between them and the main result, with a deep link | One email: what people like them use it for, and a way back in |
| End −3 | Reminder: end date, what stops, plan and price, upgrade link | Reminder plus the missing step; extension offer only if allowed | Nothing |
| End −1 or end day | Short reminder: date, what happens tomorrow, upgrade link | Same, shorter | Nothing |
| End +1 | Trial ended: what is kept and for how long, recap, upgrade link | Extension offer (if allowed) tied to finishing the step | "Start again when you're ready": how to restart, no pressure |
| End +7 | Last note from a person: one question about what held them back | Last note: what's kept, how to restart | Move to newsletter or later win-back |

## 7-day trial, no card

Compress: day 3 (value so far or missing step), end −1 (reminder), end +1 (ended), end +5 (last note). Keep at least one full day between emails.

## 30-day trial, no card

Day 10 (value so far or missing step), day 20 (second use case or team invite for activated users), end −7, end −2, end +1, end +10. Long trials lose momentum in the middle; the day-20 email gives activated users a reason to deepen use before the ask.

## Card-required trial (charges automatically at the end)

Add a before-the-first-charge reminder and change the tone from "upgrade" to "here's what happens".

| When | Email |
|---|---|
| Start | Confirmation: trial end date, the amount that will be charged and to which card (brand and last four digits only), how to cancel before then |
| Mid-trial | Value so far (activated) or the missing step (others) |
| End −7 to −3 | Reminder: the charge date and amount, the plan, how to change plan or cancel in one or two steps |
| Charge day | Receipt (a billing email from the billing system: no promotion) |
| Charge failed | Handled by the dunning emails in `churn-prevention-flow` |

Several jurisdictions regulate trials that turn into paid subscriptions (clear terms at signup, consent to the charge, a reminder before it, easy online cancellation). Requirements differ by place and change over time; check the rules where users are, and send the reminder anyway.

## Reverse trial (paid features first, then the free plan)

| When | Email |
|---|---|
| Day 3–5 | The paid feature they used most, by name, and what it did for them |
| End −3 | What they keep on the free plan, what they lose, with the exact features they used; the paid plan and price |
| End day | Moved to free: what changed today, how to switch back |
| End +7 | One email for users who hit a paid-only limit since the switch: the limit they hit and the plan that removes it |

## Freemium (no end date)

There is no countdown, so triggers come from usage:

| Trigger | Email |
|---|---|
| Reached 80% of a plan limit | The limit, how close they are, what the next plan gives; no threat |
| Hit the limit | What stopped, the plan that removes it, the price, and what they can still do for free |
| Used a paid-only feature preview | What the full feature does, with their own example if possible |
| Team signals (second user invited, shared with a client) | Team plan fit, from a person for larger accounts |
| Steady weekly use for 4+ weeks | An annual plan offer only if one exists; otherwise nothing |

Cap upgrade emails for free users at about two a month. Most free users never pay; that is expected, and over-mailing them turns users into complainers.

## Copy checklist for any end-of-trial email

- End date read from the billing system, in the user's time zone, written out.
- What happens at the end, in one sentence.
- Plan name and price exactly as on the pricing page; taxes noted if the page notes them.
- Upgrade button to checkout for that plan, with the plan preselected.
- How to cancel or downgrade, in plain words, with a link.
- What happens to their data, and for how long.
- A reply-to that reaches a person.
- Plain-text version with links written out.
