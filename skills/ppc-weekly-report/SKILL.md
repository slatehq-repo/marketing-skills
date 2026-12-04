---
name: ppc-weekly-report
description: "Writes one short weekly note on Google Ads: spend, conversions and CPA or ROAS against target and the trailing four weeks, month-to-date pacing against budget, what moved and why (traced through CPC, conversion rate, impression share, auction insights and search terms), last week's account changes and who made them, wasted spend, wins, and three to five actions with owners. Small moves stay out; data freshness and conversion lag are stated. Meta, LinkedIn or Microsoft Ads can be added from exports. Use when someone asks for a weekly PPC report, a Google Ads weekly update, how paid search did last week, a Monday ads note, or to set up a recurring paid media report. Requires Slate (slatehq.com): Google Ads data, plus Schedules and Signals for the weekly run."
license: MIT
compatibility: "Requires the Slate app: Google Ads (performance, search terms, auction insights, pacing, change history), and Schedules and Signals for the weekly run and alerts. None of these is available through the Slate MCP server yet. Other ad platforms come in as exports."
metadata:
  title: "PPC weekly report"
  category: "Paid media"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Google Ads, Schedules, Signals, Sheets and Artifacts in the Slate app; import_csv_to_sheet, create_artifact, share_artifact (Slate MCP) for exports and the note"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ppc-weekly-report"
  author: "Slate"
  version: "1.0.0"
---

# PPC weekly report

Writes the Monday note a paid search lead or a founder actually reads: one screen that says whether last week hit target, whether the month will land on budget, what moved and why, what changed in the account, where money was wasted and the three to five things to do this week. Every number carries its period and comparison, small moves stay out, and a cause is named only when the data shows it. It reads Google Ads through Slate and adds Meta, LinkedIn or Microsoft Ads from exports when you run them. The note recommends; it never changes the account.

> **Requires Slate.** This skill runs on your Google Ads account data (spend, conversions, search terms, auction insights, budget pacing and change history) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Google Ads data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Weekly PPC report", "Google Ads weekly update", "how did paid search do last week?", "Monday ads note", "set up a weekly paid media report", "send me the ads numbers every Monday".
- Every week, once targets and budgets are agreed. The first run sets the baseline.
- Not for a full account review: use `google-ads-audit`.
- Not for a list of evidence-backed improvements: use `google-ads-opportunities`.
- Not for negatives and new keywords from search terms: use `search-terms-mining`.
- Not for daily budget alerts: use `budget-pacing-monitor`.
- Not for every channel together: use `weekly-marketing-report`.

## What you need

Required:
- **The Google Ads account**, connected in Slate. With several accounts, say which; each is reported in its own currency.
- **Monthly budget** and **target CPA or ROAS**, per account or per campaign type.
- **The conversions that count**: the primary conversion actions. Secondary actions are reported apart, never added in.

Ask for, or assume and state:
- **Reporting week**: default the last full Monday–Sunday in the account's time zone.
- **Reader**: an executive (summary only) or the PPC team (full detail). Default: summary on top, detail below.
- **Known events**: promotions, launches, site or tracking changes, holidays.
- **Other platforms**: Meta, LinkedIn or Microsoft Ads exports (campaign, day, spend, impressions, clicks, conversions, conversion value) if they belong in the note.
- **Materiality thresholds**, if the team has its own. Default: step 4.
- **Delivery**: day, time, time zone and recipients for the scheduled run.

## Data and tools

