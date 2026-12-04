---
name: homepage-rewrite
description: "Rewrites a homepage section by section around one promise: captures the current page verbatim, runs a five-second test, scores every block, keeps what works and rewrites what fails, and routes secondary audiences without diluting the hero. Delivers a before/after table, the new section order and a test plan. Use when someone asks to rewrite or fix the homepage, says visitors don't get what we do, wants new homepage messaging after a repositioning, or asks why the homepage doesn't convert."
license: MIT
compatibility: "Any AI agent. A screenshot of the page and web fetch help; without them, the user pastes the homepage copy in order."
metadata:
  title: "Homepage rewrite"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, screenshot_page, web_research (Slate MCP); Brand Kit, Screenshot and Web research in the Slate app"
  homepage: "https://slatehq.com/skills/homepage-rewrite"
  author: "Slate"
  version: "1.0.0"
---

# Homepage rewrite

Rewrites a homepage so a first-time visitor knows within seconds what the company does, who it's for and why it's worth a click, and so every section below the hero supports the same promise. It quotes the current page block by block, scores each one, keeps the lines that work, and rewrites only what fails: a review that rewrites everything gets ignored. The homepage has to serve several audiences, so the skill routes them with paths and proof instead of a hero that tries to speak to everyone. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning, audiences and products.

## When to use

- "Rewrite our homepage", "people don't get what we do", "our homepage is too vague", "we repositioned, update the homepage", "the homepage doesn't convert", "what should the hero say".
- After a positioning or category change, a new main product, or a move up-market.
- Not for a single-offer campaign page: use `landing-page-copy`.
- Not for layout, speed and form problems: use `page-cro-audit`.
- Not for deciding the positioning itself: use `positioning-statement` first, then come back.

## What you need

Required:
- **The homepage**: URL, or the copy pasted in on-page order (nav, hero, every section, footer CTA).
- **The one promise**: the outcome the company wants to be chosen for. If it isn't settled, draft two candidates from the positioning and ask the user to pick before rewriting.

Ask for, or assume and state:
- **Primary audience** and up to two secondary ones, with what each needs from the homepage.
- **Proof inventory**: customers you may name, logos cleared for use, numbers with sources, ratings, certifications.
- **Conversion paths**: the main action (trial, demo, sign-up, shop) and the lower-commitment one (product tour, pricing, a free tool).
- **Words to avoid**: category clichés the team has banned, legal limits on claims.
- **Analytics**, if available: bounce rate, scroll depth, main CTA click rate. Useful for the test plan, not required.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audiences, products, competitors and CTAs. Screenshot captures the first screen and the full page as a visitor sees them. Web research reads the page text and 2-3 competitor homepages.
- **With the Slate MCP server:** `get_brand_context`; `screenshot_page` with `screenshot_type: "aboveTheFold"`, then `"fullPage"`; `web_research` with `action: "scrape"` (`extract_mode: "markdown"` for the copy in order, or `"json"` for headings, calls to action and proof points) on your homepage and competitor homepages.
- **Without Slate:** a browser screenshot from the user, the agent's web fetch, or pasted copy. Many sites build the page with scripts, so a plain fetch can come back nearly empty: if the text looks thin, ask for a screenshot or paste.

## Procedure

1. **Capture the page verbatim.** List every block in visual order: nav and nav CTA, hero (eyebrow, headline, subheadline, CTAs), proof strip, each section, final CTA. Quote the copy exactly; never score a paraphrase.
2. **Run the five-second test** on the first screen. Can a newcomer answer: What is it? Who is it for? Why should I care? What do I do next? Write the answer the page currently gives to each, or "no answer".
3. **Write the promise stack.** One-sentence promise; three supporting pillars, each tied to a real proof point; the primary and secondary action. Every section on the new page must trace to one line of this stack. Show it to the user if anything in it is inferred.
4. **Score every block** with the rubric below. Pass ships untouched; weak gets a light edit; fail gets rewritten. Say explicitly which blocks pass.
5. **Rewrite the hero first.** Draft 6-8 headline options across different angles (outcome, category plus difference, pain reversal, audience call-out, belief). Show each with its angle and its risk, recommend one, and write the subheadline and both CTAs to match. Use `headline-generator` if the team wants a deeper set.
6. **Fix the section order.** Default order: hero, proof strip, problem, three to five value blocks (each reversing one problem), how it works, deep proof, audience or use-case paths, objections, final CTA. Move or cut sections that don't fit the promise stack.
7. **Route secondary audiences** without changing the hero: a "Built for" row with one card per audience, use-case links in the nav, or a segment line under the hero. One hero, several doors.
8. **Rewrite the failing blocks.** Reuse the page's own good lines first: the best header is often a sentence buried three sections down. Every claim needs proof next to it; when proof is missing, write a marked slot instead of a number.
9. **Check the whole page.** No two sections promise different things; the nav CTA matches the hero's primary; the lowest-commitment path is visible above the fold; the final CTA restates the promise, not just the price.
10. **Write the test plan.** Hero headline first, then the proof strip position, then the section order. Name the metric for each (primary CTA clicks to completed sign-ups or demos).

