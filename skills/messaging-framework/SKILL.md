---
name: messaging-framework
description: "Builds a messaging house from agreed positioning: one core message, three or four pillars written as buyer outcomes with the proof behind each, persona versions of every pillar, answers to the main objections, boilerplates at three lengths and the words to use and avoid, plus where each part goes, so the website, sales deck, ads and emails say the same thing. Use when someone asks for a messaging framework, message house, messaging pillars, value props per persona, key messages, a company boilerplate, or says sales and marketing describe the product differently."
license: MIT
compatibility: "Any AI agent. Needs agreed positioning (or the inputs to it) and, ideally, real customer language from calls, reviews or interviews; web fetch helps to inventory the current site."
metadata:
  title: "Messaging framework"
  category: "Brand and positioning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Calls, Knowledge Base and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/messaging-framework"
  author: "Slate"
  version: "1.0.0"
---

# Messaging framework

A messaging house turns positioning into the sentences every team reuses: a core message at the top, three or four pillars holding it up, proof under each pillar, and versions for each persona. Generic frameworks list features as pillars and fill the proof column with adjectives. This one writes every pillar as an outcome the buyer cares about, runs a swap test so no pillar could belong to a competitor, labels every proof point by how solid it is, and ends with a map of where each line goes, so the framework gets used instead of filed. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Build a messaging framework", "message house", "messaging pillars", "value props by persona", "key messages for the launch", "write our boilerplate", "sales and marketing say different things", "our deck and website don't match".
- After a positioning change, before a website rewrite, a launch, a new sales deck or an agency brief.
- Not for working out the positioning itself: use `positioning-statement` first.
- Not for the change-in-the-world story: use `category-narrative`.
- Not for finished page copy: use `landing-page-copy` or `homepage-rewrite`.
- Not for testing which message wins: use `message-testing-panel`.
- Not for a sales leave-behind: use `sales-one-pager`.

## What you need

Required:
- **Positioning**: target customer, main alternatives, unique value and category, as a statement or its parts. If it's missing or disputed, stop and run `positioning-statement`; messaging can't fix unclear positioning.
- **Personas**: the 2–4 roles involved in buying (B2B) or main segments (B2C). If none exist, name them provisionally and flag them.

Ask for, or assume and state:
- **Proof inventory**: metrics with sources, case studies, reviews, logos you're allowed to use, certifications, awards.
- **Customer language**: call snippets, review quotes, survey answers, support tickets. Verbatim beats summary.
- **Objections** sales hears most, and how they answer today.
- **Current messaging**: homepage, deck, top product pages.
- **Channels** where the framework will be used first.

## Data and tools

- **In Slate:** Brand Kit gives positioning, ICP, audiences with pains, goals and objections, and products with differentiators. Calls give buyers' own words and real objections. Knowledge Base holds case studies, decks and research. Artifacts holds the framework for the team to review.
- **With the Slate MCP server:** `get_brand_context` for positioning, audiences and products; `web_research` with `action: "scrape"` for your homepage, pricing and case-study pages to inventory current claims and proof; `create_artifact` for the finished framework. Calls and Knowledge Base aren't available through MCP: paste call notes and documents.
- **Without Slate:** positioning and proof pasted or written with the team, call notes and reviews pasted, current pages read with web fetch.

## Procedure

