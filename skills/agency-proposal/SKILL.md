---
name: agency-proposal
description: "Turns a discovery call into an agency proposal the buyer can say yes to: their situation and goals in their own words, the approach in phases, two or three scoped options with deliverables, timeline, team and price, the pricing model for each with its trade-offs, the assumptions the price rests on, what's out of scope, proof that matches the problem, and one clear next step, without guaranteed rankings or invented results. Use when someone asks to write a proposal, turn discovery call notes into a proposal, a pitch document for a prospect, pricing options for a retainer or project, or a response to a request for proposal."
license: MIT
compatibility: "Any AI agent. Needs the discovery call notes or transcript and the agency's services and rates. Web search or a page reader helps to check the prospect's site."
metadata:
  title: "Agency proposal"
  category: "Agency operations"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, competitor_research, create_artifact (Slate MCP); Calls, Web research, Semrush and Ahrefs and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/agency-proposal"
  author: "Slate"
  version: "1.0.0"
---

# Agency proposal

Writes the proposal that follows a good discovery call: it opens with the prospect's problem as they described it, shows how the agency would solve it in phases, and offers two or three options that differ by scope, each with deliverables, timeline, price and the assumptions behind the price. Generic proposal prompts open with the agency's history, promise outcomes nobody controls ("page one in 90 days") and price one bundle. This skill quotes the buyer back to themselves, commits to work and leading indicators rather than guarantees, shows what each option leaves out, and ends with a dated next step.

## When to use

- "Write a proposal for <prospect>", "turn this discovery call into a proposal", "pricing options for this retainer", "pitch document", "proposal for SEO and AI visibility work".
- After a discovery call where need, budget range, decision maker and timing were at least partly covered.
- For a formal request for proposal: follow the buyer's required format and use this method for the content.
- Not for the contractual statement of work after a yes: use `sow-and-scoping`.
- Not for the free audit that opens the conversation: use `prospect-audit`.
- Not for pricing a product: use `pricing-strategy`.

## What you need

Required:
- **Discovery notes or the transcript**: the more of the prospect's own words, the better.
- **The agency's services and rates**: a rate card, day rate or the usual price of each service.
- **Who decides and by when**, if it came up.

Ask for, or assume and state:
- **Budget signal**: a range, a current spend, or nothing. Without one, price the options anyway and say which budget each suits.
- **The prospect's site and competitors**, and any audit already done.
- **Case studies** the agency may share, with the client's permission.
- **Format**: a written document (default, 4–8 pages) or a short deck.
- **Validity**: default 30 days.

## Data and tools

- **In Slate:** if the agency records its own sales calls into its own workspace, Calls finds the discovery call's pains, questions and objections with short, redacted quotes linked to the moment. Web research reads the prospect's site and Google results; Semrush and Ahrefs give a first view of the prospect's search footprint; a `prospect-audit` adds live AI answers. Artifacts keeps the proposal. Keep prospect material in the agency's own workspace, never in a client's.
- **With the Slate MCP server:** `web_research` with `action: "scrape"` for the prospect's homepage, pricing and product pages and `action: "google_search"` for their category; `competitor_research` with `view: "overview"` for the prospect's and competitors' authority and estimated traffic; `create_artifact` to save the draft. Calls aren't available through MCP: paste the notes or transcript.
- **Without Slate:** paste the notes or transcript, and use the agent's web search or page reader for the site.

## Procedure

1. **Extract the discovery facts.** From the notes, write down, each marked "said" (with the quote) or "inferred":
   - the problem, in their words;
   - why now: the trigger (a traffic drop, a launch, a board target, AI answers naming a competitor);
   - the goal and how they'd measure it;
   - constraints: budget, timeline, team, tools, approvals;
   - the decision: who signs, who else weighs in, the date, the criteria;
   - what they've tried and why it didn't work;
   - objections or worries raised.
   If budget, decision maker and timing are all unknown, stop and draft three short follow-up questions instead: a proposal now would be a guess.
