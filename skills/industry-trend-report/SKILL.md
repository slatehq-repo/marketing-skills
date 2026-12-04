---
name: industry-trend-report
description: "Finds the topics rising in an industry and separates lasting trends from spikes and fads: candidates gathered from Google Trends, news, Hacker News and Reddit, each measured for growth, acceleration and breadth across sources, placed on a stage (emerging, rising, peaking, fading, seasonal or one-off spike), explained with its drivers and who is talking, and turned into dated actions for content, product marketing and positioning. Use when someone asks for an industry trend report, what's trending in our market, emerging topics, rising themes for the content calendar, a quarterly trends briefing for leadership, or whether a topic is a fad. Needs Google Trends and Reddit data: connect a scraper or the platforms' APIs, or paste exports; news and Hacker News work with ordinary web search and fetch."
license: MIT
compatibility: "Needs Google Trends data (CSV downloads, a scraper or an API) and Reddit data (the Reddit API, a scraper or pasted threads); news and Hacker News work with web search and fetch. Slate adds Reddit research in the app, keyword volumes with a 12-month trend, web research and Brand Kit, not Google Trends or a news archive yet."
metadata:
  title: "Industry trend report"
  category: "Competitive and market intelligence"
  requires: "data"
  data-needed: "Google Trends data; Reddit data (API)"
  slate-tools: "keyword_research, web_research, get_brand_context, create_artifact (Slate MCP); Research (Reddit and YouTube), Semrush, Web research, Live AI search and Brand Kit in the Slate app. Google Trends and Google News are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/industry-trend-report"
  author: "Slate"
  version: "1.0.0"
---

# Industry trend report

Tells a marketing team which topics in its industry are actually gaining ground, how far along each one is, and what to do about it before competitors do. Candidate topics come from four kinds of evidence: what people search (Google Trends, keyword volumes), what the press covers (news), what practitioners discuss (Hacker News, Reddit). Each topic is measured the same way in every source, given a stage from emerging to fading, and kept only if more than one kind of evidence agrees. A generic attempt lists ten buzzwords from memory; this report shows the curve, the date, the source and the action for each trend, and says which popular topics are already past their peak.

> **Needs live data.** Google Trends and Reddit data don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export. News and Hacker News can be read with ordinary web search and fetch.

## When to use

- "Industry trend report", "what's trending in our market?", "emerging topics in <category>", "rising themes for next quarter's content", "trends briefing for the leadership offsite", "is <topic> a fad?"
- Quarterly, before planning content, a campaign theme or a positioning update; or when the team keeps hearing a new term in calls.
- Not for when to publish around yearly peaks: use `seasonality-planner`.
- Not for reacting to this week's news: use `newsjacking-planner`.
- Not for trending formats and sounds on TikTok: use `tiktok-trend-research`.
- Not for mentions of your brand and competitors: use `social-listening-digest`.

## What you need

Required:
- **Industry or category**, in the words buyers use, and **the audience** (role, company type or consumer segment).
- **Region and language**. Default: your main market.

Ask for, or assume and state:
- **Purpose**: content planning, product marketing and positioning, or a leadership briefing. It decides how many trends and how much depth. Default: content planning, top 5–8 trends.
- **Window**: default the last 90 days against the same 90 days a year earlier, with five years of search history for context.
- **Seed terms**: 10–20 category, problem and technology terms. If missing, derive them from Brand Kit, the website and competitors' sites.
- **Communities**: the three to five subreddits or forums where the audience talks. If missing, find them in step 2.

## Data and tools

- **In Slate:** Google Trends and a news archive aren't in Slate yet. Research in the app searches Reddit posts by term with a time window and reads a thread's comments, and searches YouTube and reads a video's details and transcript. Semrush gives a keyword's monthly volume and its 12-month trend, which sizes the demand behind a topic. Web research runs Google searches and reads articles, newsletters and Hacker News pages. Live AI search shows what ChatGPT, Perplexity and the other engines answer about a topic today, a quick check on whether a settled answer exists yet. Brand Kit gives your audience and category.
- **With the Slate MCP server:** `get_brand_context`; `keyword_research` with `view: "related"` and `keyword_type` set to `related`, `broad` or `questions` returns keyword ideas with their volume and Semrush's 12-month trend values, and `view: "overview"` gives one keyword's average monthly volume; `web_research` with `action: "google_search"` for recent coverage and `action: "scrape"` to read an article or a Hacker News thread; `create_artifact` to save the report. Reddit and YouTube research are in the app only; Google Trends isn't available through MCP.
- **Without Slate:** Google Trends CSV downloads from trends.google.com (five terms per comparison), a Trends scraper or API; the Reddit API or threads pasted by the user; Hacker News's free search API; news through the agent's web search or a news API; keyword volumes from Semrush or Ahrefs. How to pull each one: `references/trend-sources-and-scoring.md`.

