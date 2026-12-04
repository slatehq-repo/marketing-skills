---
name: sales-one-pager
description: "Writes a one-page sales leave-behind for one persona and one use case: a headline with the outcome that persona cares about, the problem in buyers' own words, how it works in three steps, three outcomes each backed by proof, what it takes to get started, and one next step with a named contact, in 250–400 words plus a layout brief. Variants for a first meeting, after a call, for a champion to forward to their boss, and for events. Every claim can be checked and every customer name is cleared for use. Use when someone asks for a one-pager, a leave-behind, a sales sheet, a product sheet for a persona, something a champion can forward internally, or a handout for an event."
license: MIT
compatibility: "Any AI agent. Positioning, the persona and two or three proof points are enough to start; web fetch helps to check claims against your own site. Call notes or transcripts make the problem section sharper."
metadata:
  title: "Sales one-pager"
  category: "Sales enablement, ABM and outbound"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact, share_artifact (Slate MCP); Brand Kit, Calls, Knowledge Base, Web research and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/sales-one-pager"
  author: "Slate"
  version: "1.0.0"
---

# Sales one-pager

A single page a buyer can scan in 30 seconds and forward without editing: who it's for, the problem in their words, how the product solves it, three outcomes with proof, what it takes to start and who to call. One persona and one use case per page, because a sheet written for everyone convinces no one. Every number traces to a source and every customer named has agreed, since reps hand these to buyers who check. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Make a one-pager for CFOs", "leave-behind for this meeting", "sales sheet for the onboarding use case", "something my champion can send to her boss", "handout for our booth".
- After a messaging change, a launch, a new persona or segment, or when reps keep rewriting the old sheet before sending it.
- Not for the full message house behind it: use `messaging-framework`.
- Not for a sheet about one competitor: use `battlecard-builder`.
- Not for a full customer story: use `case-study-writer`.
- Not for the recap email after a call: use `post-call-follow-up`.

## What you need

Required:
- **Persona**: role and seniority ("VP Finance at 200–2,000 person companies").
- **Use case**: the one job this page is about.
- **Variant**: first meeting (default), after a call, champion, or event (step 1).
- **Proof**: two or three results you may cite, each with customer, number, period and permission status, or a quote with the person's name, title and permission. If none exist, the page says what customers do with the product, not what they achieved.

Ask for, or assume and state:
- **Next step and contact**: the one action, and a named person with an email or booking link. Never a generic inbox.
- **What it takes**: setup time, integrations, who is involved, security or compliance facts, pricing model if public.
- **For "after a call"**: the call notes, so the recap uses only what the buyer actually said.
- **Brand assets**: logo, colours, fonts, one product screenshot.

## Data and tools

- **In Slate:** Brand Kit gives products (features, differentiators, pricing), audiences (roles, pains, goals, objections) and calls to action; it holds no proof points, so ask for them. Calls (app only) give the persona's problems and questions in their own words, with quotes. Knowledge Base (app only) holds case studies, decks and security documents to pull proof and "what it takes" facts from. Web research checks your own pricing, integrations and security pages so the sheet matches the site. Artifacts keep the one-pager and share a link with the team.
- **With the Slate MCP server:** `get_brand_context` for products, audiences and calls to action; `web_research` with `action: "scrape"` for your own pricing, integration and security pages; `create_artifact` and `share_artifact` to keep and share it. Calls and the Knowledge Base aren't available through MCP: paste call notes and case studies.
- **Without Slate:** paste the positioning (or a `product-marketing-context` file), proof points and call notes; the agent's web fetch reads your own pages.

## Procedure

1. **Pick the variant from the moment.**

   | Variant | When it's read | What changes |
   |---|---|---|
   | First meeting | Before or just after a first call | The standard page below |
   | After a call | The day after a discovery call or demo | Opens with "What you told us": their goals and problems, only as stated |
   | Champion | Forwarded to a boss, finance or IT | Adds "why now", the cost of waiting in their numbers if they gave them, and answers to the questions those readers ask |
   | Event | Picked up at a booth, read in 10 seconds | 150 words at most, one outcome, one link to a page (no form wall) |

