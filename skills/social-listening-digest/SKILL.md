---
name: social-listening-digest
description: "Writes a weekly digest of what people say about your brand, your competitors and your category on Reddit and the open web: every mention found, deduplicated, tagged by who is speaking and what kind of mention it is (praise, complaint, question, comparison, switching, request, misinformation), rated act now, reply, watch or log by fixed rules, grouped into themes in people's own words and compared with last week. The owner gets an alert only when something crosses a threshold. X, LinkedIn and Hacker News mentions join by paste or a connected tool. Use when someone asks for social listening, brand monitoring, what people are saying about us, a weekly mentions report, Reddit monitoring, or an alert when someone complains about us online. Requires Slate (slatehq.com): Reddit research, web research, Brand Kit, and Schedules and Signals for the weekly run."
license: MIT
compatibility: "Requires Slate: Reddit research and web research in the Slate app, Brand Kit, Artifacts for last week's record, and Schedules and Signals for the weekly run and alerts. X, LinkedIn and Hacker News mention feeds are not in Slate yet: paste exports or connect a listening tool."
metadata:
  title: "Social listening digest"
  category: "Social media and community"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_brand_context, web_research, query_artifacts, create_artifact (Slate MCP, web part only); Reddit research, Web research, Brand Kit, Artifacts, Schedules, Signals and Slack in the Slate app. X, LinkedIn and Hacker News mention data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/social-listening-digest"
  author: "Slate"
  version: "1.0.0"
---

# Social listening digest

A Monday note on what people said about you, your competitors and your category last week, and what to do about it. It searches Reddit and the open web with a saved watchlist, removes duplicates and name collisions, tags each mention by speaker and type, and rates it act now, reply, watch or log by fixed rules. Themes are written in people's own words with counts of separate people, and every number is compared with last week's saved record. A quiet week is three lines; an alert reaches the owner only when a rule is crossed.

> **Requires Slate.** This skill runs on Reddit research, web research, your Brand Kit and the weekly Schedules and Signals from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Reddit research, Schedules and Signals aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Set up social listening", "what are people saying about us?", "monitor Reddit for our brand", "weekly mentions report", "tell me when someone complains about us", "how do people talk about our competitors?"
- Every week once the watchlist is agreed. The first run takes the baseline.
- Not for drafting the reply to a thread the digest flags: use `reddit-reply-drafter`.
- Not for press coverage: use `pr-monitoring`.
- Not for what competitors themselves ship and publish: use `competitor-weekly-digest`.
- Not for a one-off deep read of brand perception: use `brand-perception-research`.

## What you need

Required:
- **Brand terms**: name and its common misspellings, product names, the domain, official handles, and the founder's name if they are public. Default to Brand Kit.
- **Competitors**: three to five. Default to Brand Kit's list.

Ask for, or assume and state:
- **Category and problem phrases**: five to ten things buyers type when they have the problem ("best way to track X", "alternative to Y"). If missing, draft them from Brand Kit and confirm.
- **Exclusions**: words that separate your brand from things with the same name.
- **Owner and destination**: who gets alerts; where the digest goes (chat, a saved document, a connected Slack channel).
- **Run time**: default Monday 08:00 in the owner's timezone, covering the previous Monday to Sunday.
- **Pasted sources**: X, LinkedIn or Hacker News results, if the team uses them.

## Data and tools

- **In Slate:** Brand Kit gives brand terms, products and competitors. Reddit research (app only) searches Reddit posts by term with a sort order and a time window, and reads a thread's comments. Web research runs Google searches for recent forum threads, blog posts, reviews and news, reads the pages it finds, and can find Hacker News threads through Google, but there is no Hacker News feed in Slate. Artifacts keep the watchlist and each week's digest, so the next run compares against a record. Schedules (app only) runs the digest every week; Signals (app only) sends the owner a short alert only when a rule below is crossed; Slack (app only) can deliver the digest to a connected channel.
- **With the Slate MCP server:** Not available through MCP yet; use the Slate app. The web part alone (`get_brand_context`, `web_research` with `action: "google_search"` and `action: "scrape"`, `query_artifacts` and `create_artifact`) works through MCP, but without Reddit it isn't this digest.
- **X, LinkedIn and Hacker News:** not in Slate yet. Paste a listening tool's export or search results each week, or connect a tool: Hacker News has a free public search API, X has a paid API, and LinkedIn has no public search API, so it needs a listening tool or a manual search.
- **Without Slate:** you rebuild the whole loop: the Reddit API under its terms (or threads pasted by hand), web search, a place to keep last week's record, a comparison step, a scheduler and an alert route.

## Procedure

