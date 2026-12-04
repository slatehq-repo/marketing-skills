# Weekly opportunity checks

Run the groups in this order: a broken measurement makes every later check unreliable. Each check gives the rule, the evidence to cite, the recommended change and a default priority. Thresholds are defaults; the account note can override them for an account.

## Gates (recap)

- Mature data only: drop the last lag days (default 7).
- Zero conversions are meaningful only when `(1 − account conversion rate) ^ clicks ≤ 0.05` and cost ≥ one target or break-even CPA.
- No bidding or budget findings within 14 days of a person changing that campaign.
- 30 conversions per side for CPA comparisons; 50 clicks and 5 conversions per segment.
- One lever per campaign per sweep; budget steps of 5–10%.

## 1. Measurement

| Check | Rule and evidence | Recommended change | Priority |
|---|---|---|---|
| No primary outcome | The account spends but has no primary conversion action. Cite the conversion actions and the window | Fix tracking before anything else | High |
| Outcome gone quiet | A primary action recorded nothing for 14 days, with 200+ clicks and conversions before that | Test the tag or import | High |
| Counting wrong | A lead or sign-up action counts every conversion per click, or two primaries record the same event, or a secondary action carries most of the volume | Count once; keep one primary | Medium |
| Auto-tagging off | The account setting is off | Turn it on | Medium |

## 2. Money

| Check | Rule and evidence | Recommended change | Priority |
|---|---|---|---|
| Budget-capped winner | CPA at or under target, and the campaign spends 90%+ of its daily budget on 20 of the last 30 days | Raise the daily budget 5–10% | Medium |
| Budget on a loser | CPA over 2× target, or zero conversions above the floor, while taking 20%+ of spend | Lower the budget 5–10%, or pause if nothing converts | High |
| Monthly drift | Projected month-end spend more than 15% from the plan. A budget change in the last 3–7 days is ramp-up, not drift | Adjust daily budgets toward the required daily figure | Medium |
| Enabled, not serving | An enabled campaign with no impressions for 7 days while others serve | Check status, approvals, budget and billing | Medium |

## 3. Match (search terms and keywords)

| Check | Rule and evidence | Recommended change | Priority |
|---|---|---|---|
| Wasted family | A family of terms sharing a word or phrase takes 15%+ of spend, or three of its terms each pass the cost floor, with zero mature conversions, after checking that no converting term or keyword shares the word | Add negatives (in Google Ads), narrowest scope | High |
| Converting term not added | A term that isn't a keyword has 2+ mature conversions in 90 days | Add it as a phrase or exact keyword in the matching ad group | Medium |
| Off-brand intent | Informational, job, support or wrong-product searches take 10%+ of spend, judged against Brand Kit | Negatives in Google Ads | Medium |
| Keyword hygiene | High spend with zero conversions, duplicates across ad groups, keywords not serving, or broad match on manual bidding | Pause, merge or change match type | Medium |
| Brand hygiene | Brand terms served by non-brand campaigns, broad brand keywords, or competitor terms with spend and no conversions | Separate brand; review competitor terms | Medium |
| Organic overlap | A paid term where the site already ranks in the top 3 organically, or a converting term with no page of its own | Hand to `paid-organic-overlap` | Low |

Conflicts between existing negatives and converting terms can't be checked from Slate's synced data yet; mark that check unknown unless the user supplies the negative lists.

## 4. Message (ads, Quality Score, landing pages)

| Check | Rule and evidence | Recommended change | Priority |
|---|---|---|---|
| Ad health | A spending ad group with poor or average ad strength, only one ad, no enabled ad, or limited or disapproved ads | New responsive search ad (`responsive-search-ads`) | Medium |
| Thin copy | Duplicate headlines, fewer than 8 distinct headlines, keyword missing, stale offer, or a missing final URL | Rewrite as a new ad, then pause the old one | Medium |
| Quality Score | A keyword scoring 4 or lower carrying spend, or many keywords below 5. Cite the weak component | Fix the matching lever: ad, ad group theme or page | Medium |
| Landing page | The final URL errors, redirects, isn't tracked, or doesn't match the ad group | Fix or replace the page | Medium |

## 5. Market (segments and competitors)

| Check | Rule and evidence | Recommended change | Priority |
|---|---|---|---|
| Network leak | Search Partners or Display take 10%+ of spend with poor CPA or no conversions | Turn the network off in Google Ads | High |
| Location waste | A country with 5%+ of spend and no conversions, poor CPA, or outside the markets in Brand Kit | Exclude it in Google Ads | Medium |
| Hours and days | A block with 5%+ of spend and no conversions | Ad schedule in Google Ads | Medium |
| Device gap | One device's CPA 1.5× another's, or 20%+ of spend with no conversions | Bid adjustment in Google Ads | Medium |
| Demographics | An age or gender with 10%+ of spend and no conversions (skip regulated categories) | Exclusion in Google Ads | Low |
| Competitor pressure | A competitor's impression share up 10+ points while yours fell 10+, or your outranking share is weak | Review bids and ads | Medium |

## 6. Machine (bidding, recommendations, changes)

| Check | Rule and evidence | Recommended change | Priority |
|---|---|---|---|
| Bidding fit | Smart bidding with too little conversion volume, manual bidding with plenty, or target ROAS without conversion values | Review the bid strategy in Google Ads | Medium |
| Auto-apply risk | A recommendation type set to auto-apply that widens match types, adds keywords or raises budgets | Turn that type off in Google Ads | High |
| Recommendation worth a look | A recommendation that supports an existing finding, or has sat unreviewed | Hand to `google-ads-recommendations-triage` | Low |
| Change and result | A large person-made change in the week before a material move | Note it as a lead with date and author; file only if the move is costing money | Medium |

## Not available from this data

Lead quality from the CRM and AI visibility are outside this sweep. Don't claim them. Brand absolute-top share is unknown until the data includes it.
