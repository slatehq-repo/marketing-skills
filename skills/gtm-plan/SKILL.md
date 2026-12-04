---
name: gtm-plan
description: "Builds a go-to-market plan for a new segment, market or product: the move and the hypothesis behind it, evidence of demand with every assumption graded, a beachhead segment and its ICP, positioning and offer for that buyer, the sales motion chosen by deal size and buying process, two or three channels with first experiments, readiness work (localisation, legal, support, enablement), a 30/60/90-day plan with owners and budget, and day-90 gates to expand, adjust or stop. Use when someone asks for a GTM plan or strategy, how to enter a new country or market, how to sell to enterprise or a new industry, or how to take a new product to market."
license: MIT
compatibility: "Any AI agent. Web search helps to check competitors and buyers in the target market; keyword data and the CRM make the demand evidence stronger but aren't required."
metadata:
  title: "GTM plan"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, keyword_research, competitor_research, create_artifact (Slate MCP); Brand Kit, Web research, Semrush and Ahrefs, HubSpot sync and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/gtm-plan"
  author: "Slate"
  version: "1.0.0"
---

# GTM plan

A go-to-market plan answers four questions before anyone spends money: who exactly will buy, why they'll pick you over what they use today, how they buy (on their own, with a salesperson, through a partner), and how you'll reach them. Generic GTM documents list every channel and every persona. This skill narrows to one beachhead, grades each assumption by the evidence behind it, chooses the sales motion from deal size and buying process, and ends with gates at day 90 that say whether to expand, adjust or stop. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the plan starts from your current positioning and competitors.

## When to use

- "GTM plan for …", "go-to-market strategy", "how do we enter Germany / the UK / Japan", "how do we sell to enterprise", "we want to go after healthcare", "taking the new product to market".
- A new segment, geography or product, or a motion change (adding sales to a self-serve product, adding partners).
- Not for the launch moment (owners, assets, launch day): use `launch-plan` after this.
- Not for a whole year's marketing across existing segments: use `marketing-plan`.
- Not for sizing the market in depth: use `market-sizing`.
- Not for choosing and budgeting channels in depth: use `channel-mix-planner`.

## What you need

Required:
- **The move**: which product, to which segment or market.
- **The business goal and horizon**: for example, first 10 customers in 6 months, or pipeline of a stated amount in two quarters.
- **Constraints**: budget, people available, deadline, anything ruled out.

Ask for, or assume and state:
- **What you already know**: customers, deals and inbound signups from that segment or country; win rate, deal size and sales cycle compared with the core business.
- **Positioning and proof** today (a `product-marketing-context` file, or the Brand Kit for positioning).
- **Competitors** in the target market, including local players.
- **Product gaps** for this buyer: language, integrations, security, compliance, data residency, payment methods.

## Data and tools

- **In Slate:** Brand Kit gives current positioning, ICP and competitors. Semrush and Ahrefs give search demand by country and competitors' traffic and keywords in the target market. Web research reads local results and competitors' pages; Live AI search shows how ChatGPT, Perplexity and others describe the category for that country. HubSpot sync (app only) shows existing deals and customers in the segment; Calls (app only) holds conversations with buyers from it. Artifacts keeps the plan.
- **With the Slate MCP server:** `get_brand_context` for the brand. `keyword_research` with `view: "overview"` and `database` set to the target country (for example `"de"`) for category demand, and `view: "related"` for the terms local buyers use. `competitor_research` with `view: "overview"` and the same `database` for local competitors' authority and traffic. `web_research` with `action: "google_search"` and `locale` for local results, and `action: "llm_search"` with `country` for local AI answers. `create_artifact` to save the plan. CRM deals and call recordings aren't available through MCP; use the Slate app or a CRM export.
- **Without Slate:** a CRM export of deals and customers by segment and country, Semrush or Ahrefs for demand, web search for competitors, and 5–10 buyer interviews. Without any of them the plan still works, with every assumption marked weak.

## Procedure

