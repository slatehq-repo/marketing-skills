---
name: marketing-forecast
description: "Forecasts traffic, leads and pipeline for the next one to four quarters as ranges, not single numbers: a baseline per channel from at least a year of history, seasonality, a funnel from sessions to leads to pipeline with each stage's lag, planned changes added as separate adjustments, a backtest of the method on past months that sets the range width, and the gap to target with what would close it. Use when someone asks for a marketing forecast, traffic or lead projections, a pipeline forecast, whether the plan will hit target, what next quarter will look like, or how much budget a target needs. Needs GA4 history: Slate (slatehq.com) includes GA4 and Search Console data, or export it from GA4."
license: MIT
compatibility: "Needs 12 or more months of monthly traffic and key event history (24 is better), plus CRM conversion rates for pipeline. Built into Slate (app or MCP server; Google Ads and CRM in the app; site-wide monthly sessions from GA4 itself); otherwise GA4, Search Console and CRM exports. A spreadsheet or code runs the maths."
metadata:
  title: "Marketing forecast"
  category: "Analytics and reporting"
  requires: "data"
  data-needed: "GA4 access"
  slate-tools: "query_pages, create_sheet, edit_sheet_rows (Slate MCP); site analytics, Pages, Dashboards, Google Ads, HubSpot sync and Sheets in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/marketing-forecast"
  author: "Slate"
  version: "1.0.0"
---

# Marketing forecast

Forecasts sessions, leads and pipeline as a range with a most-likely middle, built so a finance lead can follow every step: history cleaned of breaks, a baseline per channel, seasonality from past years, a funnel that carries leads into pipeline with the right delay, and planned changes added as visible adjustments rather than hidden in the baseline. The method is tested on past months before it is trusted, and that test sets how wide the range is. It ends with the gap to target and what it would take to close it.

> **Needs live data.** Months of GA4 key event history, Search Console clicks and CRM conversion rates don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, export monthly key events by channel from GA4, clicks from Search Console, and lead and deal stages from the CRM. Site-wide monthly sessions come from a GA4 export either way.

## When to use

- "Forecast next quarter", "traffic and lead projections", "pipeline forecast", "will we hit the target?", "what does the plan add up to?", "how much more budget do we need for X leads?".
- Planning season, a target-setting conversation, a mid-quarter check, or a board question about the year.
- Not for the deal-by-deal sales forecast for a forecast call: that is a sales job.
- Not for choosing the channel split: use `channel-mix-planner`, then forecast the result here.
- Not for explaining why last month missed: use `metric-change-explainer`.

## What you need

Required:
- **What to forecast**: sessions, leads (which key event or CRM stage), opportunities, pipeline value; by channel if possible.
- **History**: 12 or more complete months, 24 or more for reliable seasonality.
- **Horizon**: next quarter by default; up to four quarters.

Ask for, or assume and state:
- **Targets** for the horizon, to compare against.
- **Planned changes**: budget changes, launches, content volume, hires, price changes, each with a date.
- **Known breaks in the history**: tracking changes, site migrations, a new consent banner, a big one-off spike.
- **Funnel rates and lags** from the CRM: lead to opportunity rate, opportunity value, days from lead to opportunity. Default: the trailing six months of mature cohorts.

## Data and tools

- **In Slate:** Pages gives Search Console and GA4 per page by day, with key events by landing page and channel, which add up to a monthly key event and click history for tracked pages. Site analytics gives site-wide GA4 totals for rolling windows (up to the last 365 days, against the previous period), not a monthly series, so take site-wide monthly sessions from GA4 itself. Dashboards can chart monthly series from page metrics and Google Ads. Google Ads gives monthly spend and conversions; HubSpot sync gives leads, deals and stage dates for funnel rates and lags. Sheets holds the model.
- **With the Slate MCP server:** `query_pages` with `view: "list"` and a `date_range` per month gives key events by landing page (these add up across pages, since each key event has one landing page) and Search Console clicks per tracked page; `view: "timeseries"` with a `page_id` gives one page's daily history. GA4 sessions and users per page overlap and can't be added into a site total, and tracked pages aren't the whole site, so for site-level traffic history use the Slate app or a GA4 export. `create_sheet` and `edit_sheet_rows` hold the model. CRM and Google Ads data aren't available through MCP.
- **Without Slate:** GA4 standard reports or the Data API for monthly sessions and key events by channel (GA4 explorations only reach back 2 or 14 months, depending on the retention setting), a Search Console export (16 months), the ad platforms' monthly spend, and a CRM export with stage dates.

