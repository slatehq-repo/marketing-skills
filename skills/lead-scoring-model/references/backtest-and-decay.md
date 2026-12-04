# Back-test, lift and decay

## 1. Build the scoring moment for each lead

Every lead in the history needs one "scoring moment": the point at which the model would have decided. Use the date the lead was created plus a short window (default 14 days), or the date of the action that would trigger routing.

For each lead, keep only what was known at that moment:
- Fit fields as they were then. Fields filled in later by sales (industry typed in during discovery, a corrected job title) don't count. If the CRM keeps no field history, use fields that are set at creation (form fields, enrichment at creation) and say which ones may have been filled later.
- Behaviour dated before the moment. Activity after it, and anything that happens because sales engaged (meetings, onboarding, product use after a purchase), is excluded.
- The outcome after the moment: opportunity created within the horizon (default 90 days), and won or lost.

Leads whose horizon hasn't finished yet are left out of both sets. Counting them as "no opportunity" makes recent leads look worse than they are.

## 2. Split in time

- **Build set**: older leads, used to set points and thresholds.
- **Test set**: the most recent leads whose horizon has finished. Not looked at until the model is frozen.
- Keep all contacts from one company in the same set, so the same account doesn't teach and test the model.
- If the test set has fewer than about 15 wins, results are directional; say so in the spec.

## 3. Lift for fit attributes

For each attribute value, on the build set:

```text
share_of_wins(value)  = wins with this value ÷ all wins
share_of_leads(value) = leads with this value ÷ all leads
lift(value)           = share_of_wins ÷ share_of_leads
```

Illustrative example (made-up round numbers): if 50% of wins come from companies of 200–1,000 employees but only 20% of leads do, lift is 2.5. If 5% of wins come from companies under 10 employees but 30% of leads do, lift is about 0.17.

Turning lift into points (a starting rule; adjust with sales):

| Lift | Points |
|---|---|
| 2.0 or more | High (for example 25) |
| 1.3–2.0 | Medium (for example 15) |
| 0.8–1.3 | 0 |
| 0.3–0.8 | Negative (for example −10) |
| Under 0.3, or never wins | Disqualify, or strongly negative |

Values seen fewer than about 10 times in wins get no points of their own; group them ("other industries"). Blank values are their own group: if blanks never win, that's a data problem to fix, not a reason to penalise leads.

Scale the attribute points so the best possible fit is 100. Set grade cut-offs from the build set: A is the band where the win rate is clearly highest, D is the band that almost never wins.

## 4. Behaviour points

Use the same lift idea for actions where the history records them (form submissions by form, visits to pricing or comparison pages, trial signups). Where it doesn't, start from intent tiers and let the back-test correct them:

| Tier | Examples | Starting points | Cap |
|---|---|---|---|
| Hand-raiser | Demo or contact-sales request, "talk to us" chat | Route at once (no points needed) | — |
| High | Pricing or comparison page, trial signup, product limit reached, a teammate invited | 15–25 | 2 per action |
| Medium | Webinar attended, case study or ROI page, 3+ visits in a week | 5–10 | 3 per action |
| Low | Single blog visit, newsletter click | 1–3 | 5 in total |
| Negative | Careers pages only, unsubscribe, hard bounce, competitor domain | −10 to −50 | — |

Email opens get no points. Product-led motions add usage events (activation steps, invites, limits) as the main behaviour signal and often use a separate product-qualified definition.

## 5. Decay

Behaviour points lose value with age. Pick one scheme and write it in the spec.

| Scheme | Rule | Suits |
|---|---|---|
| Step (default) | Full value 0–30 days, half 31–90 days, zero after 90 | Most B2B with 1–3 month cycles |
| Short | Full 0–14 days, zero after 30 | High-volume, short-cycle or self-serve |
| Long | Full 0–60 days, half to 180, zero after 180 | Enterprise cycles of 6 months or more |
| Rolling window | Count only actions in the last N days | CRMs that score by time window rather than decay |

Fit doesn't decay. A lead rejected or recycled by sales starts its behaviour score again from the recycle date.

## 6. Metrics on the test set

| Metric | Definition | Read it as |
|---|---|---|
| Capture | Won deals that would have been MQL ÷ all won deals | How much revenue the definition sees |
| MQL opportunity rate | MQLs that became opportunities ÷ MQLs | Quality of what sales receives |
| Non-MQL opportunity rate | Non-MQLs that became opportunities ÷ non-MQLs | What the score leaves behind |
| Lift | MQL rate ÷ non-MQL rate | Whether the score separates at all (aim for 2 or more) |
| Volume | MQLs per month | Must fit sales capacity |
| Missed wins | List of won deals not flagged, with fit grade and behaviour | Where the model is blind |

Compare with today's rule (whatever currently sends leads to sales) on the same leads. A new model that captures the same wins with fewer MQLs is a win even if capture doesn't rise.

## 7. Monthly checks after launch

- Sales acceptance rate of MQLs, against the agreed floor.
- Rejection reasons, counted. One reason above a third of rejections points to the attribute to change.
- Won deals in the month that were never MQLs: read each one.
- Score distribution: if most leads sit at the top, decay or caps aren't working.
- Version log: every change with date, reason, the back-test result and who agreed.