1. **Confirm the positioning in four lines**: target, main alternative, unique value, category. Add one line on the cost of doing nothing: what the buyer keeps paying in time, money or risk by staying with the alternative. Ask for missing proof, customer language and objections in one message before going further.
2. **Inventory what's said today.** From the homepage, deck and top pages, list each claim and the proof used. Label proof *measured* (a number with a source and date), *customer* (quote, case study or review you may use), *third-party* (analyst, award, certification) or *claimed* (nothing behind it).
3. **Collect customer language.** Verbatim phrases for the problem, the outcome, the alternatives and the objections, each with its source. These words go into the pillars.
4. **Write the core message.** One sentence of 15–25 words: who it's for, the outcome, the difference. Add a two-sentence expansion. Draft three options and recommend one.
5. **Choose 3–4 pillars.** Each is a value theme from the positioning, written as a buyer outcome ("Publish pages without waiting for engineering"), not a feature bucket ("Ease of use"). Run the swap test: put a competitor's name on the pillar; if it still reads true, it's table stakes. For each pillar write the headline, 2–4 supporting points (the capabilities that deliver it), the proof, and the objection it answers.
6. **Separate table stakes.** True, expected claims (security, support, integrations, uptime) go in their own list. They belong on feature pages and in procurement answers; they never lead.
7. **Write persona versions.** For each persona: what they're measured on, which pillar leads for them, the core message in their terms, the proof they trust, their top objection and the answer. Change the emphasis and words; never change the meaning or add a claim.
8. **Answer the objections.** The 5–8 most common, each with a two to three sentence answer and the proof behind it. If an honest answer is "we're not for you", say so; it saves sales time.
9. **Write the boilerplates.** About 10 words (one-liner), about 30 words (elevator), and 60–80 words (About section and press).
10. **Set the language rules.** Words to use (from customers), words to avoid (jargon, clichés, competitor terms), and naming rules for products, plans and features.
11. **Check consistency.** The same target segment in the core message, pillars and persona lines; every number with a source; nothing in the framework the positioning doesn't support. If something seems missing from the positioning, list it under "proposed for positioning" instead of using it.
12. **Map where each part goes.** Homepage hero, feature pages, sales deck, ads, email, About page, review-site profiles, partner listings.

## Output

```markdown
## Messaging framework: <product>, v<n>, <date>
Positioning: <target> · <main alternative> · <unique value> · <category>
Cost of doing nothing: …

### Core message
<one sentence>
Expansion: <two sentences>

### Pillars
| Pillar (buyer outcome) | Supporting points | Proof (label, source) | Objection it answers |

### Table stakes
- …

### By persona
| Persona | Measured on | Lead pillar | Core message in their words | Proof they trust | Top objection and answer |

### Objections
| Objection | Answer | Proof |

### Boilerplates
- 10 words: …
- 30 words: …
- 70 words: …

### Language
Use: … · Avoid: … · Naming: …

### Evidence gaps
- <claim that needs proof> (owner, how to get it)

### Proposed for positioning
- …

### Where each part goes
| Asset | What it uses |
```

## Quality checks

- The core message, pillars and persona lines name the same target segment.
- Every pillar passed the swap test and is an outcome, not a feature category.
- Every pillar has at least one *measured*, *customer* or *third-party* proof point, or is flagged in evidence gaps.
- Persona versions keep the pillar's meaning; none introduces a new claim.
- Numbers, quotes and logos are real, sourced and cleared for use.
- Boilerplates use only claims the pillars back.
- The "where each part goes" map exists.

## Common mistakes

- **Feature buckets as pillars.** "Automation, Analytics, Integrations" describes a menu, not why anyone buys.
- **Too many pillars.** Five or more pillars means nothing leads. Merge or demote to table stakes.
- **Proof by adjective.** "Industry-leading" isn't proof. A number, a customer or a third party is.
- **Persona versions that drift.** Rewriting the pillar for the CFO into a different promise splits the story.
- **Company words.** Internal names for features and problems confuse buyers. Use the words they use.
- **A framework nobody uses.** Without a map to assets and an owner, it stays in a folder.

## Related skills

- `positioning-statement`: the input this framework is built on.
- `category-narrative`: the story that opens the deck and the homepage.
- `message-testing-panel`: test the core message and pillars before committing.
- `landing-page-copy`: turn the pillars into a page.
- `battlecard-builder`: competitor-specific versions for sales.
- `brand-consistency-across-channels`: check the website and profiles now say the same thing.
- `brand-voice`: how the messages should sound.
