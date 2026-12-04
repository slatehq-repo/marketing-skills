---
name: demand-gen-strategy
description: "Builds a B2B demand generation strategy with pipeline targets: works back from the bookings goal to the pipeline marketing must source each quarter, diagnoses where pipeline comes from today, splits programs between capturing buyers already in market and creating demand among the many who aren't yet, sizes each program's pipeline contribution, sets the hand-off rules with sales, and picks the measures that show demand building before it reaches the CRM. Use when someone asks for a demand gen strategy, a pipeline generation plan, how to create demand, more qualified pipeline, a marketing-sourced pipeline target, or a move away from MQL volume."
license: MIT
compatibility: "Any AI agent. Works from the user's pipeline numbers (bookings goal, win rate, deal size, pipeline by source); a CRM export by source and stage makes it exact. Keyword data and AI answer tracking sharpen the capture and create measures."
metadata:
  title: "Demand gen strategy"
  category: "Marketing strategy and planning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, keyword_research, get_visibility_report, query_prompt_analysis, query_pages (Slate MCP); Brand Kit, HubSpot sync, Google Ads, Calls, Semrush, AI Tracker and site analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/demand-gen-strategy"
  author: "Slate"
  version: "1.0.0"
---

# Demand gen strategy

Sets out how a B2B company will create the pipeline its sales target needs. It starts with the number (pipeline marketing must source, by quarter, with the sales cycle accounted for), finds where pipeline comes from today and where it leaks, then builds two sets of programs: capture, for the few buyers in market now who search, compare and ask AI assistants; and create, for the much larger group who will buy later and need to know and trust the brand first. Each program gets a pipeline contribution with its assumptions shown, an owner and a measure. Generic demand gen advice is a funnel diagram and a lead-scoring table; this one ties every program to pipeline and says which to fix first. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and positioning.

## When to use

- "Demand gen strategy", "we need more pipeline", "pipeline generation plan", "marketing-sourced pipeline target", "MQLs are up but pipeline isn't", "how do we create demand, not just capture it", "should we gate content".
- B2B companies with a sales team or a sales-assisted motion; product-led companies with a sales layer.
- Not for the full marketing plan across all goals: use `marketing-plan`.
- Not for one campaign: use `integrated-campaign-plan`.
- Not for a lead scoring model: use `lead-scoring-model`.
- Not for target account selection and plays: use `abm-target-list`.

## What you need

Required:
- **Bookings goal** for the period (new business), **average deal size**, **win rate** and **sales cycle length**.
- **Pipeline by source for the last 4 quarters**: inbound demo or contact requests, outbound, partners, events, product sign-ups, other. Counts and value.

Ask for, or assume and state:
- **Marketing's share**: what part of pipeline marketing is expected to source. Default: its share over the last four quarters.
- **Conversion from hand-raiser to opportunity** by source, and response time to demo requests.
- **Answers to "how did you hear about us?"** if the form or sales notes capture them.
- **Budget, team and current programs.** Category maturity: do buyers already search for the category by name?

## Data and tools

- **In Slate:** HubSpot sync gives pipeline and deals by source and stage. Google Ads gives search terms and conversions for high-intent search. Calls gives the words buyers use and how they say they found you. Semrush gives search volume for the brand name (a create-demand indicator) and for category and comparison terms (the capture pool). AI Tracker shows how often AI answers mention the brand for buying questions, with prompts labelled by buying stage. Site analytics gives traffic and key events by channel. Brand Kit gives audience and positioning.
- **With the Slate MCP server:** `get_brand_context`. `keyword_research` with `view: "overview"` for the brand name and the main category, "alternative" and "vs" terms; `view: "related"` to widen the capture pool. `get_visibility_report` with `view: "trends"` and `bucket: "month"` for share of voice over time; `query_prompt_analysis` to see visibility by buying stage. `query_pages` with `view: "list"` and `filters.channel_group` for key events by channel on the demo, pricing and contact pages. CRM pipeline, Google Ads and Calls aren't available through MCP; use the Slate app or exports.
- **Without Slate:** a CRM report of opportunities by source, stage and quarter; the ad platform's search terms; a keyword tool for brand and category volume; the form's "how did you hear about us" answers. Without a CRM export, the strategy runs on the user's stated numbers, labelled.

## Procedure

