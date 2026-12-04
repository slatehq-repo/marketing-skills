---
name: category-narrative
description: "Writes the strategic narrative a company tells everywhere: the change in the world that makes the old way fail, who wins and who loses because of it, the future the customer can reach, the obstacles in the way and how the product removes them, and the proof that it's already happening, delivered as a one-page narrative, a slide-by-slide outline, a 60-second spoken version and a one-liner. Use when someone asks for a strategic narrative, a category or company story, the why-now, a pitch narrative, a manifesto, the opening of a sales deck or keynote, or a story for a fundraise, launch or rebrand."
license: MIT
compatibility: "Any AI agent. Web search helps to find dated evidence for the change in the market; the beliefs, proof and customer stories come from the team."
metadata:
  title: "Category narrative"
  category: "Brand and positioning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Web research, Live AI search and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/category-narrative"
  author: "Slate"
  version: "1.0.0"
---

# Category narrative

A strategic narrative frames the buying decision before the product appears: something changed, the old way no longer works, some teams are pulling ahead, and here is what it takes to join them. Told well, it makes the buyer the hero and the product the means. Most attempts open with the product, claim a vague trend, or attack competitors by name. This skill grounds the change in dated evidence, sets the old way (not a competitor) as the enemy, ties every obstacle to a capability you actually have, and labels every piece of proof, then writes one story in the lengths each team needs. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write our strategic narrative", "category story", "what's our why-now", "pitch narrative", "manifesto", "the opening five slides of the sales deck", "keynote story", "the story for the fundraise", "explain why the old way is broken".
- After a positioning change, before a launch, a rebrand, a fundraise, a new sales deck or a homepage rewrite.
- Not for working out the positioning: use `positioning-statement` first.
- Not for pillars, persona messages and boilerplates: use `messaging-framework`.
- Not for a news announcement: use `press-release`.
- Not for an internal update to staff: use `internal-comms`.

## What you need

Required:
- **Positioning**: target customer, the alternative they use now, the value only you deliver, the category.
- **The change**: what's different in the world now (technology, cost, regulation, buyer behaviour, a platform shift). The team's belief is the starting point; evidence comes in step 2.

Ask for, or assume and state:
- **Proof**: customers already getting the new outcome, with numbers you may use.
- **How customers describe the old way**, in their words (calls, interviews, reviews).
- **What the market gets wrong**: the founder's or team's earned belief, and the experience behind it.
- **Audience for the first telling**: buyers, investors, employees or press. The story stays the same; the emphasis shifts.
- **Constraints**: no competitor names, regulated claims, words the brand avoids.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audiences and their pains. Web research finds dated evidence for the change (reports, studies, official data) and reads how competitors tell their story. Live AI search shows the story ChatGPT, Perplexity and Gemini already tell about the category. Calls give the customer's description of the old way.
- **With the Slate MCP server:** `get_brand_context` for positioning and audiences; `web_research` with `action: "google_search"` and `action: "scrape"` to find and read sources for the change; `web_research` with `action: "llm_search"` and a `query` such as "how is <category> changing" or "why do teams move away from <old way>" to hear the story engines repeat; `create_artifact` for the narrative document. Calls aren't available through MCP: paste call notes.
- **Without Slate:** the team's beliefs and proof, web search for evidence, and call or interview notes pasted.

## Procedure

1. **Name the old way.** The approach the target customer relies on today and the assumption holding it up that's no longer true ("more headcount means more output", "buyers start on Google"). The enemy is that approach, never a named competitor. Ask for any missing proof, customer quotes and beliefs in one message before drafting.
2. **State the shift.** One change, specific and dated, that makes the old assumption fail. Back it with two or three sources, labelled *measured* (data with a source and date), *reported* (credible third party) or *belief* (the team's view, unproven). Tests: a sceptical buyer would agree; it isn't about your product; it would be true even if you didn't exist. A trend nobody can date or measure fails.
3. **Show the stakes.** Who wins under the new conditions and who falls behind, in concrete terms: what changes for a team that adapts and one that doesn't. Avoid doom; make it recognisable.
4. **Describe the future the customer can reach.** The desirable outcome for the customer, not a product description. Make it specific and, if possible, measurable. It should be hard to reach with the old way.
5. **Name the obstacles and what removes them.** The two or three things that stop customers reaching that future, and for each the capability that removes it. This is where the product enters; every capability must map to a unique attribute from the positioning.
6. **Prove it.** Customers already there, with the before and after and the number. Label each piece of proof. If you have none yet, say "early" and use design-partner stories or the mechanism, never invented results.
7. **Draft the story in five beats** (old way and shift, stakes, future, obstacles and how they fall, proof), then write the versions:
   - one-page narrative, 250–400 words;
   - slide outline, 8–12 slides with the headline of each;
   - spoken version, about 60 seconds (150 words);
   - one-liner that carries the shift.
8. **Decide the language.** Names for the old way, the new way and the outcome. Search each candidate: if a competitor owns the phrase or buyers wouldn't understand it, choose another. Coin a new term only if the company will use it everywhere for at least a year.
9. **Pressure-test.** *Competitor test*: could a competitor tell the same story with their logo? Then the shift or the obstacles are too generic. *Customer test*: would a customer recognise their world in the old way? *Sceptic test*: is every claim about the market sourced? *Proof test*: does the future rest on proof you have?
10. **Plan the rollout.** Where it goes first (deck opening, homepage section below the hero, About page, founder talks and posts, recruiting page) and who owns keeping it consistent.

## Output

```markdown
## Strategic narrative: <company>, v<n>, <date>
For: <first audience>. Built on: <positioning reference>.

### The five beats
1. Old way and the shift: … (evidence: <source, date, label>)
2. Stakes: winners and those left behind …
3. The future: …
4. Obstacles and how they fall: | Obstacle | Capability | Proof |
5. Proof: … (label)

### One page (250–400 words)
### Slide outline
| # | Headline | What the slide shows |
### Spoken (about 60 seconds)
### One-liner
### Language
Old way: … · New way: … · Outcome: … (checked: <date>)
### Open claims needing proof
### Rollout
| Where | Owner | When |
```

## Quality checks

- The shift is specific, dated and sourced, and doesn't mention the product.
- No competitor is named; the enemy is the old way.
- The product appears only from beat four, and each capability maps to a real, shipped attribute.
- Every proof point is labelled; nothing is invented or rounded up.
- All versions tell the same story in the same order.
- The competitor, customer, sceptic and proof tests were run and noted.

## Common mistakes

- **Opening with the product.** Buyers tune out before they know why it matters.
- **A vague trend.** "AI is changing everything" is true for every company and persuades no one.
- **Picking a fight with a competitor.** It shrinks the story to a feature comparison and invites a reply.
- **A future that's a feature list.** The future is what the customer gets, not what the product has.
- **Unproven promises.** A future with no proof behind it reads as hype; label what's early.
- **Coined terms nobody uses.** A new category name the team abandons after a quarter confuses the market.
- **Different stories per team.** The deck, the homepage and the founder's talk must tell the same five beats.

## Related skills

- `positioning-statement`: the input; the narrative makes the positioning urgent.
- `messaging-framework`: the pillars and persona messages that follow the story.
- `founder-brand-strategy`: carry the narrative into the founder's posts and talks.
- `demo-script`: open the demo with the shift and the stakes.
- `homepage-rewrite`: put the story on the homepage.
- `press-release`: tell the story through a real piece of news.
