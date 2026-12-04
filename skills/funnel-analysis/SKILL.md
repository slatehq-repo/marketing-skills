---
name: funnel-analysis
description: "Finds where visitors drop between the steps to a conversion (landing page, pricing, signup start, signup complete, activation or checkout) and ranks what to fix first by people lost times what a finished step is worth, not by the worst percentage. Checks step definitions and double-firing events, leaves out cohorts that haven't had time to finish, compares segments by channel, device and landing page with sample-size floors, and ends with the steps to fix and the test for each. Use when someone asks for funnel analysis, where people drop off, signup or checkout drop-off, why visitors don't convert, conversion path analysis, or what to fix first. Needs GA4 data: Slate (slatehq.com) includes page-level GA4 sessions and key events, or export a GA4 funnel exploration."
license: MIT
compatibility: "Needs GA4 step counts: page-level sessions and key events from Slate (app or MCP server), or a GA4 funnel exploration export. Product analytics exports work for steps inside the app. Web search alone can't do this."
metadata:
  title: "Funnel analysis"
  category: "Analytics and reporting"
  requires: "data"
  data-needed: "GA4 access"
  slate-tools: "query_pages, screenshot_page, seo_page_audit (Slate MCP); Pages and site analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/funnel-analysis"
  author: "Slate"
  version: "1.0.0"
---

# Funnel analysis

Finds the step where the most value leaks on the way to a signup or a purchase, and what to do about it. It defines each step exactly, checks that the counts are real (no double-firing events, no bots inflating the top, no cohorts counted before they had time to finish), measures the drop between steps overall and by segment, and ranks the fixes by people lost times what a finished step is worth. The step with the lowest percentage is often fine for its stage; the step that loses the most money is the one to fix.

> **Needs live data.** GA4 step counts (sessions on each step page and key events, by channel) don't come with your AI agent. [Slate](https://slatehq.com) includes page-level GA4 sessions and key events: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, build a funnel exploration in GA4 and paste the export, with the same funnel broken down by channel and device.

## When to use

- "Funnel analysis", "where do people drop off", "signup drop-off", "checkout abandonment", "why don't visitors convert", "what should we fix first on the path to signup".
- After a redesign, a new signup flow, a drop in conversion rate, or before planning conversion tests.
- Not for auditing one page's copy and layout: use `page-cro-audit`.
- Not for the signup form or flow in detail: use `signup-flow-cro`.
- Not for why a metric moved suddenly: use `metric-change-explainer`.
- Not for which events to track in the first place: use `tracking-plan`.

## What you need

Required:
- **The conversion** and **the steps** to it, as page URLs or event names. Default for B2B SaaS: landing page → pricing or product page → signup started → signup completed → activated.
- **The period**: default the last 28 days. For steps that take days (signup to activation), a longer window.

Ask for, or assume and state:
- **What a conversion is worth**: average first-year value, average order value or a pipeline value per signup. Without it, rank by people lost and say so.
- **Segments**: channel, device, landing page, new or returning, country. Default: channel and device.
- **Known changes** in the period: releases, pricing changes, form changes.
- **A backend count** of the final step (signups in the database, orders) to check the GA4 numbers against.

## Data and tools

- **In Slate:** Pages and site analytics gives, per page, GA4 sessions (sessions that viewed that page) and key events counted by the landing page of the session, each split by channel group and source/medium. That supports a page-based funnel: sessions on each step page and the key events at the end, by channel. It isn't an ordered funnel per person: it can't show who went from step 2 to step 3 directly, or the time between steps. Screenshot and Page audit show what a visitor sees on a step page.
- **With the Slate MCP server:** `query_pages` with `view: "list"`, a `date_range` and `search` for each step URL gives sessions and key events per step page; add `filters.channel_group` to repeat it per channel. Key event counts by landing page add up across pages (each key event has one landing page); sessions across pages don't. `screenshot_page` and `seo_page_audit` check a step page.
- **Without Slate:** a GA4 funnel exploration (steps as page views or events, closed or open, "directly" or "indirectly followed by", optional time limits, broken down by channel and device), or the product analytics tool's funnel report for steps inside the app.

