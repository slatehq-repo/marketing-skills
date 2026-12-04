---
name: churn-prevention-flow
description: "Designs the moments where paying customers are about to be lost and writes everything in them: a cancel flow with a one-question exit survey, one save offer matched to the stated reason, a clear confirmation and a door back in, plus failed-payment (dunning) emails and card-expiry notices that recover revenue without promotion or blame. Delivers the screen copy, the reason-to-offer map, the email set with timings, subject-and-preview pairs and plain-text versions, and the numbers that show a save was real. Use when someone asks for a cancel flow, cancellation survey, save offers, pause or downgrade options, dunning emails, failed payment emails, involuntary churn, or how to reduce churn at the point of cancelling."
license: MIT
compatibility: "Any AI agent. Needs the billing system's name and settings (retries, what happens when they run out), the plans and offers the company allows, and ideally past cancellation reasons and churn split into voluntary and failed-payment."
metadata:
  title: "Churn prevention flow"
  category: "Email and lifecycle"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Calls, HubSpot sync, Web research and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/churn-prevention-flow"
  author: "Slate"
  version: "1.0.0"
---

# Churn prevention flow

Designs the two places where paying customers slip away and writes every word in them. The cancel flow asks one question, shows at most one offer that fits the answer, and lets people leave in a few clicks with a clear record of what happens next. The failed-payment emails tell customers what went wrong and how to fix it in one step, without selling anything. Saves are counted only if the customer is still paying 90 days later. Generic prompts build guilt-trip screens, show a discount to everyone, hide the cancel button, and mix upgrade offers into billing emails. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Build a cancel flow", "cancellation survey", "save offers", "should we offer pause or a discount", "dunning emails", "failed payment emails", "card expiring emails", "reduce involuntary churn", "customers cancel and we don't know why".
- Subscription businesses, B2B or B2C, self-serve cancellation or a mix with account managers.
- Not for customers who already left: use `win-back-campaign`. Not for a deep analysis of churn reasons: `churn-reasons-analysis`.
- Not for trial users who haven't paid yet: `trial-to-paid-emails`.

## What you need

Required:
- **The billing system** (Stripe, Chargebee, Paddle, Recurly, app stores, in-house) and its settings: retry schedule, what happens when retries run out (cancel, pause, unpaid), whether access continues meanwhile, and which system sends billing emails today.
- **The current cancel path**: where the button is, how many steps, whether cancelling needs a call or chat.
- **What the company can offer**: pause (and its length), downgrade plans, a discount with its depth and duration limit, a help session, an extension. Default: pause and downgrade only; no discount until someone approves its depth.

Ask for, or assume and state:
- **Churn numbers**: monthly churn, split into voluntary and failed-payment if known; failed-payment recovery rate.
- **Past cancellation reasons**: survey answers, tickets, call notes. Without them, start with the default reason list and review after the first 100 answers.
- **Account values**: which accounts are high enough to route to a person instead of an offer screen.
- **Where customers are**: rules on online cancellation, renewal notices and billing emails differ by country and state.

## Data and tools

- **In Slate:** Brand Kit gives products, plans and voice. Calls finds what customers said on recorded calls before cancelling, a good source for the reason list. HubSpot sync shows deals, lifecycle stage and logged notes, so high-value accounts can be routed to their owner. Web research reads the pricing page, terms and help docs on cancelling, so screens and emails match published terms. Artifacts holds the design.
- **With the Slate MCP server:** `get_brand_context` for plans and voice; `web_research` with `action: "scrape"` for pricing, terms and the help article on cancelling; `create_artifact` for the flow document. Calls and HubSpot aren't available through MCP yet; use the Slate app or paste notes.
- **Without Slate:** billing settings and churn data from the billing system, reasons from survey exports and tickets, terms read with web fetch.

Billing data itself (retries, invoices, decline codes) stays in the billing system in every case.

## Procedure

1. **Split the problem.** Write down voluntary churn (customers choosing to leave) and failed-payment churn separately, with numbers if known. Failed payments are often a large, quiet share and the easier one to fix; don't design only the cancel screen.
2. **Design the cancel flow: click → reason → one offer → confirm.**
   - One question, single choice, 5–7 reasons plus "Other" with a text box. Default list: too expensive; not using it enough; missing something I need; switching to another tool; technical problems; only needed it for a while; business closed or changed.
   - Show one offer matched to the answer, or none. Reason-to-offer map and screen copy: `references/cancel-flow-screens.md`.
   - Every screen keeps "Continue cancelling" visible and as easy to click as the offer. No guilt copy, no pre-ticked boxes, no forced call or chat for customers who signed up online. In many places cancelling must be as easy as signing up; design to that everywhere.
   - The confirmation screen and email state the end date of access, what happens to data and for how long, whether any refund applies, and how to come back.
