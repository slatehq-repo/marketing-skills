---
name: ai-answer-accuracy-audit
description: "Checks what ChatGPT, Perplexity, Gemini, Claude and Google AI Overviews say about your brand against a dated fact sheet, logs every wrong, outdated, missing or confused fact with the engine and the likely source, rates severity, and writes the fix plan: owned pages to correct, third-party corrections to request, and a retest. Use when someone asks whether AI gets our pricing right, ChatGPT says something wrong about us, AI answers are outdated, AI hallucinates about our product, or wants a brand fact check across AI assistants. Requires Slate (slatehq.com): live AI answers with sources, plus Brand Kit."
license: MIT
compatibility: "Requires Slate's live AI search and Brand Kit (app or MCP server); AI Tracker data on branded prompts adds history when it exists. Without Slate, the same audit needs each engine's API or answers pasted by hand."
metadata:
  title: "AI answer accuracy audit"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "web_research, get_brand_context, list_topics_prompts, query_sentiment, query_citations, manage_prompts (Slate MCP); Live AI search, Brand Kit and AI Tracker in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-answer-accuracy-audit"
  author: "Slate"
  version: "1.0.0"
---

# AI answer accuracy audit

Being named by AI assistants only helps when what they say is true. This audit asks the engines the questions buyers ask about your brand, pulls out every factual claim, checks each one against a dated fact sheet, and traces the wrong ones to the pages the engines cite. The result is a claim ledger ranked by how much each error could cost a sale, and a fix plan that corrects the source first, because rewording your homepage won't fix a price an engine reads from a stale review site.

> **Requires Slate.** This skill runs on live answers from ChatGPT, Perplexity, Gemini, Claude and Google AI Overviews with their cited sources, plus your Brand Kit, from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Does AI get our pricing right", "ChatGPT says we don't have an API", "AI answers about us are outdated", "Perplexity confuses us with another company", "fact-check what AI says about us".
- After a pricing, packaging, rename or product change; before a launch; quarterly as hygiene.
- Not for tone and positioning (how engines describe you, praise or criticise you): use `ai-brand-narrative-audit`.
- Not for whether you're named at all: use `ai-visibility-report`.
- Not for building the canonical facts page itself: use `brand-facts-page`.

## What you need

Required:
- **The brand and domain.** Brand Kit holds products, audience and competitors.
- **The facts that matter**, current and dated: pricing and plans, core capabilities and what the product doesn't do, integrations, limits, regions, security and compliance, company facts (founded, headquarters, size, leadership), and any same-name company to keep apart. Build the sheet from Brand Kit and the site in step 1; ask the owner to confirm anything the site doesn't state.

Ask for, or assume and state:
- **Recent changes** with dates (price change, rename, discontinued product): the likeliest sources of outdated answers.
- **Engines and country**: default the five engines and the main market.
- **Competitors** for the comparison prompts: default the two most-named.

## Data and tools

