---
name: paid-social-test-plan
description: "Plans the next four to eight weeks of paid social tests on Meta, LinkedIn or TikTok: a ranked backlog of hypotheses with one variable each, the right mechanism per test (a platform split test or rotation inside one ad set), cells, budget and duration worked out from the account's own baseline, the decision metric, guardrails and stop rules written before launch, a calendar that keeps tests from overlapping, and a results log. Use when someone asks for a creative testing plan, a paid social testing framework, what to test next on Meta or LinkedIn, how much budget a test needs, how to A/B test audiences, or why their ad tests are always inconclusive."
license: MIT
compatibility: "Any AI agent. Needs the account's recent results (an export from Meta Ads Manager, LinkedIn Campaign Manager or TikTok Ads Manager, or the numbers pasted). A spreadsheet holds the backlog and the log."
metadata:
  title: "Paid social test plan"
  category: "Paid media"
  requires: "none"
  data-needed: "None"
  slate-tools: "import_csv_to_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows, edit_sheet_rows, get_brand_context (Slate MCP); Sheets and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/paid-social-test-plan"
  author: "Slate"
  version: "1.0.0"
---

# Paid social test plan

Plans the next four to eight weeks of paid social testing on Meta, LinkedIn or TikTok so each test can answer its question. It turns ideas into hypotheses with one variable each, ranks them, picks the right mechanism per test (a platform split test with separate budgets, or rotation inside one ad set to screen candidates), works out cells, budget and duration from the account's own conversion rates, and writes the decision rule and stop-loss before anything launches. Most paid social tests fail before they start: too many cells, too little budget, a winner called on day three. This plan does the arithmetic first, and tests big differences when the budget can't detect small ones.

## When to use

- "Creative testing plan", "testing framework for Meta", "what should we test next on LinkedIn?", "how much budget does a test need?", "A/B test our audiences", "our tests never reach significance".
- At the start of a quarter, after a batch of new concepts, or when results stall and the team is changing things at random.
- Not for writing the ads: use `meta-ads-creative-concepts`, `ugc-video-ad-scripts` or `linkedin-ads-plan`.
- Not for landing page or website A/B tests: use `ab-test-designer`.
- Not for reading a finished test: use `experiment-results-readout`.
- Not for proving paid social drives sales at all: use `incrementality-test`.

## What you need

Required:
- **Platforms** and the **monthly budget for testing** (often 10–30% of paid social spend; say if the whole budget is in play).
- **The goal metric** (purchase, lead, qualified lead) and its **target** cost per result or ROAS.
- **A baseline** from the last 30–60 days per campaign: spend, impressions, CPM, link clicks, CTR, conversions, conversion rate per click, cost per result.

Ask for, or assume and state:
- **Ideas to test**: concepts, hooks, formats, audiences, offers. Default: build the backlog from past results and the brief.
- **The past test log**, so nothing gets retested by accident.
- **Constraints**: creatives the team can produce per week, approvals, launch dates and seasonal peaks to avoid.
- **The decision owner**: who can call a winner and move budget.

## Data and tools

- **In Slate:** Sheets hold the backlog, the calendar and the results log; an AI column can tag past ads by angle, hook type and format so patterns show. Brand Kit gives audiences and offers for new hypotheses. Meta, LinkedIn and TikTok ad accounts aren't connected to Slate: the baseline and the results come from their exports.
- **With the Slate MCP server:** `import_csv_to_sheet` to load an export; `manage_sheet_columns` to add an AI column that tags each ad, and `execute_sheet` to run it; `get_sheet_rows` and `edit_sheet_rows` to keep the log; `get_brand_context` for audiences and offers.
- **Without Slate:** a spreadsheet and the platform exports.

## Procedure

