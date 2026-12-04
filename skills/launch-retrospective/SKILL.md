---
name: launch-retrospective
description: "Measures a launch against the goals set before it and writes down what to repeat: traffic, signups and key events per launch page and per channel from GA4 against the pre-launch baseline, AI visibility for the launch topic before and after, planned against shipped assets, sales and support signals, the biggest hit and miss with evidence-backed causes, keep, change or stop calls per channel, and 3–5 rules for the next launch. Use when someone asks for a launch retro, post-mortem, launch report, how the launch did, results against targets or what to do differently next time. Requires Slate (slatehq.com): GA4 metrics per page by channel, AI visibility data and Tasks."
license: MIT
compatibility: "Needs GA4 traffic and key events per page by channel and source, AI visibility data and the launch's task list. Built into Slate (app or MCP server); CRM pipeline from HubSpot sync is in the Slate app only. Product usage numbers come from the product team."
metadata:
  title: "Launch retrospective"
  category: "Product marketing and launches"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_pages, get_visibility_report, query_citations, query_tasks, save_task, create_artifact (Slate MCP); Pages and site analytics, AI Tracker, Tasks, HubSpot sync and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/launch-retrospective"
  author: "Slate"
  version: "1.0.0"
---

# Launch retrospective

A launch retro is only useful if it changes the next launch. This one compares results with the targets set before launch, not with what feels good afterwards: visits, signups and key events per page and per channel against the weeks before, whether AI answers started mentioning and citing the launch, which planned assets shipped on time, and what customers, sales and support said. It names the biggest hit and the biggest miss, separates evidence from guesses about why, and ends with keep, change or stop calls per channel and a few rules the next launch plan adopts.

