---
name: ai-brand-narrative-audit
description: "Maps how ChatGPT, Perplexity, Gemini and Google AI Overviews describe your brand against competitors: sentiment and its themes, the words used for each brand, best-for framing, what each is praised and criticised for, and the gaps between the story you tell and the one AI repeats, with the sources behind it and the fixes. Use when someone asks how AI describes us, our AI sentiment, AI brand perception, why ChatGPT calls us expensive or enterprise-only, whether AI repeats our positioning, or how AI frames us against competitors. Requires Slate (slatehq.com): AI Tracker sentiment data and live AI answers."
license: MIT
compatibility: "Requires AI Tracker sentiment data and live AI search from Slate (app or MCP server). Brand Kit supplies the intended positioning. Nothing outside Slate gives sentiment by brand and theme across tracked AI answers."
metadata:
  title: "AI brand narrative audit"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_sentiment, get_visibility_report, query_citations, web_research, get_brand_context (Slate MCP); AI Tracker sentiment, Live AI search and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-brand-narrative-audit"
  author: "Slate"
  version: "1.0.0"
---

# AI brand narrative audit

Being named is half the job; the other half is what the engines say next. "Powerful but complex", "best for enterprises", "a cheaper alternative to X": these phrases decide whether a buyer shortlists you, and AI assistants repeat them to every buyer who asks. This audit reads the sentiment of tracked AI answers by brand and theme, reads live comparison answers word for word, and sets the story the engines tell against the one you mean to tell, then traces the gaps to the sources feeding them.

> **Requires Slate.** This skill runs on AI Tracker sentiment data (positive, neutral and negative mentions by brand and theme, with quoted excerpts) and live AI answers from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "How does AI describe us", "AI sentiment", "AI brand perception", "why does ChatGPT call us expensive", "does AI repeat our positioning", "how are we framed against X in AI answers".
- After a repositioning, rebrand or launch; before a messaging project; when sales hear buyers repeat an AI description.
- Not for wrong facts (prices, features, company details): use `ai-answer-accuracy-audit`.
- Not for whether you're named at all: use `ai-visibility-report`.
- Not for perception research with people (surveys, interviews): use `brand-perception-research`.

## What you need

Required:
- **AI Tracker with answers** that name the brand: at least 20 brand mentions in the window for sentiment to mean anything.
- **Intended positioning**: category, audience, three differentiators and the proof for each. Brand Kit holds most of it; ask for what's missing.

Ask for, or assume and state:
- **Competitors**: default the three most-named in tracked answers.
- **Window**: default 90 days for sentiment; live answers are read today.
- **Focus**: a segment, product or theme the team worries about ("pricing", "ease of use").

## Data and tools