1. **Set the baseline per platform**: weekly conversions per campaign, cost per result, CTR, CPM and conversion rate per click. If a campaign gets fewer than about 10 conversions a week, the goal metric can't decide a test within a month: pick a proxy higher in the funnel (landing page views, add to cart, lead form opens) for early reads, label it, and confirm any winner on the goal metric before scaling.
2. **Write the backlog as hypotheses**: "Because <evidence>, changing <one variable> for <audience> will <raise or lower> <metric>." Evidence comes from past winners, customer words, competitor patterns or fatigue. One variable per hypothesis; everything else stays fixed.
3. **Rank the backlog.** Score impact, evidence and ease from 1 to 5 each and sort by the total. Test big changes before small ones: concept or angle, then the hook (first line or first three seconds), then format, then the visual, then body copy, then the CTA button. With broad targeting, creative tests usually outrank audience tests.
4. **Pick the mechanism per test.**
   - **Split test** (Meta's A/B test, LinkedIn's A/B test in Campaign Manager, TikTok's split test): separate audiences and budgets, a fair comparison. Use it for audience, placement, offer and final concept decisions.
   - **Rotation inside one ad set**: the delivery system shifts spend to early leaders, so it is fast but not fair. Use it to screen many creatives, then confirm the top one or two in a split test.
   - **Holdout**, for whether a whole layer (retargeting, a new channel) earns its money: hand it to `incrementality-test`.
5. **Size each test** with `references/sample-size.md`: from the baseline rate and the smallest difference worth acting on, get the units each cell needs; budget = units × cost per unit × cells; days = budget ÷ daily test budget. Run at least 7 days to cover a full week, aim for 14, stop at 28. If the budget can't reach the sample, test a bigger difference, cut cells, or accept a directional read and label it.
6. **Write the rules before launch**: the primary metric; guardrails (frequency, CPM, lead quality from the CRM, refunds); the read date; the decision rule (for example, "the challenger wins if its cost per result is at least 20% lower and both cells reached their planned sample"); and the stop-loss (stop a cell that has spent three times the target cost per result without a conversion). Read on the planned date only.
7. **Plan the calendar**: no two tests on the same audience at once; no changes to budgets, bids, landing pages or tracking in test campaigns while a test runs; one launch day a week so reads line up.
8. **Keep the log and decide.** Winners move to the scaling campaign and become the control for the next test. Losers are written up with the likely reason. Inconclusive tests are logged as inconclusive, never as wins.

## Output

A plan in a sheet or document, with these tables:

```markdown
## Paid social test plan: <brand>, <platforms>, <weeks>, <date>
Testing budget: <amount per month>. Goal metric: <…>; target: <…>. Baseline: <period, source>.

### Backlog (ranked)
| ID | Hypothesis | Variable | Evidence | Impact | Evidence score | Ease | Total | Status |

### Test cards
| ID | Platform | Mechanism | Cells | Unit and sample per cell | Budget | Start | Read date | Decision rule | Stop-loss | Guardrails |

### Calendar
| Week | Launch | Running | Read | Frozen campaigns |

### Results log
| ID | Dates | Spend per cell | Result per cell | Sample reached? | Decision | Why | Next test |
```

## Quality checks

- Each test changes one variable, and the card names it.
- Every sample size and budget comes from the account's own baseline, with the formula shown.
- Decision rule, stop-loss and read date were written before launch.
- No two tests overlap on one audience, and test campaigns are frozen for other changes.
- Proxy metrics are labelled and confirmed on the goal metric before scaling.
- Nothing is called a winner below its planned sample.

## Common mistakes

- **Too many cells for the budget.** Six variants with a few conversions each tell you nothing. Test fewer, bigger differences.
- **Reading rotation as a test.** Uneven spend inside one ad set is the algorithm's early guess, not a fair comparison.
- **Peeking and stopping early.** Early leaders flip; read on the planned date.
- **Testing button colours first.** Concept and hook changes move results most; cosmetics come last.
- **Changing the campaign mid-test.** A budget or page change alters what the test measures.
- **Crowning CTR winners.** Clicks from the wrong people cost more later; decide on the goal metric or a labelled proxy.

## Related skills

- `meta-ads-creative-concepts`: concepts and hooks that fill the backlog.
- `ad-creative-generator`: image variants that change one thing each.
- `ugc-video-ad-scripts`: hook variants for video tests.
- `experiment-results-readout`: read a finished test with its uncertainty.
- `ab-test-designer`: landing page and website tests.
- `incrementality-test`: holdouts for whether a channel pays at all.
