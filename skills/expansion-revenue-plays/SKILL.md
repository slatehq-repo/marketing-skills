---
name: expansion-revenue-plays
description: "Builds upsell and cross-sell plays for current customers: the expansion paths the pricing allows (more seats or usage, a higher plan, add-ons, other products, other teams or entities, longer terms), the account signals that show readiness and the health checks that rule an account out, a scored account list, one play per path with trigger, owner, message, offer and channel, outreach grounded in each account's own data, and measurement through expansion revenue and net revenue retention with a holdout. Use when someone asks for upsell or cross-sell ideas, expansion plays, land and expand, how to grow revenue from existing customers, which accounts to upsell, how to improve net revenue retention, or an upgrade campaign."
license: MIT
compatibility: "Any AI agent. Works best with a CRM or billing export (accounts, plan, revenue, renewal dates, owners) and a usage export per account; without them it builds the plays and an empty scoring sheet for the team to fill."
metadata:
  title: "Expansion revenue plays"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, import_csv_to_sheet, get_sheet_rows, edit_sheet_rows, create_artifact (Slate MCP); HubSpot sync, Calls, Brand Kit, Sheets and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/expansion-revenue-plays"
  author: "Slate"
  version: "1.0.0"
---

# Expansion revenue plays

Finds where current customers can reasonably spend more and builds a play for each path: the signal that says an account is ready, who acts, what they say, what they offer and how success is counted. Every account is checked for health first, because pushing an upgrade on a struggling customer speeds up churn. Messages use each account's own numbers, never generic "upgrade now" copy, and the plays are measured against a holdout so the team knows what they added beyond the growth that would have happened anyway. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your products and plans.

## When to use

- "Upsell and cross-sell ideas", "expansion plays", "land and expand", "grow revenue from existing customers", "which accounts should we upsell", "improve net revenue retention", "upgrade campaign", "our customers stay on the cheapest plan".
- Annual planning for customer success or account management, a new add-on or product, or a base that renews but never grows.
- Not for saving customers who want to cancel: use `churn-prevention-flow`.
- Not for trial users who haven't paid yet: use `trial-to-paid-emails`.
- Not for changing the plans, limits or prices themselves: use `pricing-strategy`.
- Not for asking customers for references or case studies: use `customer-advocacy-program`.

## What you need

Required:
- **Plans, add-ons and products** with prices and limits: these define the expansion paths.
- **An account list**: plan, monthly or annual revenue, seats or usage against the limit, start and renewal dates, owner, segment (size, industry).

Ask for, or assume and state:
- **Usage per account**: active users, use of key features, usage trend over 90 days, attempts to use features in higher plans.
- **Health**: open escalations, support volume, payment issues, satisfaction scores, renewal risk.
- **Signals from conversations**: new teams or use cases mentioned, budget cycles, requests for features in higher plans.
- **Sales motion and discount rules**: self-serve only, account managers, who may offer what.
- **History**: which accounts expanded in the last 6–12 months and what they looked like beforehand.

## Data and tools

- **In Slate:** HubSpot sync (app only) gives companies, deals, amounts, owners and renewal dates. Calls (app only) surface expansion signals in customers' own words: a new team, a new use case, a question about a higher-plan feature, budget timing. Brand Kit gives products and pricing. Sheets holds the scored account list; Artifacts keeps the playbook.
- **With the Slate MCP server:** `get_brand_context` for products and pricing; `import_csv_to_sheet` for CRM, billing and usage exports; `get_sheet_rows` and `edit_sheet_rows` to score and update accounts; `create_artifact` for the playbook. CRM records and calls aren't available through MCP: use the Slate app or paste exports.
- **Without Slate:** a CRM export, a billing export, a product usage export per account, and call or account notes.

## Procedure

