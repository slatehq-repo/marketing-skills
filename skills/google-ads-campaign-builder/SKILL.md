---
name: google-ads-campaign-builder
description: "Plans a Google Ads Search build that's ready to create: campaigns split by intent and market, themed ad groups, keywords with match types and volumes, starter negative keywords, budgets worked out from the target cost per conversion, launch bidding chosen by conversion volume, the settings to check, and the order to create everything in, paused. Use when someone asks to set up Google Ads, build a new search campaign, structure a Google Ads account, launch PPC for a product or market, or turn a keyword list into campaigns and ad groups. Needs keyword volume and cost-per-click data and access to the Google Ads account: Slate (slatehq.com) includes both, or use Google Keyword Planner and Google Ads."
license: MIT
compatibility: "Needs keyword volume and cost-per-click data (Slate app or MCP server, or Semrush, Ahrefs or Google Keyword Planner). Creating the build needs the Google Ads account: through the Slate app, one approved change at a time, or by hand in Google Ads or Google Ads Editor."
metadata:
  title: "Google Ads campaign builder"
  category: "Paid media"
  requires: "data"
  data-needed: "Google Ads access"
  slate-tools: "keyword_research, get_brand_context, web_research (Slate MCP); Semrush, Ahrefs, Brand Kit and Google Ads (create campaigns, ad groups, keywords, ads) in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/google-ads-campaign-builder"
  author: "Slate"
  version: "1.0.0"
---

# Google Ads campaign builder

Turns a product, a market and a budget into a Search campaign build someone can create in an afternoon: which campaigns, which ad groups, which keywords in which match types, which searches to block, how much each campaign gets, how it bids at launch and what to check before it spends. The structure follows intent (brand, ready to buy, comparing, competitor) and the budget, so each campaign gets enough clicks to learn from instead of spreading thin across twenty ad groups. Everything is created paused and reviewed before any money moves.

> **Needs live data.** Keyword volumes, costs per click and access to the Google Ads account don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in Slate or connect the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`). New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, use Google Keyword Planner (inside Google Ads), Semrush or Ahrefs for the numbers, and create the campaign in Google Ads or Google Ads Editor.

## When to use

- "Set up Google Ads for us", "build a search campaign for <product>", "structure our Google Ads account", "launch PPC in <country>", "turn this keyword list into campaigns", "we're starting paid search".
- A first campaign, a new product or market, or a rebuild of a messy account.
- Not for reviewing an account that already runs: use `google-ads-audit`.
- Not for the ad copy itself: use `responsive-search-ads`.
- Not for organic keyword targets: use `keyword-research`.
- Not for channel and budget split across paid channels: use `channel-mix-planner`.

## What you need

Required:
- **What you sell and to whom**, and the landing pages ads can send people to.
- **Market**: country and language.
- **Monthly budget** for Google Ads.
- **The conversion** the campaign is for (demo request, sign-up, purchase) and whether it's tracked in Google Ads today. No tracking, no launch: fix it first with `tracking-plan`.

Ask for, or assume and state:
- **Target cost per conversion**, or what a conversion is worth and the margin. Without it, set budgets from clicks and say the target is missing.
- **Expected conversion rate** from the landing page: the account's or the site's history. If there's none, run the budget maths at a low and a high rate (for example 2% and 5%) and label both as assumptions.
- **Competitors** whose names you'd bid on, and whether you want to.
- **What you don't serve**: free plans, jobs, DIY, other regions, products you don't make.
- **An existing account**: its search terms and converting keywords are the best seed list.

## Data and tools

- **In Slate:** Brand Kit gives products, audience, competitors and markets. Semrush and Ahrefs give keyword volume, cost per click and related and question keywords. Google Ads in the Slate app shows an existing account's campaigns, keywords and search terms, so the build doesn't duplicate what runs. After approval, Slate can create the build in the account, one change at a time: a Search campaign (created paused, with a daily budget and Maximize Clicks bidding; you state whether it contains EU political advertising, and it's never assumed), ad groups (paused), keywords in broad, phrase or exact match (paused) and responsive search ads (paused). Negative keywords, bid strategy changes, locations, languages, networks, ad schedules, assets such as sitelinks, display paths and pins, and enabling the ads are set in Google Ads.
- **With the Slate MCP server:** `get_brand_context` for the brand; `keyword_research` with `view: "overview"` (volume, difficulty, cost per click), `view: "related"` with `keyword_type: "related"`, `"broad"` or `"questions"`, and a `database` for the country; `web_research` with `action: "scrape"` to read landing pages and `action: "google_search"` to see who appears for a keyword. Creating anything in Google Ads isn't available through MCP yet; use the Slate app or Google Ads.
- **Without Slate:** Google Keyword Planner for volumes and top-of-page bid ranges, or Semrush or Ahrefs; build in Google Ads, or in Google Ads Editor for a larger build.

## Procedure

1. **Write the brief** in five lines: product, buyer, market, conversion and its value or target, monthly budget. Confirm anything inferred in one message before pulling data.
2. **Check tracking.** If the conversion isn't recorded in Google Ads, stop the build at the plan stage and list what tracking needs.
3. **Build the keyword pool by intent.** Seeds for each tier: brand ("<brand>", "<brand> pricing", "<brand> login" goes to negatives if it's existing customers); ready to buy ("<category> software", "<product type> pricing", "<solution> for <use case>"); comparing ("best <category>", "<category> tools"); competitor ("<competitor> alternative", "<competitor> vs"); problem-aware ("how to <problem>"). Pull volume and cost per click per keyword. Drop terms with no plausible buyer.
4. **Do the budget maths before the structure.** Daily budget = monthly ÷ 30.4. Expected clicks = budget ÷ average cost per click; expected conversions = clicks × conversion rate (label both as estimates). A campaign needs enough budget for about 10 clicks a day at its cost per click to learn anything. If the budget can't fund every tier, fund brand and ready-to-buy first and park the rest.
5. **Split campaigns.** By intent tier, then by country or language only where budgets or languages differ. Brand always separate. Never split by match type. Fewer campaigns, each with enough volume, beat many starved ones.
6. **Group into ad groups.** One theme and one landing page each, 5–20 keywords that a single ad can answer. No single-keyword ad groups. Name everything consistently, for example `Search | Non-brand | <theme> | <country>`.
7. **Choose match types.** At launch, phrase and exact for control while conversion data is thin. Broad match works with smart bidding once a campaign has steady conversions (about 30 in 30 days as a rule of thumb); Google pairs the two in its own guidance. Brand: exact and phrase.
8. **List starter negatives.** From meaning, confirmed by the user: jobs and careers, free if you don't offer it, login and support (existing customers), DIY and tutorials if you don't serve them, products you don't make. Add brand terms as negatives in non-brand campaigns and competitor names as negatives outside the competitor campaign. Give each a match type and level.
9. **Choose launch bidding.** New campaigns with no conversion history: Maximize Clicks with a maximum cost-per-click limit, or Maximize Conversions if the account already records conversions reliably. Move to target CPA once a campaign has about 30 conversions in 30 days. Slate creates Search campaigns on Maximize Clicks; change the strategy in Google Ads if the plan says otherwise.
10. **List the settings to check in Google Ads** before enabling: networks (Search Partners and Display off at launch for a clean read), locations (people in or regularly in your target locations, unless you want interest-based reach), language, ad schedule, the campaign's conversion goal, assets (sitelinks, callouts, structured snippets), tracking parameters, and the EU political advertising declaration. Check Google's current defaults; they change.
11. **Brief the ads.** One or two responsive search ads per ad group, written with `responsive-search-ads` against each ad group's landing page.
12. **Create it, paused, in order.** Campaign and budget, then ad groups, then keywords, then ads, then negatives and settings in Google Ads, then a full review, then enable. In Slate, each item is shown on its own (what will be created, where, with what values, paused) and needs an explicit yes before the next; count the approvals the build needs and say so up front. Confirm Slate reports each one accepted. Nothing spends until a person enables it, and a paused build can be changed or removed without cost.
13. **Plan the first two weeks.** Read search terms after 3–7 days (`search-terms-mining`), check spend daily (`budget-pacing-monitor`), and leave bidding alone for at least two weeks unless something is broken.

## Output

```markdown
## Google Ads build: <product>, <country>, <monthly budget>
Conversion: <action>, tracked: <yes/no>. Target CPA: <value or "not given">. Data: <source>, pulled <date>.

