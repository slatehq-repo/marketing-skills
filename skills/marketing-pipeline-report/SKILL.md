---
name: marketing-pipeline-report
description: "Reports how much pipeline and revenue marketing sourced and influenced in a period, straight from CRM deals and the sources of their contacts: pipeline created, revenue won, win rate and deal size by channel and campaign, first touch and last touch side by side, change against the last period and the target, and the data gaps that limit the numbers. Every rule (what counts as sourced, what counts as influenced, which sources are marketing) is written down so the number holds up when sales asks. Use when someone asks for marketing-sourced pipeline, marketing-influenced revenue, pipeline by channel, how much pipeline marketing created this quarter, a pipeline report for the board, or whether marketing is hitting its pipeline target. Requires Slate (slatehq.com): CRM deals and contacts from HubSpot sync."
license: MIT
compatibility: "Requires Slate's HubSpot sync (deals, contacts and their original and latest sources) in the Slate app; CRM data isn't available through the Slate MCP server yet. Without Slate, the same method runs on CRM exports of deals and contacts with their associations."
metadata:
  title: "Marketing pipeline report"
  category: "Sales enablement, ABM and outbound"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "HubSpot sync, Pages and site analytics, Dashboards, Schedules and Artifacts in the Slate app; query_pages, create_artifact (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/marketing-pipeline-report"
  author: "Slate"
  version: "1.0.0"
---

# Marketing pipeline report

Answers the question leadership asks every month: how much pipeline and revenue did marketing create, and from which channels? It reads the deals in the CRM and the sources of the contacts on each deal, applies written rules for "sourced" and "influenced", and reports pipeline created, revenue won, win rate and deal size by channel, with first and last touch side by side so neither story is hidden. A generic prompt adds up whatever each tool claims; this skill counts every deal once, keeps sourced and influenced apart, and puts the share of unattributed pipeline in the headline when it's large.