3. **Set offer rules.** One save offer per customer per 12 months. Pause: 1–3 months, with a reminder email a week before it ends. Discount: only at the approved depth and duration, stated in money (for example "$40 off each of the next 3 months"), never presented as expiring when it doesn't. High-value accounts: no automated offer; the account owner gets the reason and contacts the customer within a working day.
4. **Route the reasons that need a person.** "Technical problems" goes to support at once, with the customer told who will contact them and when. "Missing something" is logged with the free text for the product team. "Business closed" gets no offer.
5. **Design failed-payment recovery: prevent → retry → email → end.**
   - **Prevent**: a card-expiry notice about 30 days before expiry, skipped if the card was already updated automatically.
   - **Retry**: the billing system owns retries and every date. Emails report its state; they never calculate dates.
   - **Email**: at the first failure, around day 3, around day 7, and a final notice only once the end date is certain. Emails for declines that retries can't fix (card reported lost, authentication required) go at once.
   - **End**: one factual email when the subscription ends: what ended, what happens to data, how to restart.
   The email set with subjects and copy: `references/dunning-emails.md`.
6. **Keep billing emails as service emails.** Each says what happened, how to fix it, and what happens if it isn't fixed: plan, amount, card brand and last four digits, next retry date. One button to the payment page, ideally without a login. No promotion, upgrade offer or cross-sell; a save offer is a separate marketing email. A reply-to that reaches billing support, never "noreply". Never ask for card details by email.
7. **Make sure only one system sends.** If both the billing system and the email platform send failed-payment emails, turn one off and say which.
8. **Plan measurement.** Cancel flow: share of cancel attempts that end in a save; offer acceptance by reason; saved customers still paying at 90 days (the real save rate); reason mix month by month. Failed payments: share of failed invoices recovered within the retry window, split into recovered by retry alone and recovered after the customer acted on an email; failed-payment churn as a share of all churn.

## Output

```markdown
## Churn prevention: <product>
Churn split: voluntary <x> / failed payment <y> (<source, period>) or "unknown"
Billing system: <name> | Retries: <schedule> | End action: <...> | Sender of billing emails: <one system>

### Cancel flow
Screens 1–3 with copy | Reason → offer map | Routing rules for people | Confirmation email

### Offer rules
### Failed-payment recovery
| # | Trigger | Subject / preview | Job | Exit |
Full copy and plain text for each email

### Measurement plan
### Open items (offer depths to approve, settings to change, events to add)
```

## Quality checks

- "Continue cancelling" is visible on every screen; cancelling takes no more than the click plus three screens; no call or chat required for online signups.
- Each reason maps to one offer or none, and every offer is one the company approved.
- The confirmation states end date, data handling, refunds and the way back.
- Failed-payment emails contain no promotion and include plan, amount, card brand and last four digits, and one fix button.
- No email states a cancellation date unless it comes from the billing system and is still true at send time.
- Only one system sends billing emails.
- Saves are measured at 90 days, not at the click.

## Common mistakes

- **A discount for every reason.** It doesn't help someone who isn't using the product or needs a missing feature, and it trains customers to threaten cancellation.
- **Hiding the exit.** Hard-to-find cancel buttons and forced calls turn customers into complaints, chargebacks and bad reviews, and break rules in many places.
- **Ignoring failed payments.** Many "churned" customers never meant to leave.
- **Selling in billing emails.** An upgrade offer inside a failed-payment email makes it marketing and makes it look like phishing.
- **Two senders.** Billing system and email platform both emailing about the same failed payment.
- **Counting saves at the click.** A saved customer who cancels a month later wasn't saved.

## Related skills

- `win-back-campaign`: emails to former customers after they leave.
- `churn-reasons-analysis`: find the reasons behind the survey answers.
- `trial-to-paid-emails`: the reminders before a trial's first charge.
- `pricing-strategy`: when "too expensive" dominates, the plans may be the problem.
- `lifecycle-map`: where these flows sit among every other email.
- `email-deliverability-audit`: billing emails that land in spam recover nothing.
