---
name: brand-perception-research
description: "Finds out what the market actually thinks of a brand by putting three sources side by side: what AI engines say (tracked sentiment by theme, with excerpts, and live answers), what people say in Reddit threads and communities, and what customers write in reviews, coded with one set of themes, compared with competitors and with the image the brand intends. It separates perceptions confirmed across sources from one-source noise and gives each gap an owner: product, messaging, support or reviews. Use when someone asks how we're perceived, what people say about us, for brand perception or reputation research, our strengths and weaknesses in customers' eyes, or why buyers see us differently from how we see ourselves. Requires Slate (slatehq.com): AI Tracker sentiment data and live AI answers."
license: MIT
compatibility: "Requires AI Tracker sentiment data and live AI search from Slate (app or MCP server). Reddit threads come from Research in the Slate app or are pasted; G2, Capterra and Trustpilot reviews are not in Slate yet, so the user pastes or exports them."
metadata:
  title: "Brand perception research"
  category: "Brand and positioning"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_sentiment, get_visibility_report, query_citations, web_research, get_brand_context (Slate MCP); AI Tracker, Live AI search, Research (Reddit), Calls and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/brand-perception-research"
  author: "Slate"
  version: "1.0.0"
---

# Brand perception research

Teams usually judge their brand from one loud source: the last angry review, a viral thread, a sales anecdote, or the sentiment score on a dashboard. This skill reads three sources together (AI answers, community threads and customer reviews), codes them with the same themes, counts before it concludes, and calls a perception established only when more than one source shows it. It then sets what the market says against the image the brand intends, compares with competitors on the same themes, and traces each gap to its cause, so product problems go to product and messaging problems go to marketing.

> **Requires Slate.** This skill runs on AI Tracker sentiment data (positive, neutral and negative mentions by brand and theme, with the excerpts behind them) and live AI answers from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "How are we perceived", "what do people say about us", "brand perception research", "reputation check", "what do customers like and dislike about us", "why do buyers think we're expensive", "are we seen as enterprise-only".
- Before a repositioning or messaging project, a rebrand, a yearly brand review, or after an incident.
- Not for how AI engines frame you against competitors in depth: use `ai-brand-narrative-audit`.
- Not for wrong facts in AI answers: use `ai-answer-accuracy-audit`.
- Not for mining your reviews for copy and customer language: use `review-voc-mining`.
- Not for competitors' reviews on their own: use `competitor-review-mining`.
- Not for a recurring brand score: use `brand-health-tracker`.

## What you need

Required:
- **AI Tracker running** with tracked prompts that name the brand: at least 20 brand mentions in the window for sentiment to mean anything.
- **The intended image**: three to five attributes the brand wants to be known for, and the two or three perceptions the team fears ("expensive", "hard to set up"). Brand Kit holds most of the positioning.

Ask for, or assume and state:
- **Reviews**: an export or pasted text from G2, Capterra, Trustpilot, app stores or Google, last 12 months, 30 or more if available.
- **Community threads**: Reddit and other forums (found in the Slate app, or pasted links and text).
- **Competitors**: two or three; default to the most-named in tracked answers.
- **People research**, optional: survey or NPS comments, interview notes, sales call notes.
- **Window**: default 90 days for AI sentiment, 12 months for reviews and threads.

## Data and tools

- **In Slate:** AI Tracker shows sentiment by brand, theme and keyword with the excerpts, and each brand's mentions. Live AI search asks ChatGPT, Perplexity, Google AI Overviews, Google AI Mode, Claude and Gemini fresh questions. Research finds Reddit threads and reads them. Calls give what buyers say in sales conversations. Brand Kit holds the intended positioning. G2, Capterra, Trustpilot and app store reviews aren't in Slate yet: paste them, use the platform's export, or a scraper.
- **With the Slate MCP server:**
  - `query_sentiment` with `view: "summary"`, `view: "by_brand"`, `view: "themes"` (set `brand`, and `sentiment: "negative"` or `"positive"`), `view: "theme_keywords"` (`themeId`) and `view: "mentions"` (`themeId`, `keywordId`) for the excerpts; filter with `dateRange` and `platforms`.
  - `get_visibility_report` for each brand's mention volume, so sentiment is read next to how often the brand appears.
  - `web_research` with `action: "llm_search"` (`query`, `platforms`) for 6–10 perception questions; `query_citations` with `view: "domains"` to see which review sites and forums the engines cite.
  - `get_brand_context` for the intended positioning.
  - Reddit isn't available through MCP: use the Slate app, or paste threads.
