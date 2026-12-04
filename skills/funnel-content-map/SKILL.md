---
name: funnel-content-map
description: "Maps existing content against personas and buying stages, from first noticing the problem to choosing a vendor and getting value, to show where the gaps are: a persona-by-stage grid marked covered, weak or missing, the buyer questions each cell must answer with their sources, the dead ends where a page offers no next step, and a ranked list of pieces to create or fix. Use when someone asks for a funnel content map, content mapping by buyer journey or buying stage, top, middle and bottom of funnel content gaps, content for each persona, or why content brings traffic but no pipeline."
license: MIT
compatibility: "Any AI agent with web fetch to read the site's sitemap and pages. Traffic and conversion data per page (GA4, Search Console) and real buyer questions (sales calls, support, AI prompts) are optional and make the gap ranking evidence-based."
metadata:
  title: "Funnel content map"
  category: "Content strategy"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_prompt_analysis, query_pages, create_artifact (Slate MCP); Brand Kit, AI Tracker, Prompt Analysis, Web research, Pages and site analytics and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/funnel-content-map"
  author: "Slate"
  version: "1.0.0"
---

# Funnel content map

Places every content page on a grid of personas against buying stages and marks each cell covered, weak or missing, so the team sees exactly which buyer, at which moment, has nothing to read. Each cell lists the questions buyers ask at that stage, taken from real sources where possible, and the pages that answer them. It also finds dead ends: pages that answer a question but offer no next step. The result is a ranked gap list, not a theory of the funnel. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your personas and products.

## When to use

- "Map our content to the funnel", "content gaps by buying stage", "do we have bottom-of-funnel content", "content for each persona", "we get traffic but no demos", "what does a CFO read before signing".
- Before planning next quarter's content, or after a positioning change or a new persona.
- Not for designing the buyer journey itself (stages, touchpoints, channels): use `buyer-journey-map`.
- Not for keywords for comparison, pricing and alternatives searches: use `bottom-funnel-keywords`.
- Not for AI prompts you lose, turned into pages: use `ai-visibility-content-plan`.
- Not for keep, update or delete decisions on each page: use `content-audit`.

## What you need

Required:
- **The site** (and sections in scope: blog, resources, docs, case studies, product pages).
- **Personas**: 2–4, each with role, what they own and what they fear. For B2B, include the buying committee (the user or champion, the budget holder, the technical or security evaluator). For B2C, segments by need or occasion.

Ask for, or assume and state:
- **The sales motion**: self-serve signup, sales-led demo, or both. It changes what the decision stage needs.
- **Buyer questions**: from sales calls, support tickets, onboarding, community threads, search queries or tracked AI prompts. Without them, questions are drafted from the personas and labelled "assumed".
- **The goal**: more pipeline (weight comparison and decision gaps) or a larger audience (weight problem and solution gaps).
- **Priority persona**, if one matters most.

## Data and tools

- **In Slate:** Brand Kit gives ICP, products, competitors and CTAs. AI Tracker and Prompt Analysis label each tracked prompt by buying stage (Discovery, Consideration, Purchase, Support) and question type (compare, alternatives, check the price, how-to, troubleshoot) and show your mention rate per stage, a ready list of real buyer questions by stage and the stages where AI answers leave you out. Web research lists the sitemap and reads pages to classify them. Pages and site analytics give traffic and GA4 key events per page. Calls (app only) give the questions and objections raised in recorded sales calls.
- **With the Slate MCP server:** `get_brand_context` for personas and products. `web_research` with `action: "sitemap"` (raise `limit` above the default 100; `include_string` or `exclude_string` to focus) lists URLs, and `action: "scrape"` with `extract_mode: "json"` and a `prompt` such as "Return the reader this page is written for, the question it answers, and its calls to action with their link targets" classifies each page. `query_prompt_analysis` with `view: "breakdown"` and `groupBy: "buyingStage"` gives the mention rate per stage; `view: "prompts"` with `groupBy: "buyingStage"` and `groupKey` such as `"CONSIDERATION"` lists the prompts in that stage. These labels describe the wording of the tracked question, not your pages, so use them as question evidence. `query_pages` with `view: "list"` adds sessions and key events per page. `create_artifact` stores the map. Calls aren't available through MCP; paste transcripts or summaries instead.
- **Without Slate:** the agent's web fetch for the sitemap and pages, personas from the user, questions from pasted call notes, support tickets and community threads, and a GA4 landing-page export with key events.