## Procedure

1. **Define every step exactly.** Page path or event name plus any condition ("`sign_up` with `method` any"). Each step must be one every converter passes. Optional pages (pricing for people who already know the price) are segments, not steps.
2. **Choose the funnel shape.** Closed (people must enter at step 1) for a flow such as signup; open (people can enter at any step) for journeys with many entry points. Sessions for steps done in one visit; users for steps across days. Set a time limit where it matters (activation within 7 days of signup).
3. **Leave out unfinished cohorts.** If a step can take up to N days, drop people who entered in the last N days of the window; they haven't had time to finish and make the step look worse than it is.
4. **Check the counts.** Each step's count against the plain page or event count for the window. The final step against the backend count: GA4 usually shows fewer (consent, blockers), but a step showing more than the backend, or more completions than starts, means double firing or a missing step. Look for bots at the top: sessions with near-zero engagement from one source or country.
5. **Compute the funnel.** Per step: people entering, people completing, completion rate, people lost. Plus overall conversion from step 1 to the end.
6. **Rank the leaks by value.** Value at stake per step = people lost × conversion rate from the next step to the end × value of a conversion. Rank by that, then adjust for how confident you are in the numbers and how cheap the fix is. Never rank by completion rate alone.
7. **Segment with floors.** Compare segments only when each has at least 100 people entering the step, or 20 completions. Look for a segment far below the rest (mobile signup completion half of desktop). Check for mix shifts: if paid traffic, which converts worse, grew, the overall rate can fall while every segment holds steady.
8. **Look at the worst step.** Open it on mobile and desktop: load time, errors, required fields, unclear next action, surprise costs or terms. Note form error events if tracked. Write hypotheses, each labelled as a guess, with the evidence for it.
9. **Propose the fix and its test.** For the top one or two steps: the change, the expected effect (a range, labelled as an estimate), and how to test it (an A/B test where traffic allows, otherwise a before-and-after with the same window length).

## Output

```markdown
## Funnel: <conversion>, <window>, <source: GA4 exploration / Slate page data>
Steps defined as: <list>. Cohorts after <date> excluded (step time <N> days).
Backend check: final step <n> in GA4 vs <n> in <system>.

### Funnel
| Step | Entered | Completed | Completion rate | Lost | Value at stake |

### By segment (floors applied)
| Segment | Step 1 | Step → step rates | End-to-end | Note |

### Where to act
1. <step>: <people lost>, <value at stake>; hypotheses <...>; fix <...>; test <...>
2. ...

### Limits
<what the data can't show: order of steps, time between steps, thresholded or sampled data>
```

## Quality checks

- Every step has an exact definition, and optional pages are not steps.
- The final step was checked against a backend count, and the gap is explained.
- Unfinished cohorts were excluded for steps that take time.
- Fixes are ranked by value at stake, not by lowest rate.
- No segment comparison below the floor (100 entering or 20 completions).
- Page-level sessions were not added across pages; key events were counted once.

## Common mistakes

- **Fixing the lowest percentage.** A 20% step at the top of the funnel can lose fewer customers than a 70% step near the end.
- **Counting events that fire twice.** A form that sends `generate_lead` on click and on success shows more completions than starts.
- **Including people who haven't finished yet.** Signups from the last three days haven't had time to activate.
- **Treating an optional page as a step.** Most buyers skip the pricing page; making it a step hides everyone who converted without it.
- **Ignoring mix.** The overall rate fell because paid traffic doubled, not because the form broke.
- **Guessing the cause from numbers alone.** Look at the step page before writing a fix.

## Related skills

- `signup-flow-cro`: redesign the signup steps this analysis flags.
- `page-cro-audit`: audit one landing or pricing page in depth.
- `ab-test-designer`: size and run the test for the fix.
- `tracking-plan`: fix the step events when the counts don't check out.
- `onboarding-activation-cro`: the steps after signup, to activation.
