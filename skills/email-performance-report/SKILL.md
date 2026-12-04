---
name: email-performance-report
description: "Reports what email actually did for the business, campaign by campaign and flow by flow: deliveries, clicks, unsubscribes, bounces and complaints from the HubSpot email export, the site visits and key events those clicks produced in GA4, and the contacts, deals and pipeline that came from email in HubSpot, with each figure labelled by its attribution view (sourced or influenced), a diagnosis of what changed and why, and the three things to do next. Use when someone asks for an email performance report, how our emails are doing, which campaigns drive pipeline, email attribution, a monthly email report, or why email results dropped. Requires Slate (slatehq.com): HubSpot contacts, deals and pipeline synced into the Slate app, joined with your HubSpot email export and GA4."
license: MIT
compatibility: "Runs in the Slate app with HubSpot connected: contacts, companies, deals and pipeline sync there (not through the MCP server yet). Per-email sends, clicks, bounces and unsubscribes come from a HubSpot email analytics export; GA4 email traffic comes from Slate's site analytics."
metadata:
  title: "Email performance report"
  category: "Email and lifecycle"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "HubSpot sync, Pages and site analytics, Schedules and Signals and Artifacts in the Slate app; query_pages, create_artifact (Slate MCP) for the GA4 and report parts"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/email-performance-report"
  author: "Slate"
  version: "1.0.0"
---

# Email performance report

Answers the question email reports usually dodge: what did these emails do for pipeline? It lines up three layers for each campaign and flow: what the inbox did (deliveries, clicks, unsubscribes, complaints), what the site did (sessions and key events from email in GA4), and what the CRM did (contacts, deals and pipeline from email-sourced and email-touched contacts in HubSpot). Every pipeline figure says which attribution view it uses, opens are shown only as a weak signal, and the report ends with a diagnosis and three actions. Generic reports rank emails by open rate, which privacy features inflate, and stop at clicks.

