---
name: landing-page-copy
description: "Writes conversion copy for a page with one goal (sign-up, demo, purchase, download): hero, early proof, problem, outcomes, deep proof, objection handling and the final call to action, ready to paste, plus alternate headlines and CTAs to test. Use when someone asks for landing page copy, a sales page, hero copy, a headline and subheadline, a demo or opt-in page, a campaign page for ads, or a section-by-section rewrite of a page that converts poorly."
license: MIT
compatibility: "Any AI agent. Web fetch helps to read the current page and competitor pages; without it, the user pastes the copy."
metadata:
  title: "Landing page copy"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, screenshot_page (Slate MCP); Brand Kit, Web research and Screenshot in the Slate app"
  homepage: "https://slatehq.com/skills/landing-page-copy"
  author: "Slate"
  version: "1.0.0"
---

# Landing page copy

Writes the full copy for a page that exists to get one action: hero, early proof, problem, outcomes, deep proof, objection handling and the closing ask, every line ready to paste. It starts from the visitor's own words and the objections that stop them, drafts several heroes and keeps the one that passes a five-question test, and checks that every real objection is answered before the button. A generic prompt returns a stack of adjectives; this returns a page a skeptical buyer can say yes to. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your voice, audience and positioning.

## When to use

- "Write a landing page for …", "sales page copy", "hero copy", "headline and subheadline", "demo page", "opt-in page", "a page for our ad campaign", "this page converts poorly, rewrite it", "review my landing page copy".
- A new page for one offer, or a section-by-section rewrite of an existing one.
- Not for a homepage, which serves several audiences: use `homepage-rewrite`.
- Not for a conversion audit of layout, forms and speed: use `page-cro-audit`.
- Not for a pricing page: use `pricing-page-copy`.
- Not for building the page in HTML or a CMS: use `landing-page-builder` once the copy is approved.

## What you need

Required:
- **The offer**: what the visitor gets and what it costs them (price, trial length, time, data they hand over).
- **The one action** the page drives. One page, one action.
- **The audience**: one segment, described by role or situation.

Ask for, or assume and state:
- **Customer language**: reviews, call notes, support tickets, survey answers. The strongest lines come from these. If there are none, use public reviews or forum threads in the category and label them proxy.
- **Proof that exists**: named customers, results with numbers, logos you may show, ratings, certifications. Never invent any.
- **Traffic source and awareness**: ad, search, email, partner; what visitors already know. Default: cold paid traffic that knows the problem but not the product.
- **The current page** (URL or text) for a rewrite.
- **Voice**: a brand guide, or 2-3 pages whose tone to match.

## Data and tools

- **In Slate:** Brand Kit gives product facts, audience, voice, CTAs and competitors, so don't ask for what it holds. Web research reads the current page and competitor pages; Screenshot shows the first screen the way visitors see it.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` for the current page and 2-3 competitor pages, and `action: "google_search"` to find category pages and public reviews; `screenshot_page` with `screenshot_type: "aboveTheFold"` to check the hero.
- **Without Slate:** the agent's web fetch and search, or the user pastes the page copy, brand guidelines and customer quotes. If a page can't be read, ask for the text rather than guessing it.

## Procedure

1. **Lock the brief.** Write five lines: offer, one action, audience, traffic source and awareness, proof available. Confirm anything you inferred in one message. If the user wants two actions, push back once, then make the second a low-emphasis link.
2. **Collect the visitor's words.** Pull exact phrases for the pain, the outcome they want and the hesitation. Mark anything taken from reviews of other products as proxy.
3. **Set length and lead from awareness and risk.** A free sign-up for visitors who already want the category needs a short page: hero, proof, three outcomes, CTA. A paid, risky or unfamiliar purchase needs all seven sections and more proof. Match the hero to the traffic source: the ad's promise appears in the headline in the same words.
4. **For a rewrite, map before writing.** Put the current copy into the seven sections in `references/page-structure.md`, quote each block verbatim, and mark it keep, fix or missing. Lines that already work stay.
5. **Scan the category.** Read 2-3 competitor or category pages and list the claims everyone makes ("easy", "all-in-one", "save time"). Your copy must say something they can't, or say the same thing with proof they lack.
6. **Draft 6-10 heroes** across different formulas from `references/page-structure.md`. Score each with the five-question test below. Keep the winner and two runners-up from different angles for testing. Give the subheadline one job: the mechanism, an audience qualifier, or proof.
7. **Write the other six sections in order**: early proof, problem, outcomes, deep proof, objections, final CTA. Turn every feature into the change it makes for the reader. Where proof is missing, write a marked slot: `[PROOF NEEDED: result from a <role> at a <segment> company, with a number and timeframe]`.
8. **Pressure-test objections.** Walk `references/objection-library.md` for this audience, pick the 5-8 that apply, and confirm each is answered before the final CTA: in copy, proof, guarantee, comparison or FAQ. An unanswered objection caps conversion whatever the headline says.
9. **Edit for friction.** Cut words that don't earn their place. Check the rhyme: the hero promises X and the button collects X. Run the failure patterns in the objection reference. Read top to bottom as the visitor: is the next step obvious?
10. **Write the test plan.** What to test first (usually the hero angle), against which alternative, on which metric (completed action, not clicks), and what result would change the page.

