---
name: message-testing-panel
description: "Screens candidate messages on a panel of AI buyer personas built from your ICP and real customer evidence, before you spend on real research: persona cards grounded in calls, reviews and interviews, each message shown to each persona on its own in a fixed neutral protocol (a five-second restatement, clarity, relevance, difference and believability with reasons, the first objection, confusing words), repeated runs, head-to-head comparisons in both orders, a control and a deliberately weak decoy to prove the panel can tell good from bad, and a verdict per message (drop, revise, or take to a real test) with the real test designed. Use when someone asks to test messages, compare headlines or taglines, pre-test positioning or a value proposition, run a synthetic or AI persona panel, or pick which message to take to a real test. AI personas are a cheap filter before real research, never a substitute for it."
license: MIT
compatibility: "Any AI agent; separate sessions or sub-agents per persona make the judgements more independent. Better with customer evidence (call quotes, reviews, interview notes) for the personas. In Slate, the Brand Kit supplies the ICP and audiences, Calls (app only) supplies buyer quotes, and Sheets runs each persona and message pair as its own row."
metadata:
  title: "Message testing panel"
  category: "Customer research and voice of customer"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows (Slate MCP); Brand Kit, Calls, Knowledge Base and Sheets in the Slate app"
  homepage: "https://slatehq.com/skills/message-testing-panel"
  author: "Slate"
  version: "1.0.0"
---

# Message testing panel

Screens candidate messages (headlines, taglines, value propositions, positioning statements, ad angles) on a panel of AI buyer personas built from your ICP and your customers' own words, so the weakest options are dropped before real buyers see anything. Each persona reads each message on its own, says back what it understood, rates it with reasons and names the objection it raises; a control message and a deliberately weak decoy check that the panel can tell good from bad. To be plain about what this is: AI personas cannot tell you what real buyers will think or do. They catch messages that are unclear, generic or that invite an obvious objection, quickly and cheaply, so that real research is spent on the two or three that deserve it. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your ICP and audiences.

## When to use

- "Test these headlines", "which tagline is clearest?", "pre-test our positioning", "run a persona panel on these messages", "a synthetic audience test", "which value proposition should we take to a real test?"
- Narrowing 5–15 candidates to 2–3 before a five-second test, a buyer panel, an ad test or a landing-page split; checking copy for jargon and predictable objections.
- Not as evidence for a final decision, a board slide or a claim that "buyers prefer X": that needs real buyers.
- Not for writing the messages: use `messaging-framework`, `headline-generator`, `value-proposition` or `positioning-statement`.
- Not for designing the live experiment itself: use `ab-test-designer`.

## What you need

Required:
- **The messages**: 3–15 candidates, and the surface where each will appear (homepage hero, ad, email subject, sales opener) with what surrounds it.
- **The target buyer**: the ICP segment or segments the messages are for.

Ask for, or assume and state:
- **Customer evidence** for the personas: call quotes, reviews, interview notes, win-loss notes. Without it the personas are thin and the run is mostly a clarity check: say so in the report.
- **The control**: the message in use today.
- **Competitors' messages**, to check whether yours could sit on their site.
- **The intended meaning** of each message in one sentence: what you want a reader to take away. Restatements are scored against it.

## Data and tools

- **In Slate:** Brand Kit gives the ICP, audiences with their pains, goals and objections, competitors and differentiators. Calls (app only) gives buyers' own words by topic (pains, objections, phrases) to ground each persona. Knowledge Base (app only) holds interview notes and research. Sheets runs the panel: one row per persona, message and run, with AI columns holding the protocol, so each judgement is made separately and the results can be counted.
- **With the Slate MCP server:** `get_brand_context` for the ICP, audiences and competitors (it previews only the first few audiences; ask for the rest if there are more). `web_research` with `action: "scrape"` reads competitors' homepages for their messages. `create_sheet` sets up the panel grid, `manage_sheet_columns` adds the protocol columns, `execute_sheet` runs them and `get_sheet_rows` reads the results. Calls aren't available through MCP: paste quotes.
- **Without Slate:** the user's ICP notes and customer quotes; a separate chat session or sub-agent per persona; a spreadsheet for the results.

## Procedure

