# Marketing KPI dictionary

Standard definitions to adapt. Write the company's own version once, with the exact source field for each metric, and keep it unchanged for the quarter. Rates always divide matching windows: a conversion rate counts only people whose chance to convert has ended (a 14-day trial still running is pending, not lost).

## Revenue and efficiency

| Metric | Definition | Formula | Notes |
|---|---|---|---|
| Customer acquisition cost (fully loaded) | Cost to win one new customer | (Marketing + sales spend, including salaries, tools, agencies, media) ÷ new customers, same period | Paid-only cost per customer is a different metric; name it so |
| Paid cost per customer | Media cost per new customer from paid channels | Paid media spend ÷ customers attributed to paid | Depends on the attribution model; state it |
| Payback period (months) | Months of gross margin to repay acquisition cost | Acquisition cost ÷ (average monthly revenue per customer × gross margin) | |
| Lifetime value | Gross margin a customer brings over their life | Average monthly revenue × gross margin × expected lifetime in months | Use cohort data where available; cap the lifetime at what the data supports |
| LTV to CAC | Value per unit of acquisition cost | Lifetime value ÷ fully loaded acquisition cost | |
| Marketing efficiency ratio | Revenue per unit of marketing spend | New revenue in period ÷ marketing spend in period | Blended; good for trend, weak for channel decisions |

## Pipeline (B2B)

| Metric | Definition | Formula |
|---|---|---|
| Pipeline created | Value of new qualified opportunities created in the period | Sum of opportunity value, created date in period, stage at or past qualified |
| Marketing-sourced pipeline | Pipeline where the first recorded source is a marketing channel | As above, filtered by source |
| Marketing-influenced pipeline | Pipeline with any marketing touch before creation | As above, filtered by touch history; always shown next to sourced, never summed with it |
| Hand-raisers | People who asked to talk to sales or for a demo, trial with sales, or quote | Count of those form or product events |
| Hand-raiser to opportunity rate | Share of hand-raisers that become qualified opportunities | Opportunities from hand-raisers ÷ hand-raisers, closed window |
| Win rate | Share of closed opportunities won | Won ÷ (won + lost), by close date |
| Sales cycle | Days from opportunity creation to close | Median over won deals |
| Pipeline velocity | Revenue the pipeline produces per day | (Opportunities × win rate × average deal value) ÷ sales cycle days |
| Pipeline coverage | Pipeline compared with the bookings target | Open pipeline expected to close in period ÷ bookings target |
| Cost per opportunity | Spend per qualified opportunity | Program or channel spend ÷ opportunities sourced |

## Product-led

| Metric | Definition | Formula |
|---|---|---|
| Sign-ups | New accounts created | Count |
| Activation rate | Share of new accounts that reach the activation event within the window | Activated ÷ sign-ups whose window has ended |
| Free or trial to paid | Share that start paying within the window | Paying ÷ sign-ups whose window has ended |
| Weekly active accounts | Accounts doing the core action in the week | Count of distinct accounts with the event |

## Ecommerce

| Metric | Definition | Formula |
|---|---|---|
| Conversion rate | Share of sessions with an order | Orders ÷ sessions |
| Average order value | Revenue per order | Revenue ÷ orders |
| New customer share | Share of orders from first-time customers | First orders ÷ orders |
| Repeat rate (90 days) | Share of new customers who buy again within 90 days | Second-order customers ÷ new customers whose 90 days have ended |
| Contribution margin per order | What an order leaves after variable costs | Revenue − product cost − shipping − payment fees − marketing cost per order |

## Traffic, search and brand

| Metric | Definition | Formula or source |
|---|---|---|
| Non-brand organic clicks | Search clicks on queries without the brand name | Search Console clicks, brand queries excluded |
| Branded search volume | How many people search the brand name each month | Keyword tool volume for brand terms; Search Console brand impressions as a second view |
| Share of voice in AI answers | How often AI answers mention the brand for tracked prompts, against competitors | Brand mentions ÷ all tracked brand mentions, per period |
| High-intent page conversion | Share of visits to pricing, demo or contact pages that become hand-raisers | Hand-raisers ÷ sessions on those pages |
| Engaged audience | People who chose to hear from the brand | Newsletter subscribers + followers on the main channel + community members, deduplicated where possible |

## Email and lifecycle

| Metric | Definition | Formula |
|---|---|---|
| Click rate | Share of delivered emails clicked | Unique clicks ÷ delivered |
| Unsubscribe rate | Share of delivered emails that led to an unsubscribe | Unsubscribes ÷ delivered |
| List growth (net) | Change in mailable contacts | New subscribers − unsubscribes − bounces − complaints |

Open rates are unreliable since mail privacy features began loading images automatically; use clicks and conversions.

## Red, amber, green

Default bands for a key result, measured against the straight line from baseline to target at the review date: green at 90% or more of the expected progress, amber at 70–89%, red under 70%. Guardrails go red when they cross their threshold, whatever the key result shows.
