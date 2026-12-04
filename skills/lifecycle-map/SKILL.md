---
name: lifecycle-map
description: "Maps the whole customer life on one page: stages from first visit to loyal customer, former customer and return, each with an entry rule written in data the team actually has, the goal that moves people to the next stage, the triggers inside it, the messages by channel and owner, and the metric that shows it working; then inventories every live email flow against the map, sets which flow wins when two overlap, and ranks the gaps. Use when someone asks for a lifecycle map, customer journey for email, lifecycle stages and triggers, a lifecycle marketing plan, which emails we're missing, an audit of all our automated emails, or how onboarding, nurture, trial and win-back fit together."
license: MIT
compatibility: "Any AI agent. Works from a description of the business and its funnel; much better with a CRM export of lifecycle stages, the email platform's list of live flows and funnel counts from product analytics or billing."
metadata:
  title: "Lifecycle map"
  category: "Email and lifecycle"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, query_pages, create_artifact (Slate MCP); Brand Kit, HubSpot sync, Pages and site analytics and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/lifecycle-map"
  author: "Slate"
  version: "1.0.0"
---

# Lifecycle map

Puts every stage of the customer's life, every trigger and every automated message on one page, so the team can see where people get stuck, where two flows email the same person on the same day, and where nobody says anything at all. Each stage is defined by a rule the CRM, product or billing system can actually evaluate, has one goal (the move to the next stage) and one owner, and is judged by how many people make that move and how fast. The map ends in a ranked list of gaps with the skill that fills each. Generic prompts draw a funnel of marketing words with no data behind the stages and no rule for overlapping flows. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Map our customer lifecycle", "lifecycle stages and triggers", "what emails are we missing", "audit all our automated emails", "how do onboarding, nurture and win-back fit together", "people get three emails from us on the same day".
- Before building a new flow, after switching email platform or CRM, or once a year as a check.
- Not for writing the emails in one flow: use `email-sequence`, `onboarding-emails`, `trial-to-paid-emails`, `win-back-campaign` or `churn-prevention-flow`.
- Not for the buyer's research journey and content per stage: `buyer-journey-map`.
- Not for finding the activation event: `activation-metric-finder`.

## What you need

Required:
- **The business model**: self-serve (free plan or trial), sales-led, or both; B2B or B2C; subscription, one-off or repeat purchase.
- **The conversion events that exist**: signup, activation, first payment, renewal, cancellation, and how each is recorded (CRM field, product event, billing status).

Ask for, or assume and state:
- **CRM lifecycle stages** and counts per stage (a CRM export or report). Default: the standard stages in `references/stage-templates.md`, marked "proposed".
- **Live flows**: every automated email, in-app message and sales sequence, with its trigger and audience (from the email platform, CRM workflows and the product team).
- **Funnel numbers**: people per stage per month and conversion between stages.
- **Owners**: who runs each stage today (marketing, product, sales, customer success).
- **Channels available**: email, in-app, push, SMS (with consent), sales or CS outreach, ads audiences.

## Data and tools

- **In Slate:** HubSpot sync gives contacts with their current lifecycle stage, original and latest source and created date, companies, and deals with stage history, so the agent can count people per lifecycle stage today and deal movement between pipeline stages. Pages and site analytics shows GA4 key events (sign-ups, demo requests, purchases) by channel for the top of the map. Brand Kit gives the ideal customer profile and products. Artifacts holds the map.
- **With the Slate MCP server:** `get_brand_context` for audience and products; `query_pages` with `view: "list"`, `filters.key_events` and `filters.channel_group` for key events by channel on the site; `create_artifact` for the map. HubSpot data isn't available through MCP yet; use the Slate app or a CRM export.
- **Without Slate:** a CRM export with lifecycle stage and stage dates, the email platform's list of active flows, product analytics funnel counts, and billing counts (paying, cancelled, failed payment).

## Procedure

