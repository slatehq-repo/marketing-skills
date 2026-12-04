---
name: value-proposition
description: "Builds a value proposition for one customer segment from evidence: the jobs they are trying to get done, their pains and gains ranked by weight, today's alternative, and the product's pain relievers and gain creators, checked for fit. Then writes the one-liner, a short paragraph, three proof-backed pillars and versions for the homepage, sales and email, each scored for specificity and proof. Use when someone asks for a value proposition, a value prop canvas, why customers should choose us, a one-liner, or says our messaging is generic."
license: MIT
compatibility: "Any AI agent. Customer quotes, reviews or call notes make it much better; without them the canvas is marked as assumptions."
metadata:
  title: "Value proposition"
  category: "Copywriting and messaging"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit and Web research in the Slate app"
  homepage: "https://slatehq.com/skills/value-proposition"
  author: "Slate"
  version: "1.0.0"
---

# Value proposition

Builds the reason a specific customer should choose you, from the jobs they are trying to get done, the pains in the way and the gains they want, compared with what they do today. Each pain and gain is ranked and sourced, each is matched to something the product actually does, and only the matches you can prove become the value proposition. The output is a one-liner, a paragraph, three pillars with proof and ready versions for each channel, so the same promise shows up on the homepage, in sales calls and in email. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audiences, products and competitors.

## When to use

- "Write our value proposition", "what's our value prop for <segment>", "fill in a value proposition canvas", "why should customers pick us", "our messaging is generic", "give me a one-liner".
- A new product or segment, a repositioning, or messaging that sales and marketing describe differently.
- Not for the competitive frame and category choice: use `positioning-statement`.
- Not for the full message hierarchy across every audience: use `messaging-framework`.
- Not for headline variations once the promise is clear: use `headline-generator`.

## What you need

Required:
- **One segment**: role, company type or customer situation. One pass per segment; a value proposition for "everyone" fits no one.
- **The product**: what it does, in plain words, and its real limits.

Ask for, or assume and state:
- **Customer evidence**: quotes, interview notes, call notes, reviews, win and loss reasons, survey answers. The more, the better; without any, everything is marked as an assumption.
- **The alternative**: what this segment uses today (a competitor, spreadsheets, an agency, a hire, doing nothing).
- **Proof**: results with numbers, named customers, demos you can show.
- **Claims to avoid**: legal limits, words the team has banned.

## Data and tools

