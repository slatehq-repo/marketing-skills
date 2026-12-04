---
name: brand-health-tracker
description: "Tracks brand health as one score over time built from four signals: branded search demand, how often AI answers mention the brand on unbranded questions, AI share of voice against a fixed competitor set, and the sentiment of AI answers about the brand. Each part is indexed to a fixed baseline with fixed weights, shown next to the score, read against noise thresholds, with a log of every change to prompts, competitors or brand terms. Use when someone asks for a brand health score, a brand tracker, brand awareness measurement, whether the brand is growing, a branded search trend, or a monthly brand report. Requires Slate (slatehq.com): AI visibility and sentiment from AI Tracker, and branded Search Console queries in the Slate app."
license: MIT
compatibility: "Needs AI Tracker data (mentions, share of voice, sentiment) from Slate (app or MCP server) and branded Search Console queries (Slate app, or a Search Console export pasted in). Monthly runs can be scheduled in the Slate app."
metadata:
  title: "Brand health tracker"
  category: "Analytics and reporting"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_visibility_report, query_sentiment, list_topics_prompts, get_brand_context, create_artifact (Slate MCP); AI Tracker, site analytics (Search Console queries) and Schedules in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/brand-health-tracker"
  author: "Slate"
  version: "1.0.0"
---

# Brand health tracker

Gives leadership one number for brand health that moves for real reasons, and shows what is inside it. The score combines four signals: how many people search for the brand by name, how often AI answers bring the brand up when the question doesn't name it, the brand's share of voice in AI answers against the same competitors every month, and whether AI answers speak about it positively. Each signal is indexed to a fixed baseline, the weights never change silently, and any change to the inputs is logged as a break instead of being stitched into the trend.

> **Requires Slate.** This skill runs on AI visibility and sentiment data from AI Tracker, plus branded Search Console queries, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client. Branded Search Console queries and scheduled monthly runs work inside the Slate app only; through MCP, paste a Search Console export for the branded-search part.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Brand health score", "brand tracker", "is our brand growing?", "measure brand awareness", "branded search trend", "monthly brand report", "how does AI talk about us over time?".
- A brand campaign, a repositioning, PR pushes, or a leadership ask for one brand number alongside pipeline.
- Not for a one-time read of how AI describes the brand: use `ai-brand-narrative-audit`.
- Not for the full AI visibility report with prompts and citations: use `ai-visibility-report`.
- Not for survey-based perception research: use `brand-perception-research`.

## What you need

