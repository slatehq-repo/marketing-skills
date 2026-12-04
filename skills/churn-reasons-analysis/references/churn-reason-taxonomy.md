# Churn reason taxonomy

Code each churned account with one primary reason (the one without which they would have stayed) and at most one secondary reason. Use the customer's evidence, not the team's assumptions.

## Reasons

| Reason | What it looks like | Typical tenure | Controllable | Usual owner |
|---|---|---|---|---|
| Never activated | Few logins after signup, setup unfinished, the key action never reached | First 90 days | Yes | Onboarding, product |
| Value not reached | Uses the product but can't point to a result; "we weren't getting much out of it" | 3–12 months | Yes | Customer success, product |
| Wrong fit | Bought for a use case the product doesn't serve well; segment outside the ICP | Any, often early | Yes, upstream | Marketing, sales (ICP, qualification) |
| Missing capability | Names a feature or integration they needed and didn't get | Any | Partly | Product |
| Quality and reliability | Bugs, outages, slowness, data problems in tickets and calls | Any | Yes | Product, engineering |
| Support experience | Slow or unresolved tickets, no named contact, bad handovers | Any | Yes | Support, customer success |
| Price and value | Says too expensive and the usage was real; renewal price increase | At renewal | Partly | Pricing, customer success |
| Budget cut | Company-wide cost cutting; layoffs; the line item was removed | Any | Rarely | Customer success (downgrade path) |
| Champion left | The buyer or main user left or changed role; nobody else owned it | Any, often 1 year+ | Partly | Customer success (multithreading) |
| Switched to a competitor | Names the product they moved to and why | Any | Partly | Product, marketing, sales |
| Consolidated | Moved to a suite or platform they already pay for | 1 year+ | Partly | Product, pricing |
| Built or did it in-house | Hired someone, built a tool, or went back to spreadsheets | Any | Partly | Product, marketing |
| Need ended | Project finished, seasonal need, event over | Any | No | None (consider pause plans) |
| Business closed or acquired | The company shut down, merged or was bought | Any | No | None |
| Payment failed | Card declined, no update, never recovered | Any | Yes | Billing (keep out of the reason analysis) |

## Evidence levels

- **Customer said**: a quote from a call, email, ticket or exit interview that states the reason. Strongest.
- **Recorded**: the cancel form, a CRM field, a ticket category, a success manager's note. Second-hand; often chosen in a hurry.
- **Inferred**: a pattern in the record (usage never started, the champion's contact marked as left, tickets spiked). Label it as inferred in the report.

A reason supported only by an inferred pattern can be primary, but the report shows how many primary reasons rest on inference.

## Coding rules

- "Too expensive" with little usage: code **value not reached** or **never activated** as primary, price as secondary.
- "Not using it" with a champion who left in the same quarter: **champion left** primary.
- "Switching to X" with a missing integration named on calls: **missing capability** primary, competitor secondary; record the competitor name.
- A budget cut that coincides with layoffs news: **budget cut**; check whether a cheaper plan was offered.
- No evidence beyond a blank form: code **unknown** and count it. Don't guess.

## When the decline started

- **Never activated**: the account never reached the key action.
- **Faded after a change**: a new owner, a price change, a release, a reorganisation; name the event and date.
- **Sudden**: a single incident (an outage, a data loss, a bad renewal call).

The start of the decline points to the owner: never activated belongs to onboarding; faded after a change usually to customer success; sudden to whoever owns the incident.
