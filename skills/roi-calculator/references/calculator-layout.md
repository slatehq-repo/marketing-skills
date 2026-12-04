# Calculator layout, formulas and a worked example

Read this when building the calculator (steps 2–10).

## Tabs

| Tab | What it holds | Who edits it |
|---|---|---|
| Inputs | Every number the model uses: name, value, unit, case (conservative, expected, high), source label, source detail, date | The buyer and the rep; the only tab anyone edits |
| Drivers | One block per value driver, formulas only, referencing Inputs | Nobody |
| Costs | One-time and yearly costs, costs removed with their start month | Nobody |
| Results | Monthly cash flow for the horizon, yearly totals, payback month, three-year ROI, per case | Nobody |
| Sensitivity | Each input at its low and high, the result for each, ranked | Nobody |

Units in every header ("hours per week", "per year", "EUR"). A version number and date on Results. No hidden rows, columns or macros.

## Source labels

| Label | Use when | Detail to record |
|---|---|---|
| Buyer-stated | The buyer gave the number | Who said it, when, where (call, email) |
| Customer data | Measured at your customers | Number of customers, range, period, how measured |
| Public source | Published research or statistics | Publisher, title, link, date |
| Default assumption | Nothing better exists yet | Flag: "replace with your own number" |

## Driver formulas

**Time saved (shown as capacity unless the buyer confirms cash)**
`people × hours per week on the task × working weeks per year × share of time saved × loaded hourly cost × adoption`

**Cost removed**
`yearly cost of the tool, agency or contractor replaced × months remaining in the year after the old contract ends ÷ 12`

**Revenue gained (at margin)**
`volume (leads, trials, deals) × change in conversion rate × average deal value × gross margin × adoption`

**Risk reduced**
`events per year × share prevented × cost per event`. Use only when the buyer has a count of past events; otherwise leave it out.

**Ramp-up**
Monthly value factor: 0 until setup is done, then the share of full value per month (for example 0, 0, 0, then 1). It's an input, labelled default assumption unless your onboarding data supports it.

## Results formulas

- Monthly net = monthly benefits × ramp factor − monthly costs; one-time costs in month 0.
- Payback month = the first month where cumulative net is zero or more.
- Three-year ROI = (total benefits − total costs) ÷ total costs, over 36 months.
- Net present value only when finance asks, with their discount rate as an input.
- Break-even for a driver = the value of its key input that makes three-year net exactly zero, other inputs unchanged.

## Worked example

Every number below is an illustrative round number for the example only, not a benchmark.

Inputs (example): 5 people; 6 hours a week each on manual reporting; 46 working weeks; loaded cost 50 per hour; conservative time saved 30% (the low end of your customers' results, in this example); subscription 12,000 per year; implementation 3,000 once; setup time 40 hours; a reporting tool costing 6,000 a year is removed from month 1; ramp: no value in months 1–3, full value from month 4.

Time driver at full value: 5 × 6 × 46 × 0.30 = 414 hours a year; 414 × 50 = 20,700 a year of capacity, or 1,725 a month.

One-time costs: 3,000 + (40 × 50) = 5,000. Monthly: subscription 1,000, tool removed saves 500.

Cumulative net, conservative case, capacity counted:
- Month 0: −5,000.
- Months 1–3: 500 − 1,000 = −500 a month; cumulative −6,500 after month 3.
- From month 4: 1,725 + 500 − 1,000 = 1,225 a month.
- After month 8: −6,500 + 5 × 1,225 = −375. After month 9: +850. Payback: month 9.

Three years: benefits = time (9 + 12 + 12 months × 1,725 = 56,925) + tool (36 × 500 = 18,000) = 74,925. Costs = 5,000 + 36 × 1,000 = 41,000. Three-year ROI = (74,925 − 41,000) ÷ 41,000 = 83%.

Cash only (saved time not converted to cash): benefits = 18,000 against costs of 41,000, so the cash case doesn't pay back. Show this line. It tells the champion the case rests on what the team does with 414 hours a year, which is the question to settle with finance.

Break-even share of time saved (capacity counted): the time driver must cover 41,000 − 18,000 = 23,000 over 33 months of value. 23,000 ÷ 33 = 697 a month; 697 ÷ (5 × 6 × 46 × 50 ÷ 12) = 697 ÷ 5,750 = about 12%. Pays back over three years if the team saves at least 12% of the time on this task.

## Sensitivity table

| Input | Low | High | Three-year ROI at low | At high | Rank |
|---|---|---|---|---|---|

Rank by the size of the swing. The top one or two go in the business case's "Assumptions to check" with their break-even values.