- **In Slate:** Brand Kit gives products, audience and positioning. Live AI search runs each prompt across ChatGPT, Perplexity, Google AI Overviews, Google AI Mode, Claude and Gemini and returns answers with cited sources. AI Tracker holds answers to branded prompts you already track, with sentiment excerpts and the URLs they cite.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` for the pricing, product, docs and about pages; `web_research` with `action: "llm_search"`, one call per prompt (prompt in `query`, `platforms`, `country`); `list_topics_prompts` (`view: "prompts"`, `brandInPrompt: ["YOUR_BRAND", "BOTH"]`) to reuse tracked branded prompts; `query_sentiment` (`view: "mentions"`) and `query_citations` (`view: "responses"` for a cited URL) for tracked answer excerpts; `manage_prompts` (`action: "create"`) to start tracking a prompt that carried an error, only when the user agrees. Live calls use workspace credits.
- **Without Slate:** run the prompts through each engine's API with web search on, or by hand in fresh, logged-out sessions, and paste the answers with their links. The method is the same; it takes longer and Google AI Overviews must be captured by hand.

## Procedure

1. **Build the fact sheet.** One row per fact: the fact, the value, "true since" date, the source URL on your site, and the owner who confirmed it. Mark facts the site doesn't state anywhere: they're a finding on their own.
2. **Write 12 to 20 branded prompts** buyers ask: what is <brand>; <brand> pricing (and for <team size>); does <brand> have <capability> (three capabilities, at least one it lacks); does <brand> integrate with <tool>; is <brand> good for <use case> (two); <brand> vs <competitor> (each); <brand> alternatives; <brand> reviews; who owns or founded <brand>; is <brand> secure or compliant with <standard>. Reuse tracked branded prompts where they exist.
3. **Run them.** Each prompt across the engines; run pricing and capability prompts twice, since answers vary. Record for each answer: engine, date, whether it cited sources (answers without sources usually come from the model's training data and change slowly), and the cited URLs.
4. **Extract every claim about the brand**, including unasked ones ("<brand> is mainly for enterprises"). One row per claim per engine.
5. **Label each claim**: correct; wrong (contradicts the sheet); outdated (was true before a "true since" date); missing (the answer leaves out a fact the question needs, or says "unclear" where the site is clear); confused (belongs to another company); unverifiable (not on the sheet: send to the owner). Opinions and framing go to `ai-brand-narrative-audit`.
6. **Count presence.** A claim is present on an engine when it appears in 2 of 2 runs, or in 1 run with a cited source that states it. A single unsourced appearance is noise: log it, don't act yet.
7. **Trace the source.** For each wrong, outdated or confused claim, list the URLs cited by the answers that carry it; the one cited most is the likely source. Read it to confirm it states the claim. Check your own site too: old blog posts, changelogs and help articles are common sources of stale prices and features. No cited source: "training data or unknown".
8. **Rate severity** with the rules below, and compute accuracy per engine: correct ÷ (correct + wrong + outdated + confused).
9. **Write the fix plan**, source first: correct or retire the owned page (update the text and its modified date; redirect or update old posts that state old facts); state the fact plainly on a page engines can quote (pricing, docs, a facts page); request a correction from a third-party page with a short note giving the fact, the proof link and the exact sentence to change; update profiles you control (review sites, directories, LinkedIn, Crunchbase). For Wikipedia, propose sourced changes on the article's talk page; never edit your own article.
10. **Set the retest**: the same prompts and engines 2 to 4 weeks after fixes are live and recrawled. Errors from training data may take months; say so.

## Decision rules

- **Critical**: price, availability, security, compliance or legal facts, or "doesn't support X" when it does. These can lose a sale or create risk. Fix this week.
- **High**: wrong comparisons, a missing core capability, a wrong category or audience, a retired product name.
- **Medium**: incomplete answers, minor outdated facts (founding year, headcount).
- **Low**: wording that is imprecise but not misleading.
- Never ask a third party to remove fair criticism. Corrections are for facts, with proof.

## Output

```markdown
## AI answer accuracy: <brand>, <date>, <country>
Prompts: <n> × engines <list>. Answers completed: <n>. Fact sheet confirmed by <owner> on <date>.

### Accuracy by engine
| Engine | Claims checked | Correct | Wrong | Outdated | Confused | Accuracy | Missing facts |

### Claim ledger (worst first)
| Severity | Claim (quoted) | Label | Correct fact | Engines (x/runs) | Prompt | Likely source URL | Fix |

### Fix plan
| # | Fix | Page or source | Type (own page / third party / profile) | Owner | Clears claims |

### Correction notes (drafts, not sent)
### Unverifiable claims for the owner
### Retest: <date>, same prompts and engines
```

## Quality checks

- Every wrong claim is quoted word for word, with engine, prompt and date.
- Every "correct fact" has a source URL and a date on the fact sheet.
- Likely sources were read and confirmed to state the claim; unconfirmed ones say "suspected".
- Single unsourced appearances are logged as noise, not acted on.
- Correction notes were drafted only; nothing was sent or posted.

## Common mistakes

- **Fixing the homepage when the source is elsewhere.** Trace the claim to the cited page first.
- **Forgetting your own old pages.** A three-year-old pricing post is often the source.
- **One run per prompt.** A wrong answer once may be noise; twice is a pattern.
- **Mixing facts and opinions.** "Expensive" is framing; "$99 a month" is a fact. Different skills.
- **Promising the fix will change answers.** Report movement at the retest; don't predict it.

## Related skills

- `brand-facts-page`: publish a canonical facts page engines can quote.
- `ai-brand-narrative-audit`: tone, descriptors and positioning in AI answers.
- `entity-consistency-audit`: make profiles and structured data agree.
- `aeo-page-optimizer`: rewrite the owned page that should carry the fact.
- `ai-prompt-set-builder`: track the branded prompts that carried errors.
