---
name: headline-generator
description: "Generates 20-30 headline options from one tight brief, spread across eight angles, scores each on a 10-point rubric with hard fails for unsupported claims and clickbait, and returns the top picks from different angles with a matching subheadline and what to test first. Works for page heroes, section heads, email subject lines, ad headlines and article titles. Use when someone asks for headline ideas, hero options, a better title, subject lines, hooks, or which headline is best."
license: MIT
compatibility: "Any AI agent. Nothing to connect; the user supplies the brief or the page."
metadata:
  title: "Headline generator"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit and Web research in the Slate app"
  homepage: "https://slatehq.com/skills/headline-generator"
  author: "Slate"
  version: "1.0.0"
---

# Headline generator

Produces many headline options for one clear brief, then judges them the way an editor would: by clarity, specificity, relevance, believability and distinctiveness, with hard fails for anything the page can't back up. The result is a short list from different angles, each with the subheadline it needs and a note on what to test, instead of ten near-synonyms of the first idea. Most weak headlines come from a vague brief, so the skill writes the brief first. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience, voice and product facts.

## When to use

- "Give me headline ideas", "10 options for the hero", "which headline is better", "punch up this title", "subject lines for this email", "ad headlines", "hooks for this campaign".
- A page, email, ad or article where the headline is the open question and the rest is roughly settled.
- Not for SEO title tags and meta descriptions: use `title-meta-rewriter`.
- Not for Google Ads responsive search ad sets: use `responsive-search-ads`.
- Not for social post openers: use `linkedin-post-writer` or `x-thread-writer`.
- Not when the real problem is the offer or the promise: use `value-proposition` first.

## What you need

Required:
- **Placement**: hero, section head, email subject, ad, article title. It sets the job and the length.
- **The promise**: what the reader gets, in one sentence.
- **The reader**: who, and what they already know.

Ask for, or assume and state:
- **Proof available**: numbers, customers, results, awards. A headline may only claim what proof supports.
- **Awareness stage**: unaware, problem-aware, solution-aware, product-aware, ready to buy. Default from the placement: cold ads are problem-aware; email to customers is product-aware.
- **Voice** and words to avoid.
- **Constraints**: character limit, a keyword that must appear, legal limits.
- **The current headline** and any results it has.

## Data and tools

