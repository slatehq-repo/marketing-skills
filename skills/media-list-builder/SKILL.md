---
name: media-list-builder
description: "Builds a media list of the journalists, newsletter writers and outlets that covered your topic recently: candidates found from news searches, competitor coverage and the sources AI engines cite, each checked against their last articles (with dates and links), beat, audience, stated pitch preferences and published contact route, then scored, tiered and given the one angle that fits them. Delivers 20 to 40 right people instead of a 500-name export. Use when someone asks for a media list, press list, journalists who cover <topic>, reporters to pitch for a launch, trade press for our industry, newsletters to pitch or who wrote about our competitors."
license: MIT
compatibility: "Any AI agent with web search and fetch. Google News RSS feeds work with a plain fetch and no API key. A paid media database is optional; this skill checks every name against recent articles either way."
metadata:
  title: "Media list builder"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, query_citations, get_brand_context, import_csv_to_sheet (Slate MCP); Web research, AI Tracker, Brand Kit and Sheets in the Slate app. Google News search is not built into Slate yet; its RSS feed is read as a web page."
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/media-list-builder"
  author: "Slate"
  version: "1.0.0"
---

# Media list builder

Builds the list of people to pitch for one story or one beat, and proves each name belongs on it. Every journalist on the list has written about the topic in the last 90 days, with the articles linked and dated, a note on what they cover and how they want to be contacted, a fit score and the angle that suits them. Databases sell thousands of contacts by keyword; most are stale or off-beat, and pitching them wastes the story. This list is short, current and ranked, and it marks the outlets AI engines already cite for your category, because coverage there also shapes AI answers. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Build a media list for our launch", "which journalists cover <topic>?", "press list for our funding news", "trade publications in <industry>", "newsletters we should pitch", "who wrote about <competitor>'s launch?", "refresh our media list".
- Before a launch, funding announcement, data study or op-ed push; every quarter for a standing beat list.
- Not for writing the pitch to each person: use `journalist-pitch`.
- Not for podcasts: use `podcast-guest-pitching`.
- Not for analysts at research firms: use `analyst-relations`.
- Not for tracking coverage after the pitch: use `pr-monitoring`.

## What you need

Required:
- **The story or beat**: what you'll pitch (a launch, data, a trend view) or the standing topics you want covered.
- **The audience**: who should read the coverage (buyer roles, industry, region). Outlets are judged on reaching them, not on size.

Ask for, or assume and state:
- **Market and language**: default the country most customers are in.
- **Competitors** whose coverage marks the beat. Default: Brand Kit competitors.
- **Existing relationships**: journalists who already know you; they're flagged, not re-researched.
- **List size**: default 1 to 3 exclusive candidates, 15 to 30 core contacts, plus newsletters and communities.
- **Exclusions**: outlets or people the team won't pitch.

## Data and tools

