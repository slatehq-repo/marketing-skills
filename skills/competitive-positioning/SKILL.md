---
name: competitive-positioning
description: "Works out where you and each competitor win (by buyer, use case and buying moment), tests every claimed differentiator against the closest rival's strongest current counterclaim, separates proven differentiation from parity and untested belief, and ends with up to three ranked moves. Use when someone asks how they compare to competitors, what really makes them different, where they win and lose, how to position against a rival, whether a differentiator holds up, or what a competitor's new messaging means for them."
license: MIT
compatibility: "Any AI agent. Web search and page fetch keep competitor claims current; without them it works from what the user pastes, labelled as such."
metadata:
  title: "Competitive positioning"
  category: "Competitive and market intelligence"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, get_visibility_report (Slate MCP); Brand Kit, Web research, Live AI search, AI Tracker and Calls in the Slate app"
  homepage: "https://slatehq.com/skills/competitive-positioning"
  author: "Slate"
  version: "1.0.0"
---

# Competitive positioning

Answers three questions with evidence: where does each competitor beat you, why, and which moves would change that. It maps who wins which buyers and use cases, then tests each thing you call a differentiator against the closest rival's strongest current claim, so shared language ("AI-powered", "all-in-one", "easy to use") doesn't pass as an advantage. The result is a short list of positions you can defend with proof, the ones that need proof first, and up to three moves ranked by effect. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "How do we compare to <competitor>", "what makes us different", "where do we win and lose", "how should we position against <rival>", "is this really a differentiator", "competitive analysis of our messaging", "<competitor> changed its homepage: what does it mean for us".
- Before rewriting the homepage, a messaging framework, a launch narrative or the sales story.
- Not for writing the positioning statement itself: use `positioning-statement`.
- Not for a sales-ready card per competitor: use `battlecard-builder`.
- Not for a full read of one rival's site, pricing and funnel: use `competitor-teardown`.
- Not for search rankings (`competitor-seo-analysis`) or AI answers (`ai-competitor-visibility-teardown`).

## What you need

Required:
- **Your product and buyer**: what you sell, to whom, the main use cases. From Brand Kit, a `product-marketing-context` file or the user.
- **The competitors**: 2–5 named rivals. Add the status quo (spreadsheets, an agency, doing nothing) when buyers often choose it.

Ask for, or assume and state:
- **The battleground**: where the comparison is decided: website messaging, offer and price, sales conversations, AI answers or search. Default: messaging and offer.
- **The differentiators you claim today**, word for word. If missing, take them from your homepage, pricing page and sales deck.
- **Evidence you hold**: win/loss notes, call notes, review excerpts, customer results. Optional, but it decides how strong a claim can be.
- **Segments that matter**: company size, industry, role.

## Data and tools

- **In Slate:** Brand Kit gives your positioning, ICP, products, differentiators and competitor list. Web research reads competitor homepages, product, pricing and comparison pages and finds third-party coverage. Live AI search shows how ChatGPT, Perplexity, Gemini and others describe each brand and which criteria they use to rank options in your category; AI Tracker, if set up, adds share of voice by competitor over time. Calls (app only) give buyers' own words when they compare you with a rival.
- **With the Slate MCP server:** `get_brand_context` for your side. `web_research` with `action: "scrape"`, `extract_mode: "json"` and a prompt such as "headline, category claimed, audience, outcomes promised, proof points with numbers, pricing signals" for each competitor page; `action: "google_search"` for reviews, analyst mentions and comparison articles; `action: "llm_search"` with a buyer question ("best <category> for <ICP>") to see how engines frame each brand. `get_visibility_report` for share of voice by competitor when AI Tracker is set up. Calls aren't available through MCP: paste the notes.
- **Without Slate:** the agent's web search and fetch for competitor pages and coverage; your positioning from the user or a `product-marketing-context` file; call, win/loss and review notes pasted in. Without web access, work only from what the user pastes and mark each competitor claim "as provided".

## Procedure

