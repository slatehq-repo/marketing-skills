---
name: local-competitor-map
description: "Maps the places that show up for a local search across an area, from Google Maps and Yelp: who ranks where on a grid of search points, their ratings, review counts and pace, categories, hours and websites, then finds the gaps: parts of town with weak results, incumbents with poor or stale reviews, services and hours nobody covers, and complaints a newcomer can answer. Use when someone asks who the local competitors are, for a local market map, a competitor map for a city or neighbourhood, where to open or advertise, which areas are underserved, or a local prospect list for an agency. Needs Google Maps and Yelp data: connect a scraper or the platforms' APIs, or paste an export."
license: MIT
compatibility: "Needs Google Maps and Yelp listing data for a search from given points: a Maps or local results scraper, Google's Places API, Yelp's Fusion API, or exports the user pastes. Web research for competitors' websites helps. Slate adds web research and keyword data, not Maps or Yelp data yet."
metadata:
  title: "Local competitor map"
  category: "SEO: local, ecommerce and programmatic"
  requires: "data"
  data-needed: "Google Maps and Yelp data (scraper or API)"
  slate-tools: "web_research, keyword_research, get_brand_context, import_csv_to_sheet (Slate MCP); Web research, Semrush, Brand Kit and Sheets in the Slate app. Google Maps and Yelp data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/local-competitor-map"
  author: "Slate"
  version: "1.0.0"
---

# Local competitor map

Shows who a customer actually finds when they search for a service in an area, and where those results are weak. It searches from a grid of points across the area, because Maps results change with the searcher's location; merges Google Maps and Yelp listings into one list of places; adds ratings, review counts, review pace, categories, hours and websites; and turns that into a map of leaders, contenders and gaps. A generic attempt lists the five businesses it knows from one search; this one says, point by point, where the market is crowded and where a better business could win.

> **Needs live data.** Google Maps and Yelp listing data (who appears for a search from a given point, with ratings and review counts) doesn't come with your AI agent and blocks plain web fetches. Connect a scraper or the platform's API, or paste an export.

## When to use

- "Who are our local competitors", "map the competition in <city>", "local market map", "which neighbourhoods are underserved for <service>", "where should we open the next location", "where should we run local ads", "find local businesses with weak profiles we could pitch".
- A local business sizing up its market, a multi-location brand choosing areas, an agency building a prospect list or a pitch.
- Not for fixing one business's own profile and website: use `local-seo-audit`.
- Not for online competitors in organic search: use `competitor-seo-analysis`.
- Not for a market sizing model: use `market-sizing`.

## What you need

Required:
- **Searches**: 1–5 phrases customers type ("dentist", "emergency dentist", "teeth whitening"). Use customer words, not trade jargon.
- **Area**: a city, district or radius around an address.

Ask for, or assume and state:
- **Grid**: default 5 × 5 points over a city district or 3 × 3 over a neighbourhood, about 1–2 km apart in dense areas and 3–5 km apart in suburbs. More points cost more data pulls.
- **The user's own business**, if any, so it can be placed on the map. Optional.
- **Thresholds** for "weak" results. Default: rating under 4.2, or fewer than 50 reviews, or no new review in 90 days.
- **Purpose**: entering the market, defending a location, choosing ad areas or prospecting. It changes which gaps lead the report.

## Data and tools

- **In Slate:** Google Maps and Yelp listings aren't in Slate yet, so the place list comes from the sources under "Without Slate" or from the user's own list. Slate does the rest: Web research reads each competitor's website (services, prices, booking, opening hours, locations) and Google's organic results for the searches; Semrush gives search demand for "[service] [city]" phrases; Sheets holds the place list and can add a column per competitor site read; Brand Kit holds the user's own business facts.
- **With the Slate MCP server:** Maps and Yelp data aren't available through MCP. Load the place list with `import_csv_to_sheet`. `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` such as "list services, any prices, booking method, opening hours and locations" for each competitor website. `web_research` with `action: "google_search"` and `locale` shows which directories and sites rank organically; it searches at country level, so it doesn't reproduce the map results for a point. `keyword_research` with `view: "overview"` and `database` for demand behind each search phrase with the city added. `get_brand_context` for the user's business.
- **Without Slate:** Google's Places API (Text Search with a location bias per grid point; Place Details for rating, review count, a few recent reviews, hours, primary type, website); a Maps or local results scraper that searches from coordinates and returns positions; Yelp's Fusion API or a Yelp scraper; or the user's export or screenshots from each point. Respect each platform's terms: Google's terms limit how long Places results may be stored, and scraping Maps or Yelp may breach their terms, so prefer the official APIs or the user's own exports.

