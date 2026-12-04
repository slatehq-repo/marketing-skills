---
name: viral-loop-design
description: "Designs product loops where users bring in new users: finds the moments a user's work already reaches people outside the product, picks the loop type that fits (collaboration invites, shared output, notifications to outsiders, public user-generated pages, incentivised referral, word of mouth), designs each link from trigger to the new user's own first value, models the loop with K-factor, cycle time and decay, finds the weakest link, and lists the events and guardrails needed. Use when someone asks about viral growth, growth loops, K-factor, product-led growth loops, invite flows, share features, 'how do users bring users', or why referrals don't compound."
license: MIT
compatibility: "Any AI agent. Counts for each loop step (shares or invites sent, viewed, signups, activated invitees) from product analytics make the model real; without them the skill designs the loop and lists exactly which numbers to collect."
metadata:
  title: "Viral loop design"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, query_pages, create_sheet, edit_sheet_rows, create_artifact (Slate MCP); Brand Kit, Pages and site analytics, Sheets and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/viral-loop-design"
  author: "Slate"
  version: "1.0.0"
---

# Viral loop design

A loop is a chain: a user gets value, something they make or do reaches a new person, that person lands somewhere that shows the value, signs up, reaches value themselves and starts the chain again. Whether it compounds depends on every link's conversion multiplied together and on how long one turn takes. This skill builds the chain around moments that already happen in the product rather than bolting on share buttons, models it with the real numbers (or names the ones to collect), and points to the one link worth fixing first. Most loops never pass a K-factor of 1; the skill treats a loop as an amplifier of other acquisition and says how much it adds.

## When to use

- "How do we get viral growth", "design a growth loop", "what's our K-factor", "product-led growth loops", "improve our invite flow", "add sharing to the product", "how do users bring users", "our referrals don't compound".
- Products where users work with or show their work to others: collaboration tools, design and document tools, scheduling, payments, forms, reports, communities, marketplaces, consumer apps.
- Not for a rewards-based referral program and its emails: use `referral-program`.
- Not for newsletter subscriber referrals: use `newsletter-growth-plan`.
- Not for the invitee's onboarding once they sign up: use `onboarding-activation-cro`.
- Not for partners paid on commission: use `affiliate-program-design`.

## What you need

Required:
- **The product and its core action**: what users do and what they create.
- **Who else sees a user's work**: teammates, clients, an audience, friends, recipients of messages or files.

Ask for, or assume and state:
- **Current share and invite features** and their counts per step: sends per user, views, accepts, signups, activated invitees.
- **Acquisition mix**: share of signups from referral, direct and word of mouth, and "how did you hear about us" answers.
- **The activation event** for new users (from `activation-metric-finder` if done).
- **Constraints**: privacy of shared content, anti-spam rules, workspace or permission models.

## Data and tools

- **In Slate:** Brand Kit gives the product, audiences and their goals. Pages and site analytics shows traffic and GA4 key events by channel and per page, including the public pages shared links land on. Sheets holds the loop model; Artifacts keeps the design document.
- **With the Slate MCP server:** `get_brand_context`; `query_pages` with `view: "list"` and `filters.channel_group` set to `["Referral"]` (or `filters.source_medium`) to see which pages referral visits land on and the key events they produce; `create_sheet` and `edit_sheet_rows` for the model; `create_artifact` for the design. Product event data (invites, shares, accepts) isn't in Slate: export it from product analytics.
- **Without Slate:** product analytics for loop events, GA4 for referral traffic, a spreadsheet for the model.

## Procedure

