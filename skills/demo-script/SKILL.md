---
name: demo-script
description: "Writes a discovery-led demo script for one buyer or one persona: a recap of what discovery found, two or three workflows each tied to a stated pain, a proof point per workflow, a differentiator moment, questions built into every scene, a plan for each person in the room, and a close with a dated next step. Each scene has timing, talk track, screen actions and the question to ask. Use when someone asks for a demo script, demo flow, demo talk track, how to structure a product demo, a technical deep-dive or executive demo, or wants to stop demos turning into feature tours."
license: MIT
compatibility: "Any AI agent. Discovery notes or a call transcript make the script specific to one buyer; without them the skill writes a persona template with a short discovery block built in. Approved customer results make the proof points real."
metadata:
  title: "Demo script"
  category: "Sales enablement, ABM and outbound"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_artifact, share_artifact (Slate MCP); Brand Kit, Calls, HubSpot sync, Knowledge Base and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/demo-script"
  author: "Slate"
  version: "1.0.0"
---

# Demo script

Writes the script for a demo that follows discovery instead of ignoring it: open by playing back what the buyer said, show two or three workflows that each solve a pain they named, prove each one with a result from a customer like them, and close on a specific next step with a date. Every scene has timing, the words to say, what to click, and a question that hands the conversation back to the buyer. A generic prompt produces a tour of the product's menus; this skill cuts every feature that doesn't map to a stated pain and keeps at least a quarter of the time for the buyer to talk. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write a demo script for <account>", "demo flow for <persona>", "demo talk track", "how should we structure our demo", "technical deep-dive script", "executive demo", "our demos are feature tours".
- After a discovery call, before the first demo with a named buyer.
- When building the team's standard demo per persona or use case.
- Not for the discovery call itself or research before it: use `account-research-brief`.
- Not for answers to objections in general: use `objection-handling-guide`; for one competitor, `battlecard-builder`.
- Not for the email after the demo: use `post-call-follow-up`.
- Not for the numbers behind the business case: use `roi-calculator`.

## What you need

Required:
- **What you sell**: the product, who it's for and the three to five workflows it does best. From Brand Kit or the user.
- **The demo type and length**: first demo after discovery (30–45 minutes, the default), technical deep-dive (45–60), or executive overview (20). Timings per type are in `references/script-template.md`.

Strongly recommended:
- **Discovery for this buyer**: notes, a transcript or recorded call quotes covering their current process, pains in their words, what each pain costs them, who is affected, and how they will decide. Without discovery, write a persona template and open with the five-minute discovery block in the reference; say so at the top.
- **Proof you're allowed to use**: named customer results with the metric, the period and where it was published or approved. Without approved proof, the script uses a live moment on the buyer's own data or a "customers usually ask…" question, never an invented number.

Optional:
- Attendees with roles, the competitor or status quo in play, the demo environment (what can be shown live, sample data, what is unfinished), and anything the buyer asked to see.

## Data and tools

- **In Slate:** Brand Kit gives products with their features, differentiators and pricing, the ICP, audiences with their roles, pains and objections (the base for a persona template), competitors and voice; it holds no case studies or customer results. Calls (app only) finds the discovery call and returns the buyer's pain points, questions and objections as short quotes, each linked to the moment it was said; across many calls it shows which pains come up most for a persona, for a template script. HubSpot sync (app only) gives the deal stage, the contacts and the company. Knowledge Base (app only) holds case studies, decks and approved customer results. Artifacts keep the script so the team works from one version.
- **With the Slate MCP server:** `get_brand_context` for the product, audiences and competitors; `create_artifact` and `share_artifact` to save and share the script. Calls, HubSpot and the Knowledge Base aren't available through MCP: paste discovery notes and case studies.
- **Without Slate:** paste the product description, discovery notes or transcript, attendee list and approved case studies. Everything in the procedure works from pasted text.

## Procedure

