---
name: onboarding-activation-cro
description: "Shortens the path from a new user's first login to the first moment the product does its job for them: defines the activation event and its time window, measures the baseline on complete cohorts, maps every step and wait on the way, then moves, removes or speeds up steps with templates, sample data, defaults and done-for-you setup. Adds stall triggers for users who stop part-way and a test plan judged on activation and later retention. Use when someone says new users don't stick, activation is low, trials end without users seeing value, asks to improve onboarding, the first-run experience, the onboarding checklist, empty states or time to value."
license: MIT
compatibility: "Any AI agent. Needs screenshots or a recording of the first session; product analytics (activation by signup cohort, step funnel) makes the diagnosis measurable."
metadata:
  title: "Onboarding and activation CRO"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context (Slate MCP); Brand Kit and Calls in the Slate app"
  homepage: "https://slatehq.com/skills/onboarding-activation-cro"
  author: "Slate"
  version: "1.0.0"
---

# Onboarding and activation CRO

Gets new users to the first moment the product does its job for them, sooner and more often. It starts by pinning down what "activated" means as an event someone can count, measures how many new users get there and how long it takes, then maps every step and wait between first login and that moment. Each step is kept, moved after value, removed or made faster. Generic onboarding advice adds tours and checklists; this skill removes steps first, and judges every change on activation within a fixed window and on retention after it, not on checklist completion.

## When to use

- "New users don't stick", "activation is low", "trials end before people see value", "improve our onboarding", "first-run experience", "our onboarding checklist", "empty states", "time to value is too long", "users sign up and never come back".
- Self-serve SaaS, apps, marketplaces and freemium products; also sales-assisted products where the first weeks decide renewal.
- Not for the sign-up form and verification before the first login: use `signup-flow-cro`.
- Not for finding which early action predicts retention from data: use `activation-metric-finder`, then come back here.
- Not for writing the onboarding emails: use `onboarding-emails`. Not for the words on each screen: use `ux-microcopy`.

## What you need

Required:
- **The first session**: screenshots or a recording from first login to the point where the product has done something useful, plus the first-week emails.
- **What value looks like**: the outcome a new user came for ("first report sent to the boss", "first invoice paid", "first playlist saved").

Ask for, or assume and state:
- **An activation definition** already in use, if any, and how it was chosen.
- **Numbers by weekly sign-up cohort**: share of new users reaching activation within the window, median time to get there, and step-by-step counts. Without them, say the baseline is unknown and make instrumenting it fix number one.
- **Segments**: role, use case, plan, company size, acquisition source. Activation often differs more between segments than between designs.
- **Where people get stuck**: support tickets and chats from week one, onboarding call notes, cancellation reasons.
- **Constraints**: steps that need an admin, IT approval, a data import or another team.

## Data and tools

- **In Slate:** Brand Kit gives the product, audience and use cases. Calls holds recorded onboarding and customer calls: ask Cowork for the moments new customers got stuck or asked for help in their first weeks, with quotes. Slate has no product analytics, and its Screenshot works on public pages only, so signed-in screens come from the user.
- **With the Slate MCP server:** `get_brand_context` for the product and audience. Call recordings, product analytics and signed-in screens aren't available through MCP.
- **Without Slate:** the product analytics tool (activation by cohort, funnels, time to event), support and chat exports, and the user's screenshots or recording.

## Procedure

