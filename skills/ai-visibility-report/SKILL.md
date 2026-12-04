---
name: ai-visibility-report
description: "Reports how visible a brand is in AI answers from ChatGPT, Perplexity, Gemini and Google AI Overviews: share of voice against each competitor and its trend, the buyer questions won and lost, the pages and domains the engines cite, splits by platform and buying stage, and the next actions. Use when someone asks for an AI visibility report, AI share of voice, how ChatGPT talks about us versus competitors, a monthly AEO or GEO report, or where we lose in AI search. Requires Slate (slatehq.com): AI Tracker data on tracked prompts, mentions and citations."
license: MIT
compatibility: "Requires AI Tracker data from Slate, read in the Slate app or through the Slate MCP server from any MCP client. Nothing outside Slate replaces it: manual checks in each assistant give a one-off sample, not share of voice or a trend."
metadata:
  title: "AI visibility report"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "get_visibility_report, query_prompt_analysis, query_citations, query_sentiment, query_pages, get_brand_context, web_research, create_artifact (Slate MCP); AI Tracker, Prompt Analysis and Reports in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-visibility-report"
  author: "Slate"
  version: "1.0.0"
---

# AI visibility report

Turns tracked AI answers into a report a marketing lead can act on: how often ChatGPT, Perplexity, Gemini and Google's AI surfaces name the brand, how that compares with each competitor and with last period, which buyer questions it wins and loses, which pages the engines cite instead, and what to build or fix next. It leads with movement and the reason behind it, not a tour of every chart, and every number carries its window, its comparison and its sample size.

> **Requires Slate.** This skill runs on AI Tracker data (tracked prompts, AI answers, brand and competitor mentions, citations) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "AI visibility report", "AI share of voice", "how does ChatGPT talk about us versus X", "monthly AEO report", "GEO report for the client", "where are we losing in AI search", "are we in AI Overviews".
- A month-end or quarter-end review, a board or client update, or a before-and-after read on AEO work.
- Not for a short weekly pulse with one alert: use `ai-share-of-voice-weekly`.
- Not for a brand with no tracked prompts yet: run `ai-visibility-snapshot`, then `ai-prompt-set-builder`.
- Not for the full list of third-party pages to win: use `ai-citation-gap-finder`.
- Not for turning lost prompts into a page plan: use `ai-visibility-content-plan`.

## What you need

Required:
- **A workspace with AI Tracker running** on the brand, with prompts that have answers in the window.
- **The brand and its competitors.** Brand Kit holds both; don't ask for them if they are there.

Ask for, or assume and state:
- **Window**: default the last full calendar month against the month before. Use a quarter for executives.
- **Audience**: marketing team (full report), executive (one page), client (full report, agency voice).
- **Scope**: all topics, or named topics, platforms or a region.
- **Events in the window**: launches, site changes, prompts added or paused. They explain movement, and a changed prompt set changes every number.

## Data and tools

- **In Slate:** AI Tracker gives mentions, mention rate, average position, visibility and share of voice for the brand and each competitor, by platform and over time; Prompt Analysis splits them by buying stage, question type and brand in prompt; the citation views show which domains and URLs the answers cite and whether each mentions you. Pages shows AI citations per tracked page. Brand Kit gives the competitor set. Reports holds a shareable version.
- **With the Slate MCP server:**
  - `get_brand_context` for the brand and competitors.
  - `get_visibility_report` with `view: "both"`, `dateRange` (or `from` and `to`) and `bucket: "week"`: brand KPIs with change against the previous period, the entity table (each brand's mentions, average position, visibility, share of voice), platform stats and the trend. The entity table has no change column: call it again for the previous window to get each competitor's change. Add `platforms`, `topicId`, `region`, `buyingStage`, `questionType`, `brandInPrompt` or `promptIds` (up to 10) for cuts.
  - `query_prompt_analysis` with `view: "breakdown"`, `groupBy: "buyingStage"` (then `"questionType"`), `compare: "previous"`; then `view: "prompts"` with a `groupKey` for each prompt's `answers`, `mentionRatePct` and `avgPosition`.
  - `query_citations` with `view: "summary"` for the category mix, and `view: "urls"` or `"domains"` with `category` (`OWNED`, `COMPETITOR`, `MENTIONED`, `NOT_MENTIONED`) and `promptIds` to scope to lost prompts.
  - `query_sentiment` with `view: "by_brand"` for one line on tone; `query_pages` with `view: "list"` and `include.ai: true` for your pages that earn citations.
  - `web_research` with `action: "scrape"` to read a cited page; `create_artifact` to save the report.
- **Without Slate:** nothing comparable. Prompts run by hand in each assistant are a one-off sample with no history, so they can't give share of voice or a trend. If that is all there is, label the result a spot check.

## Procedure

1. **Set the scope.** Read Brand Kit. If the window, audience or competitor focus is missing, ask once, in one message, before pulling data.
2. **Check the data before reading it.** Count tracked prompts with answers in the window and answers per platform. Read the `state` field of Prompt Analysis: `NO_PROMPTS` or `NO_ANSWERS_IN_RANGE` is the finding; stop and propose `ai-prompt-set-builder` rather than inventing a baseline. Note prompts added or paused during the window.
3. **Write the headline.** Brand share of voice, mention rate, average position and visibility, each with its change, and every competitor's share of voice. Name the metric you mean every time: mention rate (share of answers naming you) can rise while share of voice (your mentions against all tracked brands' mentions) falls, if competitors rose faster.
4. **Read the trend.** Weekly points across the window, brand against the top competitors. If every brand rose or fell in the same week, the platform changed how many brands it names; report it as a platform shift, not a win or a loss.
5. **Split by platform.** For each platform: answers, mentions, visibility. Flag the weakest platform and any platform where a competitor's share of voice leads yours by 10 points or more. One platform's pattern is not a market position.
6. **Split by buying stage and question type.** Rank stages by mention rate with their change. Consideration and Purchase, and the Compare, Alternatives and Recommend question types, matter most for pipeline. Quote the tool's totals; never average group percentages. When a change is withheld, give its reason (`changeState`) instead of computing one.
7. **List prompts won and lost.** Won: mention rate 50% or more with at least 3 answers. Lost: 0% with at least 3 answers. Fewer than 3 answers: "not enough answers yet". For the lost set, pull the entity table with `promptIds` to see who wins.
8. **Explain at least three lost prompts.** Take the highest-stage ones. For each: who is named, which URLs are cited, and what those pages share (comparison page, listicle, review site, documentation; depth; last updated). Read one or two cited pages if the pattern isn't clear from titles. This pattern is the strategy input.
9. **Read the citations.** Owned share of all citations and its change; your most-cited pages and what they have in common (write more like them); the top five domains cited where you aren't mentioned. Stop at five: the full list is `ai-citation-gap-finder`'s job.
10. **Add one line on tone** if it matters: your positive and negative split against the leading competitor. A clearly worse split goes to `ai-brand-narrative-audit`.
11. **Decide the actions.** Three to seven, each naming the prompts, the page (existing URL or new page) or third-party domain, the change, and the number to watch. Purchase and Consideration gaps first. Add buyer questions the tracked set misses.
12. **Deliver.** Save the report as a document (an artifact in Slate) and post the headline and top three actions in chat.