1. **Build the watchlist (first run).** Brand terms, competitor names, category and problem phrases, and exclusions. Search the bare brand name first; if most results are about something else, add exclusion words and require a product or category word next to the name. Save it.
2. **Set the window.** The previous Monday to Sunday. On the first run, also read the 30 days before, for the baseline, but report only the last 7 days as "this week".
3. **Collect.**
   - Reddit: each brand term, each competitor and each category phrase, sorted by new, limited to the week. Read the comments of every thread that mentions you or a competitor, and of category threads with ten or more comments.
   - Web: Google searches for each brand and competitor term plus recency words, and the category phrases; read the pages that mention a watchlist term. Add a search restricted to news.ycombinator.com.
   - Pasted sources, tagged by platform.
   Keep the same queries every week so the counts compare.
4. **Clean.** Remove duplicates (same URL, cross-posts, syndicated copies), name collisions and items dated outside the week. Tag the speaker: independent, owned (your team and accounts) or affiliated (partners, affiliates, competitors' staff). Count only independent mentions in volumes; list the others separately.
5. **Classify** each independent mention: subject (you, a competitor, the category), type (praise, complaint, question, comparison, switching to or away, feature request, misinformation, passing mention) and sentiment.
6. **Rate** each mention:
   - **Act now** when any alert rule is met: a security, safety, legal or outage claim about you the team may not know; a negative thread about you in its subreddit's top 10 for the week; your mentions at twice or more the previous four-week average, with at least 10 mentions; a new complaint theme from three or more separate people; false information about you in two or more places; a competitor's outage, shutdown, price rise or acquisition that its users are discussing.
   - **Reply** when an open question, comparison or complaint from the week has a useful answer you can give, under the community's rules.
   - **Watch** when a theme has two separate people behind it, or a competitor praise theme is growing.
   - **Log** for everything else.
7. **Find the themes.** Group mentions in people's own words. For each theme: the number of separate people, one or two short quotes with links, and whether it's new, growing or fading against last week.
8. **Compare** with last week's record: mentions by type and platform, conversation share (your independent mentions ÷ yours plus competitors' from the same queries), themes added and dropped. Say every count is a sample of what search returns.
9. **Hand off.** Reply candidates go to `reddit-reply-drafter` for a named person to post from their own account. Product bugs and requests go to their owner with links. Never send a direct message to someone who didn't ask for contact, and never reply from the digest itself.
10. **Alert and save.** Send at most three alerts a week, one per act-now item: what happened, the link, the suggested owner and action. Save the digest and the record for next week.

## Output

```markdown
## Social listening: week of <Monday date>
Watched: <brand>, <competitors>, <n> category phrases. Sources: Reddit, web<, pasted: X / LinkedIn / HN>.
Independent mentions: <n> (last week <n>). Conversation share: <x%> (last week <y%>).

### Act now
| What | Where (link, date) | Why it's urgent | Owner | Suggested action |

### Reply candidates
| Thread (link, date) | Subreddit or site | Type | Why we can help | Who should reply |

### Themes
| Theme (their words) | Subject | People | New / growing / fading | Quotes (links) |

### Competitors
- <competitor>: <what people praised or complained about, switching talk>

### Couldn't check
- <source or query, reason>
```

Keep it under 500 words in a normal week. Logged mentions stay in the saved record, not the note.

## Quality checks

- Every mention has a link to the post or comment itself and a date inside the week.
- Counts include only independent mentions, after duplicates and name collisions were removed.
- Every "new" or "growing" claim comes from the saved record, never from memory.
- Each act-now item meets a written rule; no more than three alerts went out.
- Quotes are short, exact and attributed by link; no personal details about posters were collected beyond what the link shows.
- Sources that failed or weren't pasted are listed under "Couldn't check".

## Common mistakes

- **Counting noise.** One thread cross-posted to five subreddits is one mention. Deduplicate first.
- **Name collisions.** A brand that shares a common word drowns in unrelated posts. Write exclusions on day one.
- **Reading Reddit as the market.** Its most vocal users are not all your buyers. Use it for direction and language, not market size.
- **Alerting on everything.** If every week has an alert, nobody reads them. Hold to the rules.
- **Replying from the brand by reflex.** Many communities don't want vendors. Check the rules before anyone posts.
- **Changing the queries.** New queries make week-on-week counts meaningless. Add terms in a separate line until they have a baseline.

## Related skills

- `reddit-reply-drafter`: draft a disclosed reply to a thread the digest flags.
- `community-engagement-plan`: a plan for showing up in the communities that keep appearing.
- `brand-perception-research`: a full read of how reviews, Reddit and AI answers describe you.
- `reddit-pain-points`: mine category threads for pain points and buyer language.
- `crisis-comms-plan`: when an act-now item turns into a crisis.
- `scheduled-routines`: set up other weekly checks that report only when something changed.
