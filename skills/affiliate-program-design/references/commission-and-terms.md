# Commission maths, tracking checklist, terms and disclosure

Load this for steps 3–10 of `affiliate-program-design`. All numbers in the examples are made up to show the arithmetic; use the company's own.

## 1. Commission ceiling

```text
Gross-margin lifetime value (LTV) = monthly price × gross margin × average lifetime in months
Average lifetime in months         ≈ 1 ÷ monthly churn
Allowable acquisition cost         = LTV ÷ target LTV:CAC ratio
Commission ceiling per customer    = allowable acquisition cost − platform, payout and management cost per customer
```

Example: $100 a month, 80% gross margin, 5% monthly churn (about 20 months).
LTV = 100 × 0.8 × 20 = $1,600. At a 3:1 target, allowable cost = $533. With about $30 a customer for platform, payout fees and management, the ceiling is about $500.

## 2. Expected cost of each model

Expected paid months within the first N months, with monthly churn c:

```text
expected months = (1 − (1 − c)^N) ÷ c
```

With 5% churn and N = 12: (1 − 0.95^12) ÷ 0.05 = (1 − 0.54) ÷ 0.05 ≈ 9.2 months.

| Model (example) | Expected cost per customer | Under a $500 ceiling? |
|---|---|---|
| 30% recurring for 12 months | 0.30 × $100 × 9.2 ≈ $276 | Yes |
| 30% recurring for life | 0.30 × $100 × 20 = $600 | No |
| $200 bounty after the first 30 paid days | $200 × share of customers who stay past 30 days | Yes |
| $50 at first payment + 20% for 12 months | $50 + 0.20 × $100 × 9.2 ≈ $234 | Yes |
| Top tier: 35% for 12 months after 10 paying referrals | 0.35 × $100 × 9.2 ≈ $322 | Yes |

Payback for the 30%/12-month model: $276 ÷ ($100 × 0.8) ≈ 3.5 months of gross margin. Compare with the payback you accept from paid channels.

Choosing:
- **Recurring share** suits subscriptions with decent retention; partners earn more when they send customers who stay.
- **Flat bounty** suits one-off purchases and partners who want predictable pay; pay it after the refund window, never on signup.
- **Hybrid** rewards activation early and quality over time; useful for agencies.
- **Pay per lead or trial** only for trusted partners, with a written definition of a qualified lead and a cap.
- **Annual plans**: prorate the commission over 12 months, or pay it on the annual payment once the refund window passes; reverse it on refund.
- **Commission base**: payments received, net of tax, discounts and refunds, in one currency, with stated rounding.

## 3. Tracking and attribution checklist

