---
name: pmf-survey
description: "Runs and reads a product-market fit survey built on the 'very disappointed' question (the 40% test): who is eligible to answer, how many answers each segment needs and the margin of error that comes with them, the core questions in the right order, the score overall and per segment, the main benefit very disappointed users name, what holds back the somewhat disappointed, and a decision on which segment to focus on and what to change before the next survey. Use when someone asks for a PMF survey, the Sean Ellis test, the 40% test, 'do we have product-market fit', 'how would you feel if you could no longer use', or how to read PMF survey results."
license: MIT
compatibility: "Any AI agent. The survey runs in a form or survey tool; a user export with last-active dates and segment fields decides who is eligible and lets answers be split by segment."
metadata:
  title: "PMF survey"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "import_csv_to_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows, create_artifact (Slate MCP); Sheets, Calls, Brand Kit and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/pmf-survey"
  author: "Slate"
  version: "1.0.0"
---

# PMF survey

Runs the product-market fit survey that asks active users how they would feel if they could no longer use the product, and reads it properly. The well-known line is 40% answering "very disappointed", a rule of thumb from comparing startups that grew with those that didn't, not a law. The score swings with who is asked, how many answer and which segment they belong to, so this skill fixes eligibility first, sizes the sample to the precision needed, reports the margin of error with every score, and splits results by segment. The open answers then say what to protect, what to build next and for whom.

## When to use

- "Run a PMF survey", "the Sean Ellis test", "the 40% test", "do we have product-market fit", "how would you feel if you could no longer use…", "read our PMF survey results", "which segment loves us most".
- Before scaling spend on acquisition, after major product changes, when choosing which segment to focus on, or as a quarterly check.
- Not for other surveys (NPS, pricing, market research): use `survey-designer`.
- Not for coding open answers from other surveys: use `survey-analysis`.
- Not for finding which action predicts retention: use `activation-metric-finder`.
- Not for in-depth interviews with the most engaged users: use `jtbd-interview-guide`.

## What you need

Required:
- **A user list** with last-active date, signup date and how often each person used the core product recently.
- **Segment fields** to split by: role, company size, use case, plan, acquisition channel.
- **A survey tool** and a sending channel (email, in-product).

Ask for, or assume and state:
- **The core action** that counts as real use. Default: the product's main action, not a login.
- **Past response rates** for surveys to these users. Default: assume low and run a small pilot.
- **Incentive policy** and whether answers will be linked to accounts (needed to split by usage).
- **Previous PMF scores**, with their eligibility rule, if any.

## Data and tools

- **In Slate:** Sheets imports the answers, codes each open answer into themes with an AI column and computes scores by segment. Calls (app only) let you compare survey themes with what customers say on calls. Brand Kit gives the audiences and segments to split by. Artifacts keeps the report.
- **With the Slate MCP server:** `import_csv_to_sheet` to load the survey export joined with segment fields; `manage_sheet_columns` to add a theme-coding column and `execute_sheet` to run it; `get_sheet_rows` to read results for the counts; `create_artifact` for the report. The survey itself runs in your survey tool.
- **Without Slate:** the survey tool's export and a spreadsheet; the agent codes open answers in batches.

## Procedure

1. **Define who is eligible.** People who have experienced the core product: a common rule is used the core action at least twice, the last time within the past two weeks, and signed up long enough ago to know the product. Exclude employees, friends, investors and test accounts. For team products, survey users, not only buyers, and record each person's account. Write the rule down: changing it later makes scores incomparable.
2. **Size the sample.** The score is a share, so its margin of error at 95% is about 1.96 × √(p × (1 − p) ÷ n). Near 40%: 30 answers give about ±17 points, 100 give about ±10, 400 about ±5. Every segment you want to compare needs its own count. Invitations = answers needed ÷ expected response rate. With a small user base, survey everyone eligible and report the margin.
3. **Build the survey.** First question, word for word: "How would you feel if you could no longer use <product>?" with four answers: very disappointed, somewhat disappointed, not disappointed, and "I no longer use it". Then open questions on: what kind of person benefits most from the product; the main benefit they get; how to make it better for them; and what they would use instead. Keep it under five minutes. Full text, invitation and consent line: `references/questionnaire.md`.
4. **Send it.** From a named founder or product lead, by email or in-product to eligible users only, with one reminder. Use the same small incentive for everyone, or none. Say whether answers are anonymous or linked to the account.
5. **Clean the answers.** Remove ineligible and duplicate responses. Take "I no longer use it" out of the denominator and report that count separately as a churn signal. Score = very disappointed ÷ (very + somewhat + not disappointed).
6. **Score overall and by segment** with the margin of error next to each score. Report the response rate and note that engaged users answer more often, which flatters the score.
7. **Find the segment that cares most.** Compare scores by role, company size, use case, plan, channel and tenure. Read how very disappointed users describe the person who benefits most; that description, checked against the segment scores, is the customer to build and market for.
8. **Read the reasons.** Code the main-benefit answers of very disappointed users into themes with counts: that is the core value to protect and the language for positioning. Then take somewhat disappointed users who name the same main benefit and code what they want improved: that is the next work. Give little weight to requests from not disappointed users; they may never be core customers. (This way of reading the answers was popularised by Superhuman.)
9. **Decide.** If a segment clears 40% with a margin that stays above the line, focus marketing and product on it and confirm with retention curves. If the interval spans 40%, call it unresolved and collect more answers rather than declaring fit. If no segment comes close, work on the core value for the best segment and resurvey after real changes.
10. **Repeat** with the same question wording and eligibility rule each quarter or after major changes, and track the score per segment over time.

## Output

```markdown
## PMF survey: <product>, <date>
Eligible: <rule>. Invited <n>, answered <n> (<rate>). "No longer use": <n> (excluded).

### Score
| Group | Answers | Very disappointed | Margin (±) | Somewhat | Not |
| All | … |
| <segment> | … |

### Who benefits most (very disappointed users' words)
### Main benefit themes (very disappointed)
| Theme | Count | Example quote |
### What holds back the somewhat disappointed (same main benefit)
| Theme | Count | Example quote |
### Decision
Focus segment, what to protect, what to build next, when to resurvey.
```

## Quality checks

- The eligibility rule is written and applied before anyone is invited.
- Every score shows its answer count and margin of error.
- "I no longer use it" answers are excluded from the score and reported.
- The first question's wording matches the standard exactly.
- Theme counts come from coded answers; quotes are verbatim and anonymised.
- Differences smaller than the margins are not called differences.

## Common mistakes

- **Surveying everyone who ever signed up.** Churned and never-active users drag the score down and say nothing about fit.
- **Tiny samples read as precise.** 38% and 42% from 40 answers each are the same result.
- **Rewording the question.** "How likely are you to keep using…" is a different question with a different answer.
- **One blended score.** Fit usually exists in a segment first; the average hides it.
- **Building what the not disappointed ask for.** It pulls the product toward people who don't need it.
- **Treating 40% as proof.** Check it against retention and organic growth before scaling spend.

## Related skills

- `survey-designer`: other surveys, and question design in general.
- `survey-analysis`: code open answers at larger scale.
- `activation-metric-finder`: the behaviour that predicts retention, to set beside the survey.
- `icp-and-personas`: turn the segment that cares most into an ICP.
- `positioning-statement`: position around the main benefit in customers' words.
- `jtbd-interview-guide`: interview the very disappointed users to go deeper.
