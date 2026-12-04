---
name: ai-question-research
description: "Finds the questions buyers in a category actually ask AI assistants, from evidence: People also ask and question keywords, Reddit and forum threads, sales calls and support tickets, the sub-questions AI engines answer, and prompts already tracked. Delivers a question bank written the way people ask assistants, tagged by persona, buying stage and question type, scored by intent and evidence, and grouped into clusters one page can answer. Use when someone asks what people ask ChatGPT about their category, for AEO or GEO question research, prompt research, questions to target, or FAQ and content ideas for AI search."
license: MIT
compatibility: "Any AI agent. Web search and web fetch make it much better; call transcripts or support tickets make it better still. Question keyword volumes need a keyword tool, and are optional."
metadata:
  title: "AI question research"
  category: "AI visibility (AEO/GEO)"
  requires: "none"
  data-needed: "None"
  slate-tools: "keyword_research, web_research, query_prompt_analysis, list_topics_prompts, get_brand_context (Slate MCP); Reddit research, Calls, Search Console queries, Live AI search and Prompt Analysis in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-question-research"
  author: "Slate"
  version: "1.0.0"
---

# AI question research

Builds the list of questions real buyers put to ChatGPT, Perplexity, Gemini and Google's AI in a category, from evidence rather than imagination. It pulls phrasing from search (People also ask, question keywords), communities (Reddit, forums), first-party sources (sales calls, support tickets) and the AI engines themselves, then rewrites each question the way people talk to an assistant, with their context and constraints. Every question carries its sources, a buying stage, a question type and a demand signal or an honest "no demand data", and the bank is grouped into clusters that one page can answer. The brand stays out until the last step, so the list measures the market, not your homepage. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "What do people ask ChatGPT about <category>?", "AEO question research", "which prompts should we target?", "questions buyers ask AI before buying", "FAQ ideas for AI search", "content ideas for AI visibility".
- Before building a tracked prompt set, a content plan for AI search, or an FAQ section.
- Not for loading prompts into a tracker and labelling them: use `ai-prompt-set-builder`.
- Not for question keywords for classic SEO only: use `question-keyword-mining`.
- Not for pain points and objections from communities: use `reddit-pain-points` or `community-question-mining`.

## What you need

Required:
- **The category**, in plain words without the brand ("invoicing software for freelancers").
- **The market**: country and language. Questions are researched in that language, not translated.

Ask for, or assume and state:
- **Personas**: 2–5 buyer roles. If missing, derive them from the site and confirm.
- **Competitors**: 3–6 names buyers compare. If missing, find them in the evidence.
- **First-party material**: sales call notes or transcripts, support tickets, chat logs, onboarding questions. The best source; ask for it explicitly.
- **Size**: default 60–120 questions after scoring.

## Data and tools

- **In Slate:** Brand Kit gives audience, products and competitors. Semrush gives question keywords with volume; Search Console queries show long question searches you already appear for; Reddit research searches and reads threads; Calls holds recorded sales and customer calls; Live AI search shows how the engines answer a question and what they cover; Prompt Analysis shows which buying stages and question types your tracked prompts cover and where you win.
- **With the Slate MCP server:** `get_brand_context`; `keyword_research` with `view: "related"` and `keyword_type: "questions"` (volume per question); `web_research` with `action: "google_search"` for results pages and their related questions, `action: "scrape"` for forum pages, and `action: "llm_search"` (`query`, `platforms`); `query_prompt_analysis` with `view: "breakdown"` and `groupBy: "questionType"` or `"buyingStage"`, and `list_topics_prompts` with `view: "prompts"` for what's already tracked. Reddit, Search Console queries and Calls are not available through MCP yet; use the app or paste the material.
- **Without Slate:** the agent's web search for People also ask, related searches and forum threads; any keyword tool for question volume (optional); transcripts and tickets pasted by the user. There is no public source of how often a prompt is asked: rank by evidence instead.

## Procedure

