---
name: objection-handling-copy
description: "Turns the objections buyers really raise into page copy: extracts every objection from call transcripts and notes, ranks them by how often they come up and how late in the deal, decides the honest answer type for each (proof, explanation, risk reversal, comparison or 'not a fit'), and writes FAQ entries, proof blocks and lines near the CTA, with a map of where each goes. Use when someone asks for FAQ copy, objection handling on a page, proof sections, what stops people buying, or copy that answers sales objections. Needs call transcripts or notes: recorded calls are built into the Slate app (slatehq.com), or paste transcripts."
license: MIT
compatibility: "Needs sales or customer call transcripts, or notes. Built into the Slate app (Calls); the Slate MCP server supplies the Brand Kit but not calls. Otherwise paste transcripts, call notes, lost-deal reasons, chat logs or support tickets."
metadata:
  title: "Objection handling copy"
  category: "Copywriting and messaging"
  requires: "data"
  data-needed: "Call transcripts"
  slate-tools: "get_brand_context, web_research (Slate MCP); Calls and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/objection-handling-copy"
  author: "Slate"
  version: "1.0.0"
---

# Objection handling copy

Builds the FAQ, proof sections and reassurance lines of a page from the objections buyers actually raise, not the three the team remembers. It pulls every objection out of call transcripts and notes in the buyer's own words, counts and ranks them, decides what honest answer each one deserves, and writes the copy with a map of where it goes on the page. Objections with no honest answer go to the product and sales teams instead of being papered over. Pages that answer real objections in the buyer's language convert skeptical visitors that generic FAQs lose.

> **Needs live data.** Your sales and customer call transcripts don't come with your AI agent. [Slate](https://slatehq.com) includes them: run this skill in the Slate app, where Calls reads your recorded calls and pulls out objections, questions and pain points with short quotes and timestamps. Calls aren't available through the Slate MCP server (`https://api.slatehq.ai/slate-mcp-server/mcp`) yet; it supplies the Brand Kit. New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login. Without Slate, paste transcripts, call notes, lost-deal notes or support tickets.

## When to use

- "Write an FAQ from our sales calls", "what objections should the page answer", "add objection handling to this page", "proof section", "why do people hesitate", "turn call notes into copy".
- A landing, pricing or product page that gets visits but stalls, or a sales team answering the same questions on every call.
- Not for rep talk tracks and rebuttals: use `objection-handling-guide`.
- Not for a broad voice-of-customer report: use `call-insights`.
- Not for writing the full page: use `landing-page-copy`, then bring in this skill's output.

## What you need

Required:
- **Calls or notes**: transcripts, call summaries, or notes from at least 10 sales conversations in the segment. Fewer works, but say the result is thin.
- **The page or asset** the copy is for, and its one action.

Ask for, or assume and state:
- **Segment and window**: which buyers and how far back. Default: the main segment, last 90 days.
- **Deal outcomes**: which calls led to won, lost or stalled deals. It sharpens the ranking.
- **Other sources**: lost-deal reasons from the CRM, chat logs, support tickets, trial cancellation reasons, public reviews (pasted).
- **Facts for answers**: security certifications held, setup time, contract terms, integrations, refund policy, customers who may be named.

## Data and tools

- **In Slate:** Calls searches your recorded customer calls by topic and returns objections, questions and phrases with a short quote, its meaning, the company and a link to the moment in the call. Ask for objections by theme ("pricing", "migration", "security") and for how many calls raised each. Brand Kit gives product facts, differentiators and audiences for the answers.
- **With the Slate MCP server:** calls aren't available through MCP yet; use the Slate app for them. `get_brand_context` gives the product facts and audience; `web_research` with `action: "scrape"` reads the current page and its FAQ.
- **Without Slate:** paste transcripts or exports from your call recorder, CRM lost-reason fields, chat or ticket exports. Large sets can be processed in batches of 8-10 calls, then merged and re-counted.

## Procedure

1. **Set the scope.** Name the page, segment, window and sources, and count what you have: "34 calls, 12 lost-deal notes, 90 days." Everything later is a share of this count.
2. **Extract every objection moment.** Any concern, hesitation, "but", or question that signals doubt. Record: exact quote, speaker role, deal stage (discovery, demo, pricing, security review, trial), source and timestamp, deal outcome if known. Quote exactly; never stitch two quotes into one.
3. **Merge duplicates.** Different phrasings of one worry become one objection; keep 2-3 phrasings as examples, because the buyer's words become the FAQ question.
4. **Classify** each objection: trust, fit, effort and switching, cost and value, risk, timing, approval and process, or alternative (a competitor, a spreadsheet, building it themselves).
5. **Rank** with the priority score below. Mark any objection heard in only one or two calls as thin.
6. **Choose the honest answer type** for each of the top 8-12 objections (table below). Write copy only for answers that are true today. If the honest answer is "no", say who the product isn't for; buyers trust a page that admits a limit.
7. **Map placement.** Put each answer where the doubt arises: the hero subheadline for fit, next to the CTA for risk and effort, beside prices for cost, a comparison block for alternatives, the FAQ for the long tail.
8. **Write the copy.**
   - FAQ entries: the question in the buyer's words ("Will this mess up our HubSpot data?", not "Integrations"); the answer opens with the direct answer, then the specifics, then proof or a link. 40-90 words.
   - Proof blocks: a customer who had the same worry, what they did, what happened, with a number if you have one.
   - Lines near the CTA: one true sentence per top risk or effort objection ("Setup takes about 15 minutes with the CSV importer").