2. **Check the fit.** Map each need to a service the agency sells. Needs outside its services are named and either excluded or handed to a partner. A proposal that stretches to cover everything gets delivered badly.
3. **Set outcomes and measures.** Two to four outcomes, each with the metric the buyer would use and a baseline if known. Commit to work and leading indicators the agency controls (deliverables shipped, pages fixed, prompts tracked). Outcomes outside its control (rankings, AI mentions, revenue) are targets with stated assumptions, never guarantees.
4. **Lay out the approach in phases.** For example: diagnose (weeks 1–4), build (months 2–3), grow (month 4 onward). Each phase says what happens and what the buyer sees at the end of it.
5. **Build two or three options.** Focused, recommended, expanded. They differ by scope (channels, volume, speed), not by quality. Each option lists deliverables with quantities and cadence, the team, the timeline, the price and the pricing model, and what it doesn't include. The recommended option fits the stated goal and budget; say why in two sentences.
6. **Price from effort.** For each option: hours per deliverable times the blended rate, plus 10–20% for account management and reporting, plus a contingency for unknowns. Compare with the budget signal. If the recommended option is above budget, keep it and show what the focused option drops; don't cut the price and keep the scope. Choose the model per the decision rules below.
7. **List assumptions and exclusions.** Assumptions: approvals within five working days, access by a set date, subject-matter experts available, revision rounds per deliverable. Exclusions: ad spend, tool licences, development beyond a set limit, translation, photography, anything the buyer mentioned that the options don't cover.
8. **Add proof that matches.** One or two case studies close to the buyer's industry or problem, real and approved, with the result and its date. If none fit, show the method and the team instead. Never write a result the agency can't show; mark placeholders clearly.
9. **Name risks and the buyer's part.** What could slow results (a site migration, slow approvals, a small budget for content) and what the buyer must do.
10. **Close with the next step.** The decision date, what happens on a yes (statement of work within N days, kickoff within N days), and when the proposal expires.
11. **Write it.** Their problem first, the agency's credentials last. Plain language, short sections, one table per option.

## Decision rules

| Model | Works when | Trade-offs |
|---|---|---|
| Monthly retainer | Ongoing work with results that build over months (SEO, AI visibility, content) | Predictable for both sides; scope creep unless deliverables and hours are named; set a minimum term (often 3–6 months) because results lag |
| Fixed-price project | A defined output (audit, migration, site build) | Clear for the buyer; the agency carries the estimating risk, so define acceptance and change requests tightly |
| Hourly or day rate | Unclear or advisory work | Low risk for the agency; hard for the buyer to budget; cap it or convert it to a project once scope is clear |
| Performance or hybrid | Clean attribution, an agreed baseline and a buyer who controls the conversion path | Aligns incentives; needs a base fee to cover costs, a cap, an exact metric definition and a dispute rule; avoid for rankings or AI mentions alone |

For the full scoping and pricing detail behind each model, see `sow-and-scoping`.

## Output

```markdown
# Proposal: <what> for <prospect>
Prepared for <name, role> by <agency>, <date>. Valid until <date>.

## What you told us
3-5 bullets in their words: problem, trigger, goal, constraints.

## What success looks like
| Outcome | Measure | Baseline | Target and assumptions |

## How we'd approach it
Phases, with what you see at the end of each.

## Options
### Option A: <name>
| Deliverable | Quantity | Cadence |
Team. Timeline. Price and model. Not included.
(Options B, C the same way. Recommended: <option> because <reason>.)

## Assumptions and exclusions
## Proof
## Risks and what we need from you
## Next steps
```

## Quality checks

- The opening section uses the prospect's own words, and each "said" item matches the notes.
- No guaranteed rankings, AI mentions, traffic or revenue; targets carry their assumptions.
- Every option lists deliverables with quantities, a price, a model and exclusions.
- Prices trace back to an effort estimate, and the effective hourly rate is at or above the agency's floor.
- Every case study or number is real and cleared for use; placeholders are marked.
- The next step has a date and the proposal has an expiry.

## Common mistakes

- **Agency first.** Three pages of history before the buyer's problem. Lead with what they said.
- **One take-it-or-leave-it price.** Options let the buyer choose scope instead of negotiating the price down.
- **Guarantees.** "Page one in 90 days" or "cited by ChatGPT" can't be promised. Commit to work and leading indicators.
- **Discounting the price, not the scope.** It sets the anchor for every renewal and squeezes delivery.
- **Vague deliverables.** "Content support" invites scope creep; "four 1,500-word articles a month" doesn't.
- **Invented proof.** A made-up statistic or borrowed case study ends the deal when it's checked.

## Related skills

- `prospect-audit`: evidence to open the conversation and anchor the proposal.
- `sow-and-scoping`: the statement of work once the buyer says yes.
- `client-onboarding`: the first two weeks after signature.
- `roi-calculator`: when the buyer needs a business case.
- `case-study-writer`: build the proof this proposal needs.