## Procedure

1. **Frame the report.** Write down the category, audience, region, purpose, window and seed terms in five lines. Confirm anything you inferred in one message before pulling data.
2. **Gather candidates (30–60).** From each source, for the window:
   - Google Trends rising related queries and topics for each seed ("Breakout" means growth above 5,000%).
   - News: category terms with words like report, launch, regulation, raises, study; note recurring subjects.
   - Hacker News: stories matching the category words, sorted by points.
   - Reddit: top posts in the audience's subreddits for the past month and quarter, plus searches on the seeds.
   - Your own signals if available: terms prospects use on calls, new questions in support.
   Write each candidate as a short noun phrase and merge synonyms ("AI agents" and "agentic AI" are one candidate).
3. **Measure each candidate in each source** over the same window: Google Trends interest (compared in batches with one shared anchor term), keyword volume and its 12-month trend, news articles per month, Hacker News stories and points per month, Reddit posts and comments per month. Write "no data" where a source has none; don't fill gaps with estimates.
4. **Score momentum** with the formulas in the reference: growth (last 90 days against the same period a year earlier, or against the previous 90 days for sources without a year of history), acceleration (last 30 days against the 60 before), and breadth (how many of the four source types show growth: search, news, Hacker News, Reddit).
5. **Assign a stage**: emerging, rising, peaking, fading, seasonal or one-off spike, using the stage table in the reference. Check five years of search history before calling anything a trend: a topic that rises every autumn is seasonal.
6. **Test durability.** Keep a topic as a trend only if it passes at least three of five tests: rising in search and in conversation; practitioners, not only vendors, are talking; a lasting cause (a technology shift, regulation, cost change, new behaviour) rather than one event; growth over at least two quarters; people's questions getting more specific (from "what is" to "how to" and "which tool").
7. **Rate fit** from 1 to 5: how much the audience cares and whether you have a credible right to speak or sell into it. Drop low-fit topics however hot they are.
8. **Explain each top trend**: what it is, its stage, the evidence table, why now, who's talking (practitioners, vendors, press, analysts), the questions people ask in their own words, the sceptical view, and what to do with a date (publish by, brief sales by, test by).
9. **List the rest**: a watch list of emerging topics with one source only, and a list of popular topics that are peaking or fading, so the team stops investing in them.

## Output

```markdown
## Industry trends: <category>, <region>, <window>
Sources: <Google Trends / news / Hacker News / Reddit / keyword data>, pulled <date>. Candidates measured: <n>.

### Headline
3–4 sentences: the trends that matter most for us and the first actions.

### Top trends
| Trend | Stage | Search growth | News growth | HN / Reddit growth | Breadth (0–4) | Durability tests passed | Fit (1–5) | Action and date |

### <Trend name> (one block per top trend)
- What it is: …
- Why now: …
- Evidence: <source, metric, window, value, link>
- Who's talking: …
- What people ask: "<question>" (<source, date, link>)
- Sceptical view: …
- What we do: <action, owner, date>

### Watch list (emerging, thin evidence)
| Topic | First seen | Source | What would confirm it |

### Peaking or fading
| Topic | Stage | Evidence | Recommendation |

### Method and limits
```

## Quality checks

- Every number states its source, metric, window and pull date.
- Google Trends values are described as relative interest (0–100), never as searches; separate downloads are compared only through a shared anchor term.
- Every top trend has growth in at least two source types and passed at least three durability tests.
- Five years of search history were checked before anything was called a trend rather than seasonal.
- Vendor announcements are not counted as adoption.
- Quotes from Reddit and Hacker News are short, exact, dated and linked.
- Each top trend ends with an action, an owner and a date.

## Common mistakes

- **Reading Google Trends as volume.** It's relative interest within one download. Pair it with keyword volumes to size demand.
- **A news spike called a trend.** One announcement makes a two-week spike. Look for two quarters of growth and more than one source.
- **Counting vendor noise.** When most posts about a topic come from companies selling it, adoption hasn't started.
- **Treating Hacker News or Reddit as everyone.** Hacker News leans to developers and founders; Reddit to its most vocal users. Use them for direction and language, not market size.
- **Missing seasonality.** Budget planning, tax and back-to-school topics rise every year. Check several years.
- **Trends without a "so what".** A list of buzzwords changes nothing. Each top trend needs an action and a date.

## Related skills

- `seasonality-planner`: dates for topics with yearly peaks.
- `newsjacking-planner`: angles on this week's news.
- `thought-leadership-angles`: defensible points of view on a rising trend.
- `original-research-report`: own a trend with first-party data.
- `content-strategy`: fold the trends into the content plan.
- `social-listening-digest`: ongoing mentions of your brand, competitors and category.