## Decision rules

**Block rubric.** Score each block 0-2 on five checks; 9-10 pass, 6-8 weak, 0-5 fail.

| Check | 0 | 1 | 2 |
|---|---|---|---|
| Clear | A newcomer can't say what it means | Understandable on a second read | Instantly clear |
| Specific | Could describe any company | Category-specific | Only this company could say it |
| Supported | Claim with no proof | Proof elsewhere on the page | Proof next to the claim |
| On promise | Contradicts or ignores the promise | Loosely related | Directly supports one pillar |
| Next step | Dead end | Implied | Clear link or CTA |

The hero must also pass all four five-second questions; if it fails any, it's a fail whatever the score.

## Examples

Made-up company and copy, for illustration: a scheduling tool for home-service businesses.

| Block | Before | After | Why |
|---|---|---|---|
| Headline | Empowering service businesses to grow | Book more jobs without answering the phone | Says what it does and the outcome; "empowering" and "grow" fit any company |
| Subheadline | The all-in-one platform for scheduling, payments and more | Customers book and pay online in two minutes; you get the job on your calendar with the address and the deposit | Gives a mechanism you can picture |
| CTAs | Get started / Learn more | Start free for 14 days / See a 2-minute tour | Each says what happens on click |
| Proof strip | Trusted by businesses everywhere | Used by 2,000 plumbers, cleaners and electricians (only if true; otherwise logos or one named result) | A number with a who beats "everywhere" |
| Section header | Features | Fewer no-shows, because every booking takes a deposit | States the point, not the category |

## Output

```markdown
## Homepage rewrite: <domain>, <date>
Promise: <one sentence>
Pillars: 1 <pillar> (proof: ...) 2 ... 3 ...
Primary action: ... Secondary action: ...

### Five-second test (current page)
| Question | Current answer | After rewrite |

### Block by block
| # | Block | Current copy (verbatim) | Score | Verdict | New copy | Reason |

### Hero options
| Option | Headline | Angle | Risk |
Recommended: <option>, because ...

### New section order
1. ... (why it sits here)

### Gaps and decisions for the team
- [PROOF NEEDED: ...]
- Decisions only the team can make: ...

### Test plan
| Test | Control | Variant | Metric | Run until |
```

## Quality checks

- Every current block is quoted verbatim before it is scored.
- Passing blocks are listed as kept, untouched.
- The hero answers all four five-second questions.
- Every section traces to the promise stack; nothing promises the opposite of another section.
- Every number, logo and customer name came from the user or a source they approved; missing proof is a marked slot.
- The nav CTA, hero CTA and final CTA point to the same primary action.
- Secondary audiences have a visible path without a second headline.

## Common mistakes

- **Rewriting everything.** Teams ignore a review that changes lines that already work. Keep passes.
- **A hero for every audience.** "For marketers, sales and support teams" says nothing to any of them. One hero, then routes.
- **Category words instead of outcomes.** "AI-powered platform" is a description of the vendor, not a reason to stay.
- **Scoring a paraphrase.** Critiquing your summary of a headline instead of the headline produces wrong fixes.
- **Logos with no context.** A row of unknown logos does little; one named result near the claim it supports does more.
- **Ignoring the scripted page.** A fetch that returned half the page produces a rewrite of the wrong page. Check against a screenshot.

## Related skills

- `positioning-statement`: settle the promise and category before rewriting.
- `value-proposition`: build the pillars from jobs, pains and gains.
- `headline-generator`: a wider set of scored hero options.
- `cta-optimizer`: nav, hero and final CTA labels and friction lines.
- `landing-page-copy`: dedicated pages for each audience or campaign the homepage routes to.
- `page-cro-audit`: layout, speed and form issues the copy can't fix.
- `ab-test-designer`: plan the hero test properly.