## Decision rules

**Five-question hero test.** Score 0-2 on each; ship only heroes scoring 8 or more.

| Question | 0 | 1 | 2 |
|---|---|---|---|
| Does the reader recognise their situation or goal? | Generic | Category only | Their words, their situation |
| Is it different from the competitor pages you read? | Interchangeable | Partly | Only this product could say it |
| Can the page below deliver it? | Unsupported | Partly | Proof on the page |
| Does it sound like the brand? | Template voice | Close | Their voice |
| Does it matter to the visitor today? | Abstract | Someday | Concrete and current |

**Length.** Starting points, not rules: low risk and warm traffic, 300-600 words; paid, risky or cold traffic, 900-1,800 words. Length follows the number of real objections, not a template.

## Examples

Made-up product, illustrative copy: a tool that chases overdue invoices for small agencies.

| | Before | After |
|---|---|---|
| Headline | The all-in-one platform for modern finance teams | Get paid on overdue invoices without writing the awkward email |
| Subheadline | Powerful automation that streamlines your workflow | Polite reminders go out from your own inbox on the schedule you set, and stop the moment the client pays |
| CTA | Get started | Start my 14-day trial |
| Under the button | (nothing) | No card needed. Connects to Xero and QuickBooks. (Only if true.) |

Why it's better: the headline names the job and the pain in the reader's words; the subheadline gives a mechanism you can picture; the button collects exactly what the hero promises; the line under it answers the first worry.

## Output

A copy document, section by section, ready to paste or hand to design.

```markdown
## Landing page copy: <offer>, for <audience>
Action: <the one action>. Traffic: <source>. Voice: <reference>.

### Hero
Headline: ...
Subheadline: ...
CTA button: ...   Under the button: ...
Visual note for design: ...

### Early proof
### Problem
### Outcomes (3-5: headline + one sentence each)
### Deep proof
### Objections handled (FAQ, comparison, guarantee)
### Final CTA

### For testing
| Element | Control | Variant | Angle | Metric |

### Gaps
- [PROOF NEEDED: ...]
- Objections with no honest answer yet: ...
```

For a rewrite, add a before/after table per section with a one-line reason for each change, and list the lines kept unchanged.

## Quality checks

- One primary action; every CTA on the page points to it.
- The hero passed the five-question test with 8 or more, and the button rhymes with the headline.
- Every feature is written as an outcome; no line could sit unchanged on a competitor's page.
- Every number, name, logo and quote came from the user, the Brand Kit or a source you read. Missing proof is a marked slot, never an invention.
- The 5-8 flagged objections are each answered above the final CTA.
- Urgency, guarantees and "no card needed" lines appear only when true.
- Proxy customer language is labelled as proxy in your notes.
- The copy reads in the brand's voice, without buzzwords like "powerful", "innovative" or "next-generation".

## Common mistakes

- **A hero that explains instead of sells.** "Acme is an AI platform for X" describes; "Get X without Y" sells. Explanation goes in the solution section.
- **Writing for everyone.** "For teams of every size" converts no one. Pick the segment the traffic is.
- **Feature lists without outcomes.** Readers buy the change in their week, not the spec.
- **Weak proof high up.** "Great product!" is worse than nothing; one named result with a number beats ten logos nobody recognises.
- **Competing CTAs.** Demo, trial, newsletter and "contact us" side by side split the decision.
- **Inventing proof to fill the template.** A marked empty slot ships; an invented quote never does.
- **Fake urgency.** Countdown timers that reset cost more trust than they win clicks; see `marketing-psychology`.

## Related skills

- `headline-generator`: more hero options, scored, when the headline is the open question.
- `cta-optimizer`: button and friction-line copy for every placement on the page.
- `objection-handling-copy`: FAQ and proof sections built from real call transcripts.
- `value-proposition`: when you can't yet say what the offer is worth in one sentence.
- `offer-design`: when the offer itself is weak, not the copy.
- `page-cro-audit`: layout, forms, speed and the rest of the conversion path.
- `ad-landing-message-match`: check the page against the ads that send traffic.
- `ab-test-designer`: size and run the headline test.