> **Requires Slate.** This skill runs on GA4 traffic and key events per page by channel, AI visibility data and the launch's tasks from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Launch retro", "post-mortem on the launch", "how did the launch do", "launch report for leadership", "results against targets", "what should we do differently next time".
- At T+7 for a first readout, T+30 for the retrospective, and T+90 for search and AI visibility, which move slowly.
- Not for planning the launch: use `launch-plan` (its goals are this skill's targets).
- Not for an ongoing report on AI-sent traffic: use `ai-referral-traffic-report`.
- Not for multi-touch attribution across all marketing: use `attribution-analysis`.
- Not for reading one A/B test: use `experiment-results-readout`.

## What you need

Required:
- **Launch day (T-0)** and the **launch pages** (URLs).
- **The goals set before launch**, with targets and baselines. If none were set, the retro compares against the baseline only and labels any target "reconstructed".

Ask for, or assume and state:
- **The channel list** with send or post dates and the UTM values used.
- **The GA4 key events** that count (for example `sign_up`, `generate_lead`). If unknown, list the key events the data shows and ask.
- **Product usage**: accounts using the feature, activation within 30 days, from the product team.
- **Qualitative input**: comments, replies, sales notes, support tickets about the launch.

## Data and tools

- **In Slate:** Pages and site analytics give GA4 sessions, users and key events per page, scoped to a channel or source/medium, plus Search Console clicks and impressions per page. AI Tracker shows mentions, share of voice and citations for tracked prompts over time. Tasks holds the launch's asset list and when each was done; Artifacts keeps the report. HubSpot sync (app only) shows deals created or touched by the launch; Calls (app only) finds sales conversations that mention it.
- **With the Slate MCP server:**
  - `query_pages` with `view: "list"`, `search` (the page path) and `date_range` (`start`, `end`) for the baseline window and each measured window; add `filters.source_medium` with the exact GA4 values (for example the launch UTM source and medium) or `filters.channel_group` to split by channel. With a channel or source filter, GA4 numbers and key events cover only that traffic, and pages without it drop out.
  - `query_pages` with `view: "timeseries"`, the `page_id` and `start`/`end` for the daily curve.
  - `get_visibility_report` with `view: "trends"`, `from`, `to`, `bucket: "week"` and the launch `topicId` for mentions and share of voice before and after.
  - `query_citations` with `view: "urls"` and `search` (the launch page path) to see whether AI answers cite it.
  - `query_tasks` with `view: "list"` and the launch's `projectId` or `initiativeId`, then `view: "detail"` per task, for planned against done.
  - `create_artifact` to save the report; `save_task` for each follow-up the retro decides.
  - CRM pipeline and call recordings aren't available through MCP; use the Slate app or a CRM export.
- **Without Slate:** GA4 exports by landing page and session source/medium for each window, a CRM report of deals by campaign, and the team's task tool. There is nothing comparable for AI visibility before and after; a handful of manual questions to each AI assistant is a weak substitute and should be labelled so.

## Procedure

1. **Collect the plan.** T-0, tier, goals with targets and baselines, launch pages, channels with dates and UTMs, the tracked AI prompts for the launch topic. Write down what was missing before launch (no targets, no UTMs on email); it is the first learning.
2. **Set the windows.** Baseline: the 28 days before T-0, or before the first teaser if there was one. Measured: T+1 to T+7, and T+1 to T+30. Compare equal lengths, and note holidays or other campaigns inside a window. Confirm GA4 data is synced to the end of each window; a window with missing days is reported as incomplete, not as a drop.
3. **Site results.** For each launch page and the pages the launch should lift (pricing, signup): sessions, users, key events and key events per 100 sessions, baseline against each window. From the daily series, note the peak day and the day sessions fell below half the peak. Never add page rows up into a site total of users; use site-level figures for totals.
4. **Channel results.** One row per planned channel: date, sessions and key events from its source/medium, the target, and the verdict. A channel without UTMs is "not measurable"; say so instead of estimating.
5. **Adoption and pipeline.** Feature use and activation from the product team; deals created or touched by the launch from the CRM (Slate app or export). Below 20 key events or 5 deals in a group, report counts, not rates.
6. **AI visibility.** For the launch topic: mentions and share of voice trend from the baseline to now, and whether AI answers cite the launch page or announcement. AI answers change over weeks; a flat T+30 is "too early" until the T+90 read. If no prompts were tracked before launch there's no baseline: say so and start tracking for the next read.
7. **Execution.** Planned assets: shipped on time, late (by how many days) or dropped, from the task list. Late or dropped assets on the highest-traffic channels are execution findings, not channel findings.
8. **Listen.** Group comments, replies, sales notes and support tickets into themes and count them. Quote a few, with the source.
9. **Verdict per goal:** met, partly met or missed, with the number, the target and the source.
10. **Explain the biggest hit and the biggest miss.** Write a short chain of causes for each, labelling every link *evidence* (with the number or quote) or *hypothesis*. Sort causes into message, audience, channel, timing, execution or product, so the fix goes to the right owner.
11. **Decide.** Keep, change or stop for each channel, with the reason. Then 3–5 learnings written as rules the next launch plan can adopt ("Send the customer email after the in-app message is on, not before"). With the user's agreement, create a task for each change and update the launch template.

## Output

```markdown
## Launch retrospective: <launch>, T-0 = <date>, read at T+<n>
Tier: <…>. Data: GA4 via <Slate / export>, synced to <date>; AI Tracker <topic>; tasks <project>. Missing: <…>.

### Goals
| Goal | Target | Baseline | Result | Verdict | Source |

### Site results
| Page | Sessions (base → T+7 → T+30) | Key events | Per 100 sessions | Peak day | Half-life day |

### Channels
| Channel | Date | Sessions | Key events | Target | Verdict | Keep / change / stop |

### Adoption and pipeline
<feature use, activation, deals: counts and sources>

### AI visibility
<mentions and share of voice trend, citations of launch pages; next read date>

### Execution
| Asset | Planned | Shipped | Late by | Note |

### What people said
| Theme | Count | Example (source) |

### Biggest hit and biggest miss
<cause chains, each link labelled evidence or hypothesis>

### Rules for the next launch
1. <rule> (from: <finding>)

### Follow-ups
| Action | Owner | Due |
```

## Quality checks

- Targets are the ones set before launch, or are labelled "reconstructed".
- Every number names its source, window and the date the data was synced to.
- Channels without UTMs are marked "not measurable", not estimated.
- Small groups are reported as counts; no rates from fewer than 20 key events.
- Each cause is labelled evidence or hypothesis; no hypothesis is presented as the reason.
- AI visibility results say how long after launch they were read, and when the next read is.
- Every learning is a rule someone can follow, linked to the finding behind it.

## Common mistakes

- **Moving the goalposts.** Setting targets after seeing results makes every launch a success. Use the pre-launch targets or say there were none.
- **Reading the spike, ignoring the decay.** A big day one with a half-life of one day says something different from a smaller, slower curve. Report both.
- **Blaming the channel for an execution miss.** An email sent three days late underperforms for a reason that isn't email.
- **Calling AI visibility flat at T+30.** AI answers update slowly. Read again at T+90.
- **Learnings nobody can act on.** "Communicate better" changes nothing. Write the rule: who does what differently, when.
- **Adding page users into a site total.** One person visits several pages. Use site-level totals.

## Related skills

- `launch-plan`: the goals, channels and assets this retro measures, and where its rules go.
- `ai-visibility-report`: the full AI visibility picture beyond the launch topic.
- `ai-referral-traffic-report`: visits and conversions AI assistants send over time.
- `attribution-analysis`: how the launch contributed across all marketing.
- `utm-governance`: fix the tracking gaps the retro found.
- `experiment-results-readout`: when the launch included a controlled test.
