---
name: survey-designer
description: "Designs a short, unbiased survey from the decision it must inform: the research questions, who should answer and how many answers the precision needs, each question mapped to a research question with the right type (screener, single or multiple choice, rating scale, ranking, number, open text), neutral wording and complete options, a logical order with branching, consent and privacy text, the invitation, a pilot plan and an analysis plan written before anything is sent. Use when someone asks to create a survey, write survey questions, design a customer feedback form, an NPS or CSAT survey, a market research or pricing questionnaire, or to review a survey for bias."
license: MIT
compatibility: "Any AI agent. The survey itself runs in a form or survey tool. In Slate, the Brand Kit fills in audiences, products and competitors, and the survey is kept as an Artifact for review."
metadata:
  title: "Survey designer"
  category: "Customer research and voice of customer"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_artifact (Slate MCP); Brand Kit, Calls and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/survey-designer"
  author: "Slate"
  version: "1.0.0"
---

# Survey designer

Writes a survey that people finish and that produces numbers you can act on. It starts from the decision, turns it into research questions, and keeps only the survey questions that answer one of them, each with the right type, neutral wording and complete answer options. It also settles who should answer and how many answers you need, writes the consent text and the invitation, and plans the pilot and the analysis before anything goes out. Most bad surveys fail before the first question: no decision behind them, the wrong people asked, or questions nobody tested. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audiences, products and competitors.

## When to use

- "Create a survey for…", "write survey questions", "a customer feedback survey", "an NPS survey", "CSAT after support tickets", "a pricing questionnaire", "review our survey for bias".
- Before a pricing, positioning or roadmap decision that needs numbers; to measure how common the themes from interviews are; to set up a recurring satisfaction measure.
- Not for running and reading a product-market fit survey: use `pmf-survey`.
- Not for analysing answers you already have: use `survey-analysis`.
- Not for planning a data study journalists will cite: use `digital-pr-data-story`, which hands the questionnaire to this skill.
- Not for finding out why people act as they do, in their own words: use `jtbd-interview-guide`.

## What you need

Required:
- **The decision** the survey informs, in one sentence.
- **Who answers**: customers, trial users, churned customers, prospects, event attendees or a bought panel.

Ask for, or assume and state:
- **Channel**: email link, in-product, panel or after an event. In-product surveys get one to three questions.
- **Length budget**: default 10 questions or fewer, under 5 minutes.
- **What is already known**: interview themes, call quotes or reviews. Answer options come from them; without them, plan a few interviews first or allow more open answers.
- **Segments to compare**: plan, company size, tenure, role.
- **Anonymity**: anonymous, or linked to the account so answers can be joined to usage. Say which in the consent text.
- **Incentive, tool and region**: data protection rules shape the consent text.

## Data and tools

- **In Slate:** Brand Kit gives audiences, products and competitors for screeners and answer options. Calls (app only) shows the words customers use, which make better answer options than internal labels. Artifacts keep the survey and share it for review. The survey itself runs in a survey tool.
- **With the Slate MCP server:** `get_brand_context` for audiences, products and competitors; `create_artifact` to save the draft for review.
- **Without Slate:** the user's notes on the audience and product, any interview notes or quotes, and a survey tool (Google Forms, Typeform, Tally, SurveyMonkey, Qualtrics, or an in-product survey tool).

## Procedure