### Summary
Campaigns <n>, ad groups <n>, keywords <n>. Estimated clicks/month <n> and conversions <n> (estimates: <assumptions>).

### Campaigns
| Campaign | Intent | Market | Daily budget | Launch bidding | Networks | Locations | Language |

### Ad groups
| Campaign | Ad group | Theme | Landing page | Keywords |

### Keywords
| Ad group | Keyword | Match type | Volume | Cost per click | Source |

### Negatives
| Level | Negative | Match type | Reason |

### Settings to check in Google Ads
- [ ] …

### Creation order and approvals
1. …
```

## Quality checks

- Every volume and cost per click names its source and pull date; estimates are labelled with their assumptions.
- The budget funds every campaign at about 10 clicks a day or more; unfunded tiers are parked, not squeezed in.
- Each ad group has one theme, one landing page and 5–20 keywords; brand is separate.
- Match types follow the bidding plan; no broad match on manual or click-based bidding without a stated reason.
- Every negative has a match type, a level and a confirmed reason.
- Conversion tracking was checked before launch; everything is created paused.
- No change was made in an account without an explicit yes for that item.

## Common mistakes

- **Too many campaigns for the budget.** Twelve campaigns on a small budget means none learns. Start narrow.
- **Single-keyword ad groups.** Close variants make them redundant and they split data.
- **Broad match with no conversion data.** Without a signal to bid against, broad match spends on loosely related searches.
- **Launching without tracking.** Smart bidding and every later decision depend on it.
- **Leaving Search Partners and Display expansion on by default.** Turn them on later, on purpose, and compare.
- **Brand and non-brand in one campaign.** Cheap brand conversions hide expensive non-brand ones.

## Related skills

- `responsive-search-ads`: write the ads for each ad group.
- `search-terms-mining`: the first search terms review after launch.
- `budget-pacing-monitor`: daily spend against the monthly plan once live.
- `google-ads-audit`: review the account after the first month.
- `tracking-plan`: set up the conversion before launch.
- `keyword-research`: deeper keyword discovery and intent work.
- `bottom-funnel-keywords`: the alternatives, comparison and pricing searches worth bidding on first.
