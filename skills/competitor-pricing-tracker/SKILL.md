---
name: competitor-pricing-tracker
description: "Keeps a dated record of competitors' pricing and packaging (plans, prices, billing units, limits, what each tier includes, trials and promotions), re-checks the pages on a schedule, classifies each change (price, packaging, model, plan, entry offer, promotion, cosmetic) and alerts the owner only when something material moved, with before and after values, a screenshot and the assets to update. Use when someone asks to track or monitor competitor pricing, get told when a competitor changes prices, see how a rival's plans changed over time, or keep battlecards and comparison pages current. Requires Slate (slatehq.com): scheduled page checks with dated screenshots, a price log and alerts."
license: MIT
compatibility: "Requires Slate for the scheduled re-check and alerts (Schedules and Signals, in the Slate app). Page reads, screenshots and the price log also work through the Slate MCP server for on-demand checks. Without Slate, one check runs with any agent's web fetch; repeating it needs a scheduler you set up."
metadata:
  title: "Competitor pricing tracker"
  category: "Competitive and market intelligence"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "web_research, screenshot_page, import_csv_to_sheet, get_sheet_rows, edit_sheet_rows, create_artifact, save_recipe, run_recipe, get_brand_context (Slate MCP); Schedules, Signals, Web research, Screenshot, Sheets, Recipes and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/competitor-pricing-tracker"
  author: "Slate"
  version: "1.0.0"
---

# Competitor pricing tracker

Pricing pages change quietly: a seat minimum appears, a feature moves up a tier, a free plan loses a limit. This skill records each competitor's plans in a fixed structure with a screenshot, re-checks the pages on a cadence, compares them field by field and raises an alert only when something material changed. Battlecards, comparison pages and your own pricing decisions then work from current facts, and every price in the log traces to a URL, a capture date and a screenshot.

> **Requires Slate.** This skill runs on scheduled checks of competitor pricing pages, with dated screenshots, a price log and alerts, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, where Schedules repeat the check, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client for on-demand checks.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Track competitor pricing", "tell me when <competitor> changes its prices", "monitor rival pricing pages", "how has <competitor>'s pricing changed", "keep the battlecard pricing current", "did anyone change packaging this quarter".
- Before your own pricing change, during a launch season, or when reps hear about a rival's new plan.
- Not for a one-off read of a rival's whole offer and funnel: use `competitor-teardown`.
- Not for setting your own prices: use `pricing-strategy`.
- Not for a weekly roundup of all competitor news: use `competitor-weekly-digest`.

## What you need

Required:
- **Competitors**: 2–8, from Brand Kit or the user.
- **Pages per competitor**: the pricing page, plus the plan comparison page, add-ons page or limits doc where they exist. Find them if they're missing.

Ask for, or assume and state:
- **Cadence**: weekly for close rivals in a fast-moving market, monthly otherwise. Default: monthly.
- **Market**: the country and currency to read. Pricing pages often vary by visitor location.
- **Tracked features**: the 5–10 features or limits whose tier placement matters to your buyers (SSO, seats, API access, usage caps). Default: the rows of your own plan table.
- **Owner and channel** for alerts, and what counts as material (defaults in step 6).

## Data and tools

- **In Slate:** Web research reads each pricing page; Screenshot keeps a dated, full-length capture as evidence; Sheets hold the price log, one row per plan per check. Schedules (app only) repeat the check at your cadence, and Signals (app only) send the owner a short alert only when a material change is found. Brand Kit lists the competitors; Recipes save the check so anyone can rerun it.
- **With the Slate MCP server:** `web_research` with `action: "scrape"`, `extract_mode: "json"` and a prompt naming the fields in step 2; `screenshot_page` with `screenshot_type: "fullPage"`; `import_csv_to_sheet` for the first log, `get_sheet_rows` to read the previous check and `edit_sheet_rows` with `mode: "add"` to append the new rows; `create_artifact` for the change report; `save_recipe` and `run_recipe` to rerun the check on demand; `get_brand_context` for the competitor list. Schedules and Signals aren't available through MCP yet: set the cadence in the Slate app, or use one of the options below.
- **Without Slate:** one check works with any agent's web fetch plus a browser screenshot; keep the log as a CSV file. To repeat it, run the agent headless with this skill from a scheduled job (cron, or a CI workflow on a weekly schedule) that appends the new rows and writes a change note, or set a recurring reminder and run it by hand. For prices before you started tracking, dated snapshots in the Internet Archive's Wayback Machine give a partial history.