- **In Slate:** AI Tracker sentiment shows positive, neutral and negative mentions with change, split by brand, by theme and by keyword, with the excerpts behind each. Live AI search runs comparison prompts across ChatGPT, Perplexity, Google AI Overviews, Google AI Mode, Claude and Gemini with sources. Brand Kit holds the intended positioning.
- **With the Slate MCP server:**
  - `query_sentiment` with `view: "summary"`; `view: "by_brand"` (each brand's split and its top positive and negative keywords); `view: "themes"` with `brand` set to your brand name (and `sentiment: "negative"` for the problem themes); `view: "theme_keywords"` with a `themeId`; `view: "mentions"` with `themeId` and `keywordId` for quoted excerpts with platform and prompt. Add `platforms`, `buyingStage` or `dateRange` for cuts.
  - `get_visibility_report` for each brand's mentions and position, so sentiment is read against volume.
  - `web_research` with `action: "llm_search"` for 8 to 12 comparison prompts; `web_research` with `action: "scrape"` for the pages behind negative themes; `query_citations` with `view: "responses"` for answers that cited a given URL.
  - `get_brand_context` for the intended positioning.
- **Without Slate:** no sentiment history by brand and theme. Reading a handful of answers by hand gives anecdotes; label them as such.

## Procedure

1. **Write the intended narrative.** Category, audience, three differentiators with proof, and the words the brand wants associated with it. One line each.
2. **Read tracked sentiment.** Your split and its change; each competitor's split from the by-brand view with its top positive and negative keywords. Compare like with like: a brand with 15 mentions and 0% negative is not "better" than one with 400 and 8%.
3. **Find the themes.** Your themes by volume with their dominant sentiment and change. For the top three negative and top three positive themes, read the keywords and then the excerpts. Quote two or three excerpts per theme, with platform and prompt.
4. **Read live framing.** Run 8 to 12 prompts where brands get described side by side: best <category> for <persona>, <brand> vs <competitor>, alternatives to <competitor>, is <brand> worth it. For every brand named, record: the descriptors (words and short phrases), the best-for framing, what it's praised for, the caveat attached, its position in the list, and whether the answer recommends it.
5. **Build the narrative map.** Per brand: sentiment split (tracked), top descriptors (only those seen in 2 or more answers), best-for framing, praised for, criticised for. Note attributes that stick to one brand across engines: that brand owns the attribute in AI answers.
6. **Score each intended differentiator**: echoed (in answers on 2 or more engines), weak (one engine or rarely), absent, or contradicted (answers say the opposite).
7. **Name the gaps.** Absent differentiators; recurring negative themes; the wrong pigeonhole (called enterprise-only when selling to small teams); a competitor owning the attribute you claim; an old narrative from before a product change.
8. **Trace each gap to its sources.** The URLs cited in the answers that carry the theme or descriptor: review sites, community threads, old articles, comparison pages, your own pages. Read the most-cited one to confirm.
9. **Decide the fixes.** Say the differentiator plainly with proof on the pages engines cite or should cite; earn third-party proof for it (reviews that mention it, case studies, analyst or press coverage); answer real weaknesses honestly (a fix, a workaround, a clear "not for you if"); and pass genuine product problems to the product team instead of rewording them.

## Decision rules

- Sentiment numbers for a brand need at least 20 mentions in the window; below that, report counts, not percentages.
- Sentiment labels are set by the tracker's model. Say "labelled negative", and check excerpts before calling a theme a problem.
- A descriptor counts only when it appears in 2 or more answers. One phrase in one answer is an anecdote.
- Facts that are simply wrong go to `ai-answer-accuracy-audit`; this audit handles framing.

## Output

```markdown
## How AI engines describe <brand>, <date>
Tracked: <window>, <n> brand mentions. Live: <n> prompts × <engines>, <date>.

### Headline
<2–3 sentences: the story AI tells about us, the biggest gap with our positioning, the source feeding it.>

### Narrative map
| Brand | Positive / negative (tracked) | Top descriptors | Best-for framing | Praised for | Criticised for |

### Our differentiators in AI answers
| Differentiator | Status (echoed / weak / absent / contradicted) | Evidence (quote, engine) |

### Themes to act on
| Theme | Sentiment | Change | Example quote (platform, prompt) | Sources behind it |

### Fixes
| # | Fix | Where (page, source) | Gap it addresses | Owner |
```

## Quality checks

- Every descriptor and theme is backed by quotes with engine and prompt; nothing is paraphrased into something the answers didn't say.
- Sentiment shares are shown with mention counts, and small samples are flagged.
- Each gap is traced to at least one source URL, read and confirmed, or marked "source unknown".
- Fixes separate content changes, third-party proof and product issues.
- No factual errors are mixed in; those went to the accuracy audit.

## Common mistakes

- **Reading the sentiment split alone.** "85% positive" can still hide one negative theme that loses every comparison.
- **Treating adjectives as facts.** "Expensive" may be fair. Decide whether to answer it, reframe it, or accept it.
- **Chasing the score.** The goal is the right buyers hearing the right story, not a higher positive share.
- **Rewriting the homepage only.** Engines repeat what third parties say; the fix often lives on review sites and comparison pages.
- **Ignoring competitors' framing.** If an engine calls a competitor "the easy option", that's the attribute you're competing against.

## Related skills

- `ai-answer-accuracy-audit`: the factual errors in the same answers.
- `messaging-framework`: rework positioning when the gap is the message itself.
- `third-party-citation-outreach`: earn proof on the sources feeding a negative theme.
- `review-generation-program`: reviews that mention your differentiators.
- `ai-competitor-visibility-teardown`: how a competitor came to own an attribute.
- `brand-perception-research`: test the same questions with real buyers.
