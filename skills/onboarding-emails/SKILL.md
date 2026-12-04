---
name: onboarding-emails
description: "Designs and writes the welcome and activation emails for new users, tied to product milestones instead of a calendar: the activation definition, the steps on the way to it, a 'stuck' email and a 'done' email for each step, separate tracks for admins and invited teammates, and every email with its trigger, exit, subject-and-preview pairs, copy, plain-text version and the step it should move. Use when someone asks for onboarding emails, a welcome sequence for new signups, activation emails, emails to get users to the aha moment, or why new users sign up and never come back."
license: MIT
compatibility: "Any AI agent. Needs the product's signup flow and setup steps (from the user or the help docs) and, for timing and measurement, signup and milestone dates per user from product analytics or the database."
metadata:
  title: "Onboarding emails"
  category: "Email and lifecycle"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_pages, create_artifact (Slate MCP); Brand Kit, Web research, Pages and site analytics, HubSpot sync and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/onboarding-emails"
  author: "Slate"
  version: "1.0.0"
---

# Onboarding emails

Writes the emails that get a new user from signup to the first moment the product proves itself, and then to doing it again. Every email is fired by what the user did or didn't do in the product, so someone who finished setup in ten minutes never gets "need help getting set up?" the next day. The result is a milestone map plus build-ready emails: trigger, conditions, exit, subject-and-preview pairs, copy with a plain-text version, and the step each email is judged on. Generic prompts write a seven-day calendar of feature tours that ignores what the user has already done. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write our onboarding emails", "welcome sequence for new signups", "activation emails", "users sign up and never come back", "emails to get people to the aha moment", "onboarding for invited teammates".
- Self-serve SaaS, apps, marketplaces and B2B products with a setup step. Works for freemium and trials.
- Not for the in-product experience itself (checklists, empty states, tours): use `onboarding-activation-cro` or `ux-microcopy`.
- Not for the conversion emails near the end of a trial: `trial-to-paid-emails`.
- Not for leads who haven't signed up: `email-sequence`. Not for users who went quiet after onboarding: `win-back-campaign`.

## What you need

Required:
- **The product and its setup steps**, in the order a new user meets them (create account, connect data, import, invite, first project…). A walkthrough, help docs or screenshots work.
- **The activation event**: the action that best predicts a user sticks around (for example "shared a first report within 7 days of signup"). If nobody knows, use the first action where the product delivers its main result, mark it as a guess, and suggest `activation-metric-finder`.

Ask for, or assume and state:
- **Events the email platform can see**: which product events and user properties reach it (from Segment, the app, a CRM). Every trigger must be an event that exists. Missing events go on a tracking request list.
- **Who signs up**: roles, company sizes, the question asked at signup (role, goal, use case). Default: one track, with variants by signup answer if one is collected.
- **Admins and invited users**: whether teammates join by invitation. They need their own short track.
- **Human help**: whether a person can follow up with high-value signups (by company size or fit). Default: one plain-text note from a named person for those accounts.
- **Funnel numbers**: share of signups reaching each step, and when. Without them, timings are starting points, labelled as such.
- **In-app guidance already running**, so email complements it instead of repeating it.
- **Where users are**, for consent and footer rules.

## Data and tools

- **In Slate:** Brand Kit gives voice, audience, products and CTAs. Web research reads the help docs, setup guides and signup pages, so each email links to a page that exists and describes the steps correctly. Pages and site analytics shows GA4 key events (such as sign-ups) by channel, useful if the product sends milestone events to GA4. HubSpot sync shows whether a signup belongs to a known account, with its lifecycle stage, owner and open deals, so those signups can be routed to a person. Artifacts holds the plan for review.
- **With the Slate MCP server:** `get_brand_context` for voice, audience and CTA; `web_research` with `action: "scrape"` for help docs and setup pages, or `action: "sitemap"` to find them; `query_pages` with `view: "list"` and `filters.key_events` for pages that drive sign-ups; `create_artifact` for the plan. HubSpot data isn't available through MCP yet; use the Slate app or a CRM export.
- **Without Slate:** product milestone dates per user from the product analytics tool (Mixpanel, Amplitude, PostHog, GA4) or a database query; help docs read with web fetch; the voice pasted.

Product usage events themselves live in the product's analytics or database in every case; Slate doesn't hold them.

## Procedure

1. **Map the path to activation.** List 3–5 milestones from signup to activation, then one habit milestone after it (second use within 7 days, or a teammate active). For each: the event name, the share of users who reach it and the median time to reach it, when known. Write the map before any email.
2. **Find the biggest drop.** The milestone that loses the most users gets the most attention. If, for example, 70% connect data but only 25% reach first value, most emails belong after the connection step, not in the welcome.
3. **Write two triggers per milestone.**
   - **Stuck**: reached the previous milestone, hasn't reached this one after a wait. First-session steps: wait about 24 hours. Later steps: 2–4 days. Use the median time to the step (when known) plus a margin, so fast users are never nudged.
   - **Done**: reached the milestone. Only for milestones that matter to the user; a one-line confirmation plus the next step, or nothing if the product already says it.
   Use `references/trigger-library.md` for common triggers and the email that answers each.
