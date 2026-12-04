# Evidence method: segments, calls and persona cards

## 1. Segment comparison

Work in a sheet with one row per deal. Columns: deal id, company, industry (normalised), size band, region, lead source, product or plan, use case, deal size, cycle days, outcome (won / lost to competitor / lost to no decision / disqualified), churned (yes/no), months retained, expanded (yes/no), best customer (yes/no).

For every attribute value, and for promising pairs, fill this table:

| Segment | Deals | Won | Win rate | Lift | Median cycle (days) | Median deal size | Churn rate | Share of best customers |
|---|---|---|---|---|---|---|---|---|

- **Win rate** = won ÷ (won + lost). Leave disqualified deals out of the denominator, but count them separately: many disqualifications in a segment is a signal too.
- **Lift** = segment win rate ÷ overall win rate.
- **Share of best customers** = best customers in the segment ÷ all best customers.
- Mark any segment with fewer than 10 deals "too small" and show counts only.

Reading the table:
- High lift, low churn, short cycle: core ICP.
- High lift, high churn: they buy but don't succeed. Check onboarding and fit before targeting more of them.
- Low lift, low churn: hard to win, good once won. Possible tier 2 with a different sales motion.
- Low lift, high churn: anti-ICP.

When the CRM fields are mostly empty, enrich a sample of 30–50 accounts (company website, careers page, public profiles) and say the analysis is based on a sample.

## 2. Call coding sheet

One row per call. Keep it factual; quote, don't paraphrase, in the quote columns.

| Call ref | Deal outcome | Role(s) on the call | Trigger (why now) | Alternatives considered | Pains (quote) | Success criteria | Objections (quote) | Who else is involved | Lost reason (if lost) |
|---|---|---|---|---|---|---|---|---|---|

After 10–15 calls, tally each column. Report as "trigger X: 9 of 14 won calls", never as percentages of a handful. A theme that appears once is a note, not a finding.

Watch for:
- The trigger that appears in won deals but not in lost ones: it's the best timing signal.
- Objections that appear in lost deals and were never answered: messaging or product gaps.
- Roles that appear late in won deals (security, finance, IT): personas to prepare for.

## 3. Persona card

One card per persona. Each field cites its evidence (call refs, survey ids, review links).

```markdown
### <Role or segment name> (evidence: <n> deals, <n> calls)
Role and context: <title range, team, who they report to, what they're measured on>
Part in the purchase: <champion / budget owner / user / evaluator / blocker>
Job to be done: <the outcome they're hiring a product for, in one sentence>
Triggers: <events that start the search>
Pains (their words):
- "<quote>" (<ref>)
- "<quote>" (<ref>)
Goals and how they measure success: …
Alternatives they consider: …
Objections and what answers them: …
Where they learn and whom they trust: <communities, publications, peers, analysts, review sites>
Proof they believe: <numbers, peer stories, demos, security documents>
Words to use / words that turn them off: …
Status: confirmed / hypothesis (why)
```

Keep cards to what changes a decision: what to say, where to reach them, what proof to bring and what will stop the deal. Drop decorative details.

## 4. B2C adaptation

Replace firmographics with customer attributes that the order or customer data supports: first-order channel, product category bought first, order value band, purchase frequency, region, life stage or use occasion when surveys capture it. "Best customer" becomes repeat purchase within a set window, high lifetime value and low return rate. Calls become support conversations, reviews, survey verbatims and community threads. Personas become segments with a job, a trigger and their own words, built the same way.