- **In Slate:** Google Ads (app only) gives spend, impressions, clicks, conversions and conversion value by account, campaign, ad group, ad and keyword, with device, location, hour and conversion-action splits; search terms; auction insights (Slate keeps weekly snapshots, because Google can't backfill them); budget pacing for the month; the account's change history with who made each change; Google's own recommendations; and how fresh the data is. Schedules (app only) run the report every week; Signals (app only) send the owner a short alert only when something material changed. Changes the report recommends can be proposed in the app and are made only after the owner approves each one. Sheets hold other platforms' exports; Artifacts keep each week's note for next week's comparison.
- **With the Slate MCP server:** Google Ads data, Schedules and Signals aren't available through MCP yet; use the Slate app. `import_csv_to_sheet` loads other platforms' exports; `create_artifact` and `share_artifact` store and share the note.
- **Without Slate:** Google Ads access through its API or scheduled report emails (campaigns by day, search terms, change history), a spreadsheet, and a scheduler or a weekly reminder.

## Procedure

1. **Fix the frame and check freshness.** Week = last full Monday–Sunday in the account time zone, compared with the week before and the trailing four-week average; month to date for pacing. Confirm the data is complete through Sunday. Days not yet synced are unknown, not zero, and the note says "data through <date>". Conversions for the last few days are still arriving, so mark the latest days' CPA as provisional.
2. **Headline numbers per account**: spend, conversions (primary actions only), CPA, conversion value and ROAS when value is tracked, clicks, CTR, CPC, conversion rate and search impression share. Compute ratios from totals (total spend ÷ total conversions), never by averaging campaign ratios, and never add up accounts in different currencies.
3. **Pacing.** Month-to-date spend against budget to date, and the month-end projection at the last seven days' daily rate. On track at 95–105%; watch at 85–95% or 105–115%; act outside that.
4. **Keep only material moves.** A change is material when it moves at least 20% against the four-week average and is worth at least one target CPA or 5% of weekly spend, whichever is larger. Everything else stays out of the note.
5. **Explain each material move through its parts.** CPA = CPC ÷ conversion rate. If CPC moved, read auction insights (a new competitor, more overlap or outranking) and impression share lost to rank or to budget. If conversion rate moved, read the device and location mix, the search terms mix, the landing page, and conversion actions edited in the change history. Name a cause only when the data shows it; otherwise write "cause not visible in the data".
6. **List last week's changes** from the change history: budgets, bid strategies and targets, new or paused campaigns, ads and keywords, with who and when. Link a move to a change only when the timing fits, and call it "likely". After a bid strategy or target change, allow for the learning period before judging it.
7. **Waste and wins.** Waste: campaigns, ad groups or keywords that spent at least two target CPAs with no conversion this week, and the five search terms with the most spend and no conversion (hand them to `search-terms-mining`). Wins: anything with CPA at least 20% better than target on five or more conversions.
8. **Other platforms, if supplied.** The same table from each export, labelled with its export date and attribution setting, in separate rows rather than blended into Google's totals.
9. **Actions.** Three to five, each with an owner, the expected effect and whether it needs approval. The report changes nothing.
10. **Schedule and alert.** Set the weekly run in Schedules (for example, Monday 08:00 in the team's time zone). Set Signals to alert the owner between reports only when the month-end projection is above 115% or below 85% of budget; a campaign that normally converts records no conversions for two days while clicks continue; CPA runs above 1.5 times target for three days; or conversions drop to zero across the account (treat it as a tracking fault until proven otherwise).

## Output

```markdown
## PPC weekly: <account>, week of <Monday date>
Data through <date> (<time zone>). Currency: <code>. Targets: CPA <x> / ROAS <y>. Budget: <monthly>.

**Verdict:** <one sentence: on or off target, on or off budget, the one thing to act on>

| Metric | Last week | Week before | 4-week average | vs target |
|---|---|---|---|---|
| Spend | | | | |
| Conversions | | | | |
| CPA / ROAS | | | | |
| Conversion rate | | | | |
| CPC | | | | |
| Search impression share | | | | |

**Pacing:** <MTD spend> of <budget to date> (<%>); month-end projection <x> (<%>): <on track / watch / act>.

**What moved and why** (material only)
- <campaign>: <metric> <from → to> (<%>, worth <amount>). Driver: <CPC / conversion rate / impression share>. Evidence: <auction insights; change on <date> by <who>; search terms>. Or: cause not visible in the data.

**Changes last week:** <date, who, what>
**Waste:** <entity, spend, 0 conversions> · **Wins:** <entity, CPA, conversions>

**Actions this week**
1. <action>; owner <name>; expected effect <…>; needs approval: <yes/no>

**Data notes:** <provisional days, missing syncs, other platforms' export dates>
```

## Quality checks

- Every number names its period, comparison and currency; the data-through date is stated.
- Ratios come from totals; no averaged rates; no mixed currencies.
- Only material moves appear, and each has a driver or "cause not visible in the data".
- The latest days' CPA is marked provisional.
- Every change listed comes from the change history, with date and author.
- Actions are recommendations; nothing was changed in the account.

## Common mistakes

- **Reporting every wiggle.** A 6% move on a small campaign is noise; the threshold keeps the note readable.
- **Treating missing days as zero.** A partial sync looks like a collapse; check freshness first.
- **Blaming the last change.** A timing fit is "likely", not proof; check which component moved.
- **Averaging CPAs across campaigns.** Weight by volume: total spend over total conversions.
- **Counting secondary conversions.** Micro-conversions inflate results and hide a real drop.
- **Judging a bid strategy change in its first days.** Let the learning period pass first.

## Related skills

- `budget-pacing-monitor`: daily spend against plan, with alerts before month end.
- `google-ads-opportunities`: evidence-backed improvements filed for review.
- `search-terms-mining`: negatives and new keywords from the waste list.
- `google-ads-audit`: a full review when the weekly note keeps flagging the same problems.
- `google-ads-recommendations-triage`: accept or dismiss Google's own suggestions.
- `weekly-marketing-report`: every channel in one note.