1. **Frame the test.** The messages, the surface, the decision this feeds, and what passing looks like: for example, "a candidate that every core persona restates correctly and that beats the control on relevance".
2. **Build 3–6 persona cards from evidence** using `references/persona-panel.md`: role, context, the job, the trigger, pains, current alternative, objections, what they distrust, the proof they believe, their own phrases, and how they meet the message (scrolling on a phone, comparing tabs). Tag each line with its source; write "unknown" rather than inventing. Include one sceptic (the person who could veto, such as IT or finance) and one off-target persona the messages should not appeal to.
3. **Prepare the stimuli.** Show each message as the reader would see it, with the brand replaced by "<Product>" so the model's prior opinion of your brand doesn't leak in. Add the control, a decoy that is deliberately vague ("The all-in-one platform to grow your business"), and, if useful, one anonymised competitor message.
4. **Run the protocol** for every persona and message, each in a fresh context (a separate session, sub-agent or sheet row) that never sees the other messages. Ask for critique before scores: the restatement ("in one sentence, what does this company do and for whom?"), what they would expect to get, the first objection or question, confusing or off-putting words, and only then 1–5 ratings for clarity, relevance to their situation, difference from what they've seen, and believability, each with a reason. Run every pair three times and keep the median; when runs disagree, mark the result unstable.
5. **Compare head to head.** The top candidates against each other and the control, per persona, in both orders. A preference that flips with the order is a tie.
6. **Check the panel works.** The decoy should come last on clarity and difference for most personas, and the off-target persona should rate relevance low. If either fails, the panel isn't discriminating: add evidence to the personas and rerun, or skip straight to real research. Report the check either way.
7. **Score the restatements** against the intended meaning: correct, partly, or wrong. Restatements and objections are the most useful output; models rate generously, so weigh scores least.
8. **Give each message a verdict**: drop (two or more personas restate it wrongly, or the core persona finds it less relevant than the control), revise (the meaning lands but an objection or word keeps coming up; name the fix), or take to a real test (the best two or three).
9. **Design the real test** for the finalists: a five-second test or message panel with people from the target role, an ad test with equal budget per message, a landing-page split if traffic allows (use a sample-size calculator with your baseline rate), or sales using each opener on calls for two weeks. State the measure and the decision rule before it runs.
10. **Label everything simulated.** Persona answers are never quoted as customer quotes and never reported as what buyers think.

## Output

```markdown
## Message testing panel (simulated): <surface>, <date>
Panel: <n> AI personas built from <evidence>; <n> runs per pair. Panel check: decoy <passed / failed>, off-target <passed / failed>.
This panel screens messages; it does not measure buyer preference. Finalists go to a real test.

### Results
| Message | Restated correctly (of persona-runs) | Clarity | Relevance (core persona) | Difference | Believability | Top objection | Confusing words | Stable? | Verdict |

### Head to head (both orders)
| Pair | Persona | Preference | Held when order flipped? |

### Revisions
| Message | Problem seen | Suggested fix |

### Real test plan
| Finalist | Test | Audience | Measure | Decision rule |

### Limits
Persona evidence (thin or strong), what the panel cannot judge, model used.
```

## Quality checks

- Every persona line has a source or says "unknown".
- Each judgement was made in isolation, repeated, and head-to-head pairs were run in both orders.
- The decoy and off-target checks are reported, and a failed check stops the verdicts.
- The report is labelled simulated; no persona answer appears as a customer quote or as buyer preference.
- Brand names were hidden from the personas.
- Finalists have a real test with a measure and a decision rule.

## Common mistakes

- **Reporting the panel as research.** "Buyers preferred B" is false when no buyer saw it. Say "the simulated panel ranked B first; a real test is planned".
- **Personas from imagination.** A persona without customer evidence repeats the model's stereotypes. Ground every line or mark it unknown.
- **Showing all the messages at once.** Each one is judged against the others, and position changes the result. One message per context.
- **Trusting the scores.** Models are agreeable, favour longer and smoother copy, and like familiar buzzwords. Restatements and objections tell you more.
- **Leaving the brand name in.** The model's existing view of your company colours every answer.
- **Stopping here.** The panel's job ends at a shortlist. Skipping the real test turns a filter into a guess.

## Related skills

- `messaging-framework`: write the core message and pillars to be screened.
- `headline-generator`: produce headline candidates for the panel.
- `value-proposition`: build the statements worth testing.
- `ab-test-designer`: plan the live test for the finalists.
- `icp-and-personas`: build evidence-based personas first.
- `call-insights`: collect the buyer quotes that ground the personas.
