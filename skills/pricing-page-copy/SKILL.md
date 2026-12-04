---
name: pricing-page-copy
description: "Writes the copy for a pricing page from the plan facts: page headline, plan names, a best-for line per plan, what changes between plans, the pricing unit explained with a worked example, a comparison table in plain words, CTAs by plan, trust lines and an FAQ built from real pricing questions. Checks every number against the facts and every badge for truth. Use when someone asks for pricing page copy, plan names or descriptions, a feature comparison table, a pricing FAQ, or says visitors can't tell which plan to pick."
license: MIT
compatibility: "Any AI agent. Needs the plan facts from the user (prices, limits, features, terms); web fetch helps to read the current page and competitor pricing pages."
metadata:
  title: "Pricing page copy"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit and Web research in the Slate app"
  homepage: "https://slatehq.com/skills/pricing-page-copy"
  author: "Slate"
  version: "1.0.0"
---

# Pricing page copy

Writes a pricing page that lets each visitor find their plan, know what they'll pay and see what happens if they grow or leave, in under a minute. It starts from a locked sheet of plan facts, so no price, limit or feature is ever rounded or invented, then writes plan names, a best-for line per plan, the differences between plans, a plain-language comparison table, honest badges and an FAQ drawn from the questions buyers actually ask. Pricing pages lose buyers to confusion more than to price; this removes the confusion. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your products, pricing and audiences.

## When to use

- "Write our pricing page", "rename our plans", "plan descriptions", "pricing comparison table", "pricing FAQ", "people can't tell which plan is for them", "too many sales calls just to ask about price".
- A new pricing model, a plan change, or a page that gets traffic but few plan choices.
- Not for setting prices, tiers or the pricing unit: use `pricing-strategy` first.
- Not for layout and conversion tests on the page: use `pricing-page-cro`.
- Not for tracking competitor prices: use `competitor-pricing-tracker`.

## What you need

Required:
- **Plan facts**: name, monthly and annual price, currency, what you pay per (seat, contact, usage), limits, features per plan, add-ons, overage rules.
- **Purchase mode per plan**: self-serve, free trial, demo, contact sales.
- **Billing terms**: trial length and whether a card is needed, renewal, cancellation, refunds, annual discount, taxes.

Ask for, or assume and state:
- **Who each plan is for**: team size, volume, need (for example single sign-on).
- **Real pricing questions** from sales calls, chat and support. These become the FAQ.
- **Proof per plan**: customers you may name, typical results.
- **Current page and competitor pricing pages**, to match the vocabulary buyers already know.

## Data and tools

- **In Slate:** Brand Kit gives products, pricing, audiences and CTAs. Web research reads your current pricing page and competitors' pages.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` and `extract_mode: "json"` on pricing pages (it returns pricing signals, FAQ items and calls to action).
- **Without Slate:** the user pastes the plan facts (a pricing sheet or the billing system export) and the FAQ questions; the agent's web fetch reads competitor pages. Never take plan facts from a competitor page or from memory.

## Procedure

1. **Build and lock the facts sheet.** One row per plan, one column per fact. Flag contradictions between sources (website, sales deck, billing system) and ask which is right. Every number in the copy comes from this sheet.
2. **Write the best-for line** per plan, using thresholds a visitor can check: "For teams up to 10 people sending under 5,000 emails a month." Avoid "for growing businesses", which every visitor believes describes them.
3. **Name the plans**, if renaming is in scope, with the naming rules below.
4. **Write each plan card**: name, best-for line, price with unit and billing period, one-sentence description, "Everything in <lower plan>, plus" with 3-5 differences that drive upgrades, CTA and a friction line.
5. **Explain the pricing unit** in one line plus a worked example: "You pay for contacts, not emails. 2,000 contacts on Growth costs <price> a month." Use the facts sheet; never estimate.
6. **Write the comparison table.** Group rows by job (create, collaborate, report, admin and security, support). Use plain feature names with a short tooltip for anything technical, numbers instead of ticks for limits, and only rows that differ between plans or decide a purchase. Put the rest behind "See all features".
7. **Choose badges honestly.** "Most popular" only if it's true by count; otherwise "Recommended for teams of 5-50". Annual savings: state the real amount or percentage, computed from the facts.
8. **Write the enterprise or custom block**: who it's for, what's included, what happens after "Talk to sales" (a reply time, a call, a quote).
9. **Add trust lines near the prices**: trial terms, cancellation, refund policy, whether prices include tax, payment methods, security or compliance you hold. If a trial turns into a paid plan automatically, say so next to the trial button.
10. **Write the FAQ** from the real questions: 6-10 entries, each answer starting with the direct answer in the first sentence (see the categories below).
11. **Write the page headline and subheadline**: the pricing model's main reassurance ("Start free. Pay per seat when your team grows."), not "Simple, transparent pricing", which every page says.
12. **Run the three-question test** and list what to test.