## Procedure

1. **Set the grid.** Draw the area, place the points, write each point's coordinates and a plain name ("north station"). One search per phrase per point.
2. **Pull the results.** For each phrase and point, the top 20 Maps places with their position, and Yelp's results for the same phrase near that point. Record place ID, name, primary category, rating, review count, address and coordinates, website, phone, hours, price level and status (open, temporarily closed). Note the pull date.
3. **Merge into one place list.** Match the same business across points and platforms by phone, website domain, or normalised name plus address. Keep both IDs. Flag duplicates of the same business (two listings, one address): they split reviews.
4. **Measure each place.**
   - Pack share: the share of points where it is in the top 3. Top-10 share as well.
   - Average position across the points where it appears.
   - Distance from the area's centre and from the user's business.
   - Rating and review count on each platform.
   - Review pace: re-pull counts 30 days apart, or use review dates from a reviews scraper. The Places API returns only a handful of reviews, so it can't measure pace on its own; say so when pace is missing.
5. **Tier the field.** Leaders: top 3 at half the points or more. Contenders: top 10 at half the points or more. Long tail: the rest. Yelp-only leaders: strong on Yelp, weak on Maps (often a profile problem, sometimes a different customer base).
6. **Find the gaps.** Score each, and keep the evidence:
   - **Weak areas**: points where the top three average below the rating threshold or below the review threshold.
   - **Weak incumbents**: leaders with falling ratings, no new reviews in 90 days, or many unanswered negatives.
   - **Coverage gaps**: services or categories nobody in the top 10 lists; hours nobody covers (evenings, weekends, emergencies).
   - **Complaint themes**: read the 1–3 star reviews of the leaders (from an export or scraper) and group repeats: slow response, hidden fees, no-shows. Each theme is a promise a newcomer can make and keep.
   - **Website gaps**: leaders whose sites have no service page, no prices, no online booking or a slow mobile page (from web research).
   - **Demand**: the search volume for each phrase with the city added, so gaps are weighed by how many people search.
7. **Place the user's business** (if given): its position at each point, its distance from the weak areas, and which gaps it can close with its real services and hours. Distance limits pack rankings; a gap far from the business's address is a website, ads or new-location opportunity, not a profile fix.
8. **Rank the opportunities** by demand, gap size, distance and the user's purpose. Five at most, each with the evidence and the first move.

## Output

```markdown
## Local competitor map: <phrases>, <area>, <date>
Grid: <rows × columns>, <spacing>. Sources: <Maps source, Yelp source>, pulled <date>.

### Leaders and contenders
| Place | Tier | Pack share | Avg position | Google rating (reviews) | Yelp rating (reviews) | Pace /month | Primary category | Hours notes | Website |

### Grid (position of each leader at each point)
| Point | <Leader 1> | <Leader 2> | <Leader 3> | <User> |

### Gaps
| Gap | Type (area / incumbent / coverage / complaint / website) | Evidence | Demand | Opportunity score |

### Top opportunities (max 5)
1. <opportunity>: <evidence>, first move: <action>

### Caveats
Points not pulled, platforms missing, pace not measured, data age.
```

Attach the merged place list as a CSV or sheet.

## Quality checks

- Every position, rating and count names its platform, point and pull date.
- Results come from several points, never one search from one spot.
- Duplicates were merged, and the merge rule is stated.
- Review pace is measured or marked "not measured", never guessed from the total count.
- Each complaint theme quotes at least three reviews from at least two businesses.
- Thresholds used for "weak" are stated, so the reader can change them.
- No platform data was stored or used beyond what its terms allow.

## Common mistakes

- **Searching from the office.** The map looks different a few kilometres away; a single search shows one point, not the market.
- **Counting reviews, not pace.** A business with 800 reviews and none this year is weaker than it looks.
- **Ignoring Yelp or the trade's own platform.** In some trades the customer decides there, not on Google.
- **Treating chains and directories as rivals to beat on the map.** Note them, but compete with the local businesses that hold the pack.
- **Calling every low-rated area an opportunity.** Without demand it is just a quiet area; weigh gaps by searches.
- **Promising pack rankings far from the address.** Distance is a ranking factor the business can't change without a staffed location.

## Related skills

- `local-seo-audit`: fix the user's own profile, reviews and local pages.
- `location-landing-pages`: pages for the areas the map shows are winnable.
- `competitor-review-mining`: a deeper read of competitors' reviews.
- `market-sizing`: turn demand and competitor counts into a market estimate.
- `prospect-audit`: turn a weak incumbent into an agency pitch.
