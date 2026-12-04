---
name: battlecard-builder
description: "Builds a one-page sales battlecard per competitor: a quick-dismiss line, where the rival wins and how to respond, where you win with proof, landmine questions, the traps the rival sets, objection answers and a like-for-like pricing note. Every claim about the competitor is sourced and dated, and a fairness check runs before handover so nothing a rep repeats could be read as disparaging or as false advertising. Use when someone asks for a battlecard, a competitive cheat sheet, how to beat a competitor in deals, what reps should say when a prospect mentions a rival, objection handling against a competitor, or to refresh stale battlecards."
license: MIT
compatibility: "Any AI agent. Web search and fetch keep competitor facts current. Call notes, win/loss notes or a CRM export of closed deals make the card much stronger; without them the card is labelled research only."
metadata:
  title: "Battlecard builder"
  category: "Competitive and market intelligence"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact, update_artifact, share_artifact (Slate MCP); Brand Kit, Web research, Calls, HubSpot sync, Knowledge Base and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/battlecard-builder"
  author: "Slate"
  version: "1.0.0"
---

# Battlecard builder

Turns what you know about a competitor into a one-page card a rep can scan in the minute before a call: what to say when the rival comes up, where the rival is strong and how to respond, where you win with proof, the questions that let the buyer see the difference, and answers to the objections the rival plants. Deal evidence comes first and website research second, so the card reflects why you actually win and lose. Every statement about the competitor carries a source and a check date, and a fairness check runs before handover, because reps repeat cards to buyers and buyers forward them. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Build a battlecard for <competitor>", "competitive cheat sheet", "how do we beat <competitor>", "what do reps say when a prospect brings up <rival>", "objection handling against <rival>", "refresh our battlecards", "we keep losing to <rival>".
- Before a sales kickoff, after a competitor launch or price change, or when a new rival starts showing up in deals.
- Not for the market-level picture of where you win: use `competitive-positioning`.
- Not for a public comparison page: use `alternatives-page-builder`.
- Not for objections that aren't about one competitor: use `objection-handling-guide`.

## What you need

Required:
- **The competitor** and its domain. One card per competitor; one per segment when the rival behaves differently in enterprise and SMB.
- **Your positioning and proof**: value props, customer results you're allowed to name, your pricing. From Brand Kit or the user.

Strongly recommended:
- **Deal evidence**: why you won and lost against this rival, from call notes or transcripts, closed deals with loss reasons, or rep anecdotes. Aim for at least 3 wins and 2 losses. With none, build from research, label the card "research only" and list what to collect.

Optional:
- An existing card to update, review excerpts, your company's rules on comparative claims, the reps who'll use it (for wording).

## Data and tools

- **In Slate:** Brand Kit gives your positioning, products, differentiators and competitor list. Web research reads the rival's homepage, pricing, docs, changelog and its own comparison pages. Calls (app only) find where prospects mentioned the rival, with their objections and phrases quoted and timestamped. HubSpot sync (app only) gives closed deals, with loss reasons and the competitor involved where your CRM records them. Knowledge Base (app only) holds existing cards, case studies and decks. Artifacts keep the card so the team works from one version.
- **With the Slate MCP server:** `get_brand_context` for your side. `web_research` with `action: "scrape"` for pricing, docs and changelog pages, and `action: "google_search"` for launches, coverage and the rival's own comparison pages. `create_artifact`, `update_artifact` and `share_artifact` to keep and share the card. Calls, HubSpot and the Knowledge Base aren't available through MCP: paste call notes or an export of closed deals.
- **Without Slate:** the agent's web search and fetch for competitor facts; deal evidence pasted from call notes, transcripts or a CRM export (deal, outcome, competitor, reason, date); review excerpts pasted, since review sites usually block plain fetches.

## Procedure

