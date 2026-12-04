# Sizing methods, sources and a worked example

Reference for `market-sizing`. Load it when choosing how to count (step 2), adjusting a source to your definition, or when the market is new and nobody counts it yet.

## Source order for counts

Use the first that exists for your unit and geography. Record source, publisher, date, and what it counts.

1. **Full counts.** Business registers and statistics offices that publish counts by industry code and size band (for example, business counts by industry and employee band from a national statistics office or census of businesses). Best for "how many companies of type X and size Y in country Z".
2. **Cited statistics.** Industry associations, regulators, licensing bodies (number of licensed clinics, registered agencies, accredited schools).
3. **Directories and platforms.** Platform marketplaces and public directories that state their own totals (stores on a commerce platform, apps in a category, members of a professional body). Note that directories over- or under-cover.
4. **Public company filings.** Customer counts and revenue of listed players, useful for the share lens and the top-down check.
5. **Extrapolated samples.** Count a sample (a few cities, one region, one size band) and scale by a stated rule (per capita, per business). Show the sample, the rule and the result as a range.
6. **Assumptions.** When nothing else exists: write the guess, its basis and the test that would replace it. Confidence: low.

## Adjusting a source to your definition

| Source counts | You need | Adjustment |
|---|---|---|
| Establishments (sites) | Companies | Divide by average sites per company for that size band, or use the company-level table |
| All companies in an industry code | Companies with the problem | Apply a share with a basis (survey, sample of websites, job postings for the role) |
| Employees | Teams or seats | Divide by typical team size for the role; state it |
| Global figure | One region | Use the region's share of the industry from the same source family, not population |
| Last year's count | This year | Keep the year visible; adjust only with a stated growth rate and source |

Never stack adjustments silently: each one is a line in the chain with its own source.

## Formulas

- **TAM value** = accounts with the problem in the TAM geography × yearly value per account.
- **SAM accounts** = TAM accounts in the SAM geography × share passing filter 1 × share passing filter 2 × …
- **SAM value** = SAM accounts × yearly value.
- **SOM, share lens** = SAM accounts × achievable share in the horizon (from comparable players or your own penetration).
- **SOM, capacity lens** = qualified opportunities you can create in the horizon × win rate, capped by the customers you can onboard in the horizon.
- **SOM** = the lower of the two lenses. If one lens has unknown inputs, use the other and flag it. If both are unknown, leave SOM blank.

A filter with no data gets share 1.0 and a flag ("SAM is an upper bound: <filter> not applied"), never 0.

## Value per account

In order of preference: your own average yearly contract value for this segment (from closed deals); your list price × typical seats or usage for this segment; comparable players' published prices for this segment. Use a range when deal sizes vary widely by account size, and size each band separately if one band dominates.

## New categories (no one counts the market yet)

When buyers don't yet buy anything called your category, size the money spent on the current way of doing the job:
- Accounts with the problem × what they spend today on the workaround (hours × loaded cost, agency fees, the tools they combine).
- Then the share of that spend your product could replace, as a stated assumption.

Label this a value-based estimate. It sizes the opportunity, not current buying.

## Worked example (illustrative, fictional, round numbers)

Product: a scheduling tool for independent physiotherapy clinics. Unit: clinic. Currency: EUR.

| Step | Input | Source type | Result |
|---|---|---|---|
| TAM accounts | example: 20,000 independent clinics across 5 countries | statistics office counts by activity code, adjusted from establishments to businesses | 20,000 |
| Yearly value | example: 1,200 per clinic (own average deal) | own data | |
| TAM value | 20,000 × 1,200 | | example: 24 million |
| SAM filter 1 | sells in 2 of the 5 countries today: 45% of clinics | same statistics | 9,000 |
| SAM filter 2 | clinics with 2–15 practitioners (product fit): 60% | sample of 200 clinic websites | 5,400 |
| SAM value | 5,400 × 1,200 | | example: 6.5 million |
| SOM, share lens | comparable tool reached about 8% of its home market in 3 years (public customer count) | filing or press release | 430 clinics |
| SOM, capacity lens | example: 900 qualified opportunities in 3 years × 25% win rate | own funnel data | 225 clinics |
| SOM | the lower | | 225 clinics, example: 270,000 a year |

Reading it: capacity, not demand, limits the next three years. The cheapest way to change the picture is to raise the number of qualified opportunities, not to enter a new country. Top-down check: a published "practice management software" figure would include hospital systems and billing services, so a large gap against it is expected and should be explained, not averaged.
