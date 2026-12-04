---
name: positioning-statement
description: "Works out a product's positioning in the order that holds up in front of buyers: the competitive alternatives they would really use, the attributes only you have, the value those attributes create and the proof for it, the customers who care most, and the market category that makes the value obvious, then writes the positioning statement and short versions from it. Use when someone asks for a positioning statement, how to position the product, what category we belong in, our differentiation, why prospects don't get what we do, why we keep getting compared to the wrong thing, or for repositioning after a pivot, a new segment or a new product."
license: MIT
compatibility: "Any AI agent. Web search and fetch help to read competitors' pages and see how the market describes the category; the core inputs come from the team, customers and deal notes."
metadata:
  title: "Positioning statement"
  category: "Brand and positioning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit, Web research, Live AI search, Calls and HubSpot sync in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/positioning-statement"
  author: "Slate"
  version: "1.0.0"
---

# Positioning statement

Positioning is the context a buyer uses to make sense of a product: what to compare it with, why it's different, why that matters and who it's for. Most attempts start from the fill-in sentence ("For X who Y, Z is a W that…") and fill it with adjectives. This skill writes the sentence last. It starts from what buyers would do without you, works through the attributes and proof only you have, picks the customers who care most, and only then chooses the category that makes the value obvious. The result is a statement the sales team can say out loud and a competitor couldn't sign. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your product, customer and competitor details.

## When to use

- "Write our positioning statement", "how should we position this", "what category are we in", "we sound like everyone else", "prospects compare us to the wrong tools", "nobody understands what we do", "reposition us for enterprise".
- After a pivot, a new segment, a pricing change or a new product line; before a website rewrite, a launch or a messaging project.
- Not for the message house, pillars and persona messages built on top: use `messaging-framework`.
- Not for the story of the change in the market: use `category-narrative`.
- Not for winning head-to-head against named competitors: use `competitive-positioning`.
- Not for a value proposition tied to one job or page: use `value-proposition`.
- Not for a tagline or name: use `tagline-and-naming`.

## What you need

Required:
- **What the product does**, concretely: a demo, product pages or a walkthrough.
- **Your best customers**: 5–10 who bought quickly, use it heavily, expanded or would be upset to lose it. Descriptions are enough; names aren't needed.

Ask for, or assume and state:
- **Alternatives buyers considered**, from deal notes, win/loss notes or sales calls.
- **Current positioning**: homepage hero, sales deck opening, how the founder describes it.
- **Proof**: case studies, metrics with sources, reviews, analyst mentions.
- **Constraints**: a category you must keep (analyst grids, review-site categories, investors), segments you won't serve.
- **Who to involve**: positioning that marketing writes alone rarely survives sales. Ask for one input each from sales, product and customer success.

## Data and tools

- **In Slate:** Brand Kit gives the description, ICP, products and competitors. Calls and HubSpot sync show which alternatives come up in deals and how buyers describe the problem. Web research reads competitors' homepages and pricing. Live AI search shows which category and competitors ChatGPT, Perplexity and Gemini put you with today.
- **With the Slate MCP server:** `get_brand_context` for the current positioning and competitors; `web_research` with `action: "scrape"` for competitor pages, `action: "google_search"` for "<brand> alternatives" and "<category> software" to see what buyers see, and `action: "llm_search"` with a `query` such as "what are the alternatives to <brand>" to see how AI engines categorise you. Calls and CRM data aren't available through MCP: paste deal and call notes.
- **Without Slate:** the team's knowledge, deal and call notes, customer interviews, and web search and fetch for competitor pages.

## Procedure

1. **Start from the best customers.** List what the 5–10 best customers have in common: situation, team, trigger, use case. Position for them, not for the average customer. Ask for any missing inputs from "What you need" in one message before going further.
2. **List the competitive alternatives.** What would those customers do if you didn't exist? Other products, spreadsheets and manual work, an agency or a hire, an add-on to a tool they already own, or nothing. Group into 3–6 types, with how often each comes up and the source. The status quo is often the biggest one.
3. **Find the unique attributes.** Capabilities, delivery model, data, expertise, integrations, pricing model: things you have that the alternatives don't. Test each:
   - true today, not on the roadmap;
   - a customer would agree it's true;
   - *swap test*: put a competitor's name on it; if it still reads true, it's table stakes, not a difference.
   Keep 3–6.