1. **Pick the stage template** for the model (`references/stage-templates.md`) and adapt it. Typical self-serve B2B: visitor → subscriber → lead → trial or free user → activated → paying customer → expanding → at risk → former customer → returned. Sales-led adds marketing-qualified, sales-qualified and opportunity. Keep 8–12 stages; more is a sign two stages share one goal.
2. **Write the entry rule for each stage in data.** "Activated: `report_shared` event within 14 days of signup" is a rule; "engaged user" is not. If no field or event can express a stage, mark it "needs data" and add a tracking request. CRM lifecycle fields often only move forward, so "at risk" and "former customer" usually need their own property.
3. **Write the goal and the exit** for each stage: the event that moves a person on, and the events that move them sideways (unsubscribed, disqualified, cancelled).
4. **List triggers inside each stage**: behaviour (did or didn't do X), time (N days without Y), value (plan, seats), dates (renewal in 60 days), and manual (a CSM flags risk).
5. **Assign messages by channel and owner.** Email reaches people away from the product; in-app reaches them in a session; a person handles accounts above a value line. One primary flow per stage; write its job in a line.
6. **Inventory what is live.** For every existing flow: name, trigger, audience, number of emails, people entering per month, last edit date, and the stage it serves. Flag: flows nobody owns, flows with no entries in 90 days, flows that never exit people who reach the goal, two flows that can hit the same person in the same week, and stages with no message at all.
7. **Set the traffic rules.** Precedence when a person qualifies for several flows, from highest: account and security emails; billing and failed-payment emails; onboarding and trial; sales sequences; nurture; newsletter; promotions. A person is in at most one flow of the onboarding, trial, nurture or win-back kind at a time. One weekly cap across all marketing email (a starting point: about three), with account and billing emails outside the cap. Suppressions every flow respects: unsubscribed, bounced, complained, open deal with sales, open support escalation.
8. **Rank the gaps.** For each missing or broken flow: people in the stage per month × the gap between its conversion and a reasonable target × value per conversion. Name the skill that builds it. A broken live flow (wrong people, no exit) ranks above a missing one of similar size.
9. **Plan measurement.** For each stage: people in the stage, conversion to the next stage, and median time in stage, by monthly cohort. Review the map quarterly.

## Output

```markdown
## Lifecycle map: <company>, <date>
Model: <self-serve / sales-led / both>, <B2B/B2C> | Data sources: <CRM, product, billing; dates pulled>

| Stage | Entry rule (data) | Goal / exit | Triggers inside | Messages (channel, owner) | Live flow | Metric now |

### Live flows inventory
| Flow | Trigger | Stage | Entries/month | Exit on goal? | Overlaps with | Status (keep / fix / retire) |

### Traffic rules
Precedence | One-flow rule | Weekly cap | Suppressions

### Gaps, ranked
| # | Gap | Stage | People/month | Why it matters | Build with |

### Tracking requests (proposed)
```

A diagram is optional; the table is the source of truth.

## Quality checks

- Every stage has an entry rule a system can evaluate, or is marked "needs data".
- Every stage has one goal, one owner and one metric.
- Every live flow appears in the inventory with its stage and exit behaviour.
- The traffic rules say which flow wins, the weekly cap, and the shared suppressions.
- Account and billing emails are outside the marketing cap and carry no promotion.
- Counts and conversion rates name their source and date; estimates are labelled.
- Each gap names the skill or team that closes it.

## Common mistakes

- **Stages that are feelings.** "Engaged" or "loyal" with no data rule can't trigger anything.
- **Mapping only acquisition.** Most money sits after the first payment: adoption, expansion, renewal, save, return.
- **No overlap rule.** A new user can be in onboarding, a webinar nurture and the newsletter at once and get three emails in a day.
- **Forcing everything into the CRM's lifecycle field.** It usually only moves forward; use separate properties for risk and churn.
- **Keeping flows nobody owns.** Old flows with stale offers and broken links keep sending for years. Retire or fix them.
- **Email for everything.** Some stages need a person or an in-app message, not another email.

## Related skills

- `email-sequence`, `onboarding-emails`, `trial-to-paid-emails`, `win-back-campaign`, `churn-prevention-flow`: build the flows the gaps call for.
- `buyer-journey-map`: the buyer's questions and content before they become a lead.
- `activation-metric-finder`: define the activated stage with data.
- `tracking-plan`: add the events the map marks "needs data".
- `email-performance-report`: see how the live flows perform against pipeline.