1. **Frame the category without the brand.** Write the category, personas, competitors, market and language. Seed 8–15 plain topics a buyer has ("send invoices", "chase late payments", "accept card payments").
2. **Harvest from search.** For each seed: People also ask and related searches from the results page, and question keywords with volume. Keep the wording.
3. **Harvest from communities.** Reddit, Quora, niche forums, Stack Exchange sites, YouTube comments: questions where people ask for a recommendation, a comparison, a fix or an explanation. Keep the context people give (team size, budget, current tool) because it is what they also tell assistants.
4. **Harvest from first-party sources.** Sales calls, support tickets, chat logs, onboarding questions. Mark these "first-party": they carry the most weight.
5. **Ask the engines what they cover.** Run 5–10 seed questions on two or three AI engines. Record the sub-questions each answer addresses and any follow-ups it suggests. Label these "AI-suggested": useful to widen the list, never evidence of demand on their own.
6. **Rewrite as people ask assistants.** One question per line, a full sentence, in the market's language. Keep a short form ("best invoicing app for freelancers") and a conversational form ("I'm a freelance designer billing 10 clients a month in euros; what invoicing app handles reminders and late fees?"). Merge duplicates.
7. **Tag each question.**
   - Buying stage: Discovery, Consideration, Purchase, Support.
   - Question type: Learn, How-to, Troubleshoot, Recommend, Compare, Alternatives, Reviews, Check the price, Buy / sign up, Other.
   - Brand in question: Unbranded, Competitor, Your brand, Both.
   - Persona, sources (search, community, first-party, AI-suggested) and demand signal (volume with its source and date, or "none").
8. **Score and cut.** Intent 1–5 (5 = choosing or buying now; 1 = general curiosity) × evidence 1–3 (1 = one source type, 2 = two, 3 = three or any first-party). Keep the top 60–120. Check the mix: at least 60% unbranded; Consideration and Purchase together at least half; every persona covered.
9. **Add the brand last.** Now add comparison, alternatives, pricing and "is it right for me" questions that name the brand and its competitors, plus 3–5 brand-accuracy questions ("who founded <brand>?", "does <brand> integrate with X?"). Keep them in their own group.
10. **Cluster.** Group questions one page could answer well. For each cluster name the page that answers it today (URL) or "gap". If tracked prompts exist, mark clusters the tracker doesn't cover yet.

## Output

```markdown
## AI question research: <category>, <country/language>, <date>
Sources: search (<n>), community (<n>), first-party (<n>), AI-suggested (<n>). Demand data: <source and date / none>.

### Clusters
| Cluster | Questions | Main stage | Answered by (URL or gap) | Tracked? |

### Question bank
| # | Question (as asked to an assistant) | Short form | Persona | Stage | Type | Brand in question | Sources | Demand signal | Intent × evidence | Cluster |

### Brand and accuracy questions
| Question | Why it matters |

### What the evidence says
3–5 sentences: which stages and types dominate, where competitors come up, what surprised you.
```

Deliver the full bank as CSV when asked; its columns match a prompt upload (question, topic = cluster, stage, type).

## Quality checks

- Every question has at least one source, and AI-suggested questions are labelled as such.
- No volume or "how many people ask" figure is invented; demand is "none" when there's no data.
- Questions are in the market's language and read like a person talking, not a keyword string.
- Unbranded questions make up at least 60% of the bank; brand questions sit in their own group.
- Every cluster names a page or "gap".
- Personal details from calls or tickets are removed.

## Common mistakes

- **Starting from the brand.** Questions written from your homepage ("what is the best all-in-one finance hub?") measure nothing. Start from the category and the buyer.
- **Keyword strings as prompts.** People give assistants context and constraints; keep both forms.
- **Treating AI-suggested questions as demand.** An engine listing a question doesn't mean anyone asks it.
- **Only top-of-funnel questions.** "What is invoicing?" is easy to find and rarely buys anything. Weight Consideration and Purchase.
- **Translating an English list.** Other markets name the category, the competitors and the problems differently; research in the language.
- **Skipping first-party sources.** Sales calls hold the exact objections and comparisons buyers then ask AI about.

## Related skills

- `ai-prompt-set-builder`: turn the bank into tracked prompts with labels.
- `question-keyword-mining`: question keywords for classic search.
- `community-question-mining`: deeper mining of forums and communities.
- `ai-visibility-content-plan`: plan pages for the gap clusters.
- `aeo-page-optimizer`: make an existing page answer its cluster.
