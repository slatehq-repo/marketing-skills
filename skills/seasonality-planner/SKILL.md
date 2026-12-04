---
name: seasonality-planner
description: "Reads three to five years of Google Trends interest for each topic, cross-checks it with monthly keyword volumes and your own Search Console history, separates real seasons from one-off spikes and long-term trends, and sets publish, refresh and promotion dates ahead of each demand peak. Use when someone asks about seasonal keywords, when to publish, demand peaks, Google Trends analysis, a seasonal content calendar, or planning content around holidays, budget cycles or buying seasons. Needs Google Trends data: connect a scraper or the Trends API, or paste a CSV export."
license: MIT
compatibility: "Needs Google Trends data: a scraper, the Trends API or CSV exports from trends.google.com. Monthly keyword volumes (Semrush or Ahrefs) and your own Search Console history make it stronger; Slate includes both, not Google Trends."
metadata:
  title: "Seasonality planner"
  category: "SEO: keywords and strategy"
  requires: "data"
  data-needed: "Google Trends data"
  slate-tools: "keyword_research, query_pages (Slate MCP); Semrush and Search Console in the Slate app. Google Trends is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/seasonality-planner"
  author: "Slate"
  version: "1.0.0"
---

# Seasonality planner

Finds when interest in each of your topics starts to climb, when it peaks and when it falls, using several years of data so a single spike isn't mistaken for a season. It then turns each pattern into dates: publish new pages well before the climb so they're indexed and ranking by the peak, refresh existing pages a few weeks ahead, and promote during the climb. Generic advice says "publish before the holidays"; this gives a date per topic, with the evidence behind it.

> **Needs live data.** Google Trends data doesn't come with your AI agent and blocks plain web fetches. Connect a scraper or the platform's API, or paste a CSV export from Google Trends.

## When to use