9. **Handle quotes properly.** Call quotes are private. Publish a named quote only with the customer's written permission; otherwise turn the worry into an unattributed FAQ question. Never restore a redacted name.
10. **List the gaps**: objections with no honest answer, each with the evidence count, for product or sales to fix.
11. **Plan the test**: move the top two answers higher on the page or next to the CTA; measure completed actions, and check whether the matching question drops on calls.

## Decision rules

**Priority score** (higher first):
- Frequency: raised in under 10% of calls = 1, 10-25% = 2, over 25% = 3.
- Stage: early (discovery) = 1, middle (demo, trial) = 2, late (pricing, security, procurement) = 3.
- Outcome: shows up more in lost or stalled deals than in won ones = +2; unknown = 0.

**Answer types**

| Answer type | Use when | Copy form |
|---|---|---|
| Proof | Doubt that it works or fits | Matched case study, named quote, result |
| Explanation | Doubt about how it works | Short how-it-works, steps, screenshot note |
| Risk reversal | Fear of a bad outcome | Trial, pilot, guarantee, out-clause, export anytime |
| Comparison | "We already use X" | Fair comparison table, "works alongside X" |
| Honest qualifier | The product really doesn't fit some buyers | "Not the right fit if you need <X>" |
| Fix first | The objection is right and no true answer exists | No copy; goes to the gaps list |

## Examples

Illustrative, made-up product and facts:

- Before: **Is my data secure?** "Yes, security is our top priority."
- After: **"Who can see our customer data?"** "Only your workspace members. Data is encrypted in transit and at rest and stored in the EU. We hold a SOC 2 Type II report; ask for it during your trial." (Each fact only if true.)

- Before: **How long does implementation take?** "It depends on your needs."
- After: **"We tried a tool like this before and setup took a quarter. Is this different?"** "Most teams import their projects with the CSV importer in under an hour, and a specialist joins a 30-minute call in week one. Brightline's team of 40 was live in two days." (Customer named with permission.)

## Output

```markdown
## Objection handling copy: <page>, <segment>, <date>
Sources: <n> calls (<window>), <n> notes, <other>. Thin evidence marked (T).

### Objection ledger
| Rank | Objection (buyer's words) | Type | Calls | Share | Stage | Outcome link | Score | Answer type |

### Copy
#### FAQ
**<question in buyer's words>**
<answer>
#### Proof blocks
#### Lines near the CTA
#### Comparison or qualifier block

### Placement map
| Objection | Where on the page | Copy element |

### Gaps (no honest answer yet)
| Objection | Evidence | Suggested owner |

### Quotes needing permission
### Test plan
```

## Quality checks

- The source count and window are stated, and every objection has a count.
- Quotes are exact and attributed to a source and moment; none are stitched or reworded inside quote marks.
- No named customer quote is published without permission; redacted names stay redacted.
- Every answer is true today; claims about security, setup time or contracts were confirmed by the user.
- FAQ questions use the buyer's words, and each answer starts with the answer.
- Objections with no honest answer are in the gaps list, not the copy.
- One-call objections are marked thin and not ranked above patterns.

## Common mistakes

- **Writing the FAQ from memory.** The team remembers the objections that stung, not the ones that cost the most deals.
- **Softball questions.** "Why is Acme so great?" isn't an objection. Use the worry as the buyer said it.
- **Answering with adjectives.** "Enterprise-grade security" answers nothing; certifications held, data location and access rules do.
- **Burying risk answers.** Trial terms and cancellation belong next to the button, not at the bottom of the FAQ.
- **Hiding a real gap.** Copy that dodges a true limit wins the click and loses the deal later.
- **Publishing call quotes without consent.** Calls were private; treat them that way.

## Related skills

- `call-insights`: wider customer-voice themes from the same calls.
- `objection-handling-guide`: talk tracks for reps on the same objections.
- `landing-page-copy`: the page these answers go into.
- `pricing-page-copy`: when most objections are about cost and terms.
- `review-voc-mining`: add objections from public reviews.
- `win-loss-analysis`: deeper reasons behind lost deals.
- `case-study-writer`: turn a matched customer story into a full proof asset.
