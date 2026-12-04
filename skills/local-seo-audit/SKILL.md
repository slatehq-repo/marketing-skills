---
name: local-seo-audit
description: "Audits a local business's presence in Google Maps and local search: its Google Business Profile against the businesses that win the local pack, name, address and phone consistency across the web, reviews and review pace, the website's local signals, and a four-week plan of Business Profile posts. Use when someone asks for a local SEO audit, a Google Business Profile or GBP audit, why they don't show up on Google Maps or in the map pack, a NAP or citation check, a review plan, or weekly GBP posts. Needs Google Maps data: connect a Maps scraper, a local results API or the Places API, or paste screenshots of what Maps shows."
license: MIT
compatibility: "Needs Google Maps data: profile fields, ratings, review counts and who appears in the local pack for a search from a given point. Use a Maps scraper, a local results API, Google's Places API or phone screenshots; owner access to the Business Profile adds categories and the Performance report. Slate adds web research, page audits and Search Console data, not Maps data yet."
metadata:
  title: "Local SEO audit"
  category: "SEO: local, ecommerce and programmatic"
  requires: "data"
  data-needed: "Google Maps data (scraper or API)"
  slate-tools: "web_research, seo_page_audit, query_pages, get_brand_context (Slate MCP); Web research, Page audit, Search Console page data and Brand Kit in the Slate app. Google Maps data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/local-seo-audit"
  author: "Slate"
  version: "1.0.0"
---

# Local SEO audit

Checks why a local business does or doesn't show up when nearby customers search, and what to fix first. It compares the business's Google Business Profile field by field with the three businesses that win the local pack for its main service, from more than one point in town; checks that the name, address and phone match everywhere they appear; measures review count, rating and pace against those winners; reads the website's location pages; and writes four weeks of Business Profile posts from real work. A generic audit runs a 60-point checklist; this one ranks at most ten gaps by what moves calls, risks first.

> **Needs live data.** Google Maps data (Business Profile fields, ratings, review counts and who appears in the local pack from a given point) doesn't come with your AI agent and blocks plain web fetches. Connect a scraper or the platform's API, or paste an export.

## When to use

- "Local SEO audit", "audit our Google Business Profile", "GBP audit", "why don't we show up on Google Maps", "competitors are in the map pack and we aren't", "check our NAP / citations", "we need more reviews", "write our Google posts for the month".
- A storefront, a service-area business (plumber, cleaner, clinic visiting homes) or a business with several locations.
- Not for mapping every competitor in an area with ratings and gaps: use `local-competitor-map`.
- Not for writing city or service-area pages: use `location-landing-pages`.
- Not for a full technical audit of the website: use `technical-seo-audit`.
- Not for a review-request program on its own: use `review-generation-program`.

## What you need

Required:
- **The business**: name, profile link or exact address, website, phone.
- **Business type**: storefront (customers visit), service-area (it visits customers, address hidden) or hybrid; number of locations.
- **Main service**: the one that brings the most valuable calls, in the words customers use ("emergency plumber", not "plumbing solutions"). Up to two more.
- **Market**: the city, and 2–3 search points: the area around the business, the city centre, and one area where it wants more work.

Ask for, or assume and state:
- **Owner access or screenshots** of the profile editor: categories, services, the Performance report (calls, direction requests, website clicks, the searches that showed the profile). Without it, run the public-only audit and list the fields you couldn't see.
- **Directories that matter in the trade** (medical, legal, home services, hospitality each have their own). Default: the general list in `references/gbp-checklist.md`.
- **Tracking**: does the profile's website link carry UTM parameters, and is the profile phone a tracked number?

## Data and tools

- **In Slate:** Google Maps data isn't in Slate yet, so the profile, review and local pack readings come from the sources under "Without Slate". Slate covers the website half: Web research reads the business's own pages and directory listings that allow fetching, and Google's organic results for "[service] [city]". Page audit checks each location page. Search Console data on location pages shows impressions and clicks. Brand Kit holds the brand profile.
- **With the Slate MCP server:** Maps data isn't available through MCP. `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` such as "return the business name, street address, phone and opening hours exactly as shown" on the site's contact and location pages and on each fetchable directory listing. `web_research` with `action: "google_search"` and `locale` for the organic results; it searches at country level, so it doesn't show the local pack for a point in town. `seo_page_audit` on each location page. `query_pages` with `view: "list"` and `search` set to the location folder. `get_brand_context` for brand facts.
- **Without Slate:** for the profile and rankings: Google's Places API (rating, review count, a few recent reviews, hours, primary type, website and phone for a place; it doesn't return local pack positions), a local results or geogrid API that searches from coordinates, or the owner's phone screenshots from each search point in a private tab. For the website: the agent's web fetch. For directories: a citation tool or manual checks.

## Procedure

