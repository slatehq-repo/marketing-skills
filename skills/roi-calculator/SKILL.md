---
name: roi-calculator
description: "Builds a buyer-facing ROI calculator and a one-page business case: two to four value drivers tied to the buyer's stated pains, the buyer's own numbers as inputs they can change, the full cost including implementation and the time to adopt, a conservative, expected and high case shown as ranges, payback and three-year return, a sensitivity check, and the break-even point for the riskiest assumption. Every input is labelled with its source; no industry benchmark is used without a named source, and saved time counts as capacity unless the buyer says it becomes cash. Use when someone asks for an ROI calculator, a business case for a deal, a payback period, a TCO comparison, numbers for the CFO, or how to justify the price to an economic buyer."
license: MIT
compatibility: "Any AI agent. A spreadsheet (Google Sheets or Excel) for the calculator. The buyer's own numbers from discovery and results from your own customers make it credible; without evidence for an improvement, the model shows break-even instead of a promise."
metadata:
  title: "ROI calculator"
  category: "Sales enablement, ABM and outbound"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_artifact, share_artifact (Slate MCP); Brand Kit, Calls, HubSpot sync, Knowledge Base and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/roi-calculator"
  author: "Slate"
  version: "1.0.0"
---

# ROI calculator

Builds the model a champion can take to finance: what the problem costs today, what changes with your product, what it all costs including the hours to set it up, and when it pays back, as ranges with the conservative case first. Every input sits in one place with its source next to it, so the buyer can replace your assumptions with theirs and watch the result move. A generic prompt returns one confident percentage built on invented "industry averages"; this skill uses the buyer's numbers and your own customers' results, refuses unsourced benchmarks, and when there's no evidence for an improvement it shows how much improvement is needed to break even. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your products and pricing.

## When to use

- "Build an ROI calculator", "business case for <account>", "the CFO wants numbers", "what's the payback?", "TCO versus what they use now", "help the champion justify the price", "value calculator for <persona>".
- After discovery, when the buyer has shared numbers and asked how to justify the purchase internally.
- For a reusable template per persona, with blank buyer inputs and your customer evidence filled in.
- Not for setting your own prices and packages: use `pricing-strategy`.
- Not for a public calculator page that captures leads: use `lead-magnet-builder`.
- Not for the return on your own marketing spend: use `content-roi-report` or `marketing-pipeline-report`.

## What you need

Required:
- **What changes for the buyer**: the two to four outcomes your product delivers, tied to pains they stated.
- **Your price** for their plan, seats or usage, and any one-time fees. From Brand Kit or the user.
- **The buyer's current numbers**: team size, hours spent on the task, volumes, current tool or agency spend. For a template, leave them as inputs with blanks.

Strongly recommended:
- **Evidence of improvement**: before-and-after measures from your own customers, with how many customers, the range and the period. Without it, the model shows break-even instead of a projected gain.

Optional:
- The time horizon (default three years), currency, contract length, what the buyer compares against (status quo, a competitor, building it in-house), and a discount rate if their finance team wants net present value.

## Data and tools

- **In Slate:** Brand Kit gives products with pricing and differentiators, and the audiences' pains; it holds no customer results or case studies. Calls (app only) finds the buyer's own numbers said on calls ("about two days a month on the report"), each quote linked to the moment, so inputs carry a source. HubSpot sync (app only) gives the deal, its amount and contacts, which shows who signs. Knowledge Base (app only) holds case studies and customer results you're allowed to cite. Artifacts keep the business case and share it with the buyer.
- **With the Slate MCP server:** `get_brand_context` for products and pricing; `create_artifact` and `share_artifact` to save and share the business case. Calls, HubSpot and the Knowledge Base aren't available through MCP: paste discovery notes and customer results.
- **Without Slate:** paste discovery notes, your pricing and your customer results, and build the calculator in Google Sheets or Excel from the layout in `references/calculator-layout.md`.

## Procedure