1. **Set the scope.** One competitor, one segment, an owner, and a review date 90 days out. Put them at the top of the card.
2. **Start with deal evidence.** List each won and lost deal involving the rival with its stated reason, in the buyer's words where you have them. Group into patterns with counts ("lost on the CRM integration: 3 of 7 losses"). A reason seen in one deal is an anecdote: it can shape a discovery question, not a claim.
3. **Gather competitor facts, dated.** From the rival's own pages: what it sells, who it targets, pricing model and limits, recent launches. From customers: review themes with three or more independent mentions. Record a URL and check date for each fact and grade it on the evidence ladder in `references/claims-check.md`. Only verified and customer-reported facts go on the card.
4. **Write "Where they win" honestly.** Two to four real strengths, each with the response: concede and move on, reframe to what this buyer needs, or qualify out early. A rep surprised by a rival's strength loses the room.
5. **Write "Where we win".** Three to five points, each as fact, why it matters to this buyer, and what to say or show, with a proof point (a named customer result, a demo moment, a doc link). No proof, no line.
6. **Write landmine questions.** Three to five discovery questions that let the buyer find the difference themselves ("How often does your team change a workflow without waiting on IT?"). Each must be true about your product and imply nothing false about theirs.
7. **Write traps and objections.** What the rival tells buyers about you (from calls and its comparison pages), then the 3–6 objections heard most in these deals. Answer each in three moves: acknowledge, ask a question, answer with proof.
8. **Write the pricing note.** Like for like: same billing period, same seat count or usage, same currency, with the check date and source. If their price isn't public, write "not published: ask what they were quoted". Never estimate it.
9. **Write the quick dismiss.** One sentence for when the rival comes up in passing, plus one question that moves the talk to where you win.
10. **Run the fairness check** in `references/claims-check.md` on every line that mentions the competitor. Rewrite or delete what fails, and add a "Don't say" list of tempting claims that are unsupported, outdated or disparaging.
11. **Cut to one page**: 400–700 words, bold labels, no paragraph longer than two lines.

## Output

```markdown
# Battlecard: <You> vs <Competitor> (<segment>)
Owner: <name> · Checked: <date> · Review by: <date>
Evidence: <N> deals, <N> calls, <N> sources · Confidence: <high / medium / research only>

**Quick dismiss:** <one sentence> → Ask: "<question>"

## Who they are
What they sell, who they win with, pricing model (as of <date>, source).

## Where they win, and what to do
- **<strength>**: <fact, source>. → <concede / reframe / qualify out>: "<talk track>"

## Where we win
- **<advantage>**: <fact>. Why it matters: <impact for this buyer>. Say or show: "<talk track>". Proof: <customer, number, link>.

## Landmine questions
1. "<question>"

## Traps and objections
| They or the buyer say | Response | Proof |

## Pricing (as of <date>)
| | Us | Them | Source |

## Don't say
- <claim>: <why: unverified / outdated / disparaging>

## Sources
- <fact>: <URL or deal>, checked <date>
```

## Quality checks

- Every competitor fact has a URL or deal reference and a check date.
- Deal patterns show counts; anecdotes aren't presented as patterns.
- "Where they win" has at least two honest entries.
- Every "where we win" point has proof a rep can use with a buyer.
- Pricing compares like with like and carries its date.
- Every line about the competitor passed the fairness check.
- A rep finds the quick dismiss and the top objection within 10 seconds.
- The card shows its review date.

## Common mistakes

- **Feature tables instead of talk tracks.** Reps need what to say and what to ask, not a matrix.
- **Trash talk.** "Their product is a mess" makes the rep look small and can be disparagement. State facts and acknowledge strengths.
- **Website-only cards.** Without win/loss evidence the card guesses why you win. Say so and collect the evidence.
- **"They don't have X" from a page that doesn't mention X.** Not listed is not absent. Check their docs, or write "not listed on their pricing page as of <date>".
- **Stale pricing.** One wrong price and reps stop trusting the whole card.
- **One card for every segment.** A rival can be strong in enterprise deals and weak in small ones.

## Related skills

- `competitive-positioning`: the market-level picture behind the cards.
- `competitor-teardown`: a full read of the rival before writing.
- `competitor-pricing-tracker`: keep the pricing section current.
- `win-loss-analysis`: the deal evidence a card is built on.
- `objection-handling-guide`: objections beyond one competitor.
- `alternatives-page-builder`: the public version of the comparison.
