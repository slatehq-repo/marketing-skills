---
name: integrated-campaign-plan
description: "Plans one campaign across channels from a single idea: a goal in numbers with the baseline taken out, one primary audience, the core message with proof, the job of each channel (kept or dropped with a reason), a hero asset and everything cut from it with owners and dates, a calendar worked back from launch day, the budget split with a test plan, tracking and the read-out. Use when someone asks for a campaign plan, an integrated or multi-channel campaign, a campaign brief, a launch or seasonal push (Black Friday, end of quarter, an event), or how to split a campaign budget across channels."
license: MIT
compatibility: "Any AI agent. Works from the user's goal, budget, dates and past results; past campaign performance and list sizes make the economics and channel choices exact."
metadata:
  title: "Integrated campaign plan"
  category: "Marketing strategy and planning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_artifact, save_task, query_tasks, query_pages (Slate MCP); Brand Kit, Tasks, Artifacts, Pages and site analytics, Google Ads and HubSpot sync in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/integrated-campaign-plan"
  author: "Slate"
  version: "1.0.0"
---

# Integrated campaign plan

Plans a campaign the team can approve in one read and start producing the same day. One idea and one primary audience run through every channel; each channel has a single job or is dropped with a reason; one hero asset is made first and everything else is cut from it; the calendar runs backwards from the launch date; and every budget line traces to a target the campaign will be judged on. Generic plans list every channel and a content calendar; this one does the economics first, so an unrealistic goal is caught before money is spent. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience, products and voice.

## When to use

- "Plan a campaign for …", "multi-channel campaign", "integrated campaign", "campaign brief", "Black Friday plan", "end-of-quarter push", "campaign around our report / webinar / event", "how should we split 20k across channels for this".
- B2B (pipeline from a report, event or offer) and B2C (sales from a season, drop or offer).
- Not for a product launch with readiness and positioning work: use `launch-plan`.
- Not for the year's plan: use `marketing-plan`.
- Not for one channel's detailed build: use `linkedin-ads-plan`, `email-sequence` or `paid-social-test-plan`.
- Not for the creative concepts themselves: use `creative-brief`.

## What you need

Required:
- **What is promoted**: product, offer or asset, and its terms.
- **Goal**: metric, number and date (for example "120 demo requests by 30 June"). If the user has no number, offer 2–3 options built from their own history and budget, and let them pick.
- **Budget** (paid media, production, tools) and **key date** (launch, event, season).

Ask for, or assume and state:
- **Baseline**: what the same period usually produces without the campaign. Default: the average of the last two comparable periods.
- **Economics**: average deal or order value, margin or the most a result may cost.
- **Past results by channel**: cost per result, conversion rates, list sizes and engagement.
- **Team and production capacity**; approvals needed (legal, brand, partners).

## Data and tools

- **In Slate:** Brand Kit gives audience, products and differentiators, voice and calls to action. Pages and site analytics give the landing page's baseline traffic and key events. Google Ads gives past paid search results; HubSpot sync gives list and segment sizes and past campaign pipeline. Artifacts keeps the brief; Tasks turns the asset list into owned, dated tasks.
- **With the Slate MCP server:** `get_brand_context` for audience, messages and proof. `query_pages` with `view: "list"` and `search` for the landing page, or `view: "timeseries"` with its `page_id`, for baseline traffic and key events. `query_tasks` with `view: "list"` to see what the team already has due. `create_artifact` for the brief; `save_task` with `title`, `brief`, `dueAt` and `assignee` for each asset and milestone. Google Ads and CRM data aren't available through MCP; use the Slate app or exports.
- **Without Slate:** the user's past campaign reports, ad platform and email exports, the CRM for list sizes, and the team's project tool for tasks.

## Procedure

