---
name: trust-signal-audit
description: "Audits the proof and reassurance on a page or buying path: customer logos, testimonials, ratings and reviews, case-study numbers, security and compliance marks, guarantees, privacy lines and company details. Maps the doubts buyers have at each moment, grades every signal on specificity, relevance, verifiability, freshness and placement, finds doubts left unanswered where they arise, and flags claims that are fake, unverifiable or risky under review and endorsement rules. Returns a gap map, a remove-now list and scored fixes. Use when someone asks to add social proof, whether a page feels credible, where to put testimonials or logos, whether to show security badges, or to check that reviews and badges are honest."
license: MIT
compatibility: "Any AI agent. Needs the page or screenshots and a list of the proof the company really has; notes from sales calls or support about buyers' doubts make the gap map evidence-based."
metadata:
  title: "Trust signal audit"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "screenshot_page, web_research, get_brand_context (Slate MCP); Screenshot, Web research, Brand Kit, Calls and Knowledge Base in the Slate app"
  homepage: "https://slatehq.com/skills/trust-signal-audit"
  author: "Slate"
  version: "1.0.0"
---

# Trust signal audit

Checks whether a page answers the doubts that stop buyers, with proof they can believe, at the moment each doubt comes up. Most pages have proof; it is just vague ("Great tool"), unverifiable, out of date, aimed at the wrong segment, or parked in the footer far from the button. This skill lists the doubts, grades every signal on five tests, maps the gaps, and flags anything that could be fake or break review and endorsement rules, which goes first because it costs trust and can cost fines.

## When to use

- "Add social proof", "the page doesn't feel credible", "where should testimonials go", "do we need security badges", "logo bar or quotes", "review our trust signals", "are our reviews and badges OK to show".
- Landing pages, homepages, pricing pages, checkout and sign-up steps, demo forms; B2B and consumer.
- Not for collecting new testimonials: use `testimonial-finder`. Not for getting more public reviews: use `review-generation-program`. Not for writing a case study: use `case-study-writer`.
- Not for expertise and author signals for search rankings: use `eeat-audit`. Not for a full conversion review: use `page-cro-audit`.

## What you need

Required:
- **The page or path**: URLs or full screenshots, including forms and checkout steps.
- **Who it is for**: segment, deal size, and how risky the purchase feels (a $20 app or a six-figure contract).

Ask for, or assume and state:
- **Buyers' doubts**: questions from sales calls, chat logs, support tickets, lost-deal reasons, reviews. Without them, use the seven common doubts below and mark them assumed.
- **The proof inventory**: logos you have permission to show, approved quotes with name and role, review ratings with platform, count and date, case-study results, certifications with their scope and date, guarantee and refund terms, customer counts and how they are counted.
- **Constraints**: regulated claims (health, finance, legal), markets you sell in.

## Data and tools

- **In Slate:** Screenshot captures the page as a desktop visitor sees it. Web research reads your pages and shows what a buyer finds when they search for your brand with "reviews". Brand Kit gives audience, products and competitors. Calls holds recorded sales calls: ask Cowork for the doubts and objections buyers raised, with quotes. Knowledge Base holds company files such as case studies and security documents, so you can check what proof exists. Slate doesn't pull G2, Capterra or Trustpilot reviews yet, and review sites often block plain fetches: paste the rating, count and date, or an export.
- **With the Slate MCP server:** `screenshot_page` with `screenshot_type: "fullPage"`; `web_research` with `action: "scrape"` for your pages and `action: "google_search"` for "<brand> reviews"; `get_brand_context`. Calls and the Knowledge Base aren't available through MCP.
- **Without Slate:** screenshots, the team's proof inventory, review-platform exports, and sales or support notes.

## Procedure

1. **List the doubts and where they arise.** Use seven types: fit ("is this for companies like mine?"), results ("does it work?"), safety ("is my data or money safe?"), effort ("will it be hard to switch or set up?"), risk ("what if it fails?"), legitimacy ("is this company real and will it be around?"), price ("is it worth it?"). For each, note the evidence and the moment on the page it appears: first screen, product explanation, price, form or payment, after submit.
2. **Inventory every signal on the page.** Type, exact location, distance from the nearest call to action, and which doubt it answers. Signals that answer no listed doubt are noted too.
3. **Grade each signal on five tests, 0–2 each:**
   - **Specific**: names, numbers, context ("Cut month-end close from 10 days to 4, Finance lead, 200-person logistics firm") versus generic praise.
   - **Relevant**: same segment, size or use case as the visitor.
   - **Verifiable**: a named person and company, a link to the review platform, a certificate or report a buyer can request.
   - **Current**: dated or recent; former customers' logos removed; ratings and counts up to date.
   - **Placed**: in view when the doubt it answers arises.
   8–10 keep; 5–7 improve; 0–4 replace or remove.