1. **Map the expansion paths** from the price list: usage or seat growth within a plan, a higher plan (what fence pushes the upgrade), add-ons, other products, new teams, business units or regions, and longer or larger commitments (monthly to annual, multi-year). For each path write the customer need that triggers it, who decides (user, admin, budget owner) and the size of the step from your own prices.
2. **Define the readiness signals per path**, using only data you have: usage near a limit (set the threshold, for example 80% of seats, and adjust it later), steady usage growth, attempts to use gated features or views of upgrade prompts, new users from new departments or email domains, requests in calls or tickets, a change at the customer (funding, hiring, new leader), and strong satisfaction. Write each as a rule a sheet can check.
3. **Set the health gate.** Exclude or pause accounts with open escalations, falling usage, failed payments, low adoption of what they already pay for, or a renewal at risk. Route them to customer success first; expansion comes after the problem is fixed.
4. **Score the accounts.** For each healthy account and path: readiness (0–3 per signal, summed with written weights) and value (the size of the step). If you have history, check the weights against it: did accounts that expanded last year show these signals beforehand? Adjust weights the history contradicts. Keep the model simple enough for account managers to explain.
5. **Write one play per path.** Name, trigger, audience role, owner (product, lifecycle email, account manager), message (the value in the customer's terms tied to the usage they've shown), offer (a trial of the higher plan, a prorated upgrade, a bundle, within the discount rules), channel order (in-product notice at the limit, then email, then a call or business review), timing (avoid the last weeks before renewal unless the play is the renewal; align with the customer's budget cycle), success metric and stop rule.
6. **Match the play to the motion.** Self-serve: warn before a limit becomes a wall, make the upgrade possible in the product, offer a time-limited trial of a gated feature, send usage-triggered emails. Sales-assisted: an account plan, a value review with the budget owner, a map of teams and entities not yet using the product, and a named sponsor at the customer.
7. **Draft the outreach** for the top plays, quoting only real account data ("your team created <n> reports last month, up from <n>"). One clear next step per message.
8. **Prioritise and assign.** List the top 20–50 accounts with their single best play, owner and date, within each owner's capacity.
9. **Pilot with a holdout.** Run each new play on part of the eligible accounts and keep a similar group untouched for the same period. Compare expansion rate and revenue, plus downgrades and churn in the following months (overselling shows up there).
10. **Measure.** Expansion revenue by play, expansion rate, time from signal to expansion, net revenue retention (starting revenue of a cohort plus expansion, minus contraction and churn, divided by starting revenue, over 12 months) and gross revenue retention. Report price increases separately from expansion.

## Output

```markdown
## Expansion playbook: <company>, <date>
Data: <CRM export dated…, usage export dated…, calls reviewed…>. Missing: <…>.

### Expansion paths
| Path | Trigger need | Decider | Step size (from price list) | Signals | Health gate |

### Plays
| Play | Trigger rule | Audience | Owner | Message (one line) | Offer | Channel order | Timing | Success metric | Stop rule |

### Top accounts
| Account | Segment | Current plan / revenue | Health | Signals seen (with source) | Best play | Owner | Next step | Date |

### Pilot and holdout
| Play | Eligible accounts | Pilot group | Holdout group | Period | Metrics |

### Outreach drafts
```

## Quality checks

- Every signal on an account cites its source (usage export, call, ticket, CRM field) and date.
- No account that fails the health gate appears in a play.
- Offers stay within the written discount rules.
- Messages use only real numbers from the account's data.
- Each new play has a holdout or a stated reason why one isn't possible.
- Price increases and expansion are reported separately.

## Common mistakes

- **Upselling unhappy customers.** It speeds up churn; fix health first.
- **Generic upgrade blasts.** "Check out our Business plan" without a reason tied to the account's usage gets ignored.
- **Hard walls mid-work.** Blocking a customer at a limit with no warning feels like a trap; warn early and make upgrading easy.
- **Discounting to close.** Expansion won with deep discounts resets the price the customer expects at renewal.
- **No holdout.** Without one, every organic upgrade gets credited to the play.
- **Talking only to the user.** The person who hits the limit often isn't the one who approves the spend.

## Related skills

- `pricing-strategy`: when the fences don't create natural upgrade moments.
- `churn-prevention-flow`: accounts that fail the health gate.
- `trial-to-paid-emails`: the first paid conversion before expansion.
- `customer-advocacy-program`: turn expanded, successful accounts into advocates.
- `lifecycle-map`: where expansion sits in the customer life.
- `call-insights`: pull expansion signals from recorded calls.
