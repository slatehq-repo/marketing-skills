---
name: abm-target-list
description: "Builds and tiers a target account list for account-based marketing and sales: fit criteria learned from the customers you win and keep, candidates from the CRM (closed-lost, stalled and dormant accounts) and from research, exclusions, a fit score and a timing score per account with the evidence behind every point, and tiers sized to what the team can actually work (one-to-one, one-to-few, one-to-many), delivered as a sheet with owners and a refresh rule. Use when someone asks for an ABM list, a target account list, which accounts to go after, to score or tier accounts, named accounts for a quarter, or a company list for LinkedIn ads. Requires Slate (slatehq.com): CRM data from HubSpot sync and Sheets."
license: MIT
compatibility: "Requires Slate: HubSpot sync (companies, contacts, deals) in the Slate app, plus Sheets, web research and Brand Kit (also through the Slate MCP server). CRM data isn't available through MCP yet: import a CRM export into a sheet instead. Third-party intent data isn't included."
metadata:
  title: "ABM target list"
  category: "Sales enablement, ABM and outbound"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "HubSpot sync, Sheets, Workflows, Web research, Brand Kit and Artifacts in the Slate app; get_brand_context, create_sheet, import_csv_to_sheet, edit_sheet_rows, manage_sheet_columns, execute_sheet, get_sheet_rows, web_research (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/abm-target-list"
  author: "Slate"
  version: "1.0.0"
---

# ABM target list

A ranked sheet of named accounts, each with a fit score, a timing score, the evidence behind both and a tier that decides how much effort it gets. Fit is learned from the customers you already win and keep, not from a wish list of famous logos. Timing comes from your own CRM and from dated public events you can show a rep, never from a score nobody can explain. Tier 1 is capped at what the account owners can actually work each week, which is the step most ABM lists skip and the reason they turn into a generic email to 300 companies.

