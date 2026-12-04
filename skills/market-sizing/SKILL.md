---
name: market-sizing
description: "Estimates TAM, SAM and SOM with every number traceable: a bottom-up count of buying accounts times their yearly value as the main method, published market figures only as a cross-check, the filters from TAM to SAM listed one by one, and a SOM bounded by both achievable share and sales capacity, with sources, assumptions, ranges and confidence shown. Use when someone asks how big a market is, for TAM SAM SOM, a market size for a pitch deck or business plan, whether a segment is big enough to enter, or to compare the size of segments."
license: MIT
compatibility: "Any AI agent. Web search finds the counts and statistics; without it the model runs only on figures the user supplies, labelled as such. A spreadsheet helps for the model."
metadata:
  title: "Market sizing"
  category: "Competitive and market intelligence"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, get_brand_context, import_csv_to_sheet, edit_sheet_rows, create_artifact (Slate MCP); Web research, Brand Kit, HubSpot sync and Sheets in the Slate app"
  homepage: "https://slatehq.com/skills/market-sizing"
  author: "Slate"
  version: "1.0.0"
---

# Market sizing

Produces TAM, SAM and SOM that hold up to questions: how many accounts could buy, how many you can serve today, and how many you can realistically win in a set period, each multiplied by what one customer is worth a year. The main method counts accounts from the bottom up; published "the market is worth X billion" figures are used only as a cross-check, because they usually measure a wider market than the one you sell into. Every input says where it came from (a count, a cited statistic, your own data or an assumption), and the result shows ranges and confidence instead of one confident number.

## When to use

- "How big is the market for <product>", "TAM SAM SOM", "market size for our pitch deck", "is <segment> big enough to go after", "compare segment sizes", "what's our addressable market in <country>".
- Before entering a market, choosing a first segment, raising money or writing a business plan.
- Not for who the players are: use `market-map`.
- Not for a forecast of your own pipeline or revenue: use `marketing-forecast`.
- Not for search demand: use `keyword-research`. Search volume measures interest, not buyers.

## What you need

Required:
- **The product and the buyer**: what is sold, to which kind of account, and the buying unit (company, team, location, household).
- **Geography**: where you could ever sell (TAM) and where you can sell today (SAM).
- **Yearly value of one customer**: average contract value or revenue per account per year. A range is fine.

Ask for, or assume and state:
- **Segments** to size separately (2–4), when a comparison is wanted.
- **Serviceability filters**: language, company size your product fits, required integrations, regulation.
- **Win rate** on qualified opportunities, **opportunities you can create** per year, and how many new customers sales and onboarding can take on.
- **Horizon** for SOM. Default: 3 years, stated.
- **Currency and year** for every figure.

## Data and tools

- **In Slate:** Brand Kit gives products, pricing, ICP and markets. Web research finds and reads the sources for counts: statistics offices and business registers, industry associations, public company filings, platform directories, analyst summaries. HubSpot sync (app only) gives your deals and pipeline, from which come real deal sizes, win rates and deals closed per quarter: the best inputs for value and SOM. Sheets hold the model so each input can be changed and traced.
- **With the Slate MCP server:** `get_brand_context` for products and markets. `web_research` with `action: "google_search"` to find statistics ("number of <business type> in <country>", "<industry> companies by employee size") and `action: "scrape"` to read and quote them. `import_csv_to_sheet` and `edit_sheet_rows` to keep the model in a sheet; `create_artifact` for the write-up. CRM data isn't available through MCP: give deal size, win rate and deals per quarter directly.
- **Without Slate:** the agent's web search and fetch for sources; the user's own figures for value, win rate and capacity; a spreadsheet for the model.

## Procedure