- **In Slate:** Brand Kit gives competitors, products and audiences (roles and pains), which become search terms. Web research runs Google searches, reads author pages, staff pages and articles, and reads Google News RSS search feeds as pages (Google News search itself isn't built into Slate yet). AI Tracker shows which domains AI engines cite for your tracked prompts, so outlets that shape AI answers get a reach bonus. Sheets hold the list so the team can filter by tier and log pitches.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` and `url` set to a Google News RSS search feed (`extract_mode: "json"`, `prompt`: "list each item with title, link, source and date"), then `action: "scrape"` on each article or author page for the byline and recent work; `action: "google_search"` with queries such as `"<competitor>" raises` or `"<topic>" newsletter`; `query_citations` with `view: "domains"` and `category: "OTHER"` to see the third-party sites AI engines cite; `import_csv_to_sheet` to load the finished list into a grid.
- **Without Slate:** the agent's web search and fetch, plus Google News RSS feeds. A media database (Muck Rack, Cision or similar) speeds up discovery but still needs the recency check below. Outlets cited by AI engines can't be measured without a tracker; skip that bonus.

Google News RSS search feed: `https://news.google.com/rss/search?q=<terms>+when:90d&hl=en-US&gl=US&ceid=US:en`. Put phrases in quotes, use `OR` between synonyms and `-word` to drop name collisions; change `hl`, `gl` and `ceid` for other markets. Feeds list headline, outlet, date and link, but not the byline: open the article for the author.

## Procedure

1. **Write the search set.** 8 to 15 terms: the category in buyers' words, the problem, two or three trend terms, each competitor's name, and job titles of the audience (for trade press). Note exclusions for ambiguous words.
2. **Find candidates from five sources.** (a) News search per term over 90 days. (b) Competitor coverage: who wrote about their launches, funding, hires and studies in the past year. (c) Outlets AI engines cite for your category prompts, when you track them. (d) Newsletters and independent writers in the niche: search for `<topic> newsletter`, check Substack and Beehiiv pages and the "recommended" lists on the ones you find. (e) Trade publications' staff or masthead pages. Add the user's existing contacts. Expect 80 to 150 raw names.
3. **Check each person.** Open their author page. Record the last 3 relevant articles with headline, date and link, the format (news, features, analysis, roundups, newsletter), and anything they say about pitches in their bio, social profile or the outlet's tips page. Confirm they still write for the outlet: a byline in the last 90 days.
4. **Qualify with fixed rules.** Keep when they have 2 or more relevant articles in the last 90 days (1 in the last 30 days for a brand-new topic). Drop when they left the outlet, ask not to be pitched, only cover companies unlike yours (public companies only, consumer only), or only write opinion with no outside sources. Record the reason for every drop.
5. **Score the survivors (0 to 10).** Beat fit 0 to 3 (3 = writes about exactly this problem or category). Audience fit 0 to 3 (3 = the outlet's readers are the buyers). Recency 0 to 2 (2 = relevant piece in the last 30 days). Reach 0 to 2 (outlet audience and influence; add 1 when AI engines cite the outlet for your prompts, capped at 2). Tier 1: 8 to 10. Tier 2: 5 to 7. Below 5: drop or keep on a watch list. Newsletters and community writers are scored the same way but listed in their own table.
6. **Write one angle per contact.** One line linking their most relevant recent article to your story: "follow-up to her May 2 piece on staffing gaps: our survey measures the manager time she said nobody tracks". If you can't write the line, they don't belong in Tier 1.
7. **Record the contact route, from public sources only.** The outlet's author page, the journalist's own site or social bio, or the outlet's tips address. Note where each detail came from. Don't guess personal email addresses or collect home details. Honor "no pitches" and any request to be removed.
8. **Pick exclusive candidates.** 1 to 3 Tier-1 names whose outlet reaches the audience best and who have written news (not only features) on the beat. Order them; an exclusive goes to one at a time.
9. **Hand over.** Load the list into a sheet with a status column, and set a re-check date: any contact not verified in 90 days is re-checked before the next pitch.

## Output

```markdown
## Media list: <story or beat>, <market>, built <date>
Sources searched: <news terms, competitor coverage, AI-cited domains, newsletters, staff pages>
Raw candidates: <n>. Kept: <n> (Tier 1 <n>, Tier 2 <n>), newsletters <n>. Dropped: <n> (reasons summarised).

### Exclusive candidates (in order)
1. <Name>, <outlet>: <why first>

### Journalists
| Tier | Score | Name | Outlet | Beat | Last relevant articles (date, link) | Format | Angle for this story | Contact route (source) | Preferences | Relationship | Status |

### Newsletters and independent writers
| Score | Writer | Publication | Audience | Recent relevant issue (date, link) | Angle | Contact route | Notes |

### Dropped (sample)
- <Name>, <outlet>: <reason>
```

## Quality checks

- Every kept contact has at least two dated, linked relevant articles (one for a new topic) from the last 90 days.
- Every contact route has a public source noted; nothing guessed.
- Stated preferences are recorded, and anyone who asks not to be pitched is off the list.
- Every Tier-1 contact has a specific angle tied to a named article.
- Scores follow the rubric; the AI-citation bonus is used only with tracker data.
- The list is sized to the story: a small feature doesn't get 40 names.
- The build date and re-check date are on the sheet.

## Common mistakes

- **Buying volume.** 500 keyword matches produce bounces, irritated writers and no coverage. Twenty checked names beat them.
- **Stale contacts.** Journalists change beats and outlets often. A byline from last year isn't proof they still cover it.
- **Ranking by outlet fame.** A trade newsletter every buyer reads can be worth more than a national outlet that will never cover the category.
- **No angle per person.** If the list can't say why each writer would care, the pitches will be generic too.
- **Ignoring stated preferences.** Pitching someone who asked not to be pitched burns the outlet, not just the person.
- **Mixing journalists, analysts and podcasters.** They need different asks and timelines; keep separate lists.

## Related skills

- `journalist-pitch`: write the pitch for each name, starting with Tier 1.
- `press-release`: the reference copy for the announcement.
- `digital-pr-data-story`: when the list shows writers hungry for numbers you could supply.
- `podcast-guest-pitching`: the podcast version of this list.
- `analyst-relations`: the analyst version, with briefings and inquiries.
- `pr-monitoring`: track who covered you after the pitches.
- `ai-citation-gap-finder`: the full list of sources AI engines cite where you're absent.
