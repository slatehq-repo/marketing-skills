---
name: trial-to-paid-emails
description: "Plans and writes the emails that turn trial or free users into paying customers at the moments that matter: split by whether the user reached value, a value recap built from their own usage, the plan that fits them, honest end-of-trial and before-the-first-charge reminders, a post-expiry path and a hand-off to sales for team accounts, with triggers, exits, subject-and-preview pairs, copy and plain-text versions. Use when someone asks for trial conversion emails, trial ending emails, free-to-paid or upgrade emails, freemium upgrade nudges, or why trials don't convert."
license: MIT
compatibility: "Any AI agent. Needs the trial terms (length, card or no card, what happens at the end), the pricing page and, for timing and segments, trial start and end dates and activation status per user from billing and product data."
metadata:
  title: "Trial-to-paid emails"
  category: "Email and lifecycle"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_pages, create_artifact (Slate MCP); Brand Kit, Web research, Pages and site analytics, HubSpot sync and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/trial-to-paid-emails"
  author: "Slate"
  version: "1.0.0"
---

# Trial-to-paid emails

Writes the emails that ask trial and free users to pay, sent when a user has seen enough value to say yes and worded so a "no" never feels tricked. Users are split by what they did in the trial, because an activated user needs a reason to pay, an engaged user needs help to finish, and a user who never started needs a different conversation. Every reminder states the real date, the price and what happens next, including how to leave. Generic prompts send the same "only 3 days left!" countdown to everyone, invent discounts, and hide what happens at the end. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Trial conversion emails", "trial ending emails", "free to paid emails", "upgrade emails for free users", "our trials don't convert", "what do we send before the card is charged".
- No-card trials, card-required trials, reverse trials (paid features first, then the free plan) and freemium upgrades.
- Not for the first days of onboarding: use `onboarding-emails`. Not for upgrade screens: `pricing-page-cro` for the pricing page, `ux-microcopy` for in-app prompts.
- Not for customers who already pay and want to cancel: `churn-prevention-flow`.
- Not for expired trials months later: `win-back-campaign`.

## What you need

Required:
- **Trial terms**: length; card required or not; what happens at the end (charged, downgraded to free, locked); how long data is kept after it ends.
- **Plans and prices** that an email may name, and the upgrade path (self-serve checkout, talk to sales, or both).
- **The activation event** (the action that predicts a user will stay). If unknown, use the first action where the product delivers its main result and mark it as a guess.

Ask for, or assume and state:
- **Per-user data the email platform can see**: trial start and end date, plan, activation status, usage counts (projects, seats, reports). Missing fields go on a tracking request list.
- **Conversion numbers**: trial-to-paid rate overall and for activated against not-activated users. Without them, targets are set after the first cohort.
- **Offers the company actually allows**: extension, annual discount, a setup session. Default: none. Never invent a discount.
- **Sales assist**: whether a person follows up on team or high-fit trials, and the rule (seats, company size, usage).
- **Where users are**, for consent, footer and automatic-renewal rules.

## Data and tools

- **In Slate:** Brand Kit gives products, positioning, voice and CTAs. Web research reads the pricing page, plan comparison and terms, so every price and condition in an email matches what is published. HubSpot sync shows lifecycle stage and open deals, so sales-assisted trials can be routed and excluded from automated pushes. Pages and site analytics shows pricing-page traffic and GA4 key events (such as purchases or upgrades) by channel, including email. Artifacts holds the plan.
- **With the Slate MCP server:** `get_brand_context` for products, plans and voice; `web_research` with `action: "scrape"` for the pricing page and terms; `query_pages` with `view: "list"` and `filters.channel_group: ["Email"]` for email-driven sessions and key events on pricing and checkout pages; `create_artifact` for the plan. HubSpot data isn't available through MCP yet; use the Slate app or a CRM export.
- **Without Slate:** trial dates from the billing system (Stripe, Chargebee, Paddle, app stores), activation and usage from product analytics or the database, deals from a CRM export, pages read with web fetch.

## Procedure

1. **Write down the trial mechanics** in five lines: length, card or no card, end action, data retention, upgrade path. Every reminder email depends on these; confirm any you inferred.
2. **Segment users by what they did**, checked again before each send:
   - **Activated**: reached the activation event. Goal: pay.
   - **Engaged, not activated**: came back at least twice but didn't reach it. Goal: reach it before the end, then pay.
   - **Dormant**: one session or none. Goal: a reason to come back; don't ask for money yet.
   - **Sales-assisted**: matches the team or fit rule, or has an open deal. Goal: a conversation; automated pushes stop.
