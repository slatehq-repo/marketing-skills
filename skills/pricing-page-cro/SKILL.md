---
name: pricing-page-cro
description: "Improves how a pricing page turns visitors into paying customers or sales conversations, without changing the prices: checks the page against the real plan facts, then fixes plan order and the highlighted plan, the billing toggle, how prices and units read, the comparison table, plan buttons, the enterprise path, objections and proof beside the price, and the phone view. Each fix is scored by impact, confidence and effort and marked ship or test, with tests judged on paid conversions or revenue per visitor. Use when someone asks for a pricing page review, why visitors leave the pricing page, which plan to highlight, monthly or annual default, how to show per-seat or usage pricing, or what to test on pricing."
license: MIT
compatibility: "Any AI agent. Needs the pricing page and the true plan facts; pricing-page traffic, plan-button clicks and plan mix make the scores measurable."
metadata:
  title: "Pricing page CRO"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "screenshot_page, web_research, query_pages, get_brand_context (Slate MCP); Screenshot, Web research, Pages and site analytics, Brand Kit and Calls in the Slate app"
  homepage: "https://slatehq.com/skills/pricing-page-cro"
  author: "Slate"
  version: "1.0.0"
---

# Pricing page CRO

Makes the pricing page do its job: help each visitor find the right plan, believe the price is fair, and take the next step, whether that is checkout, a trial or a call with sales. It works on the page, not the prices: plan order, the highlighted plan, the billing toggle, how units read, the comparison table, buttons, reassurance and proof near the numbers. It starts by checking the page against the real plan facts, because wrong or unclear numbers are the most common and most expensive defect, and it judges changes on paid conversions or revenue per visitor, never on button clicks alone.

## When to use

- "Review our pricing page", "people leave the pricing page", "which plan should we highlight", "monthly or annual by default", "how do we show per-seat or usage pricing", "enterprise or contact-sales path", "what should we test on pricing".
- SaaS, subscription and service pricing pages; plan-selection steps inside a checkout.
- Not for choosing prices, tiers or the value metric: use `pricing-strategy`. Not for writing plan names, descriptions and FAQ answers: use `pricing-page-copy`.
- Not for in-product upgrade prompts: use `trial-to-paid-emails` for the messages and `onboarding-activation-cro` for the path to value.

## What you need

Required:
- **The pricing page** (URL or full screenshots, including the toggle in both positions and the phone view).
- **The plan facts**: every plan, price, billing period, unit, limit and what changes between plans, from the billing system or the pricing owner, not from the page.
- **The buying modes**: which plans go to self-serve checkout, a trial, or sales.

Ask for, or assume and state:
- **Numbers for the last 28–90 days**: pricing-page sessions by channel and by new or returning visitors, clicks on each plan's button, checkout starts, paid conversions, plan mix and the annual share of new customers, contact-sales requests.
- **Pricing questions** from sales calls, chat and support.
- **Who arrives**: new evaluators, returning comparison shoppers, free users thinking of upgrading, procurement.
- **Constraints**: list prices fixed, legal or tax display rules in your markets, regional pricing.

## Data and tools

- **In Slate:** Screenshot captures the pricing page as a desktop visitor sees it. Web research reads your page and competitors' pricing pages. Pages and site analytics give GA4 sessions and key events for the pricing page, scoped by channel. Brand Kit gives products and audience. Calls holds recorded sales calls: ask Cowork for the pricing questions and objections buyers raised, with quotes.
- **With the Slate MCP server:** `screenshot_page` with `screenshot_type: "fullPage"` and `"aboveTheFold"`; `web_research` with `action: "scrape"` for your page and competitors' pages; `query_pages` with `view: "list"`, `search: "pricing"` and `filters.channel_group`, then `view: "timeseries"` with the `page_id` to see changes around a pricing update; `get_brand_context`. Call recordings aren't available through MCP.
- **Without Slate:** screenshots, an analytics export for the page and checkout steps, the billing system's plan mix, and notes from sales.

## Procedure