## Decision rules

**Three-question test** (every visitor must answer all three within a minute):
1. Which plan am I? (best-for lines with checkable thresholds)
2. What will I pay? (price, unit, period, taxes, worked example)
3. What happens if I grow, go over a limit, or want to leave? (overages, upgrades, cancellation)

**Plan naming rules**
- Names should show order or audience at a glance: Free, Starter, Team, Business, Enterprise. Clever names need a best-for line to work, so prefer plain ones.
- Keep the names in the same family (all sizes, or all audiences), not a mix.
- Avoid names that promise what the plan doesn't have ("Unlimited" with a fair-use cap).
- Check the names against the product's own terms (a plan called "Pro" when users are called "pros" confuses).

**FAQ categories**: billing and payment methods; limits and what happens when you exceed them; upgrades, downgrades and proration; trial; cancellation and refunds; discounts (nonprofit, education, startup) if offered; invoices, purchase orders and procurement; security and data; migration and onboarding help.

## Examples

Made-up product and prices, illustrative:

| Element | Before | After |
|---|---|---|
| Plan card | **Pro**: Advanced features for power users. $49/mo | **Team**: For teams of 3-20 who share client reports. $49 a month for 3 seats, then $12 per extra seat, billed monthly. Everything in Starter, plus white-label reports, client logins and scheduled sends. |
| Table row | Advanced analytics ✓ | Report history: 30 days / 12 months / unlimited |
| Badge | Most popular (no data behind it) | Recommended for agencies |
| FAQ | **Can I cancel?** We believe in flexibility. | **Can I cancel?** Yes. Cancel from Billing at any time; you keep access until the end of the paid period, and we don't charge again. |

## Output

```markdown
## Pricing page copy: <product>, <date>
Facts sheet version: <source, date>

### Headline and subheadline
### Plan cards
| Plan | Best for | Price line | Description | Everything in X, plus | CTA | Friction line |
### Pricing unit explained (with worked example)
### Comparison table (grouped rows)
### Enterprise block
### Trust lines
### FAQ (6-10)
### Three-question test: pass/fail with notes
### To test
| Element | Control | Variant | Metric |
### Facts to confirm
- <fact>: <conflict or missing value>
```

## Quality checks

- Every price, limit, discount and term matches the locked facts sheet exactly.
- Every plan has a best-for line with a threshold a visitor can check.
- Badges and "save X%" claims are true and computed from the facts.
- Taxes, renewals and trial-to-paid conversion are stated where the buyer decides.
- The comparison table uses words buyers use, with numbers for limits.
- Each FAQ answer begins with the answer.
- The page passes the three-question test.

## Common mistakes

- **"Advanced features"** in a plan description. Name the features that make people upgrade.
- **Tick-mark walls.** Forty ticked rows hide the five that matter. Group, trim and show limits as numbers.
- **"Contact us" with nothing behind it.** Say who the plan is for and what happens next, or larger buyers bounce.
- **A fake "Most popular" badge.** It's a factual claim; if it's not true, it's a false one.
- **Hiding the renewal.** A trial that converts to paid without saying so creates refunds, chargebacks and angry reviews.
- **Copywriting around a pricing problem.** If buyers can't predict their bill, the pricing unit needs work: send it back to `pricing-strategy`.

## Related skills

- `pricing-strategy`: prices, tiers and the pricing unit before the copy.
- `pricing-page-cro`: layout, toggle defaults and tests on the page itself.
- `objection-handling-copy`: build the FAQ from real call transcripts.
- `offer-design`: trial terms, guarantees and onboarding included in a plan.
- `cta-optimizer`: plan buttons and the lines under them.
- `competitor-pricing-tracker`: what buyers see on competitors' pricing pages.