4. **Turn attributes into value.** For each attribute ask "so what?" until you reach an outcome the customer measures: hours saved, revenue, risk avoided, a decision made faster. Group the values into 2–4 themes. Give each theme proof, labelled *measured* (a number with a source), *customer said* (a quote or case study) or *claimed* (no proof yet).
5. **Define who cares most.** The characteristics that make a customer value those themes: a trigger, a situation, a team shape, a stack, not only firmographics. Make it narrower than feels comfortable, and write who it's not for.
6. **Choose the market category.** The frame that makes the value obvious to that customer. Three options:
   - *Existing category, head-on*: you can win on the criteria buyers already use.
   - *Subsegment*: "<category> for <segment>" when the value is only obvious to one group.
   - *New category*: only when no existing frame makes the value obvious.
   Test each with: what the buyer would search for, what AI engines and review sites call you now, which features and prices the category makes buyers expect, and whether those expectations help or hurt you.
7. **Add a trend only if it's real.** A specific, dated change that makes the value more urgent for this customer now. Skip it rather than invent one.
8. **Write the statements.** Internal: "For <target> who <situation>, <product> is the <category> that <primary value>. Unlike <main alternative>, it <unique attribute>, proven by <proof>." Then a 10–15 word customer-facing one-liner and a two to three sentence version. When the category choice is close, write both versions and recommend one.
9. **Pressure-test.** Would sales say it unprompted? Could a competitor sign it? Does it exclude someone? Is every claim backed? Does the current homepage hero contradict it? Fix what fails.
10. **Record the decisions.** What was chosen, what was rejected and why, and what evidence would change it.

## Decision rules

- A value theme with only *claimed* proof can't be the lead.
- Mostly "spreadsheets" or "do nothing" as alternatives: the buyer needs the problem explained first; prefer a subsegment or problem-led framing over a crowded head-on category.
- A new category needs three things: no existing frame makes the value obvious, buyers already feel the problem, and the budget to teach the market for a year or more. Missing one, choose a subsegment.
- Two segments that need different categories: write two positionings and choose one to lead. One statement can't serve both.

## Output

```markdown
## Positioning: <product>, <date>
Best-fit customers: <what they share>. Inputs: <sources>.

### Competitive alternatives
| Alternative | Type | How often it comes up | Source |

### Unique attributes
| Attribute | Alternatives without it | Swap test | Proof |

### Value themes
| Theme | Attributes behind it | Customer outcome | Proof (measured / customer said / claimed) |

### Who cares most
Characteristics and triggers. Not for: …

### Market category
Choice and why. Expectations it sets. Rejected options and why.

### Statements
Internal: …
One-liner: …
Short version: …

### What would change this
- <evidence>
```

## Quality checks

- Alternatives came from deals, calls or customers, not from a competitor list.
- Every unique attribute passed the swap test and is true today.
- Every value theme has proof with a label; the lead theme has measured or customer proof.
- The target is narrower than "companies that need <category>" and includes a "not for".
- The category choice states the expectations it creates and the options rejected.
- The one-liner contains no claim the body can't back.

## Common mistakes

- **Writing the sentence first.** The template invites adjectives. Work the inputs, then write it.
- **Competing on "better".** Slightly better features in a crowded category lose to the incumbent. Find where you're different.
- **Ignoring the status quo.** The spreadsheet or the agency is often the real competitor.
- **Features as differentiators.** "AI-powered" says nothing until it's turned into an outcome someone measures.
- **Positioning for everyone.** A target that includes every company in the category guides no decision.
- **Choosing a category for vanity.** A new category name nobody searches for costs years of education.
- **Roadmap claims.** Positioning on features that aren't shipped breaks the first demo.

## Related skills

- `messaging-framework`: the next step; turn the positioning into a message house.
- `category-narrative`: the story of the shift that makes this positioning urgent.
- `competitive-positioning`: who wins where against named competitors.
- `icp-and-personas`: evidence for the best-fit customer from CRM and calls.
- `homepage-rewrite`: put the positioning on the homepage.
- `message-testing-panel`: test the statements on simulated buyers before a real test.