1. **Frame the decision.** Who signs, what they compare against, and the horizon. Write it in one line at the top of the business case.
2. **Pick two to four value drivers** tied to stated pains: time saved, cost removed (tools, agencies, hires not made), revenue gained (more conversions, shorter cycles), risk reduced (errors, penalties, downtime). Drop any driver the buyer didn't raise. Each driver is a formula of inputs, written out in the reference.
3. **Label every input** with its source: buyer-stated (who, when), your customer data (number of customers, range, period), public source (link, date), or default assumption, flagged for the buyer to replace. An input with no label doesn't go in. No "industry average" without a named, dated source.
4. **Set the improvement per case from evidence.** Conservative: the low end of what your customers achieved. Expected: the middle. High: the top end, worded as possible, not promised. No evidence for a driver: leave the improvement as an input, compute the break-even value, and say "pays back if the team saves at least <x>%".
5. **Count the full cost**: subscription for the right plan, one-time fees, internal hours to set up and learn (hours times loaded rate), ongoing admin time, and switching costs; subtract costs removed only from the date the old contract ends.
6. **Add realism as inputs the buyer can change**: ramp-up (months before full value), adoption (share of the team using it), whether saved time becomes cash (default no: show it as capacity hours and their value, separately from cash), and gross margin on any revenue gain (never count revenue itself as benefit).
7. **Remove double counting.** The same hour can't be saved time and extra output; the same deal can't count in two drivers.
8. **Compute each case**: annual benefit, annual cost, net benefit by year, payback month (when cumulative net turns positive, one-time costs included), and three-year ROI (total benefit minus total cost, divided by total cost). Present conservative to expected as a range: "payback in month 7 to 10".
9. **Run the sensitivity check.** Move each input to its plausible low and high and rank which changes the result most. Show the break-even value for the top one.
10. **Build the calculator** with the tab layout in the reference: one inputs tab with a source column, formulas visible, units in headers, a version and date, nothing hidden.
11. **Write the one-page business case** for the champion to forward (format below).
12. **Recheck the maths** by recomputing one driver of the conservative case by hand.

## Output

A spreadsheet calculator and a one-page business case.

```markdown
## Business case: <product> for <buyer>, <date>, version <n>
Decision: <what is being decided, by whom, against what>. Horizon: <years>. Currency: <code>.

### The problem today
2–3 sentences in the buyer's words, with what it costs per year now (range, sources).

### What changes
| Driver | Today | With <product> (conservative to expected) | Value per year | Source |

### Cost
| Item | One-time | Per year | Source |

### Result
| Measure | Conservative | Expected | High (possible, not promised) |
(net benefit year 1, years 2–3, payback month, three-year ROI; capacity hours shown apart from cash)

### Assumptions to check with your team
| Assumption | Value used | Source | Break-even value |

### Risks and how they're handled
- <adoption, integration, timing>

### Next step
Walk through the inputs with <finance contact> on <date>.
```

## Quality checks

- Every input has a source label; default assumptions are flagged for the buyer to replace.
- No benchmark appears without a named, dated source; no number was invented.
- The conservative case leads, and results are ranges, not single numbers.
- Costs include one-time fees, internal setup time and ramp-up; removed costs start when the old contract ends.
- Saved time is shown as capacity unless the buyer confirmed it becomes cash; revenue gains use margin.
- No hour or deal is counted twice; one driver was recomputed by hand.
- The buyer can change every input in one tab, and every formula is visible.

## Common mistakes

- **One big number.** "412% ROI" invites the CFO to find the flaw. Show ranges, conservative first.
- **Invented benchmarks.** "Teams waste 30% of their time" with no source sinks the whole model. Use the buyer's numbers or your own customers'.
- **Saved time as cash.** Hours saved don't reduce payroll unless the buyer says they will. Show capacity separately.
- **Forgetting adoption.** Value starts after setup and training. Model the ramp.
- **Revenue instead of margin.** A revenue gain is worth its margin, not its total.
- **A black box.** Hidden formulas make finance distrust everything. Keep inputs in one place and formulas visible.
- **Too many drivers.** Six weak drivers look padded. Two or three strong ones, tied to stated pains, hold up.

## Related skills

- `demo-script`: the executive demo that points to this business case.
- `post-call-follow-up`: send the business case after the call that asked for it.
- `case-study-writer`: collect the customer results this model needs.
- `objection-handling-guide`: answers when the buyer says "too expensive".
- `sales-one-pager`: the short version of the value story.
- `pricing-strategy`: when the model shows your pricing doesn't fit the value.