2. **Pin the persona and use case.** If asked for "a one-pager for everyone", list the persona × use case pairs, write the most requested one first, and offer the others as copies.
3. **Collect the buyer's words.** The persona's top three problems for this use case, phrased as buyers say them: from call quotes, then Brand Kit pains, then reviews. Note the three questions or objections this persona raises at this stage; the "what it takes" block answers them.
4. **Clear the proof.** List each proof point with its source and whether you may name the customer. Drop anything uncleared or unsourced. Prefer one strong number to five weak ones. Certifications (SOC 2, ISO 27001) only if current; check the date.
5. **Write the blocks, within budget.**
   - **Headline**, 10 words at most: the outcome for this persona, without category jargon.
   - **Subhead**, 20 words at most: who it's for and what it replaces.
   - **The problem**: three bullets of 15 words or fewer, in the buyer's words.
   - **How it works**: three steps of 15 words or fewer.
   - **What changes**: three outcomes, each with its proof (number with customer and period, or a named quote).
   - **Proof block**: one short customer story in two or three sentences, or one quote.
   - **What it takes**: setup time, integrations, who's involved, security facts, pricing model if public.
   - **Next step**: one action, a named person, and what happens in that step ("a 20-minute call where we run your data through it").
   Total 250–400 words; event variant 150 at most.
6. **Add the variant's extras.** After a call: "What you told us" with two or three points from the notes, checked against them. Champion: a three-line summary they can paste into an email, and two or three questions their finance, IT or security team will ask, with answers.
7. **Write the layout brief.** One side of A4 or US Letter. Reading order: headline, outcomes, proof, next step. Logo top left, contact at the bottom. Two columns at most, body text at least 10 pt, one visual (a product screenshot or a simple diagram, no stock photos), brand colours, enough contrast to print in grey. Export as a tagged PDF with alt text; file name `<company>-<persona>-<use-case>-<yyyy-mm>.pdf`.
8. **Test it.** Ten seconds in front of someone outside the team: can they say who it's for and what they get? Then ask a rep whether they'd send it unedited. Fix what either one trips on.
9. **Date it.** Put the owner and the date in the footer and set a review six months out, or sooner after a pricing or product change.

## Output

```markdown
# <Headline: outcome for persona, ≤10 words>
<Subhead: who it's for, what it replaces>

**The problem**
- <buyer's words>
- <…>
- <…>

**How it works**
1. <step> 2. <step> 3. <step>

**What changes**
- <outcome>: <proof, customer, period>
- <…>
- <…>

> "<quote>" (<name>, <title>, <company>)

**What it takes**
<setup time · integrations · who's involved · security · pricing model>

**Next step:** <action>. <Name>, <role>, <email or booking link>

<Owner · date · review by>

---
Layout brief: <format, reading order, visual, colours, file name>
Sources: <each proof point: source, date, permission>
```

## Quality checks

- One persona, one use case, one next step.
- 250–400 words (event: 150 at most); fits one side when laid out.
- Every number has a source, a date and, for named customers, permission.
- The problem bullets use buyer language, not product language.
- Pricing, integrations and security facts match your own site on the day.
- The next step names a person, not a generic inbox.
- No claims about competitors; that belongs on a battlecard.
- Owner, date and review date are on the page.

## Common mistakes

- **One sheet for every buyer.** A CFO and a team lead care about different outcomes; write two pages.
- **A feature list.** Readers want what changes for them; features go in "how it works", three at most.
- **Unprovable superlatives.** "Leading", "best-in-class" and "#1" cost trust and prove nothing. Use a number with a source.
- **Two pages squeezed onto one.** Tiny text means it wasn't edited. Cut blocks instead.
- **Stale facts.** An old price or a retired integration on a sheet reps still send.
- **A champion page without answers for the boss.** The champion needs the replies to "what does it cost?" and "is it secure?" in hand.
- **Customer names used without asking.** Get permission in writing before a logo or name goes on the page.

## Related skills

- `messaging-framework`: the messages each persona's page draws from.
- `value-proposition`: when the headline won't come, the value isn't clear yet.
- `case-study-writer`: turn the proof block into a full story.
- `objection-handling-guide`: answers for the "what it takes" block.
- `roi-calculator`: numbers for the champion variant.
- `demo-script`: the meeting the one-pager follows.
- `battlecard-builder`: the internal sheet about a competitor.
