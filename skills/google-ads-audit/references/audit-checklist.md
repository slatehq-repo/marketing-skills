# Google Ads audit checklist

Every threshold is a default. Use the user's own targets when they give them, and say which you used. A check the data can't answer is "unknown", never "pass".

## Shared gates (apply before calling anything a problem)

- **Mature data only.** Remove the last lag days (default 7) from conversion numbers. Recent days always look worse.
- **Zero-conversion gate.** A term, keyword or segment with no conversions counts as a finding only when the chance of seeing zero by luck is small: `(1 − account conversion rate) ^ clicks ≤ 0.05`. Example: at a 4% conversion rate that takes about 74 clicks; at 2%, about 150.
- **Cost floor.** It must also have cost at least one target CPA (or one break-even CPA: value per conversion × margin). Without a target, report "unproven spend", not "waste".
- **Segment floor.** At least 50 clicks and 5 conversions per segment before comparing CPA between segments.
- **Comparison floor.** At least 30 conversions on each side before saying one campaign's CPA is better than another's; below that it's a hypothesis.
- **Change freeze.** No bidding or budget finding on a campaign changed by a person in the last 14 days.

## Tracking

| Check | Fail when | Fix |
|---|---|---|
| Primary action exists | The account spends but no conversion action is primary | Set the real outcome as primary |
| Primary still fires | A primary action has 0 conversions for 14 days, with 200+ clicks and earlier activity | Test the tag or import; check the form and thank-you page |
| Counting | A lead or sign-up action counts "every" conversion per click | Count "one" for leads |
| Micro-actions | Page views, scrolls or time on site are primary | Make them secondary |
| Duplicates | Two primary actions record the same event (tag and GA4 import) | Keep one as primary |
| Auto-tagging | Off | Turn on |
| Reconciliation | Google Ads conversions differ from CRM or backend by more than 20% | Find the gap before trusting CPA |

## Structure

| Check | Flag when |
|---|---|
| Brand separation | Brand and non-brand keywords share a campaign |
| Intent split | Campaigns are split by match type, or mix countries or languages with different economics |
| Data per campaign | Many campaigns, none reaching 30 conversions in 30 days: consolidate |
| Ad group themes | Ad groups with 30+ loosely related keywords, or many single-keyword ad groups |
| Not serving | An enabled campaign with no impressions for 7 days while others serve |

## Keywords and match types

| Check | Flag when |
|---|---|
| Broad without smart bidding | Broad match keywords in campaigns on manual CPC or Maximize Clicks |
| Duplicates | The same keyword and match type enabled in several ad groups |
| Expensive non-converters | A keyword spent over 2× target CPA in the window with no mature conversions |
| Dead weight | Enabled keywords marked low search volume or not serving for 30 days |

## Quality Score (1–10, with three components)

Flag keywords scoring 4 or lower that carry spend, or a spend-weighted average below 5. Match the fix to the weakest component:
- **Expected click-through rate below average:** the ad doesn't answer the search; tighten the ad group or rewrite headlines.
- **Ad relevance below average:** the keyword's words and intent aren't in the ad; split the ad group or write to the theme.
- **Landing page experience below average:** the page doesn't deliver what the ad promised, or it's slow on mobile.

Never compensate for a low score with higher bids alone.

## Search terms

| Check | Flag when |
|---|---|
| Wasted families | A family of terms sharing a word or phrase takes 15%+ of spend with no conversions, after the gates |
| Off-brand intent | Informational, job, free, support or wrong-product searches take 10%+ of spend |
| Brand leakage | Brand searches served by non-brand or Performance Max campaigns |
| Missed winners | A term not added as a keyword has 2+ mature conversions in 90 days |
| Hidden terms | Cost not attributed to any visible term is a large share of spend; say how large |

## Bidding

| Strategy | Flag when |
|---|---|
| Target CPA | Under ~30 conversions in 30 days, or actual CPA 30%+ above target |
| Target ROAS | No conversion values, under ~50 conversions in 30 days, or ROAS 30%+ below target |
| Maximize Conversions, no target | CPA rising month on month with nothing constraining it |
| Maximize Clicks / manual | The campaign has steady conversions that smart bidding could use |
| Unconstrained target | The target is far looser than actual results, so it limits nothing |

The volume figures are common rules of thumb, not Google requirements; check Google's current guidance when a decision depends on them.

## Budgets and impression share

| Check | Flag when |
|---|---|
| Underfunded winner | At or under target CPA and losing 20%+ impression share to budget, or spending 90%+ of its daily budget on 20 of 30 days |
| Budget on a loser | CPA over 2× target (or zero conversions above the floor) and 20%+ of spend |
| Rank-limited | Losing 30%+ impression share to rank: relevance or bids, not budget |
| Monthly drift | Month-to-date spend projects more than 15% away from plan (hand to `budget-pacing-monitor`) |

Raise or lower budgets in steps of no more than 20%, one lever per campaign at a time.

## Ads

| Check | Flag when |
|---|---|
| Coverage | An ad group with no enabled responsive search ad |
| Strength | Poor or average ad strength on an ad carrying spend (a diversity signal, not a result) |
| Eligibility | Disapproved or limited ads |
| Copy | Duplicate headlines, fewer than 8 distinct headlines, main keyword absent, offer or price out of date |

## Landing pages

For the top final URLs by spend: page loads, no redirect chain, mobile usable, conversion tracked, and the page's main promise matches the ad group's theme. A broken or mismatched page beats any keyword fix.

## Settings and segments

| Check | Flag when |
|---|---|
| Networks | Search Partners or Display expansion on a Search campaign with 10%+ of spend and CPA worse than Google Search |
| Geography | A country or region with 5%+ of spend and no conversions, or outside the markets served |
| Device | One device's CPA 1.5× another's, or 20%+ of spend with no conversions |
| Hours and days | A block with 5%+ of spend and no conversions |
| Demographics | An age or gender with 10%+ of spend and no conversions (skip for regulated categories) |

Location option ("presence" versus "presence or interest") and network settings may need checking in Google Ads directly.

## Competitors and change history

- A competitor's impression share up 10+ points while yours fell 10+ points: competitive pressure; check CPC trend before blaming quality.
- A large person-made change (budget, bidding, keywords, match types) in the week before a metric moved: list it as a lead, with the date and who made it.
