# Price log: fields, extraction and comparison

Reference for `competitor-pricing-tracker`. Load it when defining the record (step 2), extracting a page (steps 3–4) or building the like-for-like comparison (step 9).

## Fields (one row per plan per check)

| Field | What to record | Notes |
|---|---|---|
| `competitor` | Name as it appears on their site | Keep the spelling fixed across checks |
| `plan` | Plan name exactly as shown | A rename is a "plan" change, not a new competitor plan |
| `price_monthly` | List price billed monthly, per billing unit | Blank if monthly billing isn't offered; never derive it |
| `price_annual_per_month` | Price per month when billed annually | Say whether the page shows it per month or per year |
| `currency` | ISO code (USD, EUR, GBP) | Record the market the page was read from |
| `billing_unit` | seat, user, contact, credit, usage tier, flat, other | Copy their word for it in `limits` if unusual |
| `limits` | Included units and caps (seats, projects, credits, API calls) | Exact numbers as shown |
| `minimums` | Minimum seats, minimum contract length, setup fees | "not stated" when absent |
| `trial` | Free plan, trial length, or none | "14-day trial", "free plan: 3 users" |
| `card_required` | yes, no, not stated | For the trial or free plan |
| `tracked_features` | Each tracked feature: included, add-on, not listed | Keep the list and order fixed |
| `promotion` | Promotion text and end date if shown | Promotions are logged, not compared |
| `contact_us` | yes when the price is "contact sales" | Never fill in a number |
| `source_url` | The page the row came from | |
| `screenshot` | Link to this check's capture | |
| `checked_on` | Date of the check | |
| `change_type` | price, packaging, model, plan, entry, promotion, cosmetic, none | Filled on re-checks |

## Extraction prompt (for a structured page read)

Use the same prompt every time so checks compare cleanly. Example wording:

"List every pricing plan on this page. For each plan return: plan name, monthly price, annual price and whether it is shown per month or per year, currency, billing unit, included limits, minimum seats or contract terms, free plan or trial details and whether a card is required, add-ons with prices, any promotion text, and whether the plan says contact sales. Also return, for each of these features, whether it is included, an add-on or not listed: <your tracked features>. Use null when the page doesn't say."

Then check the result against the screenshot. Typical errors:
- The page shows annual prices by default and the extraction labels them monthly.
- A "from" price is the lowest of a range that depends on seats or usage.
- Feature tables in tabs or accordions don't appear in the text.
- Prices are filled in by a script after load and the text shows a placeholder.

## Comparing two checks

Compare field by field, plan by plan, matching plans by name and position. Rules:
- A field that is blank this time but had a value last time is "not observed", not removed. Confirm on the next check (or a second capture now) before logging a removal.
- A changed number in `price_monthly` or `price_annual_per_month` is a price change. Record both values and the percentage: (new − old) ÷ old.
- A tracked feature moving from "included" on one plan to "included" only on a higher plan is a packaging change.
- A changed `billing_unit` or `minimums` is a model change.
- Text or layout changes with identical fields are cosmetic.

## Like-for-like comparison (periodic report)

Pick three buyer sizes that match your market (for example 1, 10 and 50 seats, or three usage levels). For each competitor and size:
1. Find the cheapest plan that covers the size and your must-have tracked features.
2. Compute the monthly cost on annual billing, including minimum seats and required add-ons.
3. Note anything the number hides (a setup fee, overage pricing, a feature only on request).

| Size | <Comp 1> plan and monthly cost | <Comp 2> plan and monthly cost | You | Notes |
|---|---|---|---|---|

Write "contact sales" where a plan has no public price; never estimate it. Put the check date and source links under the table.

## Example of a classified change (illustrative, fictional)

| Field | Previous check | This check | Change type |
|---|---|---|---|
| Team plan, `minimums` | not stated | 3 seats minimum | model |
| Team plan, SSO | included | not listed (now on Business) | packaging |
| Starter, `price_monthly` | example: 20 USD | example: 24 USD (+20%) | price |

All three are material under the default rules. Before alerting, recapture the page, confirm from the target market, and look for an announcement in the rival's changelog or blog.

## History before you started

The Internet Archive's Wayback Machine often holds dated snapshots of public pricing pages. Use them to reconstruct a rough history, labelled "archived snapshot, <date>". Snapshots can be missing, partial or show a regional variant, so don't treat a gap between snapshots as "no change".