3. **Build the timeline** from `references/trial-timelines.md` for the trial type. For a 14-day no-card trial the default skeleton is: day 3 (activation check, onboarding owns it), day 7 (mid-trial: value so far for activated users, the missing step for the rest), 3 days before the end (reminder with date, price and plan fit), the last day, and 1 and 7 days after the end. Card-required trials add a reminder before the first charge.
4. **Write the value recap from their own account.** A line like "You've created 14 reports and shared 6 with clients" (example figures) beats any feature list. Use only real usage fields; if a field is empty or zero, drop that line rather than printing "0 reports".
5. **Recommend the plan that fits**, from usage: seats, volume, the features they used. One plan, its price, monthly and annual if both exist, and the one limit or feature that makes it the right fit. Link straight to checkout for that plan.
6. **Write the reminders to an honesty standard.** Each one states:
   - The end date, in the user's time zone, written out ("Thursday 12 March"), read from the billing system, not calculated in the email.
   - What happens at the end: charged (amount and plan), moved to free (what stops working), or locked (how long data is kept).
   - How to upgrade, and how to cancel or downgrade, in plain words. For card-required trials, send the before-the-first-charge reminder 3–7 days ahead even where no law requires it; several US states and other countries require clear terms and reminders for trials that turn into paid plans, so check the rules where users are.
   - No countdown in the subject unless the date is certain, no fake scarcity, no "last chance" for an offer that will come back.
7. **Handle the end.** Activated non-payers: one email after expiry with the recap and the plan, then one at day 7. Engaged but not activated: offer an extension only if the company allows it, tied to finishing the missing step. Dormant: one "start again when you're ready" email, then move them to the newsletter or `win-back-campaign` later.
8. **Route sales-assisted accounts.** A plain-text note from the account owner replaces the automated reminders, with one question and an offer to set up the team. Record the rule so marketing and sales emails don't both fire.
9. **Set exits**: upgraded (stop everything and send the receipt and paid onboarding), cancelled, deal opened, unsubscribed from marketing. Account and billing notices are separate, always sent and promotion-free.
10. **Plan measurement.** Trial-to-paid rate by weekly start cohort, split by segment. Per email: upgrades within 72 hours of the send against a 10% holdout (when volume allows). Guardrails: refunds and first-month cancellations of converted users, unsubscribes, complaints. Not opens.

## Output

```markdown
## Trial-to-paid emails: <product>, <trial type, length>
Mechanics: card <yes/no> | End action: <...> | Data kept: <...> | Upgrade path: <...>
Activation: <event> (<measured or guessed>) | Baseline: <conversion rate, source> or "set after first cohort"

### Segments and rules
| Segment | Definition (checked at send) | Goal | Emails |

### Timeline
| Day | Segment | Email | Trigger | Exit |

### Email <n>: <name>
Trigger: <...> | Only if: <segment> | Exit if: <...>
Subject A / preview A: "<...>" / "<...>"
Subject B / preview B: "<...>" / "<...>"
Body: <copy with usage fields and fallbacks>
Button: <text> → <checkout URL for the plan, with UTMs>
Plain text: <copy>
Judged on: <upgrades within 72 hours vs holdout>

### Tracking requests (proposed)
### Measurement plan
```

## Quality checks

- Every reminder states the end date from the billing system, what happens at the end, the price, and how to upgrade and how to cancel or downgrade.
- Card-required trials have a reminder before the first charge with the amount.
- Usage fields have fallbacks; no email can print a zero or an empty field as a boast.
- Each plan, price and limit matches the published pricing page, read this session.
- No invented discounts, deadlines or scarcity; any offer is one the company confirmed.
- Sales-assisted accounts get no automated push emails.
- Each email has two subject-and-preview pairs and a plain-text version; marketing emails have a working unsubscribe and postal address.

## Common mistakes

- **One countdown for everyone.** A dormant user and a power user need different emails; segment by activation.
- **Feature lists instead of their own results.** Show what they did in the trial.
- **Hiding the end.** Users who find out about a charge from their bank statement ask for refunds and leave reviews.
- **Discounts by default.** They train users to wait out the trial. Offer an extension or a setup session first, and only what the company allows.
- **Asking dormant users to pay.** They never saw value; bring them back or let them go.
- **Counting conversions without refunds.** A push that converts users who cancel in month one isn't a win.

## Related skills

- `onboarding-emails`: the first days of the trial, up to activation.
- `pricing-page-cro`: the page every upgrade email points to.
- `churn-prevention-flow`: what happens when paying users try to leave.
- `win-back-campaign`: expired trials months later.
- `activation-metric-finder`: find the event that should split the segments.
- `lifecycle-map`: how trial emails fit with onboarding, nurture and customer email.
