---
name: marketing-psychology
description: "Applies persuasion principles to a specific page, email, offer or flow, ethically: diagnoses the barrier that stops people acting, picks the 3-5 principles that answer it (social proof, anchoring, loss framing, defaults, small first steps, risk reversal and more), rewrites the copy, and puts every tactic through a five-test ethics gate that rules out fake scarcity, fake timers, fake reviews and dark patterns. Use when someone asks to make copy more persuasive, apply psychology or behavioural science to marketing, use social proof or anchoring, add urgency, or asks whether a tactic is manipulative."
license: MIT
compatibility: "Any AI agent. Nothing to connect; analytics or customer feedback about why people don't act make the diagnosis sharper."
metadata:
  title: "Marketing psychology"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, screenshot_page, web_research (Slate MCP); Brand Kit, Screenshot and Web research in the Slate app"
  homepage: "https://slatehq.com/skills/marketing-psychology"
  author: "Slate"
  version: "1.0.0"
---

# Marketing psychology

Makes a page, email, offer or flow more persuasive by starting from the one or two reasons readers don't act, then using only the principles that answer those reasons, with true facts behind each one. Lists of 70 biases don't tell you which to use; this skill does, and rates each principle by how well the research supports it. Every tactic passes an ethics gate before it ships: no fake scarcity, fake timers, fake reviews or dark patterns, because they are deceptive, increasingly illegal, and they cost more in refunds, churn and lost trust than they win in clicks. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience, products and pricing.

## When to use

- "Make this more persuasive", "apply psychology to our landing page", "use social proof", "add urgency", "anchor our pricing", "behavioural science for this email", "is this tactic manipulative", "why don't people act on this page".
- A page or flow with traffic but weak action, or a team about to add a countdown timer, a "Most popular" badge or a pop-up.
- Not for building the offer itself (bonuses, guarantee, terms): use `offer-design`.
- Not for setting prices: use `pricing-strategy`.
- Not for a full conversion audit (layout, speed, forms): use `page-cro-audit`.

## What you need

Required:
- **The asset**: URL, screenshot or text of the page, email, ad or flow.
- **The action** you want and the audience.

Ask for, or assume and state:
- **Evidence of the barrier**: where people drop off, what they say on calls, survey answers, cancellation reasons. Without it, the diagnosis is a hypothesis and is labelled so.
- **True facts available**: customer counts, ratings, named results, real deadlines, real capacity limits, guarantee terms, the cost of the reader's current way. Each principle needs a fact; no fact, no principle.
- **Constraints**: regulated industry (finance, health), audiences who may be vulnerable (people in debt, patients, children), brand tone.

## Data and tools

- **In Slate:** Brand Kit gives audience, products, pricing and CTAs. Screenshot shows the asset as readers see it; Web research reads the page and competitor pages.
- **With the Slate MCP server:** `get_brand_context`; `screenshot_page`; `web_research` with `action: "scrape"` for the page copy.
- **Without Slate:** the user pastes the copy or shares a screenshot, plus any analytics or feedback on where people stop.

## Procedure

1. **Name the decision.** Who decides, what they do, and what it costs them: money, time, effort, risk, and how it will look to others.
2. **Diagnose the barrier.** Check the eight barriers in the table below against the evidence. Pick the top one or two. Write the evidence next to each, or "hypothesis".
3. **Match principles to the barrier** using the table. Shortlist 3-5. Read each one's ethical use, line not to cross and evidence strength in `references/principles.md`.
4. **List the fact each principle needs** ("social proof: number of agencies using it, and one named quote with permission"). If the fact doesn't exist, drop the principle and say what would make it available.
5. **Rewrite the elements.** One principle per element (headline, proof strip, price line, CTA line, email subject). Note which principle each change uses.
6. **Run the ethics gate** on every change. Any failed test means rewrite or remove.
7. **Audit what's already there.** List existing tactics that fail the gate (a resetting timer, a pre-ticked add-on, a shaming decline link) with the reason and a replacement.
8. **Score and order the changes**: fit to the barrier (0-2), evidence strength (0-2), effort (low, medium, high). Do high-fit, low-effort changes first.
9. **Write the test plan.** One principle per test. Primary metric (completed action) plus a guardrail (refunds, cancellations, complaints, trial-to-paid), because pressure tactics can lift the first and hurt the second.

## Decision rules

**Barrier to principle**

