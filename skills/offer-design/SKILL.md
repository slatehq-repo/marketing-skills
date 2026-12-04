---
name: offer-design
description: "Designs or repairs an offer, the deal itself and not just its copy: the core outcome, a fast first result, inclusions that each remove a named obstacle, a guarantee matched to the buyer's real risk, clear terms and an honest reason to act now, scored on a 14-point offer scorecard. Covers SaaS trials and pilots, services, courses, ecommerce promotions and lead magnets, and rules out fake urgency, inflated bonus values and guarantees with hidden conditions. Use when someone asks to design an offer, improve an offer that doesn't convert, add a guarantee or bonuses, create urgency without gimmicks, or structure a trial or pilot."
license: MIT
compatibility: "Any AI agent. Nothing to connect; conversion, refund and churn numbers make the diagnosis sharper."
metadata:
  title: "Offer design"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit, Web research and Calls in the Slate app"
  homepage: "https://slatehq.com/skills/offer-design"
  author: "Slate"
  version: "1.0.0"
---

# Offer design

Builds an offer people find easy to say yes to: a clear outcome, a first result that comes fast, inclusions that each remove a specific obstacle, a guarantee that matches what the buyer actually fears, plain terms, and a true reason to act now. Better copy on a weak offer moves little; a stronger offer converts with average copy. The skill scores the current offer, fixes the weakest parts first, and refuses the shortcuts that backfire: evergreen countdowns, "bonuses worth $5,000" on a $99 product, and guarantees nobody can claim. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your products, pricing, audiences and objections.

## When to use

- "Design an offer for …", "our offer isn't converting", "add a guarantee", "what bonuses should we include", "how do we create urgency without being sleazy", "trial or pilot", "launch offer", "Black Friday offer that doesn't train people to wait".
- A product or service with traffic and interest but weak sign-ups, a launch, a promotion, or a sales-led deal that stalls at the decision.
- Not for price levels, tiers and the pricing unit: use `pricing-strategy`.
- Not for the page that presents the offer: use `landing-page-copy`.
- Not for producing a lead magnet: use `lead-magnet-builder`.
- Not for persuasion tactics on an existing page: use `marketing-psychology`.

## What you need

Required:
- **What the buyer gets today**: product or service, price, trial or contract terms.
- **The buyer**: who decides, who pays, self-serve or sales-led.

Ask for, or assume and state:
- **What stops buyers**: objections from calls, reasons for lost deals or cancellations, where trials stall.
- **Numbers, if any**: conversion rate, trial activation, refund rate, churn. Useful for picking the weakest part; not required.
- **Delivery limits**: capacity, cost to serve, margin, what the team can do for each new customer.
- **Real calendar facts**: launch dates, cohort starts, planned price changes, seasons that matter to the buyer.
- **Proof**: results, case studies, customers who may be named.

## Data and tools

- **In Slate:** Brand Kit gives products, pricing, audiences with their objections, and CTAs. Calls surfaces the objections and questions buyers raise on recorded sales calls. Web research reads competitors' pricing and offer pages.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` on competitor pricing and offer pages. Calls aren't available through MCP; paste the main objections.
- **Without Slate:** the user describes the current offer and pastes objections, numbers and competitor offers; the agent's web fetch reads competitor pages.

## Procedure

1. **Write the current offer as the buyer reads it**, in one paragraph: what they get, what it costs, what happens first, what if it fails, why now. Mark each scorecard component present, weak or missing.
2. **Score it** on the 14-point scorecard. Use evidence where you have it: trials that start but don't activate point to a slow first result; demos that don't close often point to risk or approval.
3. **Map objections to components.** For each of the top 5-8 objections, name the component that should answer it (a slow-setup worry is answered by the first win; "my boss won't approve" by an inclusion such as a business-case one-pager).
4. **Design the first win**: what the buyer achieves in the first session, day or week, and what you do to get them there (an import, templates, a setup call). Name it in the offer: "Your first report in 15 minutes."
5. **Add obstacle removers**: one inclusion per real obstacle, cheap to deliver and valuable to this buyer (migration done for you, a template pack, a seat for the approver). If you can't name the obstacle an inclusion removes, cut it. State a value only if the item really sells separately at that price.
6. **Choose the risk reversal** from the guarantee table. Write the terms in one or two plain sentences, make any condition measurable and easy to claim, and estimate the cost: expected refunds against the extra buyers it should bring.
7. **Set the terms**: price and payment options (monthly, annual, instalments), commitment length, cancellation. For sales-led B2B: a pilot with written success criteria, an out-clause, procurement-ready documents.
8. **Find an honest reason to act now** from the urgency table. If none exists, use the cost of waiting in the buyer's own numbers plus the fast first win; never invent a deadline.
9. **Name the offer** after its outcome or first win ("the 30-day setup sprint"), not "Premium package".
10. **Write it up**: the new offer statement, the offer sheet, what changed and why, and the test. Don't promise a lift; say what to measure: conversion, and guardrails such as refund rate, activation and early churn.

## Decision rules

**Offer scorecard** (0-2 each, 14 points; aim for 11 or more):