- **Link**: one parameter (for example `?ref=<code>`) that works on any page of the site.
- **Cookie window**: measure the time from first visit to first payment for recent customers; set the window to cover most of them. B2B self-serve is often 60–90 days.
- **Between partners**: last click within the window is usual; some platforms default to first click, so check and set it. One partner per customer.
- **Codes**: a partner code at checkout as backup for buyers on another device or who declined tracking. Decide whether a code beats a link when both exist.
- **Consent**: where the cookie banner requires it, the affiliate script loads only after consent in the category your counsel picks (often advertising). List its cookies in the cookie policy and mention referral partners in the privacy policy. Without consent there's no click record, so the code is the only route.
- **Fast clickers**: a visitor who clicks "Sign up" a few seconds after landing can leave before the tracking script has recorded the click. Read the referral cookie or the `ref` value directly, carry `ref` forward until the script answers, and refresh outbound app links at click time.
- **Site to app**: if the app is on another domain, the website's cookie isn't readable there. Add the partner and click ids to every signup link and store them with the new account.
- **Billing match**: at signup, create the referred customer in the affiliate platform server-side with your own stable customer or organisation id, and store the same id on the customer in the payment processor. Then upgrades, renewals and teammates paying with another email all match the partner.
- **Payments outside the processor** (bank transfer invoices, another payment provider): report them to the platform through its API, and never report the same payment twice.
- **Manual runbook**: how to attach a missed customer to the right partner, whether past payments count, and what to do once a commission has been paid (add a manual adjustment; paid commissions usually can't be moved).

### End-to-end test (with a test partner, before launch)

| Test | Expected |
|---|---|
| Partner link, consent accepted, sign up | Partner and click ids reach the new account and the affiliate platform |
| Partner link, consent declined | No referral recorded (expected); the code still works |
| Direct link to the signup page with `ref` | Click and customer recorded server-side |
| Sign up within 3 seconds of landing | Still credited |
| First payment | Commission pending, on the net amount |
| Upgrade with proration; switch to annual | Commission on the net amount; annual prorated or held as designed |
| Refund (full and partial) | Commission reversed as designed |
| Teammate pays with a different email | Still credited to the partner |
| Partner code, no link | Credited |
| Affiliate platform down during signup | Signup works; a warning is logged |

Refund every test charge and reject every test commission before the first payout run.

## 4. Payouts

- Approval hold: the refund window plus a buffer for chargebacks (30 days is common).
- Schedule: for example NET-30 after approval, monthly.
- Minimum payout: for example $50; balances roll over.
- Tax forms collected before the first payout (in the US, a W-9 or W-8 form); check who files year-end forms, you or the platform.
- Payout funding method and its fees.

## 5. Terms: clause list for legal review

| Topic | Clause (plain language) |
|---|---|
| Eligibility | Who may join; whether employees, customers and agencies may; one account per person |
| Brand bidding | No search ads on <brand>, its misspellings or brand plus other words; add the brand as a negative keyword; no brand in ad copy or display URLs |
| Domains and handles | No domains, subdomains, social handles or app names containing the brand |
| Coupon and deal sites | Not allowed unless invited in writing; never publish a code not issued to you |
| Self-referral | No commission on your own purchases, your employer's or your household's; agencies buying for clients need prior agreement |
| Prohibited traffic | No cookie stuffing, forced or hidden clicks, pop-ups, injected links, browser extensions that insert links, incentivised clicks, bots |
| Spam | No unsolicited email, messages or comment spam; follow anti-spam law in every country you send to |
| Claims | Approved claims only; no invented discounts; never present yourself as the company or "official"; no false statements about competitors |
| Paid ads | Non-brand paid ads only with written approval |
| Sub-affiliates | Not allowed without written approval |
| Disclosure | Required on every placement, as in section 6; we may audit |
| Content review | We may review content that mentions us and ask for factual corrections |
| Attribution | Last click within <n> days; codes as stated; existing customers excluded; our records decide disputes |
| Commission and payout | Base, rate, duration, tiers, hold, minimum, schedule, tax forms |
| Changes | With <30> days' notice; commissions already earned are honoured |
| Termination | Either side at any time; unpaid commissions from traffic that broke these terms are forfeited |

## 6. Disclosure rules for partners (US FTC, and similar elsewhere)

- Say it plainly, close to the recommendation and before the link: "I earn a commission if you buy through this link." "Affiliate link" alone may not be understood; add the plain sentence.
- **Video**: say it at the start of the segment and show it on screen; a line in the description isn't enough.
- **Social posts**: in the post text, above the "more" cut; "#ad" or "Sponsored" are clear, vague tags (#sp, #spon, #collab, #partner) are not. Use the platform's paid-partnership label as well, not instead.
- **Blogs and newsletters**: a disclosure at the top or right next to the first link, not only in the footer or an "about" page.
- **Honesty**: partners give their real opinion, don't claim to be customers if they aren't, and don't write fake reviews.
- **Your side**: the advertiser can be held responsible for partners' missing disclosures and false claims. Put the rules in the terms, give approved claims, check a sample of live content each month, warn once, then remove.
- **Outside the US**: the UK and EU expect a clear label such as "Ad" at the start; follow the strictest rule that applies to the partner's audience.
