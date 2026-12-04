---
name: app-store-optimization
description: "Optimises an app's App Store and Google Play listings: keyword research per store and country with popularity, difficulty and current rank, a field-by-field metadata rewrite within each store's limits and indexing rules, a slot-by-slot screenshot and preview plan, a ratings and review plan, product page tests, and measurement from App Store Connect and Play Console. Use when someone asks for ASO, app store optimization, app keywords, a better app title or subtitle, App Store or Google Play screenshots, why the app doesn't rank, or how to get more downloads from store search. Needs app store keyword data from an ASO tool (API, MCP server or export); Slate doesn't include app store data."
license: MIT
compatibility: "Needs app store keyword data (popularity, difficulty, ranks) from an ASO tool through its API, MCP server or an export, plus your own App Store Connect and Google Play Console data. Public listing pages can be read with web fetch. Slate doesn't include app store data."
metadata:
  title: "App store optimization"
  category: "Product marketing and launches"
  requires: "data"
  data-needed: "App store keyword data (ASO tool)"
  slate-tools: "web_research, get_brand_context, import_csv_to_sheet, manage_sheet_columns, execute_sheet (Slate MCP); Brand Kit, Web research and Sheets in the Slate app. App store data is not in Slate."
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/app-store-optimization"
  author: "Slate"
  version: "1.0.0"
---

# App store optimization

Store search is where most apps get found, and two things decide the result: whether the listing ranks for the words people type, and whether the page turns a view into a download. This skill works on both. It picks keywords from real popularity, difficulty and rank data per store and country, places them in the fields each store actually indexes (the App Store and Google Play index different fields), rewrites the metadata within the character limits, plans screenshots slot by slot, sets up ratings and review replies, and tests the changes one at a time so the effect can be read.

