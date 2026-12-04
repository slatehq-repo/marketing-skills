# Scoring fixes and choosing ship, test or watch

Score every fix on three 1–5 scales, multiply, then decide how to release it. The score orders the work; the decision says how to learn whether it worked.

## Impact: how many visitors it touches, and how close to the decision

| Score | Meaning | Examples |
|---|---|---|
| 5 | Everyone who lands sees it, at the point of decision; or a defect that blocks conversion for a whole segment | Headline and first screen, the main call to action, message match for the main traffic source, a form that fails on iPhones |
| 4 | Most visitors, close to the action | Proof beside the call to action, the main form, answers to the top objection |
| 3 | One segment, or a section most visitors reach | Phone-only layout issue, one channel's landing variant, the "how it works" section |
| 2 | Few visitors or a secondary path | Lower-page sections with little scroll reach, footer links |
| 1 | Cosmetic | Spacing, icon style |

If you have scroll or click data, use it: a section reached by 20% of visitors can't score above 3.

## Confidence: what kind of evidence supports it

| Score | Evidence |
|---|---|
| 5 | Measured on this page: analytics shows the loss at this element (a form step, a device gap that the screenshots explain) or a past test on this page |
| 4 | Observed behaviour: session recordings, heatmaps, usability sessions, or a defect you reproduced |
| 3 | What buyers say: several sales calls, chat logs, survey answers or reviews pointing to the same issue |
| 2 | Visible on the page and consistent with a well-established pattern, with no data from this page |
| 1 | Opinion or taste |

With no numbers, no customer evidence and no reproduced defect, nothing scores above 2. Say so in the report header.

## Effort: how much work (5 = least)

| Score | Work |
|---|---|
| 5 | Copy or setting change, under an hour, no engineering |
| 4 | Needs a designer or a new asset, under a day |
| 3 | Layout or section change, a few days, some engineering |
| 2 | New component, form tool or integration change, about a sprint |
| 1 | Redesign, new offer or pricing model, several teams |

## Priority

Score = impact × confidence × effort, from 1 to 125.

| Score | Band |
|---|---|
| 60 or more | Do first |
| 27–59 | Next |
| Under 27 | Backlog |

Defects go to "do first" whatever their score. The formula informs the order; if a lower-scored fix unblocks a higher one (tracking must work before anything can be measured), do it first and say why.

## Ship, test, or ship and watch

**Ship** (no test):
- Defects: broken links, errors, wrong prices or facts, missing call to action on one device, tracking that doesn't fire.
- Confidence 4 or 5 and low risk: reversible, doesn't change price, legal terms or lead quality.

**Test** when both are true:
- The change carries real risk or real disagreement: the offer, pricing presentation, removing a section, gating content, removing navigation, form fields that affect lead quality, a new headline angle.
- The page can reach enough conversions per version within six weeks. At typical conversion rates, detecting a relative lift needs roughly 16 ÷ (lift²) conversions per version at 95% confidence and 80% power: about 1,600 for a 10% lift, 400 for 20%, 180 for 30%. Use `ab-test-designer` for the exact number.

**Ship and watch** (everything else): release it, record the date, and compare the four weeks before with the four weeks after for the same channel mix and device split. Label the result "before and after, not controlled": seasonality, campaigns and traffic mix can explain the change.

**Park**: backlog items with no strategic reason to do them soon.

Never test a defect, and never run a test the traffic can't finish: an underpowered test usually ends "no difference", which teaches the team the wrong lesson.

## Worked example (illustrative)

A campaign page for a payroll product. The ad promises a "free payroll compliance check"; the page headline says "Modern HR for growing teams" (E2, E5). Paid Search visitors convert at well under half the organic rate over 28 days (E7). The page gets about 400 paid conversions a month.

- Fix: headline and first-screen offer mirror the ad's "free compliance check".
- Impact 5 (every paid visitor, first screen). Confidence 3 (the channel gap is measured, but it doesn't isolate the headline). Effort 5 (copy change). Score 75: do first.
- Decision: test. It changes the page's angle and the team disagrees about it. Six weeks of 50/50 traffic gives roughly 280 conversions per version, enough to detect a lift of about 25% (16 ÷ 280 is about 0.057, and the square root of that is about 0.24). If the team needed to detect 10%, it would need about 1,600 per version, more than this page can reach: ship and watch instead.