1. **Check the facts first.** Compare every number, limit and feature on the page with the plan facts, in both toggle positions and on the phone. Any mismatch, missing currency, unclear tax note or "billed annually" hidden in small print is a defect: Ship.
2. **Know the visitors.** Use the numbers or ask: what share are new, returning, existing free users, and from which channels. A page that mostly serves free users deciding to upgrade needs a different emphasis from one serving first-time evaluators.
3. **Run the one-minute test.** Could a visitor in your main segment pick a plan within a minute? They need a one-line "best for" per plan, the differences that matter visible without the full table, and the pricing unit explained with an example ("10 seats × $20 = $200 a month").
4. **Check the layout and anchoring.** Plans in a logical order with prices easy to compare. Highlight one plan only if it really is the right choice for most of your target buyers; a "Most popular" badge must be true. A higher plan or enterprise option shown beside the others sets context for the middle price; it must be a real plan people buy, not a decoy.
5. **Check the billing toggle.** Default to the period you want most buyers to choose, and show both the monthly equivalent and what is charged ("$20 per seat per month, billed $240 a year"). State the annual saving in money as well as percent. Prices must read the same way in both positions.
6. **Check the comparison table.** The rows that differ between plans come first, grouped, in plain words; rows identical across plans move down or go. Plan names and buttons stay visible on long tables. On phones, the table becomes per-plan cards or a plan switcher, not a sideways scroll.
7. **Check the buttons and paths.** Each plan's button matches its buying mode ("Start free trial", "Buy now", "Talk to sales"), with the terms underneath (trial length, card or not). Enterprise says what a call gets the buyer and how fast. Existing customers and free users have a path to upgrade from their account. Procurement finds invoices, security documents and payment terms.
8. **Check objections and proof near the price.** Answer the top pricing questions beside the plans, not only in a distant FAQ: cancellation, refunds or guarantee, what happens at a limit, overage costs, data ownership, security for B2B. Put a value-focused quote or result close to the plans. For usage pricing, add a calculator or worked examples by company size.
9. **Score and decide.** Score each fix on impact, confidence and effort (1–5, effort 5 = least work) and multiply. Ship facts, clarity and phone fixes. Test changes to layout, default toggle, highlighted plan or plan order when traffic allows. Primary metric: paid conversions (or qualified sales conversations) per pricing-page visitor, or revenue per visitor. Guardrails: plan mix, annual share, refunds and early cancellations. Hand tests to `ab-test-designer`. Price changes themselves belong to `pricing-strategy`.

## Output

```markdown
## Pricing page review: <URL>, <date>
Modes: <self-serve / trial / sales by plan>. Data: <source, window> or "no numbers". Visitors: <mix>.

### Fact check
| Item on page | Plan facts say | Status |

### One-minute test
<can the main segment choose? what stops them>

### Fixes
| # | Element | Problem | Evidence | Change | I | C | E | Score | Ship or test | Metric |

### Tests to plan
| Hypothesis | Primary metric | Guardrails | Traffic check |

### Working, leave alone
- <element>: <why>
```

## Quality checks

- Every price, unit and limit on the page was checked against the plan facts, in both toggle states and on a phone.
- Badges and claims ("Most popular", "Save 20%") are true, with the basis noted.
- Every test is judged on paid conversions or revenue per visitor, with plan mix as a guardrail.
- No recommendation changes a price; those are flagged for `pricing-strategy`.
- Objections come from calls, chat or support where available, otherwise marked assumed.
- The full price, including mandatory fees, is visible before checkout.

## Common mistakes

- **Optimising clicks on plan buttons.** Clicks can rise while paid conversions fall; read the result at payment.
- **A false "Most popular".** Buyers and regulators notice; use it only when true for the segment shown.
- **Hiding "billed annually".** It produces checkout surprise, refunds and complaints. Show what is charged.
- **A 60-row table.** Show what differs first; the rest is detail for the few who want it.
- **Dropping the sales path.** Larger buyers need "Talk to sales" even on a self-serve page.
- **Testing prices as a page test.** Changing what people pay is a pricing decision with its own method, fairness and legal questions.

## Related skills

- `pricing-page-copy`: plan names, descriptions, comparison wording and FAQ answers.
- `pricing-strategy`: prices, tiers and the value metric.
- `competitor-pricing-tracker`: what buyers see on competitors' pricing pages.
- `trust-signal-audit`: proof and reassurance across the buying path.
- `ab-test-designer`: plan a pricing-page test with revenue guardrails.
- `marketing-psychology`: honest anchoring and framing.