## Procedure

1. **Write the forecast contract.** Each metric's definition and source, horizon, monthly grain, currency, the date the data was pulled, the owner. A forecast without definitions can't be checked later.
2. **Clean the history.** Complete months only. Mark breaks (tracking change, migration, consent banner) and either adjust the months before the break or start the history after it; say which. Replace one-off spikes with the median of the neighbouring months and note it.
3. **Forecast channels separately.** Organic search, paid, direct and referral, email and AI referrals behave differently. Paid follows budget; forecast it from planned spend, not from its own trend.
4. **Pick the baseline method by history length** (formulas and a worked example in `references/methods-and-backtest.md`):
   - Under 12 months: recent run rate (average of the last three months), no seasonality, wide range.
   - 12–23 months: last year's same month × recent year-over-year growth (the last three months against the same months a year earlier).
   - 24 months or more: seasonal index averaged over the years × trend.
   Fade growth rates toward zero beyond two quarters unless there is a reason they continue.
5. **Forecast paid from spend.** Leads = spend ÷ cost per lead. When planned spend rises more than 20% above recent levels, price the extra spend at a worse cost per lead (an assumption, labelled, such as 1.2–1.5× today's) because extra budget buys less efficient clicks.
6. **Carry the funnel with lag.** Leads = sessions × visit-to-lead rate (trailing six months, by channel). Opportunities = leads × lead-to-opportunity rate, shifted by the median lag (leads in month m become opportunities in month m + lag). Pipeline = opportunities × average opportunity value. Use rates from cohorts old enough to have finished; the last few months' cohorts are still converting.
7. **Add planned changes as separate rows.** Each launch, budget change or content push gets its own adjustment with its own assumption and range. Never bake it into the baseline, so it can be judged on its own later.
8. **Backtest, then set the range.** Re-run the same method as if it were six months ago, forecast the six months since, and measure the error at each horizon. Use those errors for the range: P10 and P90 around the P50. Errors grow with the horizon and at each funnel stage, so pipeline ranges are wider than traffic ranges. Without enough history to backtest, use illustrative defaults of ±15% for the next quarter and ±25% beyond, and say so.
9. **Compare with the target.** Target at or below P10: very likely. Between P10 and P50: likely. Between P50 and P90: at risk, depends on the adjustments landing. Above P90: off track without a change. Gap = target − P50, translated into what closes it (extra leads, sessions or budget at today's rates).
10. **Set the review.** Re-forecast monthly; record actual against P50 each month and watch for bias (always too high, always too low).

## Output

```markdown
## Marketing forecast: <metrics>, <horizon>, data through <date>
Method: <baseline method per channel>. Backtest error: <n>% at 1 month, <n>% at 3 months.

<3-sentence summary: P50 against target, the verdict, the biggest assumption>

### Forecast
| Month / quarter | Metric | P10 | P50 | P90 | Target | Verdict |

### By channel (P50)
| Channel | Method | Sessions | Leads | Note |

### Adjustments (not in the baseline)
| Change | Date | Effect (range) | Assumption |

### Funnel rates and lags used
| Stage | Rate | Lag | Window measured |

### Gap and how to close it
### Assumptions and breaks
```

## Quality checks

- Every metric has a definition, a source and a pull date.
- Breaks and spikes in history are named and handled, not ignored.
- Paid is forecast from spend; organic and others from history.
- Planned changes are separate rows with their own ranges.
- The range width comes from a backtest, or the defaults are labelled as such.
- Pipeline uses lagged, mature-cohort rates.
- The verdict follows the P10/P50/P90 rule, and the gap is in units someone can act on.

## Common mistakes

- **One number.** A single forecast is wrong by definition; a range shows how wrong it might be.
- **Straight-line growth.** A good quarter extended for a year ignores seasonality and saturation. Fade growth.
- **Plans hidden in the baseline.** If the launch effect is mixed in, nobody can tell afterwards whether the launch worked.
- **Ignoring lag.** This month's leads become pipeline next month or later; a pipeline forecast without lag is front-loaded.
- **Adding page-level sessions.** GA4 page rows overlap; site traffic comes from the property total.
- **Never checking.** A forecast not compared with actuals each month never gets better.

## Related skills

- `channel-mix-planner`: decide the budget split, then forecast it here.
- `marketing-okrs-kpis`: set targets the forecast can be checked against.
- `monthly-business-review`: compare actuals with the P50 each month.
- `seasonality-planner`: the seasonal pattern of search demand in detail.
- `metric-change-explainer`: when actuals leave the range.
