---
name: win-back-campaign
description: "Plans and writes a win-back campaign for inactive subscribers, inactive users or former customers: defines who counts as lapsed from their real usage cycle, sorts them by why they left and what has changed since, picks who to contact and who to leave alone, then writes a short ladder of emails that ends in a clear stop (re-permission or goodbye), with triggers, exits, subject-and-preview pairs, copy, plain-text versions and how to count what came back. Use when someone asks to win back churned customers, re-engage inactive users or lapsed subscribers, reactivate dormant accounts, run a 'we miss you' or re-permission campaign, or clean the list of people who no longer read."
license: MIT
compatibility: "Any AI agent. Needs a list or export of the lapsed people with their last activity date and, for former customers, cancellation date and reason; web fetch helps to read the changelog and pricing page for what changed."
metadata:
  title: "Win-back campaign"
  category: "Email and lifecycle"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, import_csv_to_sheet, manage_sheet_columns, create_artifact (Slate MCP); Brand Kit, HubSpot sync, Calls, Web research, Sheets and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/win-back-campaign"
  author: "Slate"
  version: "1.0.0"
---

# Win-back campaign

Brings back the people worth bringing back and lets the rest go cleanly. It defines "lapsed" from each audience's normal rhythm, groups people by why they left, checks what has actually changed since, and writes a short ladder of emails that each give a real reason to return. The last email always ends the question: subscribers confirm they want to stay or are removed, former customers get a respectful goodbye. Generic prompts send "We miss you! Here's 20% off" to everyone, which ignores the reason people left, trains customers to cancel for a discount, and keeps dead addresses on the list. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Win back churned customers", "re-engage inactive users", "reactivation campaign", "we miss you emails", "re-permission campaign", "clean out subscribers who never read", "former customers to contact now that we've shipped X".
- Three audiences, each handled differently: inactive subscribers (on the list, not reading), inactive users (have an account, stopped using it) and former customers (cancelled, didn't renew, or stopped buying).
- Not for customers in the middle of cancelling or with a failed payment: use `churn-prevention-flow`.
- Not for analysing why customers leave in depth: `churn-reasons-analysis`.
- Not for trial users near the end of a trial: `trial-to-paid-emails`.

## What you need

Required:
- **The audience** and a list or export with, per person: last meaningful activity date (click, login, purchase), and for former customers the cancellation date, plan or value, and stated reason if recorded.
- **The goal**: what counts as "back" (a click to confirm interest, a login plus the key action, a purchase, a renewal).

Ask for, or assume and state:
- **What has changed since they left**: features shipped, pricing or packaging changes, fixes to the problems people complained about. The campaign runs on these.
- **Offers allowed**: extension, a cheaper plan, a setup session, a discount with its margin limit. Default: no discount.
- **Promises made at cancellation**: data kept until a date, "we won't email you again", deletion requests. These override the campaign.
- **Consent records** for each group, and when they were last emailed.
- **Who handles high-value accounts**: for B2B accounts above a value line, a named person writes instead of an automated sequence.

## Data and tools

- **In Slate:** Brand Kit gives voice, products and CTAs. HubSpot sync gives contacts with lifecycle stage and last activity date, companies, and deals with amounts, stage history and close dates (a lost renewal deal marks a former customer where renewals are tracked as deals); logged notes and emails often hold the reason they left. Calls finds what departing customers said on recorded calls. Web research reads the changelog, release notes and pricing page for what changed. Sheets scores and groups the list with AI columns. Artifacts holds the plan.
- **With the Slate MCP server:** `get_brand_context` for voice and products; `web_research` with `action: "scrape"` for the changelog and pricing page; `import_csv_to_sheet` to load the lapsed list, `manage_sheet_columns` to add reason, priority and angle columns; `create_artifact` for the plan. HubSpot and Calls aren't available through MCP yet; use the Slate app or paste exports.
- **Without Slate:** a CRM or email platform export, billing data for cancellations, exit-survey answers, support tickets, and the changelog read with web fetch; a spreadsheet for scoring.

## Procedure

1. **Define lapsed from the natural rhythm, not a round number.**
   - Subscribers: no click in about 3× the send interval plus a margin (weekly newsletter: about 90 days; monthly: 180). Opens don't count: Apple Mail preloads images, so "openers" include people who never read.
   - Users: no key action for 2–3× their usual gap between sessions.
   - Buyers: no purchase in 2–3× the median time between orders for that product.
   - Former customers: cancellation date in bands (1–3, 3–12, 12–24 months).
   Write the definition, the count in each group, and the date pulled.
2. **Remove who must not be contacted**: unsubscribed, complained, hard-bounced, deletion requested, told "no more emails" at cancellation, or with no consent basis for marketing email. For people not emailed in over 12 months, warn that old addresses bounce and can be spam traps; send to the most recent first, in small batches.
3. **Group by reason.** Use the recorded reason when it exists; otherwise infer from evidence (usage before leaving, tickets, notes) and label it inferred. Groups: price, missing feature, low adoption, champion left, switched to a competitor, business change, unknown. Angles and timing per group are in `references/reason-angles.md`.
4. **Match each group to what changed.** A group gets a campaign only if something relevant is true now: the feature shipped, a smaller plan exists, onboarding got easier, a new owner exists at the account. No change means leave them alone or send one honest check-in. Never claim a fix that hasn't shipped.
5. **Prioritise.** Score each person or account on past value, how far they got (activation, seats, results), whether their reason is now fixed, and recency. Contact the top group first; route B2B accounts above the value line to a person with a short brief (why they left, what changed, a suggested first line).
6. **Write the ladder: three or four emails, never open-ended.**
   - Email 1: what changed that matters to their reason, or for subscribers the best of what they missed. No incentive.
   - Email 2: proof or an easy way back (a guided restart, a template, data still there if it is).
   - Email 3 (optional): an incentive, only if allowed, with its real end date.
   - Last email: the clear stop. Subscribers: "Do you still want these emails?" with a one-click "keep me" link; anyone who doesn't click within 14 days is removed from marketing sends. Former customers: a short goodbye that leaves the door open and promises no more win-back emails.
   Space emails 5–10 days apart. Exit at once on the goal event or a reply (route replies to a person).
7. **Write each email.** Name the situation honestly (for example "You cancelled in March because exports were too slow"). One reason to return, one action. Two subject-and-preview pairs; no fake "Re:", no guilt ("Did we do something wrong?"), no false "last chance". Plain-text version for each. Footer with postal address and a working unsubscribe. For returning customers, say what happens to their old data and settings.
8. **Plan for the return.** People who come back get a short re-onboarding (what's new since they left, the step that failed last time), so they don't leave again for the same reason.
9. **Plan measurement.** Reactivation rate (goal reached within 30 days of the last email) per group, against a 10% holdout; revenue recovered net of discounts; returners still active after 90 days; unsubscribes and complaints per email; the number removed by the sunset step.

## Output

```markdown
## Win-back campaign: <audience>
Lapsed means: <definition> | Pulled: <date, source> | Goal: <event>
Do not contact: <rules, count removed>

### Groups
| Group | Count | Reason (recorded/inferred) | What changed | Priority | Route (email / person) |

### Ladder for <group>
| # | Sends | Job | Action | Exit |
### Email <n>: <job>
Trigger: <...> | Only if: <...> | Exit if: <...>
Subject A / preview A | Subject B / preview B
Body | Button or link | Plain text | Judged on

### Briefs for accounts handled by a person
### Re-onboarding for returners
### Sunset rule and measurement plan
```

## Quality checks

- Lapsed is defined by clicks, logins or purchases with a stated window, not opens.
- Unsubscribed, complained, bounced and "do not email" people are removed before counting.
- Every "what changed" claim matches a shipped change on the changelog or pricing page, read this session.
- Every ladder ends with a stop: re-permission plus removal for subscribers, a goodbye for customers.
- Discounts appear only where the company allowed them, with a real end date.
- Each email has two subject-and-preview pairs, a plain-text version, a postal address and a working unsubscribe.
- Inferred reasons are labelled inferred.

## Common mistakes

- **The same discount for everyone.** It ignores why they left and teaches customers to cancel for a deal. Match the angle to the reason.
- **Defining inactive by opens.** Privacy features make non-readers look active; use clicks and product activity.
- **Win-back emails that never stop.** Three or four emails, then re-permission or goodbye.
- **Mailing a years-old list in one blast.** Bounces and spam traps hurt delivery for the whole domain. Recent first, small batches.
- **Promising what hasn't shipped.** One false "it's fixed" loses the customer for good.
- **No plan for returners.** They hit the same wall and leave again.

## Related skills

- `churn-prevention-flow`: the cancel flow and failed-payment emails, before someone becomes a former customer.
- `churn-reasons-analysis`: a full analysis of why customers leave.
- `email-deliverability-audit`: check list health before mailing an old segment.
- `onboarding-emails`: the re-onboarding track for people who return.
- `lifecycle-map`: where win-back sits among every other flow.
- `email-sequence`: nurture for re-engaged subscribers who haven't bought.