| Barrier | Reader thinks | Principles that answer it honestly |
|---|---|---|
| Doubt | "Will it work?" | Social proof from similar people, specific results, authority, demonstrations |
| Fit | "Is it for someone like me?" | Similarity in proof, identity ("built for <role>"), honest qualifiers |
| Effort | "This looks like work" | Small first step, defaults, progress shown, "done for you" |
| Risk | "What if it goes wrong?" | Risk reversal, trials with real use, candour about limits |
| Price | "Is it worth it?" | Honest anchors (cost of the current way), price framing per real unit |
| Choice | "Which one?" | Fewer options, a clear recommendation, honest defaults |
| Inertia | "Later" | Cost of waiting in their numbers, real deadlines, real capacity |
| Unclear step | "What do I do now?" | Specific CTA, one action, the next screen described |

**Ethics gate**: every tactic must pass all five.
1. **True**: every claim, number, quote and deadline is real and could be shown to a regulator.
2. **Disclosable**: it would still work if the reader knew exactly what you were doing.
3. **Reversible**: the reader can undo the choice as easily as they made it.
4. **In their interest**: it helps the reader make a decision they'd stand by a month later.
5. **Safe for the vulnerable**: it doesn't exploit fear, debt, illness, addiction or youth.

**Never ship**, whatever the test result: countdown timers that reset or have no real deadline; "only 3 left" or "12 people viewing" that isn't live and true; invented or paid reviews presented as independent; testimonials you can't trace to a real customer; "was" prices that were never charged; pre-ticked add-ons or consent boxes; shaming decline links; cancellation harder than sign-up; hidden fees added at checkout. Why: regulators treat these as deceptive (in the US the FTC bans fake reviews and testimonials; EU consumer law lists false "only available for a very limited time" claims among practices that are always unfair; the UK's CMA can fine directly for such breaches), they raise refunds, chargebacks and churn, and once a reader catches one fake, every true claim after it is doubted.

## Examples

Illustrative, made-up businesses:

| Barrier | Before | After | Principle |
|---|---|---|---|
| Inertia | "Only 2 spots left!" with a 15-minute timer that resets | "We onboard 10 new clients a month so each gets a named strategist. January has 3 openings." (only if true) | Real capacity |
| Doubt | "Loved by thousands" | "Used by 1,200 independent bookshops. 'We cut ordering time in half,' says the owner of Riverside Books" (only with real numbers and permission) | Social proof from similar people |
| Price | "$299 a month" | "$299 a month. The agency retainer it replaces averages $3,000." (with a source) | Honest anchor |
| Risk | Decline link: "No thanks, I prefer losing customers" | "Not now" | Removes a dark pattern |
| Effort | "Book a 60-minute onboarding" | "Answer 3 questions and get your setup plan in 2 minutes" | Small first step |

## Output

```markdown
## Persuasion review: <asset>, <date>
Decision: <who, what, cost to them>
Top barriers: 1 <barrier> (evidence: ...) 2 ...

### Changes
| # | Element | Before | After | Principle | Fact it relies on | Fit | Evidence | Effort |

### Ethics gate
| # | True | Disclosable | Reversible | Their interest | Safe | Result |

### Remove from the current asset
| Tactic | Why it fails | Replacement |

### Principles held back for lack of facts
- <principle>: needs <fact>

### Test plan
| Test | Principle | Metric | Guardrail |
```

## Quality checks

- The barrier is backed by evidence, or labelled a hypothesis.
- Every tactic names the true fact it relies on, supplied by the user.
- Every tactic passed all five gate tests; failures were removed, not softened.
- No timer, stock count, viewer count, "was" price, review or testimonial is invented.
- Evidence strength is stated honestly; weakly supported effects are marked "test first".
- Every test has a guardrail metric beyond the click.

## Common mistakes

- **Starting from a bias list.** Adding scarcity, social proof and anchoring to one page because they're famous; start from the barrier.
- **Principles without facts.** Social proof with no customers to cite turns into vague boasts or invented numbers.
- **Treating lab effects as laws.** Several famous effects replicate weakly outside the lab; test them on your audience.
- **Optimising the click, not the decision.** Pressure wins sign-ups that cancel; measure what happens after.
- **Stacking every lever.** A page shouting urgency, scarcity and exclusivity reads as a scam.
- **Calling a dark pattern "growth".** If it fails the disclosure test, it is manipulation.

## Related skills

- `offer-design`: when the offer needs a guarantee, bonuses or honest urgency built in.
- `landing-page-copy`: rewrite the full page around the barrier you found.
- `cta-optimizer`: smaller first steps and honest friction lines.
- `pricing-page-copy`: honest anchors, badges and price framing on the pricing page.
- `trust-signal-audit`: check the proof and trust elements across the site.
- `ab-test-designer`: run each principle as a clean test with guardrails.
