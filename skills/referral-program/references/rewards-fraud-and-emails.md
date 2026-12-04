# Reward maths, fraud checks and message templates

Load this for steps 4, 6, 8 and 9 of `referral-program`. Numbers in the examples are made up to show the arithmetic; use the company's own.

## 1. Reward ceiling and cost

```text
Customer value (gross margin)    = monthly price × gross margin × average lifetime in months
Reward ceiling per paying referral = customer value ÷ target value-to-cost ratio
Cost per referred paying customer  = friend's reward + referrer's reward + tool and handling cost
```

Example: $50 a month, 80% gross margin, 24-month average lifetime. Customer value = 50 × 0.8 × 24 = $960. At a 3:1 target the ceiling is $320.

| Design (example) | Cost per referred paying customer | Under $320? |
|---|---|---|
| Friend: first month free ($50). Referrer: $100 credit after the friend's first invoice clears 30 days | about $150 | Yes |
| Friend: 20% off for 3 months ($30). Referrer: $50 gift card | about $80 | Yes, but test whether the gift card is enough to share for |
| Friend: 50% off for a year ($300). Referrer: $100 | about $400 | No |

Count credits at face value when sizing: it's conservative, and a credit is revenue you don't collect. Tiered rewards (for example a bigger reward at the fifth paying referral) stay under the ceiling per referral.

Reward types by situation:
- **Self-serve, paid by the user**: account credit or free months; simple and keeps people in the product.
- **B2B, paid by the company**: the user may not benefit from a credit on the company bill and may not be allowed to accept cash. Offer a choice: gift card, credit, or a donation in their name.
- **Consumer subscriptions and ecommerce**: discount for the friend, credit or cash for the referrer; tiers for frequent referrers.
- **High-price, low-volume**: a meaningful thank-you (a premium plan upgrade, an event invite) often works better than a percentage.

## 2. Fraud checks

| Check | Rule (example thresholds) | Action |
|---|---|---|
| Self-referral | Same payment card fingerprint, device, billing address, or same IP plus near-identical email (plus-addressing, dots, numbering) | Block the reward |
| Disposable or fake emails | Known disposable domains; email never verified | Block signup credit |
| Same company (B2B) | Friend's email domain or billing account matches the referrer's company | No reward; it's an expansion, not a new customer |
| Existing or past customer | Email, domain, card or device seen on an earlier account | No reward |
| Velocity | More than 3 referred signups from one referrer in 24 hours, or a sudden spike from one source | Hold and review |
| Cap | For example 10 rewards per referrer per year; above it, invite them to the affiliate program | Stop rewards at the cap |
| Holding period | Referrer reward released after the friend's first payment clears the refund window | Automatic |
| Refunds and chargebacks | Friend refunds or charges back within the window | Reverse the referrer's reward |
| Code leakage | Code shows up on coupon or deal sites; uses far above the referrer's network | Expire the code; use personal links |
| Stacking | Referral discount combined with another promotion | Allow one discount per order |
| Staff and resellers | Employees, contractors, resellers, affiliates | Excluded in the terms |

Keep a review queue for held rewards with the evidence, decide within a week, and tell the customer what happened. Shared IPs (offices, mobile networks) are a reason to look, not proof.

## 3. Messages

**Launch email** (from a person, under 120 words)

```text
Subject: Give <friend reward>, get <your reward>
<First name>, a lot of you found us through a colleague. Now you can thank them properly.
Share your link: friends get <friend reward> when they start, and you get <your reward> once they've been with us <n> days.
<Your link>
Your dashboard shows who joined and what you've earned: <link>
```

**In-product prompt** (after the success moment)

```text
Nice work: <the success, e.g. "your first report is out">.
Know someone who'd want this? Give them <friend reward>, and get <your reward> when they become a customer.
[Copy link]  [Invite by email]  [Not now]
```

Show it at most once per success moment, and never again for 30 days after "Not now".

**Invite the customer sends** (pre-filled, editable, in plain words)

```text
I've been using <product> for <job>. It <one concrete result>. Here's <friend reward> if you want to try it: <link>
```

**Friend's landing page**

```text
<Referrer's first name> invited you to <product>
<Friend reward>, applied automatically.
<One line on what the product does for them>
[Start with <friend reward>]
Small print: <who qualifies, for how long, one link to the terms>
```

**Reward earned**

```text
Subject: You earned <reward>: <friend's first name> joined <product>
Thanks for sharing. <Reward> is <in your account / on its way>. You've earned <total> so far. Your link: <link>
```

**Reminder** (at the next milestone, not on a timer)

```text
You've <milestone>. If a colleague is still doing <job> by hand, your link gives them <friend reward>: <link>
```

## 4. Consent and email rules

- The invite email your system sends goes once, shows the customer's name as the person inviting, and contains no other marketing.
- No reminders to the friend, and no adding them to lists, until they sign up and consent.
- Customers can't upload address books for bulk invites.
- Rules differ by country (for example the EU, UK and Canada are stricter than the US); have counsel check the flow before launch.

## 5. Terms: clause list for legal review

- Who can refer (active paying customers in good standing; staff and resellers excluded) and who counts as a new customer.
- The friend's reward, the referrer's reward, and exactly when each is released.
- Caps per referrer and per period.
- Exclusions: same company, existing or past customers, self-referral, stacking.
- Reversal on refund, chargeback or a breach of the terms; the right to hold rewards for review.
- Rewards are never conditional on posting a review or rating.
- Tax: cash and gift card rewards may be taxable for the recipient; you may ask for tax details above a threshold.
- Changes and ending the program with notice; rewards already earned are honoured.
- No spam: referrers may share with people they know, not post links in ads or coupon sites.