## Procedure

1. **Fix personas and stages.** Use five stages unless the business has its own: **Problem** (feels the pain, doesn't know the category), **Solution** (learning approaches and the category), **Comparison** (shortlisting vendors, alternatives, reviews), **Decision** (pricing, proof, risk, approval, procurement), **Adoption** (onboarding, getting value, expanding). Prompt Analysis stages map roughly as Discovery to Problem and Solution, Consideration to Comparison, Purchase to Decision, Support to Adoption.
2. **Write the questions per cell.** For each persona and stage, 3–6 questions the buyer must get answered to move on, with the source of each (call, ticket, prompt, search, assumed). Decision-stage questions differ by committee member: the champion asks "how fast will we see results", finance asks "what does it cost all in", security asks "where is our data stored".
3. **Inventory the content.** List every page in scope. For each, record the persona it is written for (or "generic"), the stage, the question it answers, its format, its last meaningful update, its call to action and where that leads. Pages that serve two stages go in the earlier one, with a note.
4. **Mark every cell.** **Covered**: at least one page answers the cell's main questions for that persona, is current, and offers a next step to the following stage. **Weak**: a page exists but is generic, out of date, the wrong format for the stage (a 3,000-word guide where a pricing explainer is needed) or a dead end. **Missing**: nothing answers it.
5. **Find the dead ends and broken handoffs.** Pages with no call to action, a call to action that skips stages (a "book a demo" button on a problem-stage article with nothing in between), or links that never reach comparison or decision content.
6. **Read performance where available.** Traffic and key events per stage show where the funnel leaks: lots of problem-stage sessions with no route to comparison pages, or decision pages nobody reaches.
7. **Rank the gaps.** Score each weak or missing cell 1–3 on stage value (for a pipeline goal, Decision and Comparison score 3; for audience growth, Problem and Solution do), persona importance, and evidence of demand (questions heard in calls, tracked prompts, searches). Fix weak cells before creating new pages when the score ties: an update is cheaper.
8. **Recommend the asset for each top gap**: format (comparison page, pricing explainer, security overview, ROI worksheet, case study for that persona, onboarding guide), the questions it must answer, the call to action that moves the reader one stage on, and whether to create or update (name the URL).

## Output

A map (artifact or document) with the grid, the gap list and the dead ends.

```markdown
## Funnel content map: <site>, <date>
Personas: <list>. Stages: Problem, Solution, Comparison, Decision, Adoption. Pages classified: <n>. Question sources: <calls / tickets / prompts / searches / assumed>.

### Grid
| Persona | Problem | Solution | Comparison | Decision | Adoption |
| <persona> | Covered (4) | Weak (1, generic) | Missing | Weak (pricing page only) | Covered (docs) |

### Top gaps
| Rank | Persona | Stage | Unanswered questions (source) | Score | Create or update | Format | CTA to next stage |

### Dead ends
| URL | Stage | Problem | Fix |
```

## Quality checks

- Every question has a source, or is labelled "assumed".
- Every page in scope is classified; generic pages are labelled as such, not assigned to a persona by guess.
- "Covered" cells name the pages that cover them; "weak" cells say why.
- Prompt Analysis labels are used as question evidence only, not as page classifications.
- Every gap in the top list has a recommended format and a next-stage call to action.
- Traffic or key event figures name their source and window.

## Common mistakes

- **Mapping by keyword modifiers alone.** "Best" and "vs" hint at comparison, but the question and the reader decide the stage.
- **One persona for a committee purchase.** The champion is covered and the budget holder has nothing; deals stall there.
- **Counting pages instead of answers.** Ten blog posts in the problem stage don't make up for no pricing explainer.
- **Ignoring adoption.** Content for customers drives retention, expansion and referrals; it belongs on the map.
- **Calls to action that skip stages.** Asking a problem-stage reader for a demo converts almost nobody.
- **Inventing buyer questions.** Assumed questions are a starting point, labelled as such, to be checked with sales.

## Related skills

- `buyer-journey-map`: define the stages, touchpoints and channels first.
- `icp-and-personas`: build the personas this map uses.
- `bottom-funnel-keywords`: search demand for the comparison and decision cells.
- `ai-visibility-content-plan`: lost AI prompts by buying stage turned into pages.
- `content-ideas-from-customers`: real questions to fill each cell.
- `content-strategy`: fold the gaps into the plan.
- `cta-optimizer`: fix calls to action on dead-end pages.
