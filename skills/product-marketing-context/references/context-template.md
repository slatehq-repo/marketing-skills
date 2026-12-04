# Product marketing context: template

Copy this into `product-marketing-context.md`. Label every line: **[confirmed]** the team said so, **[observed: source]** stated on the site or in a document, **[customer: source]** a customer's own words, **[inferred]** your reading, to be confirmed or removed before version 1. Mark unanswered items **[open]**.

```markdown
# Product marketing context: <Company>
Version <n>, <date>. Owner: <name>. Next review: <date>.

## How to use this file
- Read this file before any marketing task. Don't ask for anything it already answers.
- Use only the claims in "Approved claims". Never invent numbers, customers or quotes.
- If something here looks out of date, say so in your reply and carry on with what's here.

## 1. Product
- One line: <what it is, for whom, the result>.
- What it does (2–3 sentences): <…>
- Category (how buyers search for it): <…>
- Product type and model: <SaaS / app / marketplace / service>; <self-serve / sales-led / both>.
- Pricing: <plans and prices as published> (checked on <date>).
- Key capabilities, each with the job it does:
  | Capability | Job it does for the user | Proof |
- Not for: <what it doesn't do; who shouldn't buy it>.

## 2. Ideal customer profile
- Company: <industry, size, region, stage, tech they already use>.
- Trigger: <the event that makes them look for a solution>.
- Buying group: <user, champion, decision maker, budget holder, technical evaluator>.
- Best-fit signals: <…>. Poor-fit signals (anti-ICP): <…>.

## 3. Personas or segments
| Persona | Role | Job to be done | Pains (their words) | Goals | Objections |

## 4. Problems and alternatives
- The problem, in customers' words: "<quote>" [customer: source]
- What they do today: <status quo, spreadsheets, an agency, a competitor>.
- Why that falls short: <…>
- Switching forces: push <…>; pull <…>; habit <…>; anxiety <…>.

## 5. Positioning
- Positioning statement: <from the positioning work>.
- Differentiators, each with proof:
  | Differentiator | Why it matters to the buyer | Proof |

## 6. Messages
- Core message: <one sentence>.
- Pillars: <3, each with one supporting point and one proof>.
- Per persona: <one line each>.

## 7. Proof library
| Proof | Type (metric, quote, logo, award, review) | Source | Date | Public use approved |

## 8. Competitors
| Competitor | URL | How buyers see them | Where we win | Where we lose | Seen in deals |

## 9. Objections and answers
| Objection | Answer | Proof |

## 10. Voice and words
- Voice: <3–5 attributes, each with "means" and "doesn't mean">.
- Words we use: <…>. Words we avoid: <…> (why).
- Product terms (as the interface labels them): <glossary>.
- Sample line that sounds like us: "<…>"

## 11. Calls to action and conversion paths
- Primary CTA: <label> → <URL>. Secondary: <…>.
- What happens after: <trial, demo, onboarding>.

## 12. Markets and languages
- <country / language, priority>.

## 13. Approved claims and claims to avoid
- Approved: <claim> (proof: <source>).
- Avoid: <claim> (why: <legal, unproven, retired>).

## 14. Learnings
- <date>: <what we learned> (source: <campaign, test, calls>).

## 15. Open questions
- <question> (recommendation: <…>, owner: <name>).

## Change log
- v<n>, <date>: <what changed and why>.
```

## Field guidance

- **One line:** 15–25 words. Test it by asking whether a stranger could tell what the product does.
- **Category:** the words buyers type into search, not a coined category, unless the team is deliberately creating one (then note both).
- **ICP:** 80–150 words in total. Include who it's not for; that line saves more wasted work than any other.
- **Pains and objections:** quote customers wherever possible, with the source (call date, review site, survey).
- **Proof library:** one row per proof. A logo without permission is "Public use approved: no". A number without a source doesn't belong in the table.
- **Competitors:** 3–7, the ones met in deals first. One line each; the detail lives in battlecards.
- **Voice:** short. A full voice guide is a separate document; link it.

## Mapping to Slate's Brand Kit

| Context file section | Brand Kit field |
|---|---|
| 1. One line and what it does | Brand description |
| 1. Domains | Brand URLs |
| 2. Ideal customer profile | Ideal customer profile |
| 1. Capabilities, pricing, not-for | Products (name, description, key features, differentiators, pricing) |
| 3. Personas or segments | Audiences (role, pains, goals, objections) |
| 8. Competitors | Competitors (name, URL, description) |
| 10. Voice and words | Writing style: author persona |
| 11. Primary CTA | Writing style: CTA text and destination URL |
| 12. Markets and languages | Geography |
| 5, 7, 13. Positioning statement, key proof, approved claims | Brand custom variables (key and value) |

Write to the Brand Kit only after the user approves the exact values. Lists (competitors, products, audiences, geography, custom variables) are saved whole, so send each list complete.