> **Requires Slate.** This skill runs on HubSpot contacts, deals and pipeline synced into [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (HubSpot data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Email performance report", "how are our emails doing", "which campaigns drive pipeline", "email attribution", "monthly email report for the leadership meeting", "why did email results drop".
- Teams that send from HubSpot (or send elsewhere but keep contacts and deals in HubSpot).
- Not for fixing delivery problems: use `email-deliverability-audit`. Not for pipeline across every channel: `marketing-pipeline-report` or `attribution-analysis`.
- Not for proving what email adds against no email: `incrementality-test`.

## What you need

Required:
- **The period** (default: last full month, compared with the month before and the same month last year if available).
- **HubSpot connected in Slate**, so contacts, companies, deals and pipeline are synced.
- **The email analytics export from HubSpot** for the period: per email or campaign, sent, delivered, hard and soft bounces, unique clicks, unsubscribes, spam reports (opens if present). For pipeline beyond source fields, the recipient-level click export of the main campaigns.

Ask for, or assume and state:
- **Which pipeline and deal stages count** (new pipeline, closed-won). Default: all pipelines, deals created in the period.
- **Key events in GA4** that mean a lead (demo request, signup, form submit).
- **How email links are tagged**: the source/medium and campaign values the links carry. Check one real link.
- **Flows versus campaigns**: which automated flows to report separately from one-off sends.

## Data and tools

- **In Slate:** HubSpot sync holds contacts (lifecycle stage, original source and its first detail field, latest source, first and last page seen, created date), companies, deals (stage, amount, close date, stage history) and the pipeline summary, so the agent can count contacts and deals that came from email marketing. It doesn't hold HubSpot's per-email statistics (sends, clicks, bounces, unsubscribes): attach the email analytics export to the chat. Pages and site analytics gives GA4 sessions and key events for the email channel per landing page. Schedules and Signals rerun the report monthly and send a short alert only when something material changed. Artifacts holds the report to share.
- **With the Slate MCP server:** HubSpot data isn't available through MCP yet; use the Slate app for the CRM layer. `query_pages` with `view: "list"`, `date_range`, and `filters.channel_group: ["Email"]` (or `filters.source_medium`) gives the GA4 layer; `create_artifact` saves the report.
- **Without Slate:** HubSpot's email analytics export plus contacts and deals exports with source fields, joined in a spreadsheet, and GA4's channel report for email. It works once; repeating it every month is slow.

## Procedure

1. **Fix the scope.** Period, comparison periods, which pipelines count, which key events count, campaigns versus flows. Write it at the top of the report.
2. **Build the inbox layer from the export.** Per email and per flow: delivered (sent minus bounces), unique click rate on delivered, unsubscribe rate, spam report rate, hard bounce rate. Definitions and denominators: `references/metrics-and-joins.md`. Opens, if shown, go in a separate column labelled "inflated by privacy features; not used for ranking".
3. **Flag health before results.** Any send with spam reports at 0.1% or more, hard bounces at 2% or more, or unsubscribes above 0.5% is listed first, with the audience it went to. Repeated flags point to `email-deliverability-audit`.
4. **Build the site layer from GA4.** Sessions and key events from the email channel per landing page. A page that only one campaign links to stands in for that campaign; when campaigns share pages, take per-campaign numbers from GA4's own campaign report (by the links' campaign value) and say so. Note the gap: untagged links, and email clients that strip tags, show up as direct traffic.
5. **Build the CRM layer from HubSpot.**
   - **Sourced by email**: contacts created in the period whose original source is email marketing, their lifecycle stages, and deals created from those contacts' companies. Strict but small: most people receive email after they already exist in the CRM.
   - **Last touch by email**: contacts whose latest source is email marketing, and their deals created in the period.
   - **Influenced** (needs the recipient-level click export): deals created within 30 days after a contact at that company clicked a campaign. Label it influence, not cause.
   Report all three side by side; never add them together.
6. **Rank campaigns and flows** by key events per 1,000 delivered and by pipeline per 1,000 delivered (influenced view), not by opens or raw clicks. Flows and campaigns are ranked separately; flows nearly always look better because they reach people at the right moment.
7. **Diagnose what changed** against the comparison period, using the decision table in the reference: clicks down with bounces or complaints up points to delivery; clicks steady with key events down points to the landing page or offer; key events steady with fewer deals points to lead quality or sales follow-up; a drop at one mailbox provider in opens alone is usually measurement, not people.
8. **Write three actions**, each tied to a number in the report and an owner: for example "Pause the monthly promo to the 180-day segment (complaints 0.14%)", "Rebuild the webinar follow-up's last email (zero key events from 1,900 delivered)", "Tag the product newsletter's links; a third of its traffic shows as direct".
9. **Set up the repeat.** Offer a monthly schedule with a short alert when complaints, bounces or email pipeline move beyond the thresholds agreed with the user.

## Output

```markdown
## Email performance: <period> (vs <comparison>)
Sources: HubSpot email export (<file, date>), HubSpot sync (<date>), GA4 (<date range>)

### Headline
3 sentences: what email produced, what changed, what to do.

### Health flags
| Email or flow | Audience | Spam reports | Hard bounces | Unsubscribes | Flag |

### Campaigns
| Campaign | Delivered | Click rate | Unsub. rate | Email sessions | Key events | Key events per 1k delivered | Influenced pipeline |

### Flows
(same columns)

### Pipeline from email
| View | Contacts | Deals created | Pipeline amount | Closed-won |
| Sourced by email | | | | |
| Last touch by email | | | | |
| Influenced (30-day click window) | | | | |

### What changed and why
### Three actions (owner, metric to watch)
### Data notes (gaps, untagged links, label definitions)
```

## Quality checks

- Every number names its source (export file, sync date, GA4 range) and its denominator.
- Opens never decide a ranking, a winner or an action.
- Sourced, last-touch and influenced pipeline are shown separately and never summed.
- Health flags appear before performance rankings.
- Flows and one-off campaigns are ranked separately.
- Small sends (under about 500 delivered) are marked "too small to compare".
- Each action ties to a specific number and has an owner.
- Nothing is reported that the data doesn't contain; gaps are named in the data notes.

## Common mistakes

- **Ranking by open rate.** Apple Mail and some security tools fire opens automatically; a high open rate can mean nothing was read.
- **Adding attribution views together.** Sourced plus influenced double-counts the same deals.
- **Crediting email with every deal a subscriber touched.** Most B2B buyers are on the newsletter; influence is not cause. Use `incrementality-test` to prove lift.
- **Comparing flows with campaigns.** Triggered emails always win on rates; compare like with like.
- **Ignoring security-scanner clicks.** Clicks on every link within seconds of delivery are often scanners; exclude them where the platform marks them, and say so.
- **Reporting without a next step.** Every report ends with what to change.

## Related skills

- `email-deliverability-audit`: when the health flags keep firing.
- `marketing-pipeline-report`: pipeline across every channel, not only email.
- `attribution-analysis`: first and last touch for signups and deals from UTMs and the CRM.
- `incrementality-test`: a holdout to measure what email really adds.
- `utm-governance`: tagging rules so email traffic stops showing up as direct.
- `lifecycle-map`: the list of flows this report should cover.
