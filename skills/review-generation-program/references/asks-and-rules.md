# Rules and ask templates

Read this before writing the program's rules (step 1) and the messages (step 5). The rules are a summary for planning, not legal advice: read each platform's current policy page and have counsel check anything unusual.

## The law (United States)

- **FTC Trade Regulation Rule on the Use of Consumer Reviews and Testimonials (16 CFR Part 465).** Bans fake reviews and testimonials (including ones written by AI or by people who never used the product), buying reviews where the payment or incentive is conditioned, openly or by implication, on a positive or negative review, undisclosed reviews by insiders (officers, managers, employees, agents and their relatives) where the company knew or should have known, company-run "independent" review sites, suppressing reviews by threats, intimidation or false accusations, and buying or selling fake social media indicators. Violations can bring civil penalties.
- **FTC Endorsement Guides (16 CFR Part 255).** Any material connection between a reviewer and the business (payment, discount, free product, gift card, employment, family) must be clearly disclosed. Asking only customers you expect to be happy (review gating) can make the overall picture deceptive.
- **Consumer Review Fairness Act.** Customer contracts can't bar or penalise honest reviews.

Elsewhere: UK and EU consumer law also bans fake reviews and concealed incentivised reviews, and businesses that display reviews may have to say how they check them. Check the rules in each market you sell to.

## Platform rules to check (read the current page and date it)

| Platform | What to know |
|---|---|
| Google Business Profile | No incentives of any kind for reviews, no selectively asking happy customers, no reviews from employees or owners, no discouraging negative reviews |
| Amazon | Requests must be neutral and go through Amazon's own request tools or messaging rules; no incentives outside Amazon's own Vine program |
| Apple App Store | Use Apple's rating prompt API; it shows at most three times in 365 days per user; custom prompts aren't allowed |
| Google Play | Use the In-App Review API, which has its own display quota; don't ask in exchange for rewards |
| G2, Capterra, TrustRadius, Gartner Peer Insights | Each has its own rules on invitations, vendor-run gift cards and how incentivised reviews are labelled; some run incentive campaigns themselves. Follow the platform's process exactly |
| Trustpilot | Has its own guidelines for businesses on invitations and incentives; read them before inviting |

## Eligibility rules for every trigger

Allowed exclusions: employees, contractors and their families; partners, resellers and agencies; people who haven't used the product or received the order; people who opted out of email; anyone asked in the last 90 days; anyone who already reviewed on that platform.

Never an exclusion: NPS or CSAT score, sentiment in calls or tickets, open support issues, churn risk, account size.

## Ask templates

Placeholders in angle brackets. Never add suggested review text.

**B2B, after go-live (from the account owner)**

```
Subject: A favour: 5 minutes on <platform>?

Hi <first name>,

Now that <team> has been live on <product> for a month, would you share your honest
view on <platform>? Buyers like you read these before they talk to us, and both good
and critical reviews help them decide.

Direct link to our review page: <review form URL>
It takes about 5 minutes. Useful things to cover: what you use <product> for, what
works, and what you'd change.

If anything isn't working, tell me too and I'll get it fixed: <contact>.

Thanks,
<name, title>
```

**B2B, before renewal**

```
Subject: How has the year been with <product>?

Hi <first name>,

You've used <product> for a year now. If you have 5 minutes, an honest review on
<platform> would help other <role>s choosing a tool: <review form URL>

Thanks either way,
<name>
```

**Reminder (once, 5 to 7 days later)**

```
Hi <first name>, a quick nudge in case this got buried: <review form URL>.
No worries if now isn't a good time.
```

**Disclosure line when a platform-run incentive applies**

```
<Platform> is offering a <gift card value> gift card for completed reviews, whatever
you rate us. Your review will be marked as incentivised.
```

**B2C, after delivery or service**

```
Subject: How did <order or service> go?

Thanks for choosing <business>. Would you tell others how it went? <review link>
Every review helps, good or bad, and we read them all.
Problem with your order? Reply to this email and we'll sort it out.
```

**In-app (before the system prompt, after a success moment)**

Show the platform's own prompt right after the user completes a core action successfully. Don't put an "Enjoying <app>?" question in front of it that sends only the "yes" answers to the store and the "no" answers to a feedback form: that is review gating in app form.

## Tracking sheet columns

customer, company, contact, trigger, trigger date, platform, sender, ask sent, reminder sent, reviewed (yes/no, date), rating, incentive (none / platform-run), opted out, notes
