---
name: pr-monitoring
description: "Monitors news coverage of your brand, competitors and topics every day: Google News searches read through their RSS feeds plus web research, deduplicated with syndicated copies collapsed into one story, each article tagged by type, prominence, sentiment toward you, accuracy, outlet tier and whether it links to you, then a short daily digest, a running coverage log with week-on-week counts, and an alert to the owner only when something needs action today (an error to correct, a negative story spreading, a reporter asking for comment, a competitor move). Use when someone asks for PR monitoring, media monitoring, press coverage tracking, news alerts for our brand, who wrote about us, competitor news or a daily coverage report. Requires Slate (slatehq.com): web research, Brand Kit, Artifacts, Schedules and Signals."
license: MIT
compatibility: "Requires Slate: web research and Brand Kit (app or MCP server) for the reads, Artifacts for the coverage log, and Schedules and Signals in the Slate app for the daily run and alerts. Google News search isn't built into Slate yet: its public RSS feeds are read like web pages. Paywalled text, broadcast, print-only and social posts are not covered."
metadata:
  title: "PR monitoring"
  category: "PR, communications and reputation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_brand_context, web_research, query_citations, create_artifact, query_artifacts, update_artifact (Slate MCP); Web research, Brand Kit, AI Tracker, Artifacts, Schedules and Signals in the Slate app. Google News search is not built into Slate yet; its RSS feeds are read as web pages."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/pr-monitoring"
  author: "Slate"
  version: "1.0.0"
---

# PR monitoring

A morning note that answers three questions: who wrote about us, our competitors or our topics since yesterday; is any of it wrong or getting worse; and what should someone do today. It reads Google News search feeds and the trade sites your buyers read, collapses fifty syndicated copies of one story into a single line, opens each article, and tags it the same way every day, so the counts mean something over weeks. A quiet day is two lines. The owner gets an alert only when a fixed rule says something needs action before tomorrow.

> **Requires Slate.** This skill runs on web research of news feeds and articles, your Brand Kit's competitors and a saved coverage log from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Set up PR monitoring", "media monitoring for our brand", "who wrote about us this week?", "track our press coverage", "alert me when we're in the news", "competitor news every morning", "coverage report for the launch".
- Daily once the watchlist is agreed; hourly checks only during a launch or an incident. The first run takes a 30-day baseline.
- Not for Reddit, X and community chatter: use `social-listening-digest`.
- Not for what competitors ship on their own sites: use `competitor-weekly-digest`.
- Not for how AI engines describe you: use `ai-brand-narrative-audit`.
- Not for running a live incident: use `crisis-comms-plan` (this skill feeds it).

## What you need

Required:
- **Brand terms**: company name, product names, executives who speak publicly, common misspellings, and words that collide with the name (a brand called Beacon needs exclusions).
- **Owner**: who receives the digest and alerts.

Ask for, or assume and state:
- **Competitors**: default the Brand Kit list, up to five.
- **Topics**: 3 to 8 category or issue terms. Default: the category and the main problem you solve.
- **Markets and languages**: default the main market.
- **Outlet tiers**: Tier 1 outlets (the ones that move buyers or investors) and must-watch trade sites that Google News may miss. Default: build tiers from the media list if one exists.
- **Run time**: default 8 a.m. in the owner's time zone.

## Data and tools

- **In Slate:** Brand Kit gives brand names, products and competitors. Web research reads Google News RSS search feeds as pages, opens each article, runs Google searches as a cross-check and reads trade sites' news pages. Artifacts keep the watchlist and the coverage log, so each run compares with a record. Schedules (app only) runs it every morning; Signals (app only) sends the owner a short alert only when an act-today rule fires. AI Tracker shows whether AI engines start citing a new article for your prompts.
- **With the Slate MCP server:**
  - `get_brand_context` for brand terms and competitors.
  - `web_research` with `action: "scrape"`, `url` set to each RSS search feed and `extract_mode: "json"` with a `prompt` such as "list every item with title, link, source and publication date"; `action: "scrape"` with `extract_mode: "markdown"` on each new article; `action: "google_search"` with `query` set to the brand name in quotes and `locale` for the market, to catch what the feeds missed.
  - `query_citations` with `view: "urls"` and `search` set to an article's domain, to see whether AI engines cite it.
  - `query_artifacts` with `view: "repository"` and `q` to find the log; `create_artifact` or `update_artifact` to save today's entries and digest.
  - Schedules and Signals are in the app only.
- **Running it daily without Slate's scheduler:** your agent's own scheduled task or a cron job that starts the agent with this skill and the Slate MCP server connected; alerts go wherever that scheduler can post.
- **Without Slate:** Google Alerts delivered to RSS and Google News feeds in a feed reader, plus a spreadsheet. You rebuild deduplication, tagging, the log and the alert rules by hand.

Feed format, query syntax and tag definitions: `references/feeds-and-tags.md`.