1. **Set the pipeline number.** Bookings goal ÷ win rate = pipeline value needed. Multiply by marketing's share. Spread by quarter, shifted by the sales cycle: with a 120-day cycle, the pipeline for Q3 bookings is created in Q1 and Q2. Divide by deal size for the opportunity count. Run low, expected and high cases with the range of win rates seen.
2. **Read today's pipeline.** For each source: opportunities, value, win rate, cycle, conversion from hand-raiser to opportunity. Note where opportunities really start (self-reported answers often name podcasts, LinkedIn posts, peers and AI assistants that the CRM records as "direct" or "organic"). Write the three biggest leaks, for example slow follow-up, a low demo-to-opportunity rate, or high-intent searches won by competitors.
3. **Judge the category.** Established (buyers search the category and compare vendors), emerging (they search the problem, not the category) or new (they don't search yet). This sets the split.
4. **Fix capture leaks first.** They are the fastest pipeline. Typical fixes: answer demo requests within the hour, with an SLA sales agrees to; comparison and alternatives pages; high-intent search ads on category and competitor-alternative terms; a pricing page that lets buyers qualify themselves; presence on review sites and in AI answers for "best <category> for <use>" questions; retargeting of engaged visitors.
5. **Set the split between capture and create.** Only a small share of a market buys in any quarter (the B2B Institute's 95:5 idea); the rest buys later from the brands it already knows. Defaults: established category 60% capture, 40% create; emerging 40/60; new 25/75. Move toward capture while leaks from step 4 remain open.
6. **Choose create programs.** Programs that reach the right people where they already spend time and teach them something they use: expert content on LinkedIn, YouTube, podcasts and newsletters; original research; a point of view on the problem; communities and events; partner co-marketing; executives and customers speaking. Ungated by default; gate only assets valuable enough that the audience will trade an email for them, and route those leads to nurture, not to sales.
7. **Size every program.** Reachable audience × engagement × conversion to hand-raiser × conversion to opportunity = opportunities per quarter, with each rate labelled (own history, user, assumption). Create programs get a longer read window (two to three quarters) and earlier measures (step 9). Sum the programs; if they miss the target, add programs, extend time or show the gap.
8. **Agree the hand-off with sales.** Definitions (hand-raiser, accepted, qualified, opportunity), the response time, the number of follow-up attempts, routing, and a monthly review of rejected leads. Retire MQL volume as a target if it doesn't predict opportunities.
9. **Choose the measures.** Pipeline sourced and influenced (CRM); self-reported source; capture measures (share of high-intent searches, demo conversion rate, response time, cost per opportunity); create measures (branded search volume, direct traffic, engaged audience size, newsletter subscribers, share of voice in AI answers, return visits from target accounts). Review capture monthly, create quarterly.
10. **Write the 90-day plan**: leaks to fix, programs to start, owners, dates and the first review.

## Output

```markdown
## Demand gen strategy: <company>, <period>
In short: pipeline target, split, top three moves, main risk.

### Pipeline target
| Quarter | Bookings | Pipeline needed | Marketing share | Opportunities | Low / high |

### Where pipeline comes from today
| Source | Opps | Value | Win rate | Cycle | Hand-raiser → opp |
Leaks: 1. … 2. … 3. …

### Split
Category: <established / emerging / new>. Capture <x>% / create <y>%. Why.

### Programs
| Program | Capture / create | Audience | Opps per quarter (assumptions) | Owner | Budget | Measure | Read date |

### Sales hand-off
Definitions, SLA, routing, review.

### Measures and cadence
### First 90 days
```

## Quality checks

- The pipeline target traces to the bookings goal, win rate and cycle; quarters are shifted by the cycle.
- Every program's opportunity estimate shows its rates and their source; the sum is compared with the target.
- Capture leaks are listed before new create programs are funded.
- Create programs have measures that move before pipeline does.
- Sales has agreed definitions and a response time, or the plan says it hasn't yet.
- No benchmark rate is presented as the company's own.

## Common mistakes

- **Counting MQLs as success.** A rising lead count with flat opportunities means the target is wrong.
- **Only capturing.** Spending everything on the few in-market buyers leaves next year's pipeline empty.
- **Only creating.** Brand programs with slow demo follow-up and no comparison pages leak the demand they built.
- **Gating everything.** Forms on every asset shrink the audience you need to reach and fill sales with people who wanted a PDF.
- **Trusting last-click attribution alone.** It credits the final search and hides the podcast that started it; read self-reported answers next to it.
- **Judging create programs in a month.** They are read over quarters, on leading measures first.

## Related skills

- `marketing-plan`: the full plan this strategy feeds.
- `channel-mix-planner`: how much budget each program gets.
- `lead-scoring-model`: scoring and routing once hand-raisers arrive.
- `abm-target-list`: the account list for targeted programs.
- `marketing-pipeline-report`: the monthly pipeline read-out.
- `attribution-analysis`: how sources and touches get credit.