4. **Map the gaps.** A grid of doubts by moment. Mark each cell answered, weak, or empty. The usual costly gaps: nothing specific within one screen of the main button; no privacy or security line beside a form or payment; quotes that praise the team but not the result; logos only in the footer; enterprise logos on a page for small businesses.
5. **Run the risk check and build the remove-now list.** Remove or fix at once: reviews or testimonials that are invented, edited to change their meaning, or used without consent; undisclosed paid, incentivised or employee endorsements; ratings without a source or with an outdated count; badges that imply a certification or audit you don't hold or that has lapsed; logos of former customers or used without permission; customer counts with no basis; stock photos presented as customers; rating markup in structured data that doesn't match reviews visible on the page. Consumer protection rules on reviews and endorsements (for example the FTC's in the US, and similar laws in the UK and EU) apply; flag anything doubtful for the team's legal review.
6. **Choose the fix for each gap.** Pick the best signal from the inventory; if none exists, mark it "collect" and name the skill (`testimonial-finder`, `case-study-writer`, `review-generation-program`). Placement: answer each doubt where it arises; put the most specific result-based proof within one screen of the main call to action; put privacy and security lines beside forms and payment; logos near the top for recognition, results lower down for belief.
7. **Specify the format.** A quote: name, role, company, photo with permission, a specific result, a link where public. A number: what, for whom, over what period, as of when. A rating: platform, score, review count, date, link. A certification: the standard, its scope, and where to get the report. A guarantee: the terms in one sentence, with the conditions visible.
8. **Score and decide.** Score each fix on impact, confidence and effort (1–5, effort 5 = least work) and multiply. Ship the remove-now list and most additions; they are low risk. Test large changes, such as a new proof section that pushes the call to action down, when traffic allows, using `ab-test-designer`.

## Output

```markdown
## Trust signal audit: <page(s)>, <date>
Audience: <segment, deal size>. Doubts sourced from: <calls / support / assumed>.

### Remove or fix now
| Signal | Location | Risk | Action |

### Doubt map
| Doubt | First screen | Product | Price | Form / payment | After submit |

### Signal inventory
| Signal | Location | Answers | Specific | Relevant | Verifiable | Current | Placed | Total | Keep / improve / remove |

### Fixes
| # | Gap | Signal to use (or collect) | Placement | Format | I | C | E | Score | Ship or test |

### To collect
- <missing proof> → <skill or owner>
```

## Quality checks

- Every signal recommended exists in the inventory, or is marked "collect"; nothing is invented to fill a gap.
- Every rating has a platform, count and date; every quote has consent recorded or flagged.
- The remove-now list was produced before any additions were suggested.
- Each doubt's source is named, or it is marked assumed.
- Placement recommendations name the exact section and nearby call to action.
- The phone view was checked: proof that sits beside a button on desktop may land far below it on a phone.

## Common mistakes

- **More logos as the answer to everything.** Logos answer legitimacy; they don't answer "will it work for us" or "is my data safe".
- **Generic praise.** "Amazing team" persuades nobody. Ask the customer for the result and the before-and-after.
- **Proof far from the decision.** A great case study three clicks away doesn't help at the form.
- **Badges as decoration.** A security mark on a page that asks for nothing sensitive adds noise; a missing privacy line beside a form costs completions.
- **Stale proof.** A count of reviews from two years ago or a churned customer's logo reads as neglect.
- **Fabricated or gated reviews.** Showing only selected reviews as if they were all of them, or inventing quotes, risks fines and destroys the trust it was meant to build.

## Related skills

- `testimonial-finder`: find usable praise in reviews, calls and social posts.
- `review-generation-program`: ask happy customers for public reviews.
- `case-study-writer`: turn a customer result into a full story.
- `page-cro-audit`: the rest of the page's conversion problems.
- `objection-handling-copy`: FAQ and proof sections built from real objections.
- `eeat-audit`: experience and expertise signals for search.
