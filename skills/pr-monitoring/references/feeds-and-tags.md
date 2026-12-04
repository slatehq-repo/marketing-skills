# Feeds, queries and tags

Read this when building the watchlist (step 1) and when tagging (step 5).

## Google News RSS search feeds

```
https://news.google.com/rss/search?q=<query>&hl=<lang>-<COUNTRY>&gl=<COUNTRY>&ceid=<COUNTRY>:<lang>
```

- United States, English: `hl=en-US&gl=US&ceid=US:en`. United Kingdom: `hl=en-GB&gl=GB&ceid=GB:en`. Germany: `hl=de&gl=DE&ceid=DE:de`. India, English: `hl=en-IN&gl=IN&ceid=IN:en`.
- Time window inside the query: `when:1d`, `when:2d`, `when:7d`, `when:30d`.
- URL-encode the query: spaces as `+` or `%20`, quotes as `%22`.
- Each item gives a headline, a Google News link, the outlet name and a publication time. There is no byline and no full text: open the article.
- A feed returns a limited number of items (often around 100). If a baseline query fills it, split the query by product or shorten the window.

## Query patterns

| Need | Query |
|---|---|
| Exact brand | `"Beacon Health"` |
| Brand variants | `"Beacon Health" OR "BeaconHealth" OR "Beacon Rx"` |
| Name collision | `"Beacon" (clinic OR scheduling OR staffing) -lighthouse -"Beacon Hill"` |
| Executive | `"Maria Lund" (Beacon OR clinic)` |
| Competitor | `"Northwind Care" OR "Northwind Health"` |
| Topic | `"clinic staffing" OR "nurse scheduling" OR "staffing ratios"` |
| One outlet | `"Beacon Health" site:example-trade-news.com` |

Test every query once by reading its results. If more than a fifth of items are about something else, add exclusions or context words.

## Sources the feeds miss

Small trade publications, association newsletters and regional outlets are often missing from Google News. List them as must-watch sites and read their news or latest-articles page each run. Paywalled sites appear in feeds, but their text can't be read: tag from headline and snippet and mark "not read".

## Tags

| Tag | Values | Rule |
|---|---|---|
| Group | brand, competitor, topic | Brand wins if a story mentions you and a competitor |
| Type | feature, news, quote, mention, list inclusion, review, syndicated release, opinion | Syndicated release = your or a competitor's release text reprinted |
| Prominence | headline or lead; body with quote; passing mention | Headline or lead = named in the headline or first two paragraphs |
| Sentiment toward you | positive, neutral, negative, mixed | About you, not the article's topic; quote the sentence |
| Accuracy | correct; errors listed | Check against your facts page or Brand Kit; name each wrong fact |
| Tier | 1, 2, 3 | From the media list; otherwise 1 = national or top trade outlet buyers read, 2 = trade and regional, 3 = blogs, aggregators, release sites |
| Links to you | yes, no | Any link to your domain |
| Messages carried | list | Which of your key messages appear in the writer's words or a quote |

Sentiment examples:
- Positive: "Beacon's scheduler cut overtime at three clinics."
- Neutral: "Beacon, Northwind and others sell scheduling tools."
- Negative: "Several clinics said Beacon's rota tool failed during the March outage."
- Mixed: praise and a complaint about you in the same piece.

## Rating rules (summary)

| Rating | Fires when |
|---|---|
| Act today | Wrong fact about you in a Tier 1 or 2 outlet; negative story with 3+ pickups in 24 hours; crisis terms about you (breach, outage, lawsuit, layoffs, recall, investigation); a reporter waiting on comment; competitor funding, acquisition or major launch |
| This week | Positive or neutral feature or quote; mention without a link; outdated facts in a list or comparison |
| Log | Everything else |

An alert names the rule that fired. One alert per story, even if more pickups arrive later; add the new count to the next digest instead.

## Weekly roll-up table

| Week | Stories about us | Tier 1 | Negative | Errors found / fixed | Links earned | Share of coverage vs competitors | Messages carried | Newly cited by AI engines |