1. **Set the goal of the call.** Write one line: what the buyer must believe by the end, and the next step you want (technical session, trial, proposal, meeting with the economic buyer). A demo without a target next step drifts.
2. **Extract the pains.** From discovery, list each pain in the buyer's words, what it costs them (only numbers they gave), who owns it and whether that person attends. Rank: stated priority first, then cost, then owner present. Keep the top three. If discovery is thin, mark the gaps as questions for the opening.
3. **Map each pain to one workflow.** One workflow per pain, at most three in a 30–45 minute demo (roughly eight to ten minutes each). For each, write: the pain as they said it, how they handle it today, the workflow to show, the outcome in their terms, the proof, and the question to ask. Any feature that maps to no pain goes to a "parking lot" list, shown only if asked.
4. **Pick the differentiator moment.** One thing the buyer's alternative (status quo, spreadsheet, named competitor) can't do, tied to one of the three pains, and shown live. If you can't show it, it isn't the differentiator.
5. **Attach proof to each workflow.** Choose the closest match on industry, size and use case. State the result with its metric, period and source. Rank proof: the buyer's own data in the demo, then an approved named customer result, then an anonymised result you can source, then a question ("how much time does that take your team today?"). Never round up, combine two customers into one, or use a result without a source.
6. **Build in questions.** No more than three to four minutes of talking without a question. Use three kinds: confirm the pain ("is this still the biggest one?"), compare to today ("how does your team do this now?"), and picture use ("who would run this every week?"). Mark where the buyer could take the mouse.
7. **Plan for the room.** List each attendee, what they care about, and the moment or question aimed at them. Technical people get a slot for security, data and integrations; the economic buyer gets outcome and the cost of waiting; users get the daily workflow.
8. **Write the opening and the close.** Opening: agenda, the discovery playback in three bullets, "has anything changed?", permission to reorder. Close: replay value against the three pains, propose the specific next step with a date and who else should join, and agree what each side does before then.
9. **Prepare the detours.** The five questions or objections most likely to come up, each with a two-sentence answer and where to show it. A "don't show" list: unfinished features, roadmap promises, screens that break, anything sales can't commit to.
10. **Time it.** Add up the scenes. Buyer talk time must be at least 25% of the call. If the plan runs long, cut a workflow, never the close.

Use the scene format and timing tables in `references/script-template.md`.

## Output

One document, 800–1,500 words, readable in five minutes before the call.

```markdown
## Demo script: <account or persona>, <demo type>, <length> min
Goal: <what they must believe>. Target next step: <step> by <date>.
Built from: <discovery source and date, or "persona template: no discovery">.

### Room
| Attendee | Role | Cares about | Their moment |

### Pains to solve (from discovery)
| # | Pain, in their words | Cost they gave | Owner | Workflow |

### Run of show
| Time | Scene | Purpose | Question |

### Scenes
#### <Scene name> (<minutes>)
- Say: <talk track, 2–4 sentences>
- Show: <screen actions in order>
- Ask: <question>
- Proof: <result, metric, period, source>

### Close
Value recap against the three pains, the proposed next step and date, who else joins.

### Detours
| Likely question or objection | Short answer | Where to show it |

### Don't show
- <feature or claim, and why>
```

## Quality checks

- Every workflow maps to a pain the buyer stated, quoted or paraphrased from a named source.
- Every number in the script is either the buyer's own or a customer result with a source; nothing is estimated.
- The differentiator is shown, not claimed, and is tied to one of the pains.
- There is a question at least every four minutes and buyer talk time is 25% or more.
- Each attendee has at least one moment or question aimed at them.
- The close names one next step with a date, not "let us know".
- Nothing on the "don't show" list appears in a scene, and no roadmap item is presented as available.

## Common mistakes

- **The feature tour.** Showing every menu because it exists. Show three workflows the buyer asked for and park the rest.
- **Skipping the recap.** Starting the demo without playing back discovery tells the buyer you weren't listening. Open with their words.
- **Proof that doesn't match.** An enterprise logo shown to a 20-person team, or a result with no source. Match on size, industry and use case, or ask a question instead.
- **One script for five people.** The engineer and the budget owner care about different things. Plan a moment for each.
- **Monologues.** Ten minutes of clicking without a question. Build questions into the script, not into the last five minutes.
- **Ending on "any questions?"** Close with a proposed step, a date and the people who need to join.
- **Demoing the roadmap.** Promising what isn't built creates a commitment sales can't keep. Put it on the "don't show" list.

## Related skills

- `account-research-brief`: research the account before discovery.
- `objection-handling-guide`: answers to the objections that come up in demos.
- `battlecard-builder`: when a named competitor is in the deal.
- `roi-calculator`: the business case the executive overview points to.
- `post-call-follow-up`: the recap email after the demo.
- `call-insights`: the most common pains per persona, for a template script.
- `sales-one-pager`: the leave-behind that matches the demo.
