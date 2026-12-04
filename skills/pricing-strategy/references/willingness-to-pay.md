# Willingness-to-pay methods

Read this when choosing how to set price points (step 5 of the procedure). Use the strongest evidence you can get; combine two methods when a decision is large.

## Evidence ranked by strength

1. **What buyers did.** Prices paid, discounts needed to close, deals lost on price, upgrades and downgrades, churn after past price changes. Real money, but shaped by your past prices and sales habits.
2. **Live tests.** New visitors or new customers see a different price and you measure conversion, revenue per visitor and early retention. The best evidence; needs volume and care (below).
3. **Price conversations.** Sales and customer calls: budget available, what the alternative costs, who must approve what amount. Rich, but small samples and buyers negotiate when asked.
4. **Surveys.** Van Westendorp, Gabor-Granger, conjoint, MaxDiff. Cheap and fast, but what people say they would pay is not what they pay. Results are ranges and relative signals.

## Van Westendorp price sensitivity meter

**When:** a new product or category, no price yet, you need a sensible range.

**Questions** (after describing the product and plan clearly; ask in this order, with open number answers in one currency and billing period):
- At what price would it be so expensive that you would not consider buying it? (too expensive)
- At what price would it be so cheap that you would doubt its quality? (too cheap)
- At what price would it start to feel expensive, though you would still consider it? (getting expensive)
- At what price would it feel like a bargain, a great buy for the money? (bargain)

Drop answers that are out of order (bargain above getting expensive, and so on).

**Reading:** plot the share of respondents at or above each price for "too expensive" and "getting expensive", and at or below each price for "too cheap" and "bargain". The lower edge of the acceptable range sits roughly where "too cheap" crosses "getting expensive"; the upper edge roughly where "too expensive" crosses "bargain". Implementations differ in which curves they invert, so state the definition you used. The crossing of "too cheap" and "too expensive" is often labelled the optimal price; it only marks where equal shares object in each direction.

**Optional demand add-on:** ask how likely they are to buy at their own "bargain" and "getting expensive" prices (a 5-point scale). This gives a rough purchase curve, still stated, not observed.

**Sample:** the curves are percentages, so precision follows the usual rule: about 100 answers per segment gives roughly ±10 points at the middle of the curve; about 400 gives ±5. Compare segments only when each has enough answers.

**Limits:** no competitor context unless you give it; respondents anchor on whatever price they've seen; it says nothing about conversion, revenue or churn at a price.

## Gabor-Granger

**When:** one plan, a few candidate prices, you want relative demand at each.

**Method:** show the plan at a price chosen at random from 4–6 candidates; ask likelihood to buy (definitely, probably, not sure, probably not, definitely not). If they would buy, show a higher price; if not, a lower one; stop after 3–4 steps. For each price, compute the share who would buy and revenue index = price × share.

**Reading:** count only "definitely" answers, or report "definitely" and "definitely + probably" side by side, and use the curve to rank prices against each other rather than as a forecast of conversion. The peak of the revenue index is a candidate to test, not an answer.

**Limits:** stated intent runs well above real buying; the price ladder itself teaches respondents to hold out for a lower price; one plan at a time.

## Conjoint (choice-based) and MaxDiff

**When:** the real question is packaging: which features carry value, and what a feature is worth in money.

**Choice-based conjoint:** respondents pick one of several plan profiles (plus "none") that vary on 3–6 attributes, price included, each with 2–5 levels, across 8–15 screens. A survey tool estimates the relative value of each level and the price sensitivity, and simulates the share of choices for plans you design. A common sample rule of thumb: respondents × screens × profiles per screen ÷ the largest number of levels in any attribute should be at least 500, per segment you want to read separately. Use the tool's design check.

**MaxDiff:** for 10–30 features, show 4–5 at a time and ask for the most and least valuable; each feature should appear at least three times per respondent. It ranks features for packaging (which go in the middle plan, which are top-plan only) but doesn't price them.

**Limits:** needs a proper tool and careful attribute wording; results depend on the levels you chose; still stated preference.

## Live price tests

- **New customers only.** Existing customers keep their price during a test.
- **Designs:** a time-based switch (new price for all new visitors from a date, compared with the prior period, watching for seasonality); a market-based split (different countries or currencies); or a randomised split of new visitors where it is lawful in your markets and you can live with a customer seeing both prices. If someone sees both, honour the lower one.
- **Measure** conversion to paid, revenue per visitor, plan mix and early churn or refunds, not conversion alone: a lower price can raise conversion and lower revenue.
- **Volume:** use `ab-test-designer` for the sample size; low-volume products learn faster from deal data and calls.

## Hypothetical bias, in one line

People asked what they would pay have nothing at stake. Every survey result in the recommendation carries its method, n, date and this caveat, and the final price is checked against what buyers actually did.