- "Seasonal keywords", "when should we publish …", "when does demand peak for …", "Google Trends for …", "seasonal content calendar", "plan content around Black Friday, tax season, back to school, budget season".
- Annual and quarterly planning; ecommerce holiday preparation; B2B topics tied to budget cycles, fiscal years, events or regulation deadlines.
- Not for a dated calendar with owners, formats and channels: use `editorial-calendar-builder` (feed it this skill's dates).
- Not for angles from today's news: use `newsjacking-planner`.
- Not for finding the keywords: use `keyword-research`.
- Not for pacing ad budgets through a season: use `budget-pacing-monitor`.

## What you need

Required:
- **Topics or keywords**: 5–30. Use one representative head term per topic; long-tail terms are too sparse for Trends.
- **Market**: country, and region if it matters. Seasons differ by country (the southern hemisphere's summer is the north's winter) and by local holidays.

Ask for, or assume and state:
- **Horizon**: default the next 12 months.
- **Lead time**: how long your new pages take to rank. Default 8 weeks before the climb for new pages and 4 weeks for refreshes; use longer for new sites or competitive topics.
- **Your own history**: 12–16 months of Search Console data, if available.
- **Fixed dates**: launches, events, sales periods.

## Data and tools

- **In Slate:** Google Trends isn't in Slate yet. Two Slate sources still help. Semrush keyword data includes a 12-month trend next to each keyword's average volume, and Search Console data on the Pages screen shows your own pages' daily impressions over the last year: your real seasonality for the queries you already rank for.
- **With the Slate MCP server:** Google Trends isn't available through MCP. `keyword_research` with `view: "related"` returns keyword rows that include Semrush's 12-month trend values (the `Td` field) when Semrush provides them; `view: "overview"` gives average monthly volume. One year can't separate a season from a one-off, so use it as a check, not the source. `query_pages` with `view: "list"` finds page ids, and `view: "timeseries"` with `page_id` and `preset: "365d"` gives a page's daily Search Console impressions.
- **Without Slate:** Google Trends CSVs from trends.google.com (up to five terms per comparison), a Trends scraper or API; monthly volume history from Semrush or Ahrefs; Search Console's Performance report, which keeps 16 months.

Google Trends facts to keep in mind: values run 0–100 and are relative to the highest point in that download, not search counts; two separate downloads are not comparable unless they share a term; data is sampled, so repeat pulls differ slightly; low-volume terms show zeros and noise.

## Procedure

1. **Pick the terms and batch them.** One head term per topic. Group into batches of five. To compare scale across batches, put the same anchor term (a mid-volume term in your category) in every batch and rescale each batch to it.
2. **Pull five years.** For each batch, the market's last five years (three at minimum). Trends returns weekly points for that range; average them by calendar month. Record the pull date and settings.
3. **Build each topic's seasonal index.** For each calendar month, average its value across the years. Divide by the average of all twelve months and multiply by 100, so an average month is 100. A month at 140 has 40% more interest than the topic's typical month.
4. **Classify the pattern.** These thresholds are defaults; say so in the output.
   - **Seasonal:** the peak month reaches 130 or more and falls in the same month (plus or minus one) in at least three of the years.
   - **Evergreen:** every month sits between 85 and 115.
   - **One-off spike:** a high peak in a single year only (news, a launch, a viral moment). Don't plan around it.
   - **Rising or falling:** the yearly average moves more than 20% across the period. Note it separately; a topic can be seasonal and rising.
   - **No reliable signal:** too many zeros or no consistent peak.
5. **Cross-check.** Compare the latest year's shape with Semrush's 12-month trend, and with your own Search Console impressions where you rank. If your impressions peak at a different time, check whether your rankings changed; otherwise trust your own data for your own pages.
6. **Find the windows.** For each seasonal topic: the climb starts in the first month that rises above 110 before the peak; the peak is the highest month (or two); the fall is the first month back under 110.
7. **Set the dates.**
   - **New page:** publish by climb start minus the lead time.
   - **Existing page:** refresh 4–6 weeks before the climb (figures, examples, screenshots, the year in the title only if the content changed).
   - **Promotion:** email, social, paid and internal links from the home page during the climb and the peak.
   - **After the peak:** keep the page live and its URL undated (`/black-friday-deals`, not a year in the slug) so it keeps its links for next year.
8. **Build the calendar.** Lay the dates on a month-by-month view for the horizon and flag months where several topics climb at once (capacity).

## Output

```markdown
## Seasonality plan: <market>, next 12 months from <month>
Data: Google Trends <dates pulled>, 5 years, monthly averages of weekly data; Semrush 12-month trend (<date>); Search Console <range>.
Thresholds: seasonal peak ≥130, evergreen 85–115 (defaults).

| Topic | Pattern | Peak month(s) | Index at peak | Climb starts | Long-term trend | New page by | Refresh by | Promote | Evidence |
|---|---|---|---|---|---|---|---|---|---|

### Month by month
- <Month>: publish <topic>; refresh <topic>; promote <topic>

### Not seasonal or no signal
- <topic>: <evergreen / one-off spike in <year> / too sparse>
```

## Quality checks

- Every pattern rests on at least three years of data, with the pull dates and market stated.
- No Trends value is presented as a search count.
- Batches are comparable through a shared anchor term, or the report says they aren't compared.
- One-off spikes are named and excluded from the calendar.
- Every date is derived from a climb start and a stated lead time.
- Where Slate's 12-month trend or your Search Console data disagree with Trends, the disagreement is shown, not hidden.

## Common mistakes

- **Reading one year.** A single year can't tell a season from a news spike.
- **Publishing at the peak.** By then the pages that rank were indexed weeks ago.
- **Comparing separate downloads** as if 60 in one meant the same as 60 in another.
- **Treating the 0–100 index as volume.** Use Semrush or Ahrefs volumes for size, Trends for timing.
- **Ignoring market differences.** Seasons, holidays and fiscal years differ by country.
- **Dated URLs for recurring pages.** A new URL every year throws away last year's links and rankings.

## Related skills

- `editorial-calendar-builder`: put these dates on a calendar with owners and channels.
- `keyword-research`: find and size the topics before timing them.
- `content-refresh`: plan the pre-peak refreshes in detail.
- `newsjacking-planner`: timely angles that don't follow a season.
- `content-strategy`: the pillars and cadence the seasonal plan fits into.
- `integrated-campaign-plan`: a full campaign around the biggest peak.