- **In Slate:** Brand Kit gives audiences with their pains, goals and objections, products, differentiators and competitors. Web research reads competitor pages and public reviews so you can see which claims are already taken.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` on competitor homepages and pricing pages, and `action: "google_search"` to find reviews and forum threads in the category.
- **Without Slate:** the user pastes customer quotes, notes and the product description; the agent's web search for competitor claims. If there's no customer evidence at all, say the result is a hypothesis to test.

## Procedure

1. **Fix the segment** in one line. If the user names several, do the most valuable one first and list the rest.
2. **List the jobs.** Write each as verb + object + context, in the customer's words: "get month-end numbers to the board without a weekend of spreadsheets". Separate functional jobs (the task), emotional jobs (how they want to feel) and social jobs (how they want to be seen). Keep 3-6.
3. **List and rank pains.** Obstacles, risks and bad outcomes around the jobs. Score each for severity (1-3) and frequency (1-3); weight = severity x frequency. Tag the evidence: strong (heard from three or more customers), some (one or two), assumed.
4. **List and rank gains.** Required (must have to consider you), expected (normal for the category), desired (would love), unexpected (didn't know to ask). Rank by how much they move the decision.
5. **Describe the alternative.** What the segment does today, what it costs them in money, time and risk, and why they haven't switched. This is what your value proposition is measured against.
6. **Map value.** For each pain or gain with weight 6 or more, write the product capability that relieves or creates it, and label it: only us, better than the alternative, same as the alternative (table stakes), or not addressed.
7. **Check fit.** The value proposition is built from the top three rows labelled "only us" or "better" that have proof. If none exist, the difference is in the how (speed, simplicity, focus on this segment, service): say that plainly. Rows marked "not addressed" go to the product team, not into the copy.
8. **Write the statements**: the one-liner, a 40-60 word paragraph, three pillars (benefit headline, how it works in one line, proof), and channel versions. Use the customer's words from step 2.
9. **Score every statement** with the rubric below and rewrite anything under 8.
10. **Plan validation.** Show the one-liner to 5-10 people in the segment for ten seconds and ask them to say what the product does and for whom. If they can't, rewrite. Record what you hear; never report results you didn't get.

## Decision rules

**Statement rubric** (0-2 each, 10 points; ship at 8 or more):

| Test | 0 | 2 |
|---|---|---|
| Specific | "Grow your business" | Names the job and the result |
| Different | A competitor could sign it | Only you could say it |
| Provable | No evidence | Proof you can show today |
| Customer-worded | Internal jargon | Phrases customers actually use |
| Repeatable | Needs explaining | A buyer could repeat it to a colleague |

**One-liner formats** (pick the one that reads most naturally):
- [Outcome] for [segment], without [pain of the alternative].
- [Product] helps [segment] [do the job] so they can [gain].
- For [segment] who [situation], [product] [does what], unlike [alternative], which [limitation].

## Examples

Made-up company, illustrative copy: payroll software for restaurant groups.

Top pain (severity 3, frequency 3, strong evidence): "Tips and split shifts come out wrong, and I fix paychecks by hand on Sunday night." Alternative: a general payroll tool plus a spreadsheet for tips. Mapped capability: tip pooling and split-shift rules built in (better than the alternative; proof: one named customer case).

- Before: "The all-in-one people platform for modern businesses." Score 2: not specific, not different, not provable.
- After: "Payroll for restaurant groups that gets tips and split shifts right, so managers stop fixing paychecks on Sunday night." Score 9: the one point lost is proof, until the customer case is published.

## Output

```markdown
## Value proposition: <segment>, <date>
Evidence used: <sources, how many quotes/calls/reviews>. Assumptions marked (A).

### Customer profile
Jobs: ...
| Pain | Severity | Frequency | Weight | Evidence |
| Gain | Type (required/expected/desired/unexpected) | Evidence |

### Today's alternative
<what they use, what it costs, why they stay>

### Value map
| Pain or gain | What the product does | Label (only us/better/table stakes/not addressed) | Proof |

### Statements
One-liner: ... (score x/10)
Paragraph: ...
Pillars:
1. <benefit> | <how> | <proof>
2. ...
3. ...

### Channel versions
Homepage headline and subheadline: ...
Sales opener (30 seconds, spoken): ...
Cold email line: ...
Ad headline: ...

### What we won't claim, and why
### Gaps for the product team
### Validation plan
```

## Quality checks

- One segment only, named in the title.
- Every pain and gain has an evidence tag; assumptions are marked.
- The alternative is named, including "doing nothing" when that's the real competitor.
- Every pillar has proof you can show today, or is marked as needing it.
- Every statement scored 8 or more on the rubric.
- No superlatives you can't prove: "best", "leading", "#1".
- The channel versions say the same thing in different lengths, not different things.

## Common mistakes

- **Starting from features.** A list of capabilities is a spec sheet. Start from the job and the pain, then find the capability.
- **Ignoring the alternative.** Value is the difference from what they do today, not from nothing.
- **Claiming table stakes.** "Secure" and "easy to use" are expected in most categories; they rarely decide anything.
- **One value proposition for every segment.** The CFO and the analyst feel different pains; write separate passes.
- **Your words, not theirs.** "Revenue intelligence" may be your category; your buyers may say "know which deals will close".
- **Testing with colleagues.** People who know the product can't run the ten-second test.

## Related skills

- `positioning-statement`: category, competitive alternatives and the frame the value proposition sits in.
- `messaging-framework`: roll the pillars out across audiences and channels.
- `icp-and-personas`: define the segment before you start.
- `review-voc-mining`: collect customer language from reviews first.
- `homepage-rewrite`: put the value proposition on the homepage.
- `headline-generator`: more ways to say the one-liner.
- `message-testing-panel`: screen the statements on simulated buyer personas before testing with real buyers.
