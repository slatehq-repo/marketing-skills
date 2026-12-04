---
name: pricing-strategy
description: "Sets or reworks pricing and packaging: the value metric customers pay by, good-better-best plans with fences that make the right customers upgrade, price points backed by willingness-to-pay evidence (Van Westendorp, Gabor-Granger, conjoint, deal data, live tests) read with each method's limits, the revenue impact on current customers, and a rollout with grandfathering and customer communication. Use when someone asks what to charge, how to price a new product, whether to raise prices, per seat or usage-based, how many plans, what goes in each plan, free plan or trial, how to run a pricing survey, or how to announce a price increase."
license: MIT
compatibility: "Any AI agent. Web search helps to read competitors' pricing pages. A deal export, a usage export per account or survey answers make the price points much stronger; without them the output says which evidence is missing and proposes a test."
metadata:
  title: "Pricing strategy"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, import_csv_to_sheet, create_artifact (Slate MCP); Brand Kit, Web research, Calls, HubSpot sync, Sheets and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/pricing-strategy"
  author: "Slate"
  version: "1.0.0"
---

# Pricing strategy

Decides what customers pay for, how the plans differ and what each one costs, then how to roll the change out without losing trust. It works in a fixed order: value metric, then packaging, then price points, because most pricing problems are a wrong unit or muddled plans rather than a wrong number. Every price point names its evidence, every willingness-to-pay method is read with its known bias, and no industry benchmark is invented: where evidence is thin, the recommendation says so and comes with a test. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your products and competitors.

## When to use

- "What should we charge", "price our new product", "should we raise prices", "per seat or usage-based", "how many plans should we have", "what goes in Pro vs Business", "free plan or free trial", "run a pricing survey", "how do we tell customers about the increase", "our pricing confuses people".
- A new product or segment, a plan rework, a price increase, a move from seats to usage (or back), or a new feature that is expensive to serve (AI, data, human service).
- Not for the pricing page layout and its tests: use `pricing-page-cro`. Not for plan names, descriptions and FAQ copy: use `pricing-page-copy`.
- Not for watching competitors' prices over time: use `competitor-pricing-tracker`. Not for bonuses, guarantees and urgency around one offer: use `offer-design`.

## What you need

Required:
- **The product and its buyers**: what it does and the segments that buy (company size, role, use case).
- **Current pricing**, if any: plans, list prices, limits, the discounts actually given, and how many customers sit on each plan.
- **Sales motion**: self-serve, sales-assisted or enterprise, or a mix.

Ask for, or assume and state:
- **Goal**: more new customers, more revenue per customer, a move upmarket or less discounting. Default: revenue per customer without hurting new-customer conversion.
- **Cost to serve** per unit, especially for compute, data or service-heavy features. It sets the floor, never the price.
- **Evidence on hand**: closed deals with list price and discount, win/loss notes that mention price, call recordings, churn reasons, usage per account, and any past price change with what happened after it.
- **Alternatives** buyers compare: 3–6 competitors plus the non-software option (a spreadsheet, an agency, a hire, doing nothing).
- **Constraints**: existing contracts and their price-change clauses, marketplaces, currencies, regions.

## Data and tools

- **In Slate:** Brand Kit gives products with their current pricing, ICP and competitors. Web research reads competitors' public pricing pages and plan tables. Calls (app only) finds the moments buyers talk about price, budget, approval and alternatives. HubSpot sync (app only) gives deal amounts, discounts and won or lost reasons by segment. Sheets holds survey answers and usage exports for the analysis; Artifacts keeps the recommendation for review.
- **With the Slate MCP server:** `get_brand_context` for products and competitors; `web_research` with `action: "scrape"` and `extract_mode: "markdown"` on each competitor pricing page, and `action: "google_search"` for "<competitor> pricing" when the page hides prices; `import_csv_to_sheet` for survey answers or a usage export; `create_artifact` to save the recommendation. Call recordings and CRM deals aren't available through MCP: use the Slate app or paste exports.
- **Without Slate:** the agent's web fetch for pricing pages (record "contact sales" as a fact; never guess a hidden price), a CRM export of closed deals, a billing or usage export, and a survey tool for willingness-to-pay research.

## Procedure