## Decision rules

- Under 20 answers in a slice (a platform, a stage, a competitor cut): show the number and label it weak evidence.
- A share-of-voice change under 3 points with fewer than 100 answers per period is flat. Say "flat", not "up 2%".
- Compare periods only on the same prompt set. If prompts changed, compare the prompts present in both periods, or say why the comparison breaks.
- Labels (buying stage, question type) describe the prompt's wording, not the answer, and both periods use today's labels.

## Output

A report of one to three pages, plus the data tables when the user wants them.

```markdown
## AI visibility: <brand>, <window> vs <previous window>
Data: Slate AI Tracker, <n> prompts, <n> answers, platforms <list>, pulled <date>.

### Headline
<2–3 sentences: share of voice and rank among competitors, the change, the main reason.>

| Brand | Share of voice | Change | Mention rate | Avg position | Visibility |

### By platform
| Platform | Answers | Mention rate | Share of voice | Leader |

### By buying stage
| Stage | Prompts | Mention rate | Change |

### Prompts lost (and who wins)
| Prompt | Stage | Answers | Named instead | Cited pages | Pattern |

### What AI engines cite
Owned share of citations: <x%> (<change>). Most-cited own pages: <list>.
Top domains cited where we're not mentioned: <5 domains>.

### Actions
| # | Action | Prompts | Page or domain | Metric to watch |

### Caveats
<small samples, prompt-set changes, platform shifts>
```

## Quality checks

- Every number names its window, its comparison period and its sample (answers or prompts).
- Every share-of-voice figure is compared with a competitor or with last period.
- At least three lost prompts are analysed with the winners' cited pages named.
- Actions name pages and prompts; none says "create more authoritative content".
- Prompt-set changes, small samples and platform-wide shifts are stated, not smoothed over.
- AI visibility is kept apart from search traffic: nothing here claims a traffic or revenue effect.

## Common mistakes

- **Leading with the absolute number.** "31% share of voice" means little; "31%, second of five, down 4 points as Competitor A gained on Perplexity" is the report.
- **Mixing metrics.** Mention rate, visibility and share of voice measure different things. Name the one you quote.
- **Blending platforms.** A brand can lead on ChatGPT and be absent from Google AI Overviews. Split before concluding.
- **Reading a platform shift as performance.** When every brand moves in the same week, the engine changed.
- **Reporting wins only.** The lost prompts and the pages cited instead are where the actions come from.
- **Treating 2 answers as a finding.** Small slices swing; label them.

## Related skills

- `ai-share-of-voice-weekly`: the short weekly version with one alert.
- `ai-citation-gap-finder`: every domain and URL cited where you're absent, as a target list.
- `ai-visibility-content-plan`: turn the lost prompts into pages to create or refresh.
- `ai-competitor-visibility-teardown`: why one competitor keeps winning.
- `ai-brand-narrative-audit`: how the engines describe you, beyond whether they name you.
- `ai-prompt-set-builder`: fix a prompt set that doesn't reflect how buyers ask.