- **In Slate:** Brand Kit gives audience, voice, products and differentiators. Web research reads the page the headline sits on and competitor headlines for the same topic.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` for the page, and `action: "google_search"` to see the headlines readers already meet for the topic.
- **Without Slate:** the user pastes the brief or page; the agent's web search for competitor headlines.

## Procedure

1. **Write the brief in six lines**: placement and limit, reader, awareness stage, promise, proof, voice. If any line is a guess, say so. A headline can't be better than its brief.
2. **Collect raw material.** Exact customer phrases for the pain and the outcome, the specific numbers you may use, the mechanism (how it works, in plain words), and the claim every competitor makes (so you avoid it).
3. **Generate 20-30 options across the eight angles** below, 3-4 per angle, varying length and structure. Skip angles that don't fit the awareness stage, and say which you skipped.
4. **Apply hard fails first.** Remove any option that claims something the proof doesn't support, breaks the character limit, promises a payoff the page doesn't deliver, clashes with the voice, or would mislead a reader.
5. **Score the rest** on the 10-point rubric. Score honestly; most first drafts land at 5-7.
6. **Pick the short list**: the top 5, with at most two from any angle. Mark one recommendation and two test challengers from different angles.
7. **Pair each finalist** with a subheadline that does one job (mechanism, audience or proof) and check the CTA still matches the promise.
8. **Write the test note**: the control, the challenger, the metric and the cheapest place to test first.

## Decision rules

**The eight angles**

| Angle | Pattern | Fits awareness |
|---|---|---|
| Outcome | Get [result] without [cost or pain] | Problem- and solution-aware |
| Pain reversal | Stop [named pain] | Problem-aware |
| Mechanism | [Result] because/with [how it works] | Solution-aware, crowded categories |
| Proof | [Measured result] in [time], for [who] | Product-aware; needs a sourced number |
| Audience call-out | For [specific who] who [situation] | Any; narrow audiences |
| Contrast | [Category] without [the known annoyance] | Solution-aware |
| Belief | A claim the reader could disagree with | Unaware and problem-aware |
| Question | The question the reader is already asking | Search and email; only if the page answers it |

**Scoring rubric (0-10)**

| Criterion | Points | Full marks when |
|---|---|---|
| Clear | 0-3 | Understood in one read with no context |
| Specific | 0-2 | Has a concrete noun, number or scene |
| Relevant | 0-2 | Uses the reader's words and stakes |
| Believable | 0-2 | Every claim is backed by proof you have |
| Distinct | 0-1 | A competitor couldn't use it unchanged |

8-10: shortlist. 6-7: rewrite once and rescore. Under 6: drop.

**Length by placement** (starting points; check the platform's current limits): page heroes usually work at 6-12 words; Google Ads headlines allow 30 characters; for email subjects, put the point in the first 35-40 characters because phones cut the rest; article titles for feeds and search, keep the topic in the first half.

## Examples

Made-up brief, illustrative copy. Placement: hero for a time-tracking app for design agencies. Reader: agency owners who lose billable hours. Proof: one customer recovered about 6 billable hours per designer per month (made-up number for this example). Stage: problem-aware.

| Option | Angle | Score | Note |
|---|---|---|---|
| Time tracking that works for you | Outcome | 3 | Vague; any tool could say it |
| Stop losing billable hours to forgotten timers | Pain reversal | 9 | Their pain, specific, supportable |
| Bill every hour your designers work | Outcome | 8 | Clear; lacks the mechanism |
| Timers that start themselves when a file opens in Figma | Mechanism | 8 | Picture-able; check it's literally true |
| Agencies recover 6 billable hours per designer a month | Proof | 7 | One customer isn't "agencies": rewrite as a named case or drop |
| Revolutionize your agency's productivity | None | Fail | Empty claim, buzzword |

Recommended: "Stop losing billable hours to forgotten timers", subheadline: "Timers start when a design file opens and stop when it closes, so every hour lands on the right client." Challenger: the mechanism headline, to learn whether "how" beats "pain" for this audience.

## Output

```markdown
## Headlines: <placement>, <date>
Brief: placement/limit | reader | stage | promise | proof | voice

### Short list
| # | Headline | Angle | Score | Subheadline | Notes |
Recommended: #<n>, because ...

### Test
Control: ... Challenger: ... Metric: ... Cheapest place to test: ...

### All options (scored)
| Headline | Angle | Clear | Specific | Relevant | Believable | Distinct | Total |

### Removed by hard fails
- "<headline>": <reason>
```

## Quality checks

- The six-line brief is written down, with guesses labelled.
- At least five angles are represented before scoring.
- Every number or claim in a shortlisted headline has a source the user gave.
- The short list has no more than two options from one angle.
- Each finalist has a subheadline, and the page's CTA still matches it.
- Character limits are checked for the placement.
- No buzzwords, no puns that cost clarity, no exclamation marks.

## Common mistakes

- **Ten synonyms of one idea.** "Save time", "Save hours", "Get time back" is one option. Vary the angle, not the verb.
- **Clever over clear.** Wordplay needs the reader to work; most readers won't. Clear wins unless the brand is built on wit.
- **Claims the page can't pay off.** A curiosity headline that leads to a generic page raises bounces and burns trust.
- **Ignoring awareness.** A product-name headline means nothing to a reader who doesn't know the category yet.
- **Testing word swaps.** "Get" versus "Grab" rarely moves anything measurable. Test angles.
- **Judging alone.** The writer's favourite is often the cleverest, not the clearest. Score against the rubric, then test.

## Related skills

- `landing-page-copy`: the full page around the winning headline.
- `homepage-rewrite`: when the headline is the homepage hero.
- `value-proposition`: when no headline works because the promise isn't clear.
- `cta-optimizer`: the button that has to match the headline.
- `title-meta-rewriter`: search titles and descriptions.
- `ab-test-designer`: sample size and duration for the headline test.
- `message-testing-panel`: screen angles on simulated buyer personas before spending real traffic.