> **Requires Slate.** This skill runs on your CRM data from HubSpot sync and Sheets from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (CRM data isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Build our ABM list", "which accounts should we target?", "tier our accounts", "score this account list", "named accounts for next quarter", "a company list for LinkedIn ads", "we have 2,000 companies; which 50 matter?"
- Before an ABM program, a quarter's outbound plan, territory planning or a company-list ad campaign.
- Not for defining the ideal customer from scratch: run `icp-and-personas` first.
- Not for a deep read of one account: use `account-research-brief`.
- Not for adding people and emails to the accounts: use `lead-enrichment`.
- Not for watching accounts for new signals every week: use `buying-signals-monitor`.

## What you need

Required:
- **The motion**: new logos, expansion into customers, or win-back. And what tier 1 gets: sales outreach, ads, events, gifts.
- **Capacity**: how many people own accounts, and how many each can work actively. Default: 10 tier 1 accounts per owner.

Ask for, or assume and state:
- **The ideal customer profile** from Brand Kit or `icp-and-personas`. If none exists, step 1 derives one from closed-won deals; confirm it before scoring.
- **Lists the team already has**: event attendees, partner lists, a bought list (only with a stated source and legal basis).
- **Exclusions**: regions you don't serve, partners, competitors, do-not-contact accounts. Current customers are excluded unless the motion is expansion.
- **Size of the list**: default tier 1 = owners × 10, tier 2 = three to five times tier 1, tier 3 = every other account above the fit threshold.

## Data and tools

- **In Slate:** HubSpot sync gives closed-won customers to learn fit from, closed-lost deals with their dates, open deals and their owners, each company's contacts with lifecycle stage, created date and original source, and each company's last activity date. Sheets holds the list, one row per account and a column per criterion, and can run a published workflow on every row (for example, read each account's site and fill industry, model and open roles); pilot ten rows first. Web research checks sites, careers pages and news. Brand Kit gives the profile, products and competitors. Artifacts keep the scoring model write-up.
- **With the Slate MCP server:** `get_brand_context`; `create_sheet` with the columns defined up front; `import_csv_to_sheet` for a CRM export or an existing list; `edit_sheet_rows` (`mode: "add"` or `"update"`); `manage_sheet_columns` to add a workflow column; `execute_sheet` with `scope: "column"`, `selectionMode: "first_rows"` and `rowLimit: 10` for the pilot, then `selectionMode: "remaining_rows"`, and `"failed_rows"` for retries; `get_sheet_rows` to read results; `web_research` (`scrape`, `google_search`) for spot checks. CRM data isn't available through MCP: export companies, contacts and deals from the CRM and import them.
- **Without Slate:** a CRM export and a spreadsheet, the agent's web search for research. Use paid intent or technographic data only if the team already has it, and label its source in the sheet.

Not available in Slate: third-party intent data, job-board feeds and LinkedIn company data. Read hiring from each company's own careers page.

## Procedure

1. **Learn fit from your wins.** Pull closed-won deals from the last 24 months and keep the customers still active. For each, note industry, size band, region, business model, use case and any tool that matters (one you integrate with or replace). Traits shared by at least 60% of them are fit criteria; usually three to six. Repeat for closed-lost and churned accounts: a trait common in losses and rare in wins is a disqualifier. With fewer than 15 wins, take the profile from Brand Kit and mark every criterion "assumed".
2. **Write the model before scoring anything.** Defaults, adjusted to the motion and written into the sheet's notes:

   | Fit (100) | Points | Scoring |
   |---|---|---|
   | Industry | 25 | match 25, adjacent 12, other 0 |
   | Size band | 25 | in band 25, one band off 12, other 0 |
   | Model and use case | 20 | match 20, partial 10 |
   | Tool fit | 20 | uses a tool you integrate with or replace 20 |
   | Region | 10 | served 10, partly 5 |

   | Timing (100, capped) | Points | Source and window |
   |---|---|---|
   | New contacts or a lifecycle stage moved to lead or later | 30 | CRM, last 90 days |
   | Closed-lost on timing or budget, not fit | 20 | CRM, 6–18 months ago |
   | Open roles that would use or buy your product | 20 | careers page, open now |
   | Funding, acquisition, new leader in the buying team, launch or expansion | 20 | news, last 6 months |
   | Uses a competitor | 10 | their site or job ads, current |

   A hard disqualifier excludes the account whatever it scores. An unknown scores 0 and is flagged.
3. **Gather candidates**, about three to five times the number you'll keep. First the CRM: closed-lost 6–18 months ago, stalled opportunities, companies with contacts but no deal, former customers for win-back. Then lookalikes of your ten best customers: partner directories, integration marketplaces, industry associations, conference sponsor lists. Then lists the team already has.
4. **Clean.** Dedupe on domain, never on name. Merge subsidiaries into the parent when the parent buys centrally. Remove exclusions. Accounts with an open deal stay on the sheet as "in pipeline" with the owner's name; marketing doesn't target them without that owner's yes.
5. **Fill the evidence.** One column per criterion and signal: the value, its source (CRM field or URL) and the date. Run the research on ten rows, check every cell by hand, fix the instructions, then run the rest. An account with two or more unknown fit criteria goes to "needs research", not into a tier.
6. **Tier.**
   - **Tier 1 (one-to-one):** fit 75+ and timing 40+, ranked by fit plus timing, ties broken by likely deal size. Capped at capacity; the overflow drops to tier 2.
   - **Tier 2 (one-to-few):** fit 75+ with timing under 40, or fit 60–74 with timing 40+. Group into clusters of 10–30 that share an industry or use case; one message per cluster.
   - **Tier 3 (one-to-many):** fit 60–74, timing under 40. Ads and nurture.
   - **Not now:** fit under 60. Kept, rescored each quarter.
7. **Assign owners and first actions.** Every tier 1 account gets an owner and a first action within two weeks (an `account-research-brief`, then outreach). Each tier 2 cluster gets a message angle. Tier 3 goes to ads or nurture.
8. **Check with sales.** Show the top 20 to two account owners. Record the reason for every veto; if a reason repeats, it becomes a disqualifier or a weight change.
9. **Set the refresh.** Timing signals expire. Recheck tiers 1 and 2 monthly and the rest quarterly. A tier 1 account with no engagement after 90 days drops a tier. Each quarter, compare pipeline created per account by tier: if tier 1 doesn't beat tier 3, the model isn't predicting anything, so revisit the weights.

## Output

The sheet, plus a one-page summary.

```markdown
## ABM target list: <motion>, <date>
Fit learned from <N> active customers won <date range> (or: assumed from Brand Kit). Weights in the sheet notes.
Capacity: <N> owners × <N> = <N> tier 1 accounts.

| Tier | Accounts | Play | Owner |
|---|---|---|---|
| 1 one-to-one | <N> | brief, personal outreach, ads | <names> |
| 2 one-to-few | <N> in <N> clusters | cluster message, ads | <names> |
| 3 one-to-many | <N> | ads, nurture | marketing |
| Needs research | <N> | | |
| Excluded | <N> (customers <N>, open deals <N>, other <N>) | | |

### Tier 1
| Account | Domain | Fit | Timing | Why now (signal, date, source) | Owner | First action |

### Tier 2 clusters
- <cluster>: <N> accounts, shared trait <…>, angle <…>

### Refresh
Monthly: tiers 1–2 timing. Quarterly: full rescore, pipeline by tier.
```

Sheet columns: account, domain, candidate source, industry, size band, region, model, tool fit, one score column per fit criterion, fit total, one value-source-date column per timing signal, timing total, tier, cluster, CRM status, deal owner, account owner, notes, last checked.

## Quality checks

- Fit criteria trace to a stated number of active customers, or are marked "assumed".
- Every timing point has a source and a date inside its window.
- No current customers (unless expansion), competitors, partners or do-not-contact accounts.
- Accounts with open deals are flagged with their owner.
- Deduped on domain; parents and subsidiaries handled once.
- Tier 1 is no larger than capacity.
- Unknowns are flagged, not guessed, and "needs research" is counted.
- The pilot rows were checked by hand before the full run.

## Common mistakes

- **Dream logos.** The biggest brands in the market instead of lookalikes of who buys and stays.
- **Two hundred one-to-one accounts.** Nobody can personalise that many; they all get the same email.
- **Scores nobody can explain.** A rep should see why an account is tier 1 in one line of evidence.
- **Ignoring your own CRM.** Closed-lost and stalled accounts are often the warmest on the list.
- **A list made once.** Timing decays in weeks; a January list is stale by April.
- **Separate lists for marketing and sales.** One sheet, owners named, open deals respected.
- **Firmographics only.** Fit says who could buy; timing says who might buy now. Use both.

## Related skills

- `icp-and-personas`: define fit before scoring accounts.
- `account-research-brief`: a one-page brief per tier 1 account.
- `lead-enrichment`: the people and contact details at each account.
- `linkedin-ads-plan`: upload the tiers as company lists.
- `linkedin-outreach-campaign`: reach the people at tier 1 and 2 accounts.
- `buying-signals-monitor`: keep timing scores current.
- `marketing-pipeline-report`: pipeline and win rates by tier.