4. **Split the tracks.** Admin or account owner: setup, data, inviting the team. Invited user: what the team uses the product for, their first action, who invited them. Variants by signup answer (role, goal) only where the first step really differs.
5. **Set the rules.**
   - Welcome email within minutes of verification: one first step, how long it takes, a deep link straight to it.
   - At most one onboarding email a day and about six in the first 14 days per person. A user acting in the product right now gets nothing; hold emails until they have been away a few hours.
   - **Exit to the next stage**: activated users leave the stuck emails and enter the habit track; users inactive for 14 days in their first month move to `win-back-campaign`; upgrades move to paid onboarding.
   - Account emails (verification, password reset, invitations, security, billing) are separate, always sent and contain no promotion. Onboarding tips carry an unsubscribe from tips that leaves account emails untouched.
6. **Write each email.**
   - **One step per email**: what to do, how long it takes, where (a deep link to the exact screen, not the dashboard), and what the user gets when it's done.
   - **Subject**: the step or the result, in plain words ("Connect your first data source (2 minutes)"). Two subject-and-preview pairs per email. No fake "Re:", no false urgency.
   - **Body**: 50–150 words. A screenshot or short GIF only if the screen is confusing, always with alt text and the step written out in words.
   - **Stuck emails name the likely blocker**: the error, the missing permission, the file format. A reply-to that reaches support, and a line saying replies are read.
   - **The human note** for high-value accounts: plain text, from a named person, one question ("What are you hoping to get done first?"), no link except a calendar link if offered.
   - **Plain-text version** for every email, links written out.
   - **Footer**: company name and postal address, why they're receiving it, an unsubscribe from onboarding tips.
7. **List missing events.** Any trigger without a matching event goes on a tracking request ("needs event `data_source_connected` with `user_id` and timestamp sent to the email platform"), marked "proposed: confirm with engineering".
8. **Plan measurement.** Primary: activation rate within the activation window, by weekly signup cohort. Per email: the share of recipients who complete the email's step within 48 hours, compared with a 10% holdout that gets no onboarding emails (once signups pass a few hundred a week). Guardrails: unsubscribes and support tickets per email. Not opens.

## Output

```markdown
## Onboarding emails: <product>
Activation: <event, window> (<measured or guessed>) | Biggest drop: <milestone, rate>

### Milestone map
| # | Milestone | Event | Reached by | Median time | Stuck trigger | Done email |

### Track: <admin / invited user / role variant>
### Email <n>: <stuck or done>, <milestone>
Trigger: <event + wait> | Only if: <...> | Exit if: <...> | Hold if active in the last <hours>
Subject A / preview A: "<...>" / "<...>"
Subject B / preview B: "<...>" / "<...>"
Body: <copy> | Deep link: <URL>
Plain text: <copy>
Judged on: <step completion within 48 hours vs holdout>

### Rules: frequency, exits, account emails kept separate
### Tracking requests (proposed)
### Measurement plan
```

## Quality checks

- Every email is triggered by an event or the absence of one, never by the calendar alone.
- No user can get a "stuck" email for a step they've completed: each email re-checks the milestone at send time.
- Admin and invited-user tracks don't overlap; invited users don't get "set up your account" emails.
- Every deep link opens the screen the email describes, and the steps match the current product (checked against help docs or screenshots).
- Account emails are separate and promotion-free; tip emails have a working unsubscribe.
- Each email has two subject-and-preview pairs and a plain-text version.
- Timings are labelled measured or starting point; missing events are listed.

## Common mistakes

- **A feature tour by day number.** Day 3 "Did you know about reports?" to someone who hasn't connected data. Trigger on the step they're stuck on.
- **Emailing people who are in the product right now.** Hold sends while the user is active.
- **Celebrating every click.** "Done" emails for minor steps train people to ignore the important ones.
- **Linking to the dashboard.** Link to the exact screen for the step.
- **Treating invited users as new customers.** They didn't choose the product; tell them why their team did.
- **Measuring on opens.** Judge each email by whether recipients completed its step, against a holdout.
- **Upgrade pitches in week one** for users who haven't reached first value. Value first; the upgrade belongs to `trial-to-paid-emails`.

## Related skills

- `activation-metric-finder`: find the activation event before building around a guess.
- `onboarding-activation-cro`: fix the in-product steps the emails point to.
- `trial-to-paid-emails`: the emails that follow activation in a trial.
- `win-back-campaign`: users who went quiet after signing up.
- `lifecycle-map`: how onboarding fits with nurture, trial and customer emails.
- `ux-microcopy`: empty states and in-app prompts that match these emails.