1. **Name the buyer and the battleground.** One line each: the decision this serves (for example, a head of marketing at a 200-person SaaS company choosing a content platform) and where the comparison happens. Judge everything after this from that buyer's seat.
2. **Collect current claims, dated.** For you and each competitor, from their own pages: category claimed, audience, main outcome promised, mechanism (how it works), top three proof points, entry price and pricing model. Quote rather than paraphrase, with URL and check date.
3. **Collect evidence of who wins.** In order of weight: win/loss and call notes in the buyer's words, customer results, review themes with three or more independent mentions, third-party comparisons, AI-engine answers. Record sample sizes: two lost deals is an anecdote, not a pattern.
4. **Map who wins where.** Rows are buyer segments, use cases or buying moments (first evaluation, switching, renewal); columns are you and each competitor. Each cell: who wins, why, and the evidence. Include where you win, not only where you lose. Treat AI answers as what the market currently believes, not as proof.
5. **Test each differentiator against the strongest counterclaim.** For every point you call different, find the closest rival's best current claim on the same point, then classify:
   - **Proven**: you can show it (a demo, a number, a named customer) and no rival claims it credibly.
   - **Contested**: a rival claims it too; you may be better, but a buyer can't tell from outside. It needs a proof asset.
   - **Parity**: everyone says it. Stop leading with it.
   - **Hypothesis**: you believe it but hold no evidence. Write the test that would prove or kill it.
   A homepage shows a claim is made, not that the capability exists or that buyers believe it. Keep the three apart, and don't wait for someone else to point out parity.
6. **Find the openings their strengths create.** For each main rival, write what its position stops it from saying credibly: a broad suite can't go deep on one workflow; an enterprise leader can't promise "live in a day". An opening counts only when a buyer segment from step 3 cares about it.
7. **Choose up to three moves.** For each: what changes (a message, a proof asset, the offer, a page, a sales talk track), the evidence behind it, the expected effect on which buyer, an owner, effort (S, M or L), and the signal that will show it worked (win rate against that rival, demo-to-close rate, page conversion, how AI answers frame you). Rank by effect against effort. A move that rests on an unproven differentiator starts with its proof test.
8. **Note watch items.** The competitor moves that would change this picture (a price change, a new tier, a launch into your segment) and when to recheck.

## Output

```markdown
## Competitive positioning: <brand> vs <competitors>, <date>
Buyer: <who>. Battleground: <where>. Evidence: <sources and sample sizes>.

### Summary
2–4 sentences: where we win, where we lose, the move that matters most.

### Who wins where
| Segment / use case / moment | Winner | Why | Evidence |

### Current claims (checked <date>)
| | Us | <comp 1> | <comp 2> |
| Category claimed | | | |
| Audience | | | |
| Outcome promised | | | |
| Mechanism | | | |
| Top proof | | | |
| Entry price and model | | | |

### Differentiators tested
| Our claim | Strongest counterclaim (who, source) | Verdict | Proof held / proof needed |

### Openings
- <rival>: <what its position stops it from saying> → <buyer segment that cares>

### Moves (at most three)
| Move | Evidence | Expected effect | Owner | Effort | Success signal |

### Watch items
```

Add one representative quote per key finding (a buyer, a review or an AI answer) with its source. Keep the prose outside tables under 500 words.

## Quality checks

- Every competitor claim is quoted with its URL and check date.
- Where you win is shown next to where you lose.
- Nothing is labelled proven without proof you could show a buyer tomorrow.
- Parity is called parity, including in your own messaging.
- Every evidence line gives its sample size; anecdotes are labelled.
- No motive is assigned to a competitor ("they're going upmarket") unless they said it publicly.
- There are at most three moves, each with a success signal.

## Common mistakes

- **Whitespace from slogans.** "Nobody else says X" often means nobody checked whether buyers care. Find the buyer evidence first.
- **Feature lists as differentiation.** Buyers choose outcomes for their situation. Say who each difference matters to and why.
- **Only losses.** Without the segments you win, you can't tell where to double down.
- **Treating the homepage as the product.** Verify capability in docs, a trial or customer evidence before building on it.
- **A stale picture.** Positioning shifts with every launch. Date everything and recheck before reuse.
- **Ten recommendations.** Three ranked moves get done; ten get filed.

## Related skills

- `positioning-statement`: write the statement once the defensible position is clear.
- `messaging-framework`: turn the position into messages per audience.
- `battlecard-builder`: per-competitor cards for the sales team.
- `competitor-teardown`: a full read of one rival's site, offer and funnel.
- `market-map`: the whole landscape, before choosing who to compare against.
- `ai-competitor-visibility-teardown`: how AI engines frame a rival and why.