1. **Map value and alternatives per segment.** Write the job the product does, the outcome it changes (hours saved, revenue gained, cost or risk avoided) and what the buyer pays today for the next-best alternative. The alternative's cost is the reference buyers will compare against; the outcome's value is the ceiling; cost to serve is the floor. If the gap between floor and ceiling is small, the problem is the product or the segment, not the price.
2. **Choose the value metric.** List 3–5 candidates: seats, active users, records or contacts, usage units (credits, API calls, runs), projects or locations, transactions. Score each 1–3 on five tests: grows with the value the customer gets; the buyer can predict the bill; easy to measure and hard to game; tracks your cost to serve; matches how buyers budget. Pick the highest. Check it against the usage export: if almost every account sits in the lowest band, the metric won't grow revenue. A usage metric needs a predictable wrapper (included units plus overage, or prepaid credits with a cap) so finance can approve it.
3. **Package into good-better-best.** Usually three paid plans, plus a free plan or trial and an enterprise plan only when the motion needs them. Each plan gets one target segment and a sentence: "for teams that…". Sort features: table stakes go in every plan; what the core segment values most goes in the middle plan; what only large or regulated buyers need (SSO, audit logs, roles, SLAs, invoicing terms) goes in the top. Keep the first value moment in every plan.
4. **Set the fences.** A fence is the limit that moves a customer up: a value-metric limit, a feature, support level, admin and security, or contract terms. A fence works when the segment that should upgrade hits it in normal use and the segment that shouldn't doesn't. Check each fence against usage per account; a limit nobody reaches is decoration, and one most small customers hit in week one is a wall.
5. **Gather willingness-to-pay evidence.** Use what you have before buying research, strongest first: what customers already paid and where deals stalled or needed discounts; price conversations in calls (ask what budget exists, what the alternative costs, and what amount the buyer can approve alone, since approval limits act as real price thresholds in B2B); then surveys. Pick the survey method from `references/willingness-to-pay.md`: Van Westendorp for an acceptable range in a new category, Gabor-Granger for demand at specific prices for one plan, conjoint when the question is which features are worth what. All stated-preference methods overstate willingness to buy; treat their results as ranges and relative signals.
6. **Set price points.** For each plan, place the price inside the evidence range, below the value of the outcome and sensibly against the alternative. Size the step between plans by what the next plan adds, not by a fixed multiplier. Decide the annual discount and a discount policy (who may give what, with which approval), because uncontrolled discounting is pricing too. When the evidence is one weak source, mark the price "provisional" and pair it with a live test.
7. **Model the impact on current customers.** Map every account to its new plan by its actual usage. Per segment: accounts paying more, the same and less; the revenue change if nobody leaves; and the break-even churn, the share of affected revenue that could leave before the change loses money: 1 − (old revenue ÷ new revenue) for those accounts. Report break-even churn instead of inventing an elasticity.
8. **Plan the rollout.** New customers first: launch the new prices for new sign-ups and compare conversion, plan mix and average deal with the prior period. Existing customers: choose a grandfathering rule with an end date, a notice period that covers at least one billing cycle and any contract clause, an offer that softens the move, and the accounts that are handled one by one. Options, notice timing and the email template are in `references/price-change-rollout.md`.
9. **Set the watch list.** Before launch, write the baseline and the stop-or-adjust threshold for: new-customer conversion by plan, plan mix, average revenue per new account, discount rate, downgrades and churn among moved customers, and price-related support tickets. Review at 30, 60 and 90 days.

## Output

A recommendation document plus the impact sheet.

```markdown
## Pricing recommendation: <product>, <date>
Goal: <…>. Evidence used: <deals n=…, calls n=…, survey n=… per segment, usage export dated …>. Missing: <…>.

### Value metric
Chosen: <metric>, because <tests it passed>. Rejected: <metric>: <reason>.

### Plans
| Plan | For | Monthly | Annual | Metric limit | Key features | Fence that triggers upgrade |

### Evidence behind each price
| Plan | Source or method | Result (n, date) | Confidence | What would change it |

### Impact on current customers
| Segment | Accounts | Pay more / same / less | Revenue change, nobody leaves | Break-even churn |

### Rollout
| Group | Effective date | Price they get | Notice sent | Offer | Owner |

### Watch list
| Metric | Baseline | Stop or adjust if |
```

## Quality checks

- Every price names its evidence, sample size and date; anything the user didn't supply is labelled an assumption.
- No benchmark appears as fact ("most SaaS companies charge…", "the annual discount should be…") unless the user gave a source.
- Each plan has one target segment and a fence that segment actually reaches, checked against usage data when it exists.
- A buyer can predict the bill on every plan.
- The impact table covers every current customer group, including those who would pay less.
- The rollout names who is grandfathered, until when, and who approved it.
- Survey results show n per segment and the method's limit next to the number.

## Common mistakes

- **Starting with the number.** Arguing $49 against $59 before the metric and plans are right.
- **Copying a competitor.** Their costs, discounts and strategy are invisible; their price is a reference point for buyers, not a target for you.
- **Cost-plus pricing.** Cost sets the floor. The value of the outcome sets the ceiling.
- **Reading Van Westendorp as "the optimal price".** It gives a range people call acceptable; it predicts nothing about conversion or revenue.
- **Fences that block value.** Gating the first value moment behind a higher plan stops people from ever reaching the point where upgrading makes sense.
- **Grandfathering forever by default.** A growing share of revenue stays on old prices; set an end date or a trigger.
- **Surprising customers.** An increase discovered on an invoice costs more trust than it earns revenue.

## Related skills

- `pricing-page-cro`: layout, highlighted plan and tests on the pricing page.
- `pricing-page-copy`: plan names, descriptions, comparison table and FAQ.
- `competitor-pricing-tracker`: watch competitors' pricing and packaging changes.
- `survey-designer`: build the willingness-to-pay survey.
- `ab-test-designer`: plan a live price test.
- `expansion-revenue-plays`: turn the new fences into upgrade plays for current customers.
- `churn-prevention-flow`: downgrade paths and save offers after a change.