1. **Define the market in one sentence**: who buys, to do what, where, and the unit. For example: "marketing teams at B2B software companies with 50–1,000 employees in North America and Europe, buying one platform per company". Everything after counts that unit.
2. **Count TAM from the bottom up.** Accounts that have the problem and could buy, in the TAM geography, times yearly value. Use the best count available, in this order: a full count (business register or census by industry code and size band), a cited statistic, a directory or platform count, then a sample extrapolated by a stated rule. Record the source, its date and exactly what it counts, and adjust when its definition differs from yours (establishments are not companies). Rules and adjustments: `references/sizing-methods.md`.
3. **Cross-check from the top down.** Find one to three published market figures for the category and note what each includes (services, hardware, adjacent categories), its year and currency. If your bottom-up TAM differs by more than about three times, find and write down the reason. Never average the two: the published figure checks your count, it doesn't replace it.
4. **Narrow to SAM.** Apply each filter that limits what you can serve today, one at a time, as a share with its source: the geography you sell in, language, company size your product fits, required integrations or tech stack, regulatory fit. Show the chain: TAM accounts × share 1 × share 2 = SAM accounts. A filter without data becomes a stated assumption with low confidence and a note on how to measure it.
5. **Estimate SOM two ways and keep the lower.**
   - **Share lens**: SAM accounts × the share comparable players reached in a similar period (from their public customer counts, with sources), or your own penetration in a segment you already know.
   - **Capacity lens**: qualified opportunities you can create in the horizon × win rate, capped by the customers sales and onboarding can take on.
   Say which lens set the limit. When an input is unknown, leave SOM blank and say what's missing; never fill it with "1% of the market".
6. **Put values and ranges on it.** Multiply accounts by yearly value at each level. Where inputs are ranges, show low and high. Mark confidence per level: high (full count or cited statistic, your own deal data), medium (extrapolated or a single source), low (built on assumptions).
7. **Test sensitivity.** Name the two or three inputs that move the result most (usually yearly value, one SAM filter and win rate) and show the result with each at its low and high value.
8. **Compare segments when asked.** Same method for each segment, side by side, ranked by SOM value (or SAM value when SOM can't be estimated for all of them), with confidence.
9. **Name what would sharpen it.** The cheapest next count or data pull that would raise the lowest-confidence input.

## Output

```markdown
## Market size: <market definition>, <date>
Unit: <account type>. Currency and year: <…>. SOM horizon: <months>.

### Summary
| Level | Accounts | Yearly value per account | Market value (low–high) | Confidence |
| TAM | | | | |
| SAM | | | | |
| SOM | | | | |
SOM limited by: <share lens / capacity lens>.

### How each number was built
- TAM: <count> (<source, date>) × <value> = <…>
- SAM: <TAM accounts> × <filter 1 share (source)> × <filter 2 share (source)> = <…>
- SOM: share lens <…>; capacity lens <…>; SOM = the lower.

### Top-down cross-check
| Source | Figure | Year | What it includes | Gap against bottom-up, and why |

### Assumptions
| # | Assumption | Basis | Confidence | How to test it |

### Sensitivity
| Input | Low | High | SOM value at low | SOM value at high |

### Segment comparison (when sized)
### Sources
```

For a slide: one line per level with its unit and year, the market definition, and the main assumption.

## Quality checks

- The definition names the buyer, the job, the geography and the unit.
- Every count and statistic has a source, a date and what it measures.
- The published figure appears only as a cross-check, with the reason for any gap.
- SAM filters are listed one by one, each with its share and source.
- SOM shows both lenses and which one set the limit.
- Ranges and confidence are shown; assumptions are labelled as assumptions.
- Currency and year are the same across all inputs.
- No number was invented to fill a gap.

## Common mistakes

- **An analyst headline as TAM.** "A 40-billion market" usually includes products and services you don't sell. Count your buyers instead.
- **"If we get just 1%".** A share picked from the air isn't SOM. Use comparable players or your sales capacity.
- **Users instead of buyers.** Ten users in one company are one account when the company buys.
- **Search volume as market size.** Searches show interest, not the number of buyers or what they spend.
- **Mixed years and currencies.** Normalise before multiplying.
- **One number, no range.** A point estimate hides how far the inputs could move it.

## Related skills

- `market-map`: who serves each segment you've sized.
- `icp-and-personas`: define the accounts behind the SAM filters.
- `gtm-plan`: turn the chosen segment into a go-to-market plan.
- `marketing-forecast`: forecast your own pipeline once the target is set.
- `pricing-strategy`: when the yearly value per account is the open question.
- `abm-target-list`: turn the SAM into a named account list.
