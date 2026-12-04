---
name: sow-and-scoping
description: "Writes the statement of work for an agency engagement: objectives, each deliverable with quantity, format, acceptance criteria and due date, the timeline and milestones, roles and approval times on both sides, assumptions, exclusions, a change-request process, the pricing model with payment terms, and the reporting and review cadence, so both sides know what is and isn't included before work starts. Covers retainer, fixed-price project, hourly, hybrid and performance pricing and their trade-offs, with an effort check on the price. Use when someone asks to write an SOW or statement of work, scope a project, define deliverables, price a retainer, stop scope creep, write a change request, or turn an accepted proposal into a contract-ready scope. Not legal advice."
license: MIT
compatibility: "Any AI agent. Needs what was agreed (the accepted proposal or notes) and the agency's rates. A lawyer should review the legal terms, which usually sit in a master services agreement."
metadata:
  title: "SOW and scoping"
  category: "Agency operations"
  requires: "none"
  data-needed: "None"
  slate-tools: "create_artifact, update_artifact (Slate MCP); Artifacts and Agency in the Slate app"
  homepage: "https://slatehq.com/skills/sow-and-scoping"
  author: "Slate"
  version: "1.0.0"
---

# SOW and scoping

Turns "we agreed to work together" into a statement of work that prevents the three most common agency disputes: what counts as done, who waits for whom, and whether a new request costs extra. Each deliverable gets a quantity, a format and an acceptance rule; each assumption gets a consequence when it fails; every change goes through one written process. Generic templates list services and a monthly fee; this skill checks the price against the effort it buys and makes the exclusions as explicit as the inclusions.

## When to use

- "Write the SOW for <client>", "scope this project", "what's in and out", "price this retainer", "they keep adding requests", "write a change request", "turn the proposal into a statement of work".
- After a proposal is accepted, before kickoff; at renewal, when the scope changes; mid-engagement, when scope creep needs a reset.
- Not for the persuasive proposal before the yes: use `agency-proposal`.
- Not for the first two weeks after signature: use `client-onboarding`.

## What you need

Required:
- **What was agreed**: the accepted proposal, or notes and emails that say what the client said yes to.
- **Services, start date and term.**
- **Price or rate card**, and the agency's target effective hourly rate.

Ask for, or assume and state:
- **Master agreement**: if one exists, the SOW sits under it and doesn't repeat its legal terms (liability, IP, confidentiality, governing law). If none exists, flag that one is needed and leave legal terms to counsel.
- **Client roles**: day-to-day contact, approver, decision maker.
- **Approval time**: default five working days.
- **Revision rounds**: default two per deliverable.
- **Currency, invoicing and payment terms**: default monthly in advance for retainers, net 15 or 30.

## Data and tools

- **In Slate:** Artifacts keeps the SOW draft and its versions. Once signed, the client's record in Agency holds the engagement model (retainer, project or hourly), the retainer or project value, contract start and renewal dates, auto-renewal and the notice period, so renewal alerts and client health use the same dates as the contract (app only).
- **With the Slate MCP server:** `create_artifact` to save the draft and `update_artifact` for new versions. The client's contract fields in Agency aren't available through MCP; enter them in the Slate app.
- **Without Slate:** the agency's document template and its project tool's time records for effort estimates.

## Procedure