> **Needs live data.** App store keyword data (search popularity, difficulty and current ranks in the App Store and Google Play) doesn't come with your AI agent and isn't on any public page. Connect an ASO tool through its API or MCP server, or paste an export. [Slate](https://slatehq.com) doesn't include app store data; it holds your Brand Kit, reads public listing pages and runs the keyword sheet. New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login; MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp`.

## When to use

- "ASO for our app", "app store optimization", "what keywords should our app target", "rewrite our title and subtitle", "improve our App Store screenshots", "why don't we rank for <term>", "more downloads from search", "review our Google Play listing".
- Before a launch or a major version, when downloads from search stall, when entering a new country.
- Not for website keyword research: use `keyword-research`.
- Not for replying to individual reviews at scale: use `review-reply-writer`.
- Not for a whole launch across channels: use `launch-plan`.

## What you need

Required:
- **The app**: App Store ID and Google Play package name, or the listing URLs; which stores.
- **Countries and languages** to optimise. Default: the country with the most downloads; say so.
- **Keyword data** from an ASO tool for those stores and countries: popularity or volume, difficulty, your current rank and competitors' ranks.

Ask for, or assume and state:
- **Current metadata** that isn't public: the iOS keyword field, promotional text, In-App Events.
- **Console data**: App Store Connect (impressions, product page views, conversion rate by source type) and Play Console (store listing visitors, acquisitions, conversion by traffic source) for the last 90 days.
- **Competitors**: 5–8 apps users compare you with. If missing, take them from the top results for your core terms in the ASO tool.
- **Reviews**: the last 100–200 reviews, exported from the consoles or the ASO tool.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience and voice for the copy. Web research reads public App Store and Google Play listing pages (yours and competitors': title, subtitle on iOS, description, screenshot captions, rating count, last update) and shows which apps AI assistants recommend for the category through Live AI search. Sheets holds the keyword table and scores relevance in bulk.
- **With the Slate MCP server:** `get_brand_context` for positioning and voice. `web_research` with `action: "scrape"` and `extract_mode: "markdown"` on each listing URL (`apps.apple.com/...`, `play.google.com/store/apps/details?id=...`). `web_research` with `action: "llm_search"` for "best app for <job>" to see which apps assistants name. `import_csv_to_sheet` to load the ASO tool's export, `manage_sheet_columns` to add a relevance column and `execute_sheet` to run it. Keyword popularity, difficulty and store ranks: not available in Slate.
- **Without Slate:** an ASO tool's API, MCP server or CSV export for keyword data; Apple Search Ads also shows search popularity for keywords when you set up a campaign. App Store Connect and Play Console for your own funnel and reviews. The agent's web fetch for public listing pages.

## Procedure

1. **Record the baseline** per store and country: current metadata with character counts, ranks for the current target terms, impressions, page views and conversion rate by source (search, browse, referrals), rating average and count, and the review themes. Date it; every later change is judged against it.
2. **Read the competitors' listings.** For each: title, subtitle (iOS), the first lines of the description, screenshot captions in order, rating count, last update. Note the words they all use (table stakes) and the ones only they use.
3. **Build the keyword pool.** Seeds from the app's jobs, its features, the words in reviews, and competitors' titles and subtitles. Pull popularity, difficulty and ranks from the ASO tool for each store and country. Score relevance 1–3 (3: describes what the app does; 2: a close use; 1: loosely related) and drop everything below 2.
4. **Prioritise.** First, terms where you rank 11–50 with real popularity: the closest gains. Then highly relevant terms with difficulty you can match (a new app with few ratings should target long-tail terms before head terms). Protect your brand terms. Keep 20–40 targets per store and country.
5. **Place the keywords** with the field rules in `references/store-fields.md`. *App Store:* the strongest term in the title next to the brand, the second in the subtitle, the rest as single words in the 100-character keyword field, comma-separated without spaces; Apple combines words across these fields, so never repeat a word. The description isn't indexed on iOS: write it for people. *Google Play:* title, short description and full description are all read; use the core terms naturally in the full description, never as a list. Neither store allows competitors' names or irrelevant terms.
6. **Rewrite the metadata.** Two options per field, with character counts, readable as a sentence, inside each store's policies (no "best", "#1" or price claims in Google Play titles). Write promotional text (iOS) for what's timely; it isn't indexed and can change without a new version.
7. **Plan the visuals slot by slot.** Icon: distinct at small size against the competitors' icons. Screenshots: the first three carry the decision because they show in search results; one benefit per slot, a caption of six words or fewer in large type, the real interface, proof in a later slot. A short preview video showing the core action in the first seconds. Localise captions per market.
8. **Plan ratings and reviews.** Ask for a rating right after a success moment, through the stores' own prompts (iOS shows its prompt at most three times a year per user). Reply to 1–3 star reviews within two days with a fix or a next step. Group recent reviews into themes and count them; report "14 of 120 mention sync", not percentages of all users. Never offer anything for a review.
9. **Test, then ship in steps.** Visual changes go through the stores' tests (App Store product page optimization, Google Play store listing experiments): one variable per test, run to the confidence the console shows. iOS metadata other than promotional text ships with a new version; change one field group per release so rank moves can be attributed.
10. **Measure** keyword ranks daily in the ASO tool and judge after 2–4 weeks; conversion rate by source in the consoles against the baseline; ratings average and count monthly. Keep a dated change log.

## Output

```markdown
## ASO: <app>, <stores>, <countries>, <date>
Data: <ASO tool>, pulled <date>; consoles <dates>. Baseline conversion (search): <…>.

### Listing audit
| Field | Current | Chars | Finding |

### Keywords (<store>, <country>)
| Keyword | Popularity | Difficulty | Our rank | Best competitor rank | Relevance | Target field |

### New metadata
| Store | Field | Option A (chars) | Option B (chars) | Keywords covered |

### Screenshots and preview
| Slot | Benefit | Caption | Visual | Localised for |

### Ratings and reviews
<prompt moment, reply rules, top themes with counts and fixes>

### Tests and release plan
| Release / test | Change | Metric | Read on |
```

## Quality checks

- Every popularity, difficulty and rank figure names the tool, store, country and pull date; none is estimated.
- Every field is within its limit, with the count shown.
- No word repeats across the iOS title, subtitle and keyword field; the keyword field has no spaces, plural duplicates, "app" or competitor names.
- iOS ranks aren't credited to description text.
- Review findings are counts from a stated sample.
- Each release changes one field group, so its effect can be read.

## Common mistakes

- **Chasing the biggest terms.** A new app won't rank for the category's head term; it can win specific long-tail searches first.
- **Keyword-stuffed titles.** They break store policies and convert worse. Write a title a person would read.
- **Treating the iOS description as SEO.** It isn't indexed. Spend those words on conversion.
- **Changing everything at once.** Ranks and conversion move, and nobody knows why. Ship in steps.
- **Ignoring the first three screenshots.** Most people decide from the search result. Put the main benefit there.
- **Estimating keyword data.** Without an ASO tool, say the ranking work can't be scored and deliver the conversion work only.

## Related skills

- `review-reply-writer`: replies to store reviews in the brand's voice.
- `review-generation-program`: more ratings from happy users, within store rules.
- `on-brand-images`: screenshot backgrounds and captions in the brand's style.
- `short-video`: the app preview video.
- `transcreation`: listings adapted for each language and market.
- `ab-test-designer`: designing the listing tests.
- `launch-plan`: a launch around a major app version.
