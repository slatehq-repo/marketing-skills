# Failed-payment and card-expiry emails

These are service emails about a payment, not marketing. They carry no promotion, upgrade offer, cross-sell or social links, and they go from the brand the customer pays, on the company's own authenticated domain, with a reply-to that reaches billing support. A marketing unsubscribe doesn't stop them; a hard bounce does, and then another channel is needed.

## Before you write

- The billing system owns retries, subscription status and every date. Emails show what it reports.
- Check payment status at send time, not when the email was scheduled. Anyone who has paid leaves the sequence at once.
- Only one system sends these emails. Name it.
- Match the fix to the failure: an expired or declined card needs "update your card"; a payment waiting for bank authentication (3-D Secure) needs "confirm your payment".

## The set

| # | Trigger | Subject | Preview |
|---|---|---|---|
| 0 | Default card expires in about 30 days and hasn't been updated automatically | "Your card for <product> expires soon" | "Update it before <month> to keep your plan running" |
| 1 | First failed payment | "Your <product> payment didn't go through" | "Nothing's changed on your account yet. Here's the fix." |
| 2 | About day 3, still unpaid | "We couldn't charge your card for <product>" | "We'll try again on <next retry date>" |
| 3 | About day 7, still unpaid | "Action needed: update your payment for <product>" | "Your <plan> stays active while we retry" (only if true) |
| 4 | Final notice, end date confirmed by the billing system | "Your <product> plan ends on <date> unless payment is updated" | "Update your card and nothing changes" |
| 5 | Subscription ended for non-payment | "Your <product> plan has ended" | "Your data is kept until <date>. Here's how to restart." |

Each subject is different so the emails don't collapse into one ignored thread. Use the date in a subject only when it comes from the billing system and is still true at send time; otherwise say the payment will be retried.

## Body pattern (email 1)

> Hi {first name | there},
>
> We tried to charge <amount> for your <plan> plan on <date>, using the <card brand> card ending <last four>, and the payment didn't go through. This happens when a card expires, is replaced, or the bank declines an unusual charge.
>
> You don't need to do anything else to keep your account. Updating the card takes about a minute:
>
> [Update payment method]
>
> We'll try again on <next retry date>. If you'd rather pay another way, or think this is a mistake, reply to this email and our billing team will help.
>
> <Company> billing

Plain text: the same words, the payment link written out in full, and the manual path in words ("Log in, then Settings, then Billing") for readers whose email tools strip tracked links.

## Rules for every email in the set

- What happened, how to fix it, what happens if it isn't fixed. Three things, in that order.
- Plan, amount, card brand and last four digits, charge date, next retry date. Without specifics, a billing email reads like phishing.
- One button to the payment page, ideally a link that doesn't need a login.
- No blame: the payment failed; the customer did nothing wrong.
- Never ask for card numbers by reply, and never paste card details from a reply anywhere.
- Short, mostly text, light branding. Plain text works well for these.
- Annual and high-value plans: a longer window and a person who calls or writes before the final notice.

## Optional second channel

One text message as an escalation where email has stalled, only with the customer's consent to texts about their account, sent inside local daytime hours. Keep it to the brand, what failed and where to fix it; no amount or card digits, since phone numbers get reassigned.

## Measuring

- Recovery rate: failed invoices paid within the retry window, divided by all failed invoices.
- Split it: paid by a retry with no customer action, and paid after the customer clicked an email. Only the second is credit for the emails.
- Failed-payment churn as a share of all churn, month by month.
- Pre-dunning: cards updated after the expiry notice, out of notices sent.
