---
name: buyer-journey-map
description: "Maps how your buyers get from noticing a problem to buying, using and renewing: stages named from the buyer's side with an exit test for each, and per stage the buyer's goal, the questions they ask in their own words, who is involved, the channels and touchpoints they use (search, AI assistants, peers, review sites, communities, sales), the content and proof that answer them, what moves them on, where they stall and one measure, every cell marked as evidence or assumption, ending in the gaps to fix first. Use when someone asks for a buyer journey map, customer journey stages, what buyers ask at each stage, touchpoints and channels by stage, how our buyers decide, or where prospects get stuck."
license: MIT
compatibility: "Any AI agent. Much better with evidence: call notes, CRM stage history, search queries or AI prompt data. In Slate, Prompt Analysis (app or MCP server) labels tracked AI prompts by buying stage and question type; HubSpot sync and Calls (app only) add stage history and buyers' questions."
metadata:
  title: "Buyer journey map"
  category: "Customer research and voice of customer"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, query_prompt_analysis, list_topics_prompts, query_pages (Slate MCP); Brand Kit, Prompt Analysis, HubSpot sync, Calls and Pages and site analytics in the Slate app"
  homepage: "https://slatehq.com/skills/buyer-journey-map"
  author: "Slate"
  version: "1.0.0"
---

# Buyer journey map

Maps how your buyers get from noticing a problem to buying, using and renewing, stage by stage: what they are trying to do, the questions they ask, who is involved, where they look, what content and proof answers them, and what moves them on or makes them stall. Every cell says whether it comes from evidence (calls, CRM stage history, search and AI prompt data, interviews) or is an assumption to test, so the map shows where you know your buyers and where you are guessing. The result is a working document for content, sales and lifecycle teams rather than a poster. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audiences and competitors.

## When to use

- "Map our buyer journey", "customer journey stages", "what do buyers ask at each stage?", "touchpoints and channels by stage", "how do our buyers actually decide?", "where do prospects get stuck?"
- Before a content strategy, a website restructure, a lifecycle programme or a change to the sales process; when entering a new segment.
- Not for checking your existing content against the stages: use `funnel-content-map`.
- Not for the messages sent across the customer life: use `lifecycle-map`.
- Not for choosing which AI prompts to track: use `ai-prompt-set-builder`.
- Not for drop-off between website or signup steps in analytics: use `funnel-analysis`.

## What you need

Required:
- **The buyer**: one persona or segment per map. Two very different buyers need two maps.
- **The motion**: self-serve, sales-led or a mix; B2B or B2C.

Ask for, or assume and state:
- **Deal size and cycle length**: they decide how many stages and people a journey has.
- **The buying group** in B2B: user, champion, budget holder, IT or security, procurement.
- **Evidence available**: calls, interviews, CRM stage history, search queries, AI prompt data, reviews, attribution answers ("how did you hear about us?").
- **Scope**: default from the first trigger to renewal, with purchase and the first 90 days in most detail.
- **Alternatives buyers consider**, including doing nothing.

## Data and tools

- **In Slate:** Brand Kit gives audiences and competitors. Prompt Analysis (AI Tracker) labels your tracked AI prompts by buying stage (discovery, consideration, purchase, support) and question type (how-to, compare, alternatives, check the price, reviews, recommend and others), and shows how often your brand is mentioned in the answers for each stage: a ready list of questions per stage and a view of where you are absent. HubSpot sync (app only) gives deal stages, time in each stage, lead source and contacts per deal. Calls (app only) finds the questions and objections buyers raise, by topic and date. Pages and site analytics show which pages get traffic and key events; Search Console queries (Site analytics, app only) show the words people search with.
- **With the Slate MCP server:** `get_brand_context`. `query_prompt_analysis` with `view: "breakdown"` and `groupBy: "buyingStage"` gives prompts, answers and mention rate per stage; `view: "prompts"` with `groupBy: "buyingStage"` and a `groupKey` such as `"CONSIDERATION"` lists the prompts in one stage; `groupBy: "questionType"` shows the question mix. `list_topics_prompts` with `view: "prompts"` lists prompts with their labels. `query_pages` gives Search Console and GA4 numbers per page. CRM and call data aren't available through MCP.
- **Without Slate:** interview notes, a 30-minute session with two or three salespeople, a CRM export with stage dates, a Search Console query export, "People also ask" questions from web search, and reviews.