- **Without Slate:** no tracked sentiment by brand and theme. Asking assistants by hand gives anecdotes, not a measure; label them so. Reddit through its API or pasted threads; reviews pasted.

## Procedure

1. **Write the intended image and the fears.** One line each. Every finding is judged against them. Ask for reviews, threads, competitors and any people research in one message before starting.
2. **Set the samples.** Window and count per source; write them down. Under the minimums (20 AI mentions, 30 reviews, 10 relevant threads), report counts, not percentages.
3. **Read the AI answers.** Tracked sentiment split and its change; your split next to competitors'; top positive and negative themes with two or three excerpts each. Then ask 6–10 questions across engines: "what do people say about <brand>", "<brand> pros and cons", "is <brand> worth it", "<brand> vs <competitor>", "best <category> for <segment>". Record descriptors, caveats and cited sources.
4. **Read the community threads.** Search the brand name, "<brand> vs", "alternatives to <brand>" and category questions. Per thread: date, community, context (recommendation request, complaint, comparison), what's said about the brand, sentiment, score. Separate first-hand experience from hearsay, and flag posts by employees, affiliates or vendors.
5. **Read the reviews.** Per review: rating, date, reviewer segment where shown, praise themes, complaint themes, one short quote. Note whether a review campaign was running; solicited reviews skew positive.
6. **Code everything with one codebook.** Start with: product capability, ease of setup, ease of use, reliability, support, price and value, integrations, onboarding, sales experience, company trust. Add themes that keep appearing; merge ones that overlap. Optional people research goes through the same codebook.
7. **Triangulate.** A theme table: theme by source, with counts and dominant sentiment. *Established* means it appears in two or more source types; *source-specific* means one (for example, AI repeating one old article). Split the last six months out when the trend matters.
8. **Compare with competitors** on the same themes: where you're seen as stronger, weaker or the same.
9. **Score the gap.** Each intended attribute: *recognised* (two or more sources say it unprompted), *partial*, *absent* or *contradicted*. Each fear: *confirmed*, *partly* or *not found*.
10. **Find the cause and the owner.** Real product or service problem (product, support), messaging that doesn't land (marketing), outdated information still circulating (content, the sources AI cites), or one source distorting the picture (a viral thread, an old comparison page). Recommend one or two actions per owner.

## Output

```markdown
## Brand perception: <brand>, <date>
Sources: AI (<window>, <n> mentions; <n> live prompts × <engines>), communities (<n> threads), reviews (<n>, <platforms>), people research (<…>).

### Headline
<3–4 sentences: what the market thinks, what's confirmed, the biggest gap>

### Theme table
| Theme | AI answers | Communities | Reviews | People research | Status | Versus competitors |

### Intended image vs perception
| Attribute or fear | Verdict | Evidence (quotes with source) |

### Causes and actions
| Gap | Cause | Owner | Action |

### Limits
Sample sizes, missing sources, sentiment labels set by a model.
```

## Quality checks

- Every percentage has a sample of at least the stated minimum; smaller samples show counts.
- Every quote is verbatim with its source and date; no usernames or personal details.
- "Labelled negative" is used for tracker labels, and excerpts were read before calling a theme a problem.
- A perception is called established only when two or more source types show it.
- Review-solicitation bias and affiliate or employee posts are noted where present.
- Each recommended action has an owner, and product problems aren't handed to marketing as a wording fix.

## Common mistakes

- **One loud source.** A single viral thread or a wave of solicited five-star reviews isn't the market's view.
- **Trusting labels blindly.** Automated sentiment misreads sarcasm and mixed reviews; read the excerpts.
- **Percentages from tiny samples.** "40% negative" from five reviews is two people.
- **Ignoring competitors.** "Support is slow" matters less if buyers say it about every vendor in the category.
- **Messaging fixes for product problems.** If customers say setup is hard, it probably is.
- **Old news treated as current.** Check dates; AI engines often repeat what was true two years ago.

## Related skills

- `ai-brand-narrative-audit`: the AI-only deep dive into framing against competitors.
- `review-voc-mining`: turn your reviews into customer language for copy.
- `reddit-pain-points`: the category's pains in community threads.
- `competitor-review-mining`: what competitors' customers praise and complain about.
- `brand-health-tracker`: track the perception themes over time.
- `positioning-statement`: rework the positioning when the gap is strategic.