1. **Define activation as a countable event in a window.** Write it as "a new account does X within N days of sign-up", where X is the first moment of real value with the user's own data or work, not a setup step. Examples: "connects a data source and views one report within 7 days"; "sends the first invoice within 14 days"; "saves 3 items within the first session". If no definition exists, propose one and mark it a candidate until `activation-metric-finder` checks it against retention.
2. **Measure the baseline on complete cohorts.** Activation rate = activated accounts ÷ accounts that signed up in the cohort, counting only cohorts old enough to have had the full window. A 7-day window means last week's sign-ups don't count yet. Record the median time to activation and the rate by segment.
3. **Map the path.** List every step from first login to activation, with who does it (the user, a teammate, an admin), whether it is required, and every wait (data sync, approval, email). Note where the user leaves the product (to find an API key, to ask IT). Count steps and minutes.
4. **Sort each step into three groups.** Needed for value now; needed later; not needed. Move "later" steps (profile, notifications, billing, invites unless value is collaborative) after activation. Remove "not needed". Make "needed now" faster:
   - **Defaults and templates** so the user edits instead of creating from blank.
   - **Sample data** so the product shows value while real data syncs.
   - **Import or connect** instead of manual entry.
   - **Do it for them**: a human or automatic setup for high-value accounts.
   - **Hand off blockers**: let the user invite the admin to do the one step that needs admin rights, and save their progress.
5. **Fix the first screen after login.** One clear next action that leads toward value. Empty states that say what goes there, show an example and offer the first action. A checklist only if setup really has several steps: 3–5 items, ordered by value, the first already done for them, dismissible. Product tours at most a few steps, skippable, never blocking. A welcome question only if the answer changes what the user sees next.
6. **Catch users who stall.** Define a stall per step (signed up but no data connected after 24 hours, for example). For each stall, one trigger: an email or in-app message about that exact missing step, a resume link that returns to it, and for high-value accounts a person who offers help. Hand the email copy to `onboarding-emails`.
7. **Score and decide.** Score each change on impact, confidence and effort (1–5, effort 5 = least work) and multiply. Ship removals of steps nobody needs and fixes to broken states. Test changes to the path itself (a new first screen, a required step made optional, a setup wizard) if enough people sign up: onboarding tests often run on hundreds, not thousands, of users, so check the sample with `ab-test-designer`. Otherwise ship to new cohorts and compare cohorts before and after, labelled as not controlled.
8. **Set the measures.** Primary: activation rate within the window, by weekly cohort. Secondary: median time to activation, step conversion. Guardrails: retention in a later week (for example week 4) and support contacts per new account. An onboarding change that lifts activation but not retention moved the counting, not the customer.

## Output

```markdown
## Onboarding and activation review: <product>, <date>
Activation: "<X within N days>" (<confirmed / candidate>). Baseline: <rate> of <cohorts>, median <time>. Data: <source, window> or "not measured yet".

### Path to value today
| # | Step | Who | Required? | Wait | Group (now / later / not needed) | Drop-off |

### Proposed path
<numbered steps, with steps and minutes compared with today>

### Fixes
| # | Change | Evidence | I | C | E | Score | Ship, test or cohort compare |

### Stall triggers
| Stall (step, time) | Message and channel | Owner |

### Measurement
Primary: <metric>. Guardrails: <retention week, support contacts>. Read on: <date>.
```

## Quality checks

- The activation event is countable and has a window; "understands the product" is not an event.
- The baseline uses only cohorts that had the full window.
- Every step in the map comes from the user's screens or recording.
- Each "later" step has a new place in the journey, not just "removed from onboarding".
- Every test or change has a retention guardrail.
- Segments with different paths (admins versus members, small versus large accounts) are treated separately when their numbers differ.

## Common mistakes

- **Counting checklist completion as activation.** Users tick boxes without getting value; measure the value event.
- **Adding before removing.** A tour on top of a long path makes the path longer. Remove steps first.
- **Asking setup questions before showing anything.** Ask only what changes the next screen.
- **Reading immature cohorts.** Counting yesterday's sign-ups as "not activated" makes every recent change look bad.
- **Confusing correlation with cause.** Users who invite teammates retain better, but forcing invites may not help; test it.
- **One path for everyone.** An admin setting up a team and a member invited to it need different first screens.

## Related skills

- `activation-metric-finder`: find and check the action that predicts retention.
- `signup-flow-cro`: the steps before the first login.
- `onboarding-emails`: emails tied to each activation step and stall.
- `ux-microcopy`: empty states, tooltips and checklist copy.
- `ab-test-designer`: sample size for onboarding tests with small cohorts.
- `trial-to-paid-emails`: the conversion moment after activation.