1. **Fix the canonical NAP.** Write the business name as it appears on its signage, the address in one format, the main phone and the website URL. Every later check compares against this line.
2. **Capture the local pack.** For each main service, search three forms ("emergency plumber", "emergency plumber near me", "emergency plumber <city>") from each search point. Record the top three businesses, the business's own position (or "not in top 20"), and the query, point, date and device. These captures become next month's re-check.
3. **Read four profiles on the same fields.** The business and the top three from the business's own area: primary category, secondary categories (owner view or a category-reveal tool), rating, review count, date of the newest 10 reviews, share of the last 20 reviews with an owner reply, photo count and newest photo date, newest post date, hours, services listed, attributes, and the page the website button opens. Field rules are in `references/gbp-checklist.md`.
4. **Run the risk checks first.** Name with keywords or a city added (a guideline breach that invites suspension), an address that isn't staffed (virtual office, PO box), a service-area business showing its address, every phone number on the profile reaching someone who tracks it, the website link carrying UTM parameters, duplicate or old listings at an old address, hours wrong or missing holiday hours, suggested edits nobody reviews.
5. **Check NAP consistency.** Compare the canonical line with the website (footer, contact page, LocalBusiness markup), Apple Business Connect, Bing Places, Yelp, Facebook, the main data aggregators for the country and the top industry directories. Classify each mismatch: wrong (old address or phone, fix now), inconsistent format (fix when convenient), missing listing (create if the directory ranks for the service). Fix the profile and the website first; directories follow them.
6. **Measure reviews against the winners.** Reviews per month over the last 90 days, rating, reply rate, and how many recent reviews mention the service or the area. Say the gap plainly: "the top three average N a month, you get M". A review gap of more than 3x is usually the biggest prominence gap.
7. **Read the website's local signals.** One page per location (or per real service area) with the full NAP, hours, a map, local proof and LocalBusiness markup that matches the profile; the profile's website button pointing to that page, not the homepage, for multi-location businesses; title and H1 naming the service and city; a tap-to-call link on mobile.
8. **Rank the gaps.** Google names three local ranking factors: relevance, distance and prominence. Tie each gap to one of them, or to conversion, and rank: risks from step 4; relevance (a primary category different from all three winners outranks everything else); prominence (review pace, then reply rate, then rating); conversion (hours, photos of real work, the landing page); habits (posts, new photos). Name distance but don't fight it: if the business is far from a search point, say that point's pack may be out of reach and send those areas to `location-landing-pages`. Ten gaps at most; each says what was found, the fix, the effort, and whether Google's own guidance backs it or it is practitioner experience.
9. **Write four weeks of posts.** One a week: a recent job (problem, area, fix, real photo), a seasonal prevention tip, a real customer question answered, and an offer only if a real one exists with terms and an end date. Rules in the reference: the point in the first two lines, no phone number in the text, one button to the matching page with UTM parameters.
10. **Set the re-check.** Same queries, points, device and fields, monthly. Judge posts by their views and calls in the Performance report, not by rank.

## Output

```markdown
## Local SEO audit: <business>, <city>, <date>
Data: <Maps source and capture date>, owner view <yes/no>. Fields not observed: <list>.

### Local pack today
| Query | Point | #1 | #2 | #3 | Us |

### Profile vs the top three
| Field | Us | <Winner 1> | <Winner 2> | <Winner 3> |

### Risks (fix this week)
- <risk>: <evidence> → <fix>

### Ranked gaps (max 10)
| # | Gap | Factor | Fix | Effort | Backed by (Google / practitioner) |

### NAP consistency
| Source | Name | Address | Phone | Status (match / format / wrong / missing) |

### Reviews
Ours: <per month, rating, reply rate>. Top three: <same>. Target: <per month> by <date>.

### Posts, weeks 1–4
| Week | Type | Text (first two lines carry the point) | Button and link | Photo brief |

### Re-check card
Queries, points, device, fields, date of next check.
```

## Quality checks

- Every pack position and profile number has its source, point and capture date; anything not observed is listed, not guessed.
- The comparison uses the winners from the business's own area, not national brands.
- No fix suggests keywords in the business name, an unstaffed address or fake reviews.
- Every phone number and link on the profile was checked, not assumed.
- Posts contain only real jobs, real questions and real offers; nothing is invented to fill a week.
- The gap list has ten items or fewer and starts with risks.

## Common mistakes

- **Checking rankings from one spot.** The pack changes with the searcher's location; one search from the office flatters the business.
- **Treating every checklist item as equal.** A wrong primary category matters more than twenty missing attributes.
- **Chasing distance.** A business can't rank in the pack across the whole city from one pin; the website covers far areas.
- **Citation building before fixing the profile and site.** Directories copy the main sources; fix those first.
- **Posts as a ranking trick.** Google hasn't confirmed posts as a ranking factor; write them for the people reading the profile.
- **Advising review gating or incentives.** Asking only happy customers, or paying for reviews, breaks Google's policies.

## Related skills

- `local-competitor-map`: every competitor in the area with ratings, reviews and gaps.
- `location-landing-pages`: pages for the areas the profile can't reach.
- `review-generation-program`: a steady, policy-safe flow of new reviews.
- `review-reply-writer`: replies to the reviews this audit found unanswered.
- `schema-markup-generator`: LocalBusiness markup that matches the profile.
- `technical-seo-audit`: crawl and speed problems on the website itself.