1. **Frame the job.** Product or offer, occasion, date, budget, goal. Ask everything missing in one message, product and goal first.
2. **Do the economics.** Subtract the baseline from the goal: the campaign is judged on the increment, not the total. Implied cost per result = budget ÷ incremental goal. Compare with past cost per result and with what a result is worth. If the expected case misses, show what more budget, more time, a smaller goal or an earlier-stage goal (for example qualified leads instead of deals) each buys, and let the user choose before planning further.
3. **Pick one primary audience.** Who, roughly how many are reachable, where they already pay attention, what they believe now and what must change. Add a secondary audience only if the same message works for it.
4. **Set the idea and the message.** The idea in one line: why this, why now. One core message, three supporting points, each with proof the company can show. Mark claims that need sign-off.
5. **Choose one action.** One primary call to action and one landing page per audience. Secondary actions only for people not ready for the first.
6. **Give each channel one job.** List every candidate: owned (email, site, social, community), earned (PR, partners, creators), paid (search, social, display, sponsorships) and sales (outbound, follow-up calls). Keep a channel only with a job (reach, engage, convert or follow up) and a reason tied to the audience. Drop the rest with one line each. A paid channel stays only if its budget can buy enough results to learn (as a default, spend that buys 30–50 of the event it optimises for over the test window); otherwise move it to a higher-funnel event, merge it or drop it.
7. **Make the hero asset first.** One substantial piece (a report, tool, webinar, video, event or offer page). Then the cut list: every derivative asset per channel with format, size or length, owner and due date. A designer or writer should be able to start from this list today.
8. **Work the calendar backwards.** From launch day (T): claims and brief signed off by T−6 weeks; hero asset done by T−3; landing page, tracking and paid set-up by T−2; QA and seeding by T−1; launch at T; sustain T to T+4 weeks; read-out at T+6. Shorten proportionally for fast campaigns. Write dependencies ("ads don't start before the landing page passes QA").
9. **Split the budget and plan tests.** Lines by channel and phase (pre-launch, launch week, sustain). Within the campaign, about 70% on channels that have worked before, 20% on promising ones, 10% on a test; hold 10–15% back and release it after the first 7–14 days to the leg beating its target. Each test changes one thing, with cells, budget per cell, the threshold to call it and an end date.
10. **Set tracking.** One UTM convention (`utm_campaign=<campaign-slug>`, source and medium per channel, content per asset), the conversion events, where results are read, and a read date per leg.
11. **List approvals and risks.** Who signs off what by when; what could slip (production, stock, partner dates) and the fallback.
12. **Write the brief** in the output format and, if wanted, create the tasks.

## Output

```markdown
## Campaign plan: <name>, <dates>
In short: <goal, idea, main channels, budget, first move>, 3–4 sentences.

### Goal and economics
Goal <metric, number, date>. Baseline <n> → incremental target <n>.
Implied cost per result <amount> vs past <amount> vs allowable <amount>. Verdict: <realistic / stretch / renegotiate>.

### Audience, idea, message
Primary audience. Idea (one line). Core message. Supporting points with proof.

### Channels
| Channel | Job | Kept / dropped | Reason | Target | Budget |

### Hero asset and cut list
| Asset | Channel | Format and specs | Owner | Due |

### Calendar
| Date (T±) | Milestone | Owner | Depends on |

### Budget and tests
| Line | Phase | Amount | Share | Target it buys |
| Test | Variable | Cells | Budget per cell | Threshold | End date |

### Tracking
UTM convention, events, read dates.

### Approvals and risks
### Read-out (filled after): result vs target per leg, keep / change / stop.
```

## Quality checks

- The goal is a number with a date, and the campaign is judged on the increment over the baseline.
- Every budget line traces to a channel target; lines sum to the budget.
- Every channel has one job or a reason it was dropped.
- Every asset has specs, an owner and a due date; the calendar's dependencies are possible in time.
- Every claim has proof or is marked for sign-off.
- Each paid leg's budget can buy enough results to read, or the leg is relabelled as directional.

## Common mistakes

- **Crediting the campaign with the baseline.** Normal demand would have arrived anyway; measure the increment.
- **Being everywhere a little.** Six channels with small budgets produce six unreadable results.
- **A different message per channel.** The campaign works when the same idea repeats; vary format, not message.
- **Making assets channel by channel.** Make the hero first, then cut; it saves time and keeps the message whole.
- **Launching before tracking works.** Test the UTMs and conversion events before the first euro or dollar is spent.
- **No read-out.** Without a dated read-out, the next campaign repeats the same guesses.

## Related skills

- `marketing-plan`: where this campaign sits in the year.
- `channel-mix-planner`: the evidence behind which channels get budget.
- `creative-brief`: concepts and briefs for the hero and its cuts.
- `launch-plan`: when the campaign is a product launch.
- `utm-governance`: a shared tracking convention across campaigns.
- `experiment-results-readout`: read the campaign's tests properly.