1. **List what was agreed.** Pull every commitment from the proposal and the emails after it. Anything discussed but not agreed goes to an "Open points" list for the client to confirm; it doesn't enter the SOW by default.
2. **Write the objectives.** Two to four, each with the measure. State that the agency commits to deliverables, effort and timelines; outcomes outside its control (rankings, AI mentions, traffic, revenue) are goals, not obligations, unless a performance fee defines them exactly.
3. **Define each deliverable.** One row each: ID, name, quantity per period, format, acceptance criteria (what "done" means, checkable by someone else), revision rounds, due date or cadence, and what the agency needs from the client first. Example acceptance rule: "article of 1,500–2,500 words matching the approved brief, delivered as a Google Doc; accepted after two revision rounds or five working days without feedback".
4. **Check the effort.** Estimate hours per deliverable from past work. Add 10–20% for account management, meetings and reporting. Divide the price by total hours: if the effective rate is below the agency's floor, cut scope or raise the price now, not at renewal.
5. **Set the timeline.** Milestones with dates, and the rule that the timeline moves day for day when a client dependency is late.
6. **Name the roles.** Who on each side does, approves and is informed for each deliverable type. One client approver per deliverable; more approvers add revision rounds.
7. **Write the assumptions.** Each with its consequence: "Client provides CMS access by <date>; later access moves the first milestone by the same number of days." Typical: access dates, approval time, number of stakeholders, client-supplied content or subject-matter time, the platforms in scope, the markets and languages.
8. **Write the exclusions.** As explicit as the deliverables: ad spend, third-party tool licences, development beyond a set number of hours, translation, design and photography, legal review of claims, crisis communications, work for other brands or markets, extra reports or meetings beyond the cadence.
9. **Set the change-request process.** Who can request (named people), in writing, the agency's impact estimate (hours, cost, dates) within a set number of working days, written approval before work starts, and a log. Optionally a small monthly flex allowance (for example four hours) for minor requests, logged and not rolled over. Form and rules: `references/pricing-models.md`.
10. **Choose the pricing model and terms.** Use the trade-offs in `references/pricing-models.md`. Write the payment schedule, the rate for out-of-scope work, expenses, late payment and, for retainers, whether unused hours roll over (default: no, or at most one month).
11. **Add cadence, term and acceptance.** Reporting (monthly report, quarterly review), the term, renewal and notice period (matching the master agreement), and deemed acceptance after a set number of working days without feedback.
12. **Review.** Every deliverable measurable, every assumption with a consequence, every exclusion explicit, numbers adding up. Mark the document "not legal advice; legal terms per the master agreement".

## Output

```markdown
# Statement of work: <engagement> for <client>
Under master agreement dated <date> (or: master agreement to be agreed).
Version <n>, <date>. Term: <start> to <end>. Notice: <days>.

## 1. Objectives
| Objective | Measure | Baseline | Goal |

## 2. Deliverables
| ID | Deliverable | Quantity / period | Format | Acceptance criteria | Revisions | Due / cadence | Needs from client |

## 3. Timeline and milestones
## 4. Roles and approvals
| Activity | Agency | Client approver | Approval time |
## 5. Assumptions (and what happens if one fails)
## 6. Exclusions
## 7. Change requests
## 8. Fees and payment
Model: <retainer / project / hourly / hybrid>. Fee: <amount, currency>. Schedule. Out-of-scope rate. Expenses. Unused hours.
## 9. Reporting and reviews
## 10. Acceptance
## Open points to confirm
```

## Quality checks

- Every deliverable has a quantity, a format, an acceptance rule and a date or cadence.
- Every assumption states what happens when it doesn't hold.
- Exclusions name the requests most likely to come up for this client.
- The effective hourly rate was computed and is at or above the agency's floor.
- The change-request process names who can request and who approves.
- Fees, schedule and term match the accepted proposal and the master agreement.
- Nothing in the SOW promises an outcome the agency doesn't control, unless a performance fee defines it.

## Common mistakes

- **"Ongoing SEO support."** An unmeasurable deliverable can't be accepted or limited. Name the quantity and the format.
- **Assumptions without consequences.** "Client will provide access" is a wish; "late access moves the timeline day for day" is a term.
- **No change process.** Every small favour becomes the new baseline, and the retainer quietly doubles in effort.
- **Pricing that ignores effort.** A retainer priced by competitor benchmark rather than hours loses money from month one.
- **Performance fees on rankings or AI mentions alone.** They are volatile and outside the agency's control; tie any performance fee to a conversion the client measures, on top of a base fee.
- **Repeating legal terms.** Conflicting clauses in the SOW and the master agreement create disputes; reference the master agreement instead.

## Related skills

- `agency-proposal`: the proposal this SOW turns into commitments.
- `client-onboarding`: kickoff, access, baselines and the 30-60-90 plan once signed.
- `client-monthly-report`: reporting against the objectives set here.
- `pricing-strategy`: when the agency needs to rethink its packages and rate card.