## Procedure

1. **Set the watch list.** Per competitor: page URLs, market, cadence and owner. Note pages that need a monthly/annual toggle or only show prices after a script runs.
2. **Define the record.** One row per plan per check, with the fields in `references/price-log.md`: plan, monthly list price, monthly price when billed annually, currency, billing unit, included units and limits, minimums (seats, contract length), free plan or trial (length, card required), each tracked feature (included, add-on or not listed), add-ons, promotion text, a "contact us" flag, source URL, screenshot link, check date.
3. **Take the baseline.** Capture each page (text and full screenshot) and extract the record. Check the extraction against the screenshot: toggles, tabs and "from" prices cause most errors. Anything unclear is "not observed", never a guess.
4. **Re-check at the cadence.** Capture again and extract the same fields the same way.
5. **Compare field by field** with the previous check and classify each difference:
   - **Price**: list price up or down, with both values and the percentage.
   - **Packaging**: a tracked feature or limit moved between tiers, or a limit changed.
   - **Model**: billing unit changed (seat to usage, flat to seat), minimums added or removed.
   - **Plan**: a plan added, removed or renamed.
   - **Entry offer**: free plan or trial added, removed or shortened, or a card now required.
   - **Promotion**: a time-limited discount or offer.
   - **Cosmetic**: copy or design only; nothing a buyer gets or pays changed.
6. **Decide what's material.** By default: any list price change on a plan your buyers use; any packaging change that touches a tracked feature; any model, plan or entry-offer change; a promotion still running after 30 days. Cosmetic changes and short promotions go in the log only.
7. **Verify before alerting.** Capture once more and compare with the screenshot. Rule out a regional or test variant (different currency, region banner, or a change that disappears on the next capture). Look for the rival's own announcement in its changelog or blog. Mark the change "confirmed" or "single observation".
8. **Alert, briefly.** Only for material, verified changes: what changed (before and after), the window it happened in, the evidence, and which of your assets it affects (a battlecard, a comparison page, open deals). No guesses about motive.
9. **Report periodically.** Monthly or quarterly: every change in the period, a like-for-like price comparison at three sizes (for example 1, 10 and 50 seats, or your real unit), and which assets were updated.

## Output

Alert (only for material changes):

```markdown
**Pricing change: <Competitor>, detected <date>** (<confirmed / single observation>)
- What: <plan>, <field>: <before> → <after> (<+/-%>)
- When: between <previous check date> and <this check date>
- Evidence: <URL>, screenshot <link>
- Update: <battlecard / comparison page / sales note>
```

Price log (sheet or CSV), one row per plan per check:

```
competitor,plan,price_monthly,price_annual_per_month,currency,billing_unit,limits,minimums,trial,card_required,tracked_features,promotion,contact_us,source_url,screenshot,checked_on,change_type
```

Periodic report: the change table, the like-for-like comparison at three sizes with its date, open questions ("single observation" changes to recheck).

## Quality checks

- Every price traces to a URL, a check date and a screenshot.
- Extracted rows were checked against the screenshot for toggles, tabs and "from" prices.
- Each change is classified, with before and after values.
- Alerts went out only for material, verified changes; cosmetic ones stayed in the log.
- A field that is "not observed" once isn't logged as removed until a second check confirms it.
- No motive is attached to a change.
- Cross-competitor comparisons use the same billing period, size and currency.

## Common mistakes

- **Alerting on everything.** Alerts for copy edits train the team to ignore the channel. Use the materiality rules.
- **Monthly and annual mixed up.** Many pages default to annual prices. Record both and the toggle state.
- **Trusting memory or a cached page.** Use this check's capture only.
- **Missing regional pricing.** A "change" can be a different region's page. Confirm from the target market.
- **Deal quotes in the log.** An enterprise price a rep heard in a deal goes on the battlecard as "reported in a deal, <date>", not in the list-price log.
- **Logging in or posing as a buyer.** Track public pages only.

## Related skills

- `competitor-teardown`: a full read of one rival's offer and funnel.
- `battlecard-builder`: the sales card whose pricing section this log keeps current.
- `alternatives-page-builder`: public comparison pages that need current prices.
- `pricing-strategy`: decide what to do about your own pricing.
- `competitor-weekly-digest`: all competitor moves, not just pricing.
- `scheduled-routines`: other recurring checks in the same workspace.