## Procedure

1. **Build the watchlist once.** Three groups: brand (names, products, executives), competitors, topics. Write one feed query per group and market, with quotes for phrases, `OR` between variants and `-word` exclusions for collisions. Save the watchlist in the log.
2. **Take the baseline.** First run: read the feeds with a 30-day window, tag everything (steps 4 and 5), and record daily averages per group. Don't alert on baseline items.
3. **Collect.** Each run reads every feed with a 2-day window (overlap is safe; step 4 removes repeats), runs one Google search per brand term, and reads the news pages of must-watch trade sites. Keep only items not already in the log.
4. **Deduplicate.** Same URL: one item. Same headline or same first paragraph across outlets: one story, with the syndicated copies counted as pickups and the original source named. Resolve feed links to the outlet's own URL by opening the article.
5. **Read and tag.** Open each item. Tag: group (brand, competitor, topic); type (feature, news, quote, mention, list inclusion, review, syndicated release, opinion); prominence (headline or lead, body with quote, passing mention); sentiment toward you (positive, neutral, negative, mixed) with the sentence that shows it; accuracy (list any wrong fact about you: price, funding, customer, product, people); outlet tier; author; links to your site (yes, no); your key messages carried (which). Paywalled: tag from headline and snippet and mark "not read". Never guess what's behind a paywall.
6. **Rate each story.** Act today: a factual error about you in a Tier 1 or 2 outlet; a negative story picked up by 3 or more outlets in 24 hours; any story with crisis terms about you (breach, outage, lawsuit, layoffs, recall, investigation); a reporter's request for comment found in coverage ("did not respond by press time"); a competitor's funding, acquisition or launch that sales will be asked about this week. This week: positive or neutral features (thank the writer, share internally, add to the press page), a mention without a link (`unlinked-mentions`), outdated facts in a list article. Log: everything else.
7. **Compare.** Count today's stories by group, type and sentiment against the 7-day and 28-day daily averages. Share of coverage: stories naming you versus each competitor over 7 days. Flag a change only when it's both twice the average and at least 3 stories.
8. **Write and save.** Append the tagged stories to the log, write the digest, and send one alert per act-today story through Signals, keyed to the story so a second run doesn't repeat it. Pass crisis-term stories to `crisis-comms-plan`.
9. **Roll up weekly and monthly.** Stories by tier, share of coverage against competitors, sentiment mix, message pickup, links earned, errors found and corrected, and which new articles AI engines now cite.

## Output

Daily digest (the log holds the detail):

```markdown
## Coverage, <date> (since <last run>)
Act today: <n> · This week: <n> · Logged: <n> · vs 7-day average: <up/down/flat>

### Act today
- <Outlet (tier)>, <author>: "<headline>" (<link>). <type, prominence, sentiment>.
  Why: <rule fired>. Do: <correct the error with … / prepare comment / brief sales>. Owner: <name>.

### This week
- <one line each, with the action>

### Competitors and topics
- <Competitor>: <story, one line>
- <Topic>: <n> stories; notable: <headline, link>

Not read (paywall): <n>. Feeds checked: <n>. Errors: <feeds that failed>.
```

Log columns: date found, published, group, outlet, tier, author, headline, URL, original source, pickups, type, prominence, sentiment, evidence sentence, accuracy issues, links to us, messages carried, rating, action, owner, status.

## Quality checks

- Every story in the digest was opened, or is marked "not read".
- Syndicated copies are collapsed into one story with a pickup count.
- Every negative or inaccurate tag quotes the sentence it rests on.
- Alerts fired only on the written rules, once per story.
- Counts compare against the saved log, not memory; feed failures are reported, not hidden.
- Name collisions were filtered; nothing about another "Beacon" got in.

## Common mistakes

- **Counting copies as coverage.** Thirty wire pickups of your own release are one story you paid for, not thirty articles.
- **Alerting on everything.** An owner who gets ten pings a day stops reading them. Alert on rules, digest the rest.
- **Tagging sentiment from the headline.** A neutral headline can sit over a damaging paragraph. Read the article.
- **Missing errors.** The most useful catch is a wrong price or funding figure in a well-read outlet; correct it the same day.
- **Guessing reach.** Don't invent audience numbers or advertising-value figures. Use tiers.
- **Only watching the brand.** Competitor and topic coverage shows who to pitch next and what reporters are asking.

## Related skills

- `crisis-comms-plan`: what to do when an act-today story is the start of an incident.
- `media-list-builder`: turn the writers who covered your topic into a pitch list.
- `unlinked-mentions`: ask for links from coverage that names you without one.
- `social-listening-digest`: the same discipline for Reddit and the open web.
- `competitor-weekly-digest`: competitors' own launches, pricing and pages.
- `ai-brand-narrative-audit`: whether the coverage is changing what AI engines say about you.
