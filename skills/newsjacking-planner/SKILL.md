---
name: newsjacking-planner
description: "Finds timely angles in the news for your category and decides which ones are worth acting on: scans Google News and the sources your audience follows, runs each story through fit, safety, something-to-add and timing gates, then plans the fastest credible response (expert comment, reactive post, explainer, data point or journalist pitch) with an owner, an approval path and a publish-by time. Use when someone asks for newsjacking, reacting to industry news, timely content ideas, what's happening in our space this week, trending topics to comment on, or how to respond to a breaking story."
license: MIT
compatibility: "Any AI agent with web search or web fetch. Google News RSS feeds can be read with a plain fetch, no API key needed. Search demand data (Semrush or Ahrefs) is optional."
metadata:
  title: "Newsjacking planner"
  category: "Content strategy"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, keyword_research (Slate MCP); Brand Kit, Web research and Live AI search in the Slate app. Google News search is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/newsjacking-planner"
  author: "Slate"
  version: "1.0.0"
---

# Newsjacking planner

Scans the news your buyers are reading, picks the few stories where your brand has something real to add, and plans a response fast enough to matter. Every story passes four gates in order (fit, safety, something to add, timing) before anyone writes a word; most stories should fail one of them. The survivors get an angle, a format matched to how far the story has run, a named spokesperson, an approval path and a publish-by time, plus a follow-up that turns a one-day reaction into a page that keeps working. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Anything in the news we should jump on?", "newsjacking ideas", "react to <announcement>", "what's happening in our industry this week", "timely angles for the newsletter", "should we comment on this".
- A daily or twice-weekly scan for a team with a fast lane for reactive content, or a one-off decision about a breaking story.
- Not for longer-term trends and rising topics: use `industry-trend-report`.
- Not for durable points of view: use `thought-leadership-angles` (and apply them to news here).
- Not for writing the pitch itself: use `journalist-pitch` and `media-list-builder`.
- Not for trending sounds and formats on TikTok: use `tiktok-trend-research`.

## What you need

Required:
- **The brand**: what it sells, to whom, and the topics it can speak on credibly.
- **Spokespeople**: who can be quoted, on which topics, and how fast they can respond.

Ask for, or assume and state:
- **Watch terms**: 10–20 terms in four groups: category terms, customer problems, platforms and regulators the audience depends on, and the audience's own industry. Default: derive them from the brand and list them.
- **Exclusions**: competitors you never mention, topics legal won't touch.
- **Market and language**: default the main customer market.
- **Approval path**: who can approve a reactive post within two hours, and who for a press comment.
- **Scan window**: default the last 48 hours.

## Data and tools

- **In Slate:** Brand Kit gives positioning, products, voice and competitors for the fit gate. Web research runs Google searches and reads articles and primary sources. Live AI search shows whether ChatGPT, Perplexity, Gemini and Google's AI answers have picked up the story yet, and what they say. Google News search isn't in Slate yet: read its RSS feed with a plain web fetch.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"`, a `query` and `locale` to see who has covered a story, `action: "scrape"` to read the primary source (the announcement, filing, study or changelog) rather than the coverage, and `action: "llm_search"` with a `query` to see how AI engines answer questions about it now. `keyword_research` with `view: "overview"` checks whether a story's main term already has search demand; brand-new terms show little or none, so zero doesn't mean no interest. Google News isn't available through MCP.
- **Without Slate:** the agent's web fetch on Google News RSS: `https://news.google.com/rss/search?q=<terms>+when:2d&hl=en-US&gl=US&ceid=US:en` (change `hl`, `gl` and `ceid` for other markets; quote phrases; `when:1d` or `when:7d` sets the window). Add the sources the audience follows: regulators' and standards bodies' release pages, major platforms' official blogs and changelogs, industry newsletters, relevant subreddits and Hacker News.

## Procedure