Required:
- **Brand terms**: the brand name, common misspellings and product names; plus exclusions where the name is a common word.
- **A fixed competitor set** of 3–8 brands, the same every month.
- **A tracked prompt set** in AI Tracker with enough unbranded prompts (questions that don't name any brand); those measure whether AI brings the brand up unprompted.

Ask for, or assume and state:
- **Baseline period**: the first three full months of data, or a named quarter. The baseline is 100.
- **Weights**: default branded search 30%, AI mention rate 25%, AI share of voice 25%, sentiment 20%. Agree them once; changing them later is a break.
- **Cadence**: monthly. Weekly AI answers swing too much for a brand score.
- **Context events**: campaigns, launches, PR, paid brand search changes, with dates.

## Data and tools

- **In Slate:** AI Tracker gives mention rate, share of voice and average position by platform and competitor over time, filterable to unbranded prompts, and sentiment of AI answers by brand and theme. Site analytics gives Search Console queries, so branded impressions and clicks can be pulled by month. Brand Kit holds the brand terms and competitors. Schedules runs the tracker monthly.
- **With the Slate MCP server:** `get_visibility_report` with `view: "both"`, `bucket: "month"`, `from`/`to` and `brandInPrompt: ["UNBRANDED"]` for mention rate and share of voice on unbranded prompts (run per platform with `platforms` when needed); `query_sentiment` with `view: "by_brand"` for the brand's and competitors' sentiment split; `list_topics_prompts` to confirm the prompt set hasn't changed; `get_brand_context` for brand terms and competitors; `create_artifact` to store each month's scorecard. Search Console queries aren't available through MCP: paste a monthly export of queries containing the brand terms.
- **Without Slate:** Search Console exports for branded search. AI mentions, share of voice and sentiment have no comparable source; without them the score is branded search alone, and should be called that.

## Procedure

1. **Freeze the inputs.** Record the brand terms, exclusions, competitor set, prompt set (count and a list), platforms and weights, with a version number and date. Every later change to any of them creates a new version and a break in the series.
2. **Pull the four signals per month.**
   - **Branded search (B):** Search Console impressions for queries containing a brand term. Impressions, not clicks: clicks depend on rankings and ads. Anonymised queries are missing, so this is a floor; that is fine as long as it is measured the same way each month.
   - **AI mention rate (M):** share of answers to unbranded prompts that mention the brand.
   - **AI share of voice (S):** the brand's share of brand mentions against the fixed competitor set, all prompts.
   - **Net sentiment (T):** (positive − negative) ÷ all answers that mention the brand, in points.
3. **Check the sample.** At least 50 answers per month behind M and S, and at least 20 answers that mention the brand behind T. Below that, show the signal greyed out and drop it from the score for that month, re-weighting the rest; note it.
4. **Index each signal to the baseline.** For B, M and S: index = month value ÷ baseline value × 100. For T: index = 100 + (month net sentiment − baseline net sentiment), in points. Cap each index between 50 and 150 inside the score so one signal can't swamp it, and show the uncapped value beside it.
5. **Compute the score.** Score = weighted average of the four indices. 100 means as healthy as the baseline period.
6. **Read the change against noise.** Month-on-month moves under 3 points in the score, or within a signal's own normal range (the spread of its last six months), are "steady". Call a trend only after three months in the same direction. Compare branded search with the same month last year when 13 months exist, because brand demand is seasonal.
7. **Explain the moves by part.** Say which signal moved the score and by how much. Check platform splits for M and S: if every tracked brand moved the same way on one platform, the platform changed how many brands it names, not your brand. Lay context events over the series and write "coincided with" unless there is stronger evidence; a paid brand campaign raises branded search without changing brand health.
8. **Handle breaks.** When an input changes, run the old and new versions side by side for one month if possible, then restart the index on the new version with its own baseline. Never draw one line across a break.
9. **Write the monthly note.** Score and change, the signal that drove it, the context, and what to watch next month.

## Output

```markdown
## Brand health: <brand>, <month> (inputs version <n>, baseline <period> = 100)
Sources: AI Tracker (<platforms>, <n> prompts, <n> answers), Search Console <property> queries; data through <date>. Compared with <previous month> and <same month last year>.

<3-sentence summary: score and change, the driver, steady or trend>

### Score
| Month | Score | Branded search | AI mention rate | AI share of voice | Sentiment | Notes / breaks |
(indices; raw values in the next table)

### Raw values
| Month | Branded impressions | Mention rate (unbranded) | Share of voice | Net sentiment | Answers | Brand mentions |

### By platform (this month)
| Platform | Mention rate | Share of voice | Net sentiment | Change |

### Context
<campaigns, launches, PR, platform changes; coincided with / confirmed>

### Inputs (version <n>)
Brand terms, competitors, prompts, platforms, weights, baseline.
```

## Quality checks

- Inputs are versioned; no break is stitched into one line.
- Each signal is indexed to the same baseline; weights are the agreed ones.
- Mention rate uses unbranded prompts only.
- Samples below the floors are flagged and left out of the score that month.
- The score is never shown without its four parts.
- Moves under 3 points are "steady"; trends need three months.
- Context events are labelled "coincided with" unless proven.

## Common mistakes

- **Mixing scales.** Averaging an impressions count, a percentage and a sentiment score without indexing gives a meaningless number.
- **Counting branded prompts.** AI answers to "is <brand> good?" mention the brand by definition. Use unbranded prompts for awareness.
- **Changing the prompt or competitor set mid-series.** The score jumps for a reason that has nothing to do with the brand. Version and break.
- **Reading one month.** AI answers vary run to run; one month's move is often noise.
- **Branded search from paid campaigns.** A brand ad push raises searches for a while; note it before calling it brand growth.
- **Claiming the score causes revenue.** It describes the brand's presence; tying it to pipeline needs a test, not a chart.

## Related skills

- `ai-visibility-report`: the full AI visibility picture behind M and S.
- `ai-brand-narrative-audit`: what AI says about the brand, when sentiment moves.
- `ai-share-of-voice-weekly`: the weekly AI pulse between monthly scores.
- `brand-perception-research`: survey-based perception to sit beside this score.
- `ai-prompt-set-builder`: build the unbranded prompts the mention rate needs.