| Component | 0 | 2 |
|---|---|---|
| Outcome | Features only | A specific result the buyer wants |
| Believability | No proof | Matched proof and a clear method |
| First win | Value comes "over time" | A named result in the first session or week |
| Effort removed | Buyer does all the work | The hard parts are done for them or templated |
| Risk reversal | None, or fine print | Plain terms that cover the buyer's main fear |
| Terms | Unclear price or commitment | Price, payment options and exit stated plainly |
| Reason to act now | None, or fake | A true deadline, true capacity or a calculated cost of waiting |

**Guarantee chooser**

| Type | Fits | Watch for |
|---|---|---|
| Money back, no conditions, N days | Low-price self-serve, buyers new to you | Refund cost; set N to the time a real result takes |
| Conditional (did the work, still no result) | Courses, programmes, services that need effort | Conditions must be measurable and simple to prove |
| Outcome-based (refund or credit if metric X isn't reached) | Services and B2B with a measurable result | Agree the baseline and how it's measured up front |
| Do-over (we redo it until it meets the brief) | Creative and agency work | Limit rounds in writing |
| Pilot with exit (paid or free, success criteria, no renewal if missed) | Sales-led B2B | Write the criteria before the pilot starts |
| Monthly terms or out-clause in an annual contract | SaaS | Price the flexibility; say how to exit |

**Honest urgency**

| Use | Never |
|---|---|
| A cohort or event that starts on a date | A countdown that resets for each visitor |
| A price change that will happen on a stated date, and stays | "Ends tonight" that runs every night |
| Real capacity ("we onboard 8 clients a month") | "Only 3 left" for a digital product |
| A seasonal need of the buyer (budget year end, peak season) | A bonus "expiring" that returns next week |
| The cost of waiting, from the buyer's own numbers | Invented risks or fear |

Fake urgency is a false claim of fact; consumer law in many markets treats it as deceptive, and buyers who notice it stop trusting the rest of the page.

## Examples

Made-up B2B SaaS product (an SEO reporting tool for agencies), illustrative:

- **Before**: "Start your 14-day free trial." Score 6/14: outcome vague, first win missing, no obstacle removal, no reason to act.
- **After**: "See your clients' first branded report in 15 minutes. Free for 14 days, no card. We'll import up to 10 client sites for you and join a 20-minute setup call in week one. If you move to a paid plan and it doesn't save your team time in the first 60 days, cancel and we'll refund the full amount." Score 12/14: the reason to act now stays honest at "your first report today" instead of inventing a deadline.

Made-up service (a bookkeeping firm), illustrative:
- **Before**: "Monthly bookkeeping from $400." **After**: "Clean books by the 10th of every month, from $400. We catch up your last 12 months in the first 30 days at no extra charge, and if the books aren't ready by the 10th, that month is free. We take 6 new clients a month so each gets a named bookkeeper." (Capacity and terms only if true.)

## Output

```markdown
## Offer design: <product or service>, <date>
Buyer: ... Buying mode: self-serve / sales-led

### Current offer (as the buyer reads it)
<paragraph>  Score: x/14
| Component | Now | Score | Evidence |

### Objections to components
| Objection | Component that answers it | Change |

### New offer
Name: ...
Offer statement (2-4 sentences): ...
| Component | What's included | Cost to deliver | Obstacle it removes |
Risk reversal (exact terms): ...
Terms: ...
Reason to act now: ... (source of truth: ...)
New score: x/14

### What we chose not to do, and why
### Test plan
| Change | Metric | Guardrails (refunds, activation, churn) | Run until |
```

## Quality checks

- Every inclusion names the obstacle it removes.
- Every stated value is a real price the item sells for; no "worth $X" without one.
- Guarantee terms fit in two sentences, with measurable conditions, and the team has agreed to honour them.
- The reason to act now is true and verifiable, or replaced by the cost of waiting.
- The delivery team can fulfil the offer at the expected volume.
- The test has guardrail metrics, not only conversion.
- The offer statement says the same thing as the offer sheet.

## Common mistakes

- **Discounting instead of designing.** A lower price is the costliest lever and trains buyers to wait; fix the first win and risk first.
- **Bonus piles.** Ten bonuses nobody asked for make the core look weak. Two that remove real obstacles beat ten that don't.
- **Guarantees nobody can claim.** A guarantee with hidden conditions is worse than none when buyers find out.
- **Fake deadlines.** They lift one launch and teach the list to ignore every deadline after it.
- **Promising outcomes you don't control.** "Double your traffic" depends on the buyer; guarantee what you deliver, or set measured conditions.
- **Changing everything at once.** Change the weakest component first so the test says what worked.

## Related skills

- `pricing-strategy`: price levels, tiers and packaging around the offer.
- `landing-page-copy`: present the new offer on a page.
- `marketing-psychology`: honest persuasion on the page that carries the offer.
- `pricing-page-copy`: put trial terms and guarantees beside the prices.
- `objection-handling-copy`: find the obstacles the offer should remove, from calls.
- `lead-magnet-builder`: when the offer is a free resource.
- `ab-test-designer`: test the change with proper guardrails.