1. **Write the research questions.** Three to six things you need to learn to make the decision. Under each, write what result would change the decision ("if more than 30% of churned customers pick X, we fix X before Y"). Deciding this before fieldwork stops the results being read to fit.
2. **Check a survey fits.** Surveys measure how common something is; they explain little about why. If you can't yet list the likely answers to a question, interview five to eight people first or keep that question open.
3. **Decide who and how many.** Define the population and how you'll reach it, and write down who that misses (emailing active users misses everyone who left). For a percentage within about ±10 points you need roughly 100 answers; within ±5 points, roughly 400, per segment you want to compare. Divide by the expected response rate (the user's past surveys, or the pilot) to get the number of invitations.
4. **Draft the questions.** One survey question per piece of information a research question needs. Pick the type with `references/question-guide.md`. Ask about behaviour in a set period ("in the last 30 days") rather than habits or the future. One idea per question, neutral wording, options that cover every answer once, and separate options for "Other (please specify)", "None", "Don't know" and "Prefer not to say" where they apply.
5. **Order the questions.** Screeners first, with a kind exit for people who don't qualify. General before specific, behaviour before opinion, any standard measure (NPS, CSAT) before questions that could colour it, sensitive and demographic questions last, then one optional open question. Randomise option lists with no natural order; keep every scale running the same direction.
6. **Add branching** only where groups need different questions, for example a "what's the main reason for your score?" follow-up shown to everyone, but a "what would make you stay?" question only to people planning to leave.
7. **Check the length.** Allow about 10–15 seconds per closed question and 30–60 seconds per open one. Over budget: cut questions that don't map to a research question, not the ones that are hard to answer.
8. **Write the consent and privacy text** at the top: who is asking and why, how long it takes, whether answers are anonymous, how they will be used and stored, the incentive and its terms, and a contact. Collect no personal data you won't use, and don't ask for sensitive information (health, ethnicity, religion) unless the decision needs it and the law allows it.
9. **Write the invitation** from a named person, with the time needed and the incentive, plus one reminder.
10. **Plan the pilot**: 5–10 people from the audience, two or three of them thinking aloud. Check finishing time, questions that confused, and options that were missing (an "Other" chosen by more than 10% means options are missing). Fix, then send.
11. **Write the analysis plan**: for each question, how it will be reported, which segments it will be cut by, and how open answers will be coded (`survey-analysis`), plus the thresholds from step 1.

## Output

```markdown
## Survey: <name>, for <audience>, <date>
Decision: <one line>. Channel: <…>. Target answers: <n> (precision ±<x> points); invitations: <n>.

### Research questions
1. <question> → changes the decision if <threshold>

### Consent text
<text>

### Questions
| # | Question | Type | Options | Logic | Required | Research question |

### Invitation and reminder
<text>

### Pilot plan
<who, how many, what to check>

### Analysis plan
| Question | Report as | Cut by | Threshold |
Coverage gaps: <who the survey misses>.
```

When reviewing an existing survey, list each problem with the rule it breaks and a rewritten question.

## Quality checks

- Every question maps to a research question; none is there out of curiosity.
- No question asks two things, leads, or uses internal jargon.
- Options cover every answer exactly once, and numeric ranges neither overlap nor leave gaps.
- Scales are balanced, labelled and run the same direction.
- Estimated time fits the budget for the channel.
- Consent text says who, why, how long, anonymity, use, storage and contact.
- The sample size and its precision are stated, with who the survey misses.

## Common mistakes

- **Asking about the future.** "Would you pay $49 a month?" predicts little. Ask what people do and pay today.
- **Leading wording.** "How much did our new dashboard help you?" assumes it helped. Ask whether it did, then how.
- **Agree/disagree grids.** People tend to agree. Ask about the thing directly ("How easy was setup?") with labelled options.
- **Too long.** Every extra minute loses answers, and the people who stay are the most engaged, which skews results.
- **Surveying whoever is easy to reach.** Active users can't tell you why others left.
- **Rewording a standard question.** Change the NPS or CSAT wording and you can no longer compare with past results or benchmarks.

## Related skills

- `survey-analysis`: code the open answers and report the results.
- `pmf-survey`: the product-market fit survey and how to read it.
- `jtbd-interview-guide`: interview first when you don't know the likely answers.
- `interview-synthesis`: turn interview themes into answer options.
- `original-research-report`: write up a survey as a published study.
- `digital-pr-data-story`: shape a survey journalists will cite.
