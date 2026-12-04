# Routine rules: thresholds, de-duplication, instruction template

Read this at step 4 (thresholds), step 6 (writing the instruction) and step 10 (tuning).

## Starting thresholds

These are starting points to agree with the owner, not benchmarks. Tune them after four runs. Every relative threshold has a floor so small numbers can't trigger it.

| Check | Source in Slate | Compare | Alert when (example starting point) | Floor |
|---|---|---|---|---|
| Organic clicks to key pages | Pages (Search Console) | Last complete 7 days vs the 7 before, window ending a few days back | Down 25% or more | Page had 200+ clicks in the earlier week |
| Key event conversions from organic | Pages (GA4) | Same as above | Down 30% or more | 20+ conversions in the earlier week |
| AI share of voice | AI Tracker | This week's runs vs the 4-week average, same prompt set | Down 5 percentage points or more | 20+ tracked prompts in the set |
| Brand dropped from AI answers | AI Tracker | Same prompt, this run vs last run | Was mentioned on 2 runs in a row, now not mentioned | Prompts labelled as buying-stage or brand prompts only |
| New domain cited for your prompts | AI Tracker citations | This week vs last 4 weeks | A domain cited 3+ times that wasn't cited before | — |
| Key page regression | Page audit, web research | Today vs the stored baseline | Any change to: status code, noindex, canonical, title, H1 | Only the named key pages |
| Competitor pricing page | Web research (scrape) | Today vs the stored text | A price, plan name or plan limit changed | Ignore whitespace and date stamps |
| Rankings for priority keywords | Keyword Tracker | This week vs last week | Lost 3+ positions out of the top 10 | Keyword has 100+ searches a month |
| Ad spend pacing | Google Ads | Spend to date vs plan to date | 15% or more over or under plan | Campaigns with a plan over a set budget |
| AI crawler errors | Bot Analytics | This week vs last | Error share doubles | 100+ crawler requests in the week |

For yes/no facts (a noindex tag, a changed canonical, a new price), any change is material; the floor is the scope (only named pages, only named competitors).

## De-duplication

Build a key from the fact, not the message: `<check>|<item>|<direction>|<period>`. Examples: `clicks|/pricing|down|week-14`, `noindex|/demo|added|open`.

- Before sending, look up the key in the log. If an alert with the same key exists and the issue is still open, don't send again.
- Send again only when the issue worsens by another threshold step (down 25%, then down 50%), or when it resolves (one short "back to normal" note, if the owner wants those).
- Mark issues closed in the log when the metric returns inside the threshold on two runs.

## Log columns

`date | check | item | value | comparison value | change | threshold | floor met (yes/no) | status (ok / alert / no data / open / closed) | dedupe key | alert sent (yes/no)`

One row per check per item per run. Quiet runs still write their rows: that's what lets the next run compare and lets the owner see the routine is working.

## Standalone instruction template

The saved instruction runs with no chat history. Name everything. Leave out cadence words (weekly, every Monday, at 9am); the schedule settings hold the timing.

```text
Goal: check <what> for <brand> and alert <owner> only on material change.

1. Read <source> for <exact scope: these URLs / the prompts in topic "<name>" / these competitors' pricing URLs>.
2. Compare <the last complete 7 days ending 3 days ago> with <the 7 days before>.
3. For each item, apply: alert when <threshold>, only if <floor>. For <yes/no facts>, any change is material.
4. If a source returns no data, write "no data" for those items. Alert only if the previous run also had "no data".
5. Append one row per item to the log at <sheet or artifact link> with these columns: <columns>.
6. Before alerting, build the key <check|item|direction|period> and skip it if the log already has it open.
7. If at least one item crosses its threshold, send one Signal to <owner>: urgency <urgent only if …; otherwise normal>. Title: what changed and where. Body: value then and now, the period, the threshold crossed, the likely cause if you checked it, and a link. Put the action first.
8. If nothing crosses a threshold, send nothing.
Report at the end of the run: items checked, alerts sent, items with no data.
```

## Tuning after four runs

| What happened | Change |
|---|---|
| Alerts the owner ignored | Raise the floor or the threshold, or drop the check |
| A change the owner cared about with no alert | Lower the threshold, or widen the scope |
| Repeated "no data" | Check the connection; fix it before tuning anything else |
| Alerts arrive before the data is complete | Move the run later or end the window further back |
