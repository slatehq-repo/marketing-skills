# Trend sources and scoring

How to pull each source the same way, and how to turn the numbers into a stage.

## Sources

**Google Trends** (trends.google.com)
- Values run 0–100, relative to the highest point in that one download. They are not search counts.
- Compare up to five terms per download. To compare more, keep one anchor term (a stable, mid-sized term in the category) in every download and express each term as a ratio to the anchor.
- Use "Past 5 years" (weekly points) to see seasons and long-term direction; "Past 12 months" for recent shape. Set the region and, where it helps, the category.
- "Rising" related queries and topics list what grew most in the period; "Breakout" means growth above 5,000%, often from a near-zero base.
- Low-volume terms show zeros and noise; repeat pulls differ slightly because the data is sampled.
- Download the CSV for each comparison and keep it with the report.

**Keyword volumes** (Semrush or Ahrefs; built into Slate)
- Average monthly searches give absolute size; the 12-month trend shows direction. Use them to tell a big, steady topic from a small, fast one.

**News**
- Use the agent's web search with recent results, a news API, or Google News's RSS search feed (`https://news.google.com/rss/search?q=<term>`), which many agents can fetch.
- Count distinct articles per month for the term; drop syndicated copies of the same press release.
- Note the share of coverage that is a company's own announcement versus independent reporting.

**Hacker News** (free, no key)
- Search API: `https://hn.algolia.com/api/v1/search_by_date?query=<term>&tags=story&numericFilters=created_at_i><unix time>` returns stories newest first, with points and comment counts. Use `search` instead of `search_by_date` to sort by relevance.
- Count stories per month and sum points and comments. Read the top threads' comments for practitioner opinion.
- Best for developer tools, data, security, AI and startup categories; thin for most consumer and non-technical B2B topics.

**Reddit**
- Use the Reddit API, a scraper, Research in the Slate app, or threads the user pastes.
- Pick three to five subreddits where the audience talks (check member counts and that recent posts are on topic). Pull top posts for the past month and the past year, and search each candidate term with a time filter.
- Count posts per month mentioning the term and the median comments per post. Read the comments of the top threads for the language people use.

**YouTube** (optional; Research in the Slate app or the YouTube Data API)
- New videos on the topic per month and their views, for categories where buyers learn by video.

## Momentum formulas

For each candidate and each source with data:

- **Growth** = (value in the last 90 days ÷ value in the same 90 days a year earlier) − 1. Where a source has less than a year of history, use the previous 90 days and say so.
- **Acceleration** = monthly rate in the last 30 days ÷ monthly rate in the 60 days before. Above 1.2 is speeding up; below 0.8 is slowing.
- **Breadth** = number of source types (search, news, Hacker News, Reddit) with growth above +25%. Range 0–4.

Show growth as a percentage with the two values behind it. On small numbers (under 10 posts or articles a month), show the counts instead of a percentage.

## Stages

| Stage | Rule of thumb |
|---|---|
| Emerging | Small base, growth above +100% in one or two sources (usually Reddit or Hacker News), little news, search interest near zero |
| Rising | Growth above +25% in three or more sources, news coverage climbing, search interest growing for two or more quarters |
| Peaking | High level in all sources, acceleration below 1, many vendors marketing it, mainstream press explaining it |
| Fading | Declining for two or more quarters in search and conversation |
| Seasonal | Rises and falls at the same time each year in at least three of the last five years |
| One-off spike | A jump tied to one event that returns to its old level within weeks |

A topic can be seasonal and rising at the same time (each year's peak higher than the last): say both.

## Durability tests (keep a trend that passes three or more)

1. Rising in search and in conversation, not only one.
2. Practitioners are talking, not only vendors: fewer than half of the posts and articles come from companies selling it.
3. A lasting cause: a technology shift, regulation, a cost change or a new behaviour, rather than a single event.
4. Growth over at least two quarters.
5. Questions are getting more specific: from "what is" to "how to", "which tool", "how much".

## Evidence table per trend

| Source | Metric | Window | Value | Prior value | Change | Link or file | Pulled |
|---|---|---|---|---|---|---|---|

Values are placeholders until pulled. Never fill a row from memory; write "no data" instead.