1. **Scan.** Fetch the feed for each watch term over the window. For each story keep: headline, outlet, publish time with time zone, link. Group duplicates into one story and count the outlets covering it (more outlets in fewer hours means momentum). Drop anything older than the window.
2. **Gate 1, fit.** Does the story change something your audience does, buys, risks or must decide? Can you state the connection to your expertise in one sentence without stretching? If not, skip it.
3. **Gate 2, safety.** Hard no: deaths, disasters, tragedies, layoffs, crises where commercial comment looks opportunistic, and politically divisive stories ridden for reach. Caution: a competitor's outage, breach or lawsuit (never gloat; say nothing, or offer genuinely useful guidance without naming them), legal cases involving named people, anything where facts are still unclear. When in doubt, stay out.
4. **Gate 3, something to add.** What can you contribute that coverage lacks: an expert reading of what it means for a specific audience, first-party data, a practical "what to do now", a well-founded counter-view, or history and context? If the honest answer is "our logo", skip it.
5. **Gate 4, timing.** Place the story in its cycle and choose the format that fits:
   - **Breaking (0–24 hours)**: an expert comment for journalists, a short post from the spokesperson, a note in the next newsletter.
   - **Developing (1–3 days)**: an explainer ("what <change> means for <audience>"), a LinkedIn post with a practical take, a pitch to writers covering it.
   - **Settled (3–14 days)**: an analysis with data, a webinar or podcast segment, a guide update.
   - **After the cycle**: update the evergreen page the story affects; reactive formats now look late.
   If the team can't ship within the window with approval, choose the next stage's format or skip.
6. **Check facts at the source.** Read the primary source, not only the coverage. Don't repeat unverified claims; mark developing facts as such and plan to update or correct when they change.
7. **Plan each go.** Write a card: the angle in one sentence, the format, the spokesperson, the owner, the approval path, the publish-by time with time zone, distribution (newsletter, social, journalist outreach), the facts to verify, and the evergreen follow-up (which page to update or create if search interest appears).
8. **Keep a watch list.** Stories that passed fit and safety but have nothing to add yet: note what would change the decision (data you could pull, a customer you could ask).
9. **Set the rhythm.** A 15-minute scan daily or twice a week, a pre-agreed fast lane (who approves within two hours, topics cleared in advance, the spokesperson's standing positions), and a monthly look at which reactions earned coverage, engagement or links.

## Output

A triage table and a card for each go.

```markdown
## Newsjacking scan: <market>, <window>, scanned <date time zone>
Watch terms: <list>. Sources: Google News RSS, <others>.

### Triage
| Story (headline, outlet, time, link) | Outlets | Fit | Safety | What we add | Stage | Decision (go / watch / skip) |

### Go: <story>
- Angle: <one sentence>
- Format: <…>  Spokesperson: <…>  Owner: <…>
- Approval: <who>, by <time>. Publish by: <date time zone>
- Facts to verify: <primary source link>; developing points: <…>
- Distribution: <…>
- Follow-up: update <URL> / create <page> if search interest appears

### Watch list
- <story>: needs <data, customer quote> to have something to add.
```

## Quality checks

- Every story has a link, an outlet and a publish time; nothing is described from memory as "current".
- Every go passed all four gates, in order, with the reason written down.
- Facts in each go trace to a primary source, and developing facts are marked.
- No go touches a hard-no topic; caution topics name who signed off.
- Every go has a spokesperson, an approver and a publish-by time the team can meet.
- The plan says Google News was read through its RSS feed and when.

## Common mistakes

- **Starting from the brand instead of the reader.** "How can we get into this story" produces forced angles; "what does our reader need to know about this" produces useful ones.
- **Arriving late with a breaking-news format.** After three days, add depth or skip; a hot take on cold news reads as out of touch.
- **Commenting without adding anything.** Repeating the headline with a logo attached costs credibility.
- **Touching tragedy.** No commercial angle on deaths, disasters or layoffs, however relevant the category.
- **Quoting the coverage, not the source.** Secondary reports get details wrong; read the original.
- **Letting reaction replace the plan.** Reactive work belongs in the flex slots, not in place of the pillars.

## Related skills

- `thought-leadership-angles`: the standing positions a quick reaction should apply.
- `journalist-pitch` and `media-list-builder`: get the expert comment to the right writers.
- `industry-trend-report`: slower, rising topics rather than this week's news.
- `linkedin-post-writer`: write the spokesperson's post.
- `fact-checker`: verify every claim before it goes out.
- `editorial-calendar-builder`: the flex slots these reactions fill.
- `content-refresh`: update the evergreen page a story affects.