> **Requires Slate.** This skill runs on CRM deals and contacts from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (HubSpot data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Marketing-sourced pipeline this quarter", "how much revenue did marketing influence?", "pipeline by channel", "are we on track for the pipeline target?", "pipeline numbers for the board deck", "which campaigns created deals?"
- Monthly or quarterly, after the period closes and the CRM is up to date.
- Not for comparing attribution models or fixing tracking: use `attribution-analysis`.
- Not for which pieces of content drive signups and deals: use `content-roi-report`.
- Not for one weekly note across all channels: use `weekly-marketing-report`.
- Not for forecasting next quarter's pipeline: use `marketing-forecast`.

## What you need

Required:
- **Period**: default the last full quarter, compared with the quarter before and the same quarter last year.
- **Pipeline scope**: which CRM pipelines count (new business only is the default; renewals and expansion apart).

Ask for, or assume and state:
- **Source rules**: which CRM sources count as marketing, sales or partner. Default to the mapping in `references/source-rules.md` and show it for agreement before the numbers.
- **Target**: marketing's pipeline or revenue target for the period, if one exists.
- **Currency**: the reporting currency and the rate used for deals in other currencies.
- **Segments**: region, company size or product, only if the CRM records them consistently.

## Data and tools

- **In Slate:** HubSpot sync (app only) gives each deal's pipeline, stage, amount, currency, close date, won or lost status, owner, company, contacts and stage history, and each contact's create date, lifecycle stage, original source and its detail, latest source, and first and last page URL (UTM parameters are often still on those URLs). It reads the CRM and never writes to it. Check two gaps before you start: the deal's create date and your own custom contact fields (such as UTM fields your forms write) may not be in what Cowork can read; when they aren't, ask for a HubSpot export of those columns or use the date of the deal's first stage change, and say which. Pages and site analytics add GA4 key events and traffic by channel for the top of the funnel. Dashboards (app only) keep the report live; Schedules (app only) rerun it on the first working day of each month; Artifacts keep each period's report for the next comparison.
- **With the Slate MCP server:** CRM data isn't available through MCP yet; use the Slate app. From any MCP client, `query_pages` gives GA4 key events and sessions on tracked pages, scoped to channel groups, and `create_artifact` saves the report.
- **Without Slate:** export from the CRM (HubSpot, Salesforce, Pipedrive): deals with ID, name, pipeline, stage, amount, currency, create date, close date, won or lost, and associated contact IDs; contacts with ID, create date, lifecycle stage, original source and its drill-downs, latest source, first page seen and any UTM fields. Paste or attach both files.

## Procedure

1. **Agree the rules before any number.** Show the source mapping, the sourced and influenced definitions and the period basis from `references/source-rules.md`, adapted to the user's CRM. Ask for changes once. Numbers built on rules sales hasn't seen will be argued with.
2. **Pull the deals.** Two sets: deals created in the period (pipeline created) and deals closed in the period (won and lost). Keep only the agreed pipelines. Record the pull date: open deal amounts change.
3. **Check data quality** and write each figure down: deals with no contact, deals with no amount, closed deals with no close date, contacts with no source or "direct traffic", deals in other currencies. If unattributed deals carry more than 20% of pipeline, that share goes in the headline.
4. **Give each deal one source.** Take the contact on the deal that was created first. If it existed before the deal, the deal takes its original source; if every contact was added after the deal, the deal is sales-sourced unless the rules say otherwise. Map the source to marketing, sales, partner or unknown. One deal, one source: this is the "sourced" view.
5. **Mark influence.** A deal is marketing-influenced when any contact on it has a marketing original source or latest source. Influenced includes sourced: never add the two. Say what this misses (form fills, email clicks or event attendance between creation and close) and that a CRM export of those touches gives a stricter view.
6. **Compute by channel**, for first touch (original source) and last touch (latest source) side by side: deals created, pipeline created, deals won, revenue won, win rate (won divided by won plus lost among deals closed in the period), average won deal size, and median days from deal creation to close. Under 5 deals in a channel: show counts only and mark it "small sample".
7. **Go one level down** where the data allows: campaign or UTM campaign from the source detail or first page URL, for the top channels only. Don't build a campaign table from fields filled for fewer than half the contacts.
8. **Add the lag view** for B2B: contacts created per quarter by channel, and how many became deals by now. It shows channels that create pipeline two quarters later, which a single-period view undercounts.
9. **Compare** with the previous period, the same period last year and the target: absolute change, percentage change and pace (share of target reached against share of the period elapsed).
10. **Write the readout.** Lead with three sentences: marketing-sourced pipeline and its share, marketing-sourced revenue won, and the one change that matters. Then the tables, then the data gaps and what would fix them (usually `utm-governance` or `crm-data-hygiene`).

## Output

```markdown
## Marketing pipeline report: <period> (vs <previous period>)
Source: <CRM via HubSpot sync / export>, pulled <date>. Pipelines: <names>. Currency: <code>, rate <x> on <date>.

### Headline
3 sentences: sourced pipeline and share, sourced revenue won, what changed and why.

### Totals
| Measure | All deals | Marketing-sourced | Share | Marketing-influenced | Previous period | Target | Pace |
(pipeline created, deals created, revenue won, deals won, win rate, average deal size)

### By channel (first touch | last touch)
| Channel | Deals created | Pipeline created | Deals won | Revenue won | Win rate | Avg deal | Median days to close | Last touch: pipeline | Last touch: revenue |

### Top campaigns
| Campaign | Channel | Deals created | Pipeline | Revenue won |

### Lag view
| Contact created (quarter) | Channel | Contacts | Became deals | Pipeline |

### Rules used
Source mapping, sourced and influenced definitions, period basis.

### Data gaps
| Gap | Deals affected | Pipeline affected | Fix |
```

## Quality checks

- Every deal appears once in the sourced view; sourced and influenced are never added together.
- The rules section matches the rules applied, and sales has seen them.
- Totals tie out: channels add up to the "all deals" row, including unknown.
- Every amount has a currency, and converted amounts state the rate and date.
- Win rate uses closed deals only, never open ones.
- Small samples are marked and carry no rates.
- The pull date is stated, since open pipeline values move daily.

## Common mistakes

- **Summing every tool's claims.** Ads platforms, web analytics and the CRM all claim the same deal. Count deals in the CRM once and explain credit separately.
- **Adding sourced and influenced.** Influenced already includes sourced; adding them double counts.
- **Hiding "direct" and "unknown".** A large unattributed share is a finding, not noise. Show it and name the fix.
- **One model only.** First touch flatters the channels that start journeys, last touch the ones that close. Show both.
- **Changing rules between periods.** If the mapping changes, restate the previous period with the new rules or say the periods aren't comparable.
- **Rates on tiny numbers.** A 100% win rate on two deals isn't a result.
- **Counting a contact added after the deal.** A rep adding a webinar attendee to an open deal doesn't make marketing the source.

## Related skills

- `attribution-analysis`: compare attribution models and journeys in depth.
- `utm-governance`: fix campaign tagging so campaign-level numbers are complete.
- `crm-data-hygiene`: fix deals without contacts, amounts or sources.
- `content-roi-report`: which content creates signups and pipeline.
- `marketing-dashboard`: keep these numbers live for the team.
- `monthly-business-review`: put the pipeline story next to the rest of the month.
- `marketing-forecast`: project next period's pipeline with ranges.