1. **State the move and the hypothesis** in one sentence: "<segment> will buy <offer> instead of <alternative> because <reason>, through <motion>." Name the move type: existing product to a new segment, existing product to a new country, new product to existing customers, or new product to a new market. The last is the riskiest; say so.
2. **Gather the evidence and grade it.** For each assumption (they have the problem, they'll pay, we can reach them, we can win against local alternatives), record the evidence and a grade: *strong* (your own data: deals, usage, signups), *medium* (third-party data: search demand, competitor traffic, analyst numbers), *weak* (opinion, a single anecdote). Two or more core assumptions at weak means the first 30 days are validation (interviews, a landing page test, 20 outbound conversations), not a launch.
3. **Choose the beachhead.** List 3–5 candidate sub-segments and score each 1–5 on urgency of the pain, ability to reach them with channels you have, proof you already hold, deal economics (deal size against cost to sell and serve), competitive intensity (inverted) and product fit today. Pick the top one; write who is out of scope.
4. **Define the ICP and buying group** for the beachhead: company profile, trigger events, the roles involved and what each cares about, where they learn, how they buy (budget cycle, procurement, security review, references needed).
5. **Position for this buyer.** Their alternative, what's different for them, the proof they need. Missing proof (no customer in that industry, no local reference) becomes a task with an owner. Note local terms and language; plan translation as adaptation, not word swaps.
6. **Shape the offer.** Package, price and currency, how they start (free plan, trial, pilot, demo), contract and payment terms, partner margins. Hand detailed pricing to `pricing-strategy`.
7. **Choose the motion** with the rules below, and write why the others were rejected.
8. **Pick 2–3 channels** where the beachhead learns and buys. For each: the first experiment, its budget, the success metric and the threshold that stops it.
9. **List readiness work:** localisation (site, product, docs, support), legal and compliance (privacy, data residency, contracts, tax and invoicing), support hours and language, sales enablement (a relevant case study, battlecard, demo data), partners, and measurement (segment and country fields in the CRM, UTMs).
10. **Set goals and gates.** Leading indicators for weeks 1–8 (meetings booked, signups and activation in the segment, reply rates) and lagging ones for the quarter (pipeline, wins, deal size, cycle length), each with a target. At day 90: *expand* when leading indicators hit target and the first deals close; *adjust* one variable (segment, offer or channel) when results are mixed; *stop* when results are far below target and the evidence contradicts the hypothesis.
11. **Write the 30/60/90-day plan** with owners, budget per line, dependencies and the top risks. Hand the launch moment, if there is one, to `launch-plan`.

## Decision rules

Starting points for the motion; adjust with your own deal data.

| Signal | Self-serve | Sales-assisted | Enterprise sales | Partner-led |
|---|---|---|---|---|
| Annual deal size | Under about 5k | About 5k–50k | Over about 50k | Any |
| Who can buy | One user or team, card payment | A manager with budget | Procurement, security and legal involved | Buyers purchase through resellers, marketplaces, agencies or integrators |
| Time to first value | Under a day, alone | Days, with a guided trial | Weeks, with a pilot | Depends on the partner |
| What you need | Signup, onboarding, pricing page | Trial plus sales calls, demo | Account plans, references, security documents | Partner programme, margins, enablement |

Use a hybrid only with a stated hand-off rule (for example, self-serve until an account has five users or asks for SSO, then sales).

## Output

```markdown
## GTM plan: <product> → <segment / market>, <date>
Goal: <…> by <date>. Budget: <…>. Owner: <name>.
Hypothesis: <one sentence>. Move type: <…>.

### Evidence
| Assumption | Evidence | Source | Grade |

### Beachhead
| Candidate | Urgency | Reach | Proof | Economics | Competition | Fit | Total |
Chosen: <…>. Out of scope: <…>.

### ICP and buying group
<profile, triggers, roles, how they buy>

### Positioning and offer
Alternative: <…>. Why us for them: <…>. Proof: <…> (missing: <…>). Offer: <package, price, start path>.

### Motion
<chosen, why; rejected options and why>

### Channels and first experiments
| Channel | Experiment | Budget | Metric | Stop if |

### Readiness
| Item | Owner | Due | Status |

### Goals and day-90 gate
| Indicator | Target | Source |
Expand if <…>. Adjust if <…>. Stop if <…>.

### 30/60/90 days
| Period | Actions | Owner | Budget |

### Risks
| Risk | Likelihood | Impact | Mitigation |
```

## Quality checks

- Every assumption has a grade and a source; numbers from data tools carry the tool and date.
- One beachhead is chosen, and what's out of scope is written down.
- The motion choice states deal size and buying process, and why the alternatives were rejected.
- Each channel has a budget, a metric and a stop threshold.
- The day-90 gate has numbers, not adjectives.
- Local requirements (language, legal, payment, support hours) are listed for a new country, or marked not applicable.

## Common mistakes

- **Every segment at once.** Spreading a small team across five industries produces no proof in any. Win one beachhead first.
- **Translating instead of adapting.** Local buyers compare you with local alternatives and use their own terms. Rework the message, not only the words.
- **Copying the home market's motion.** An enterprise market won't buy by card; a self-serve market won't wait for a demo.
- **Treating opinions as evidence.** "Our investors say Germany is big" is a weak assumption. Grade it and test it.
- **No stop rule.** Without a day-90 gate, a failing market keeps its budget for a year.

## Related skills

- `launch-plan`: the launch moment for the new market or product.
- `icp-and-personas`: a deeper ICP and persona build from customer evidence.
- `positioning-statement`: positioning for the new buyer.
- `market-sizing`: the size of the opportunity before committing.
- `channel-mix-planner`: channel choice and budget in depth.
- `pricing-strategy`: packaging and price for the new segment.
- `transcreation`: adapting copy for a new language and market.