1. **List the exposure moments.** Every point where a user's work or activity reaches a non-user: shared links (documents, designs, dashboards, reports), exports that carry the product's mark, collaboration invites, messages the product sends to outsiders (booking links, invoices, signature requests, forms), public pages (profiles, templates, listings that rank in search) and moments worth telling someone about. For each, note how often it happens per active user per month, who sees it, and whether those people could become users or buyers.
2. **Pick the loop type per moment.** *Collaboration*: the user needs others inside to get value; recipients have a reason to join. *Shared output*: recipients see a result and can make their own. *Outsider touch*: the product's job involves people outside it. *Public pages*: user content ranks and brings searchers. *Incentivised referral*: a reward for inviting; it speeds up recommendations that already happen and doesn't create them. *Word of mouth*: no mechanic, just a result worth repeating and easy to describe. Choose one primary loop, the one closest to the core value and the most frequent moment.
3. **Design each link.**
   - Trigger: right after the user gets value, never at signup before value.
   - Action: the fewest steps to invite or share; a prefilled message the user can edit; suggestions only from data the user chose to connect.
   - Landing: the recipient sees the actual work, who sent it and why, without signing up where possible, with a clear "make your own" or "join" path.
   - Signup: keeps the context (lands inside the shared item, already in the team).
   - New user's first value: may differ from the sender's; design it.
   - Re-entry: the new user now has their own reason to share, which closes the loop.
   - Sender payoff: their work gets done, they look good, or they earn a reward.
4. **Model the loop.** K = shares or invites per user per cycle × conversion from each share to an activated new user. Break the conversion into steps (sent → seen → signed up → activated). Measure cycle time: days from a user's signup to their invitees' signups. With K below 1, every user acquired elsewhere brings 1 ÷ (1 − K) users in total; a shorter cycle delivers that sooner. Track decay: sends per user by cohort age. Formulas and a worked example: `references/loop-model.md`.
5. **Find the weakest link.** K is a product, so a 20% relative gain at any step lifts K by 20%. Pick the step with the most headroom and the cheapest change; compare steps with each other and with your own past numbers, not with outside benchmarks.
6. **Set guardrails.** No contact scraping or automatic invites without the user's explicit action; one invite and at most one reminder per recipient; clear defaults for what is public; a way to opt out of product-branded marks where customers need it; anti-fraud for any reward (self-referral, disposable emails, caps); invitation emails that meet anti-spam and consent rules in your markets.
7. **Instrument the chain.** Events: `share_created` or `invite_sent`, `invite_viewed`, `invitee_signed_up`, `invitee_activated`, each carrying the sender's ID so chains can be traced across generations. Report K, its steps and cycle time per monthly cohort.
8. **Plan the tests.** One test per link, weakest first, through `growth-experiment-backlog` and `ab-test-designer`. Recalculate K after each result.

## Output

```markdown
## Loop design: <product>, <date>
Primary loop: <type>, built on <exposure moment>. Data: <source, dates> / <assumed>.

### Exposure moments
| Moment | Frequency per active user | Who sees it | Likely buyers? | Loop type |

### Link-by-link design
| Link | Current | Proposed | Metric |
(trigger, action, landing, signup, new user's first value, re-entry, sender payoff)

### Loop model
| Step | Value | Measured or assumed | Source |
Invites per user per cycle; sent → seen; seen → signup; signup → activated; K; cycle time; amplification 1 ÷ (1 − K).

### Weakest link and first tests
### Events to track
### Guardrails
```

## Quality checks

- K uses activated new users, not signups or invites sent.
- Every number in the model is marked measured (with source and dates) or assumed.
- The trigger comes after the user's first value.
- The recipient can see the shared work before being asked to sign up, unless privacy requires otherwise.
- Guardrails cover consent, frequency, privacy defaults and reward fraud.
- Events carry the sender's ID so the chain can be measured.

## Common mistakes

- **A referral bonus on a product nobody recommends.** Rewards amplify existing word of mouth; they don't create it.
- **Counting invites sent.** Sends are easy to inflate; count activated invitees.
- **Ignoring cycle time.** The same K over a week and over a quarter are very different growth engines.
- **A sign-up wall in front of the shared work.** Recipients came to see something; show it.
- **Reading K from a launch spike.** Measure per cohort once the spike has passed.
- **Dark patterns.** Pre-ticked contact imports and repeated reminders bring complaints and blocklisted domains.

## Related skills

- `referral-program`: rewards, terms and emails for customer referrals.
- `activation-metric-finder`: the event that defines an activated invitee.
- `onboarding-activation-cro`: the invitee's path to first value.
- `tracking-plan`: the events and properties for each link.
- `growth-experiment-backlog`: rank the loop tests with other ideas.
- `newsletter-growth-plan`: subscriber referrals for a newsletter.