Prompt labels describe the wording of prompts your team chose to track. They are a sample of questions, not a measure of demand: mark them as such.

## Procedure

1. **Set the frame**: persona, motion, scope. One sentence each.
2. **Name the stages from the buyer's side**, not your funnel's. Default for B2B: problem noticed, exploring approaches, comparing options, deciding and getting approval, onboarding, using and expanding, renewing and recommending. Self-serve and B2C usually merge comparing and deciding into "try and buy". Give each stage an exit test: what is true when the buyer leaves it ("has a shortlist of two or three tools").
3. **Write the buyer's goal and questions** per stage, 5–10 questions in their words, from calls, interviews, prompts by stage, search queries and reviews. Tag each question with its source.
4. **List who is involved** per stage and what each person needs. From CRM deals, note the typical number of contacts by stage; from calls, who joins when.
5. **Map channels and touchpoints**: where buyers look and whom they ask in each stage (search, AI assistants, peers, communities, review sites, analysts, your site, sales calls, the trial, docs, support). Use lead source, "how did you hear" answers and what buyers say on calls as evidence.
6. **Name the content and proof each stage needs**: what answers each question, and the proof that settles the stage (a comparison, a case study, a security pack, pricing, an ROI estimate). Mark what you know exists or is missing; the full content audit belongs to `funnel-content-map`.
7. **Find movers and stallers.** What moves buyers to the next stage, where they stall (median time in stage from CRM, the stage where lost deals die, trial drop-off), the main worry at that stage and the objections heard there.
8. **Add one measure per stage**: a number you can track, such as mention rate on consideration prompts, demo-to-proposal rate, or time to first value.
9. **Mark every cell** E (evidence, with its source) or A (assumption). List the five assumptions that matter most and how to test each (five interviews, a survey question, a CRM report).
10. **Pick the gaps to fix first**: three to five, each tied to a stage. Typical ones: questions buyers ask that nothing of yours answers, channels where you are missing (often AI answers at the comparing stage), stages where deals stall without an owner.

## Output

```markdown
## Buyer journey: <persona>, <motion>, <date>
Evidence used: <calls / CRM / prompts / search / interviews / reviews>, with dates.

### Journey at a glance
| Stage | Exit test | Buyer goal | Top questions (their words) | Who is involved | Channels | Content and proof needed | Stalls and worries | Measure |

### Stage detail
#### <Stage>
- Questions: "<question>" (source)
- Touchpoints: <list with evidence>
- What moves them on: <…>
- Where they stall: <evidence, e.g. median days in stage>
- Have / missing: <content and proof>

### AI answers by stage (if prompt data exists)
| Stage | Tracked prompts | Mention rate | Brands named instead |

### Assumptions to test
| Assumption | Stage | How to test |

### Gaps to fix first
| Gap | Stage | Why it matters (evidence) | Owner |
```

## Quality checks

- Stages are named from the buyer's side and each has an exit test.
- Questions are in buyers' words, each tagged with a source or marked as an assumption.
- Every cell is marked E or A; the share of assumptions is visible.
- B2B maps name the people involved at each stage, not one generic "buyer".
- Prompt data is described as tracked prompts, not search demand.
- Each gap names its stage, its evidence and an owner.

## Common mistakes

- **Mapping your funnel instead of their journey.** "MQL" and "SQL" are your stages. Buyers don't know they're in them.
- **One journey for everyone.** A self-serve founder and an enterprise buying group take different routes. Make two maps.
- **Filling every cell from imagination.** A complete-looking map built on guesses misleads more than a half-empty one with sources.
- **Stopping at purchase.** Onboarding and renewal decide whether the customer stays and recommends you.
- **Ignoring AI assistants.** Buyers now ask ChatGPT or Perplexity for shortlists; if you're absent at the comparing stage, it belongs in the map.
- **No exit tests.** Without them, nobody can tell which stage a buyer is in or what would move them.

## Related skills

- `funnel-content-map`: audit your content against these stages and questions.
- `ai-prompt-set-builder`: turn each stage's questions into tracked AI prompts.
- `lifecycle-map`: plan the messages for onboarding, use and renewal.
- `jtbd-interview-guide`: test the biggest assumptions with buyers.
- `call-insights`: pull the questions and objections per stage from calls.
- `content-strategy`: set pillars and priorities from the gaps.
