---
name: original-research-report
description: "Plans, analyses and writes up original research (a survey, a study of your own product data, or an analysis of a public dataset): the research question, method and analysis plan before any data is collected, cleaning and analysis with sample sizes and margins stated, one defensible headline finding, and a report with a visible methodology, charts and copy-ready stats others can cite. Use when someone asks for a state-of-the-industry report, a survey report, a benchmark report, a data study, original research, or statistics that journalists and AI assistants will quote."
license: MIT
compatibility: "Any AI agent. Needs the user's data (a survey export, aggregated product data or a public dataset). A spreadsheet or code tool helps with analysis; web search helps to check what research already exists."
metadata:
  title: "Original research report"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "create_sheet, import_csv_to_sheet, get_sheet_rows, manage_sheet_columns, execute_sheet, web_research, create_artifact, get_brand_context (Slate MCP); Sheets, Web research, Knowledge Base, Artifacts and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/original-research-report"
  author: "Slate"
  version: "1.0.0"
---

# Original research report

Takes a research idea from question to published report: what to study and why nobody has answered it, how to get data that can carry the claim, how to clean and analyse it without cherry-picking, and how to write it up so one finding travels and the method holds up when a journalist or a competitor checks it. Generic prompts jump to "key findings" and round 38% up to "nearly half"; this skill fixes the analysis plan before the data arrives, states the sample size next to every percentage and refuses to invent a single data point. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write up our survey results", "state of <industry> report", "benchmark report from our product data", "we want original research", "a data study for links and PR", "stats people will cite".
- Planning a study before fieldwork, or rescuing one where the data is already in.
- Not for writing the questionnaire itself: use `survey-designer`.
- Not for coding open-text answers or NPS comments into themes on their own: use `survey-analysis`.
- Not for choosing a press angle and pitching journalists: use `digital-pr-data-story`.
- Not for whitepapers and guides built on existing knowledge: use `long-form-content`.

## What you need

Required:
- **The question or topic**, and who the report is for (buyers, practitioners, press).
- **The data source**: a survey (own list, panel or partner), aggregated product data, or a public dataset. If no data exists yet, the output of this skill is a study plan, not a report.

Ask for, or assume and state:
- **The data itself** when it exists: the raw export with one row per respondent or record, plus the questionnaire or data dictionary.
- **Fieldwork or data period**, **who was included and how they were found**, and **any weighting**.
- **Constraints**: privacy rules for product data (minimum group size, no customer named), deadline, and whether a sponsor or the company's own category is involved (that goes in the disclosure).
- **Format**: default a web report of 1,500–3,000 words with charts, plus a short summary for social and sales.

## Data and tools

- **In Slate:** Sheets holds the raw responses and does bulk work over rows with AI columns, for example coding open-text answers into themes you defined. Web research searches for studies that already answer the question and reads public dataset pages. Knowledge Base holds past reports and uploaded exports. Artifacts keep the report draft and share it for review. Brand Kit gives the audience and positioning for the framing.
- **With the Slate MCP server:** `create_sheet` (it creates a grid when you omit `gridId`), then `import_csv_to_sheet` with that `gridId` and the CSV text to load a survey export; `get_sheet_rows` to read it back; `manage_sheet_columns` with `action: "add"` and `execute_sheet` to run an AI column over open-text answers; `web_research` with `action: "google_search"` to check for existing studies and `action: "scrape"` to read them; `create_artifact` for the report; `get_brand_context` for audience and positioning.
- **Without Slate:** a spreadsheet, or Python or R, for the analysis; the agent's web search for existing research. Nothing here needs paid data, but nothing can replace the dataset itself: the skill never fills gaps with estimated or synthetic data.

## Procedure

1. **Frame the question.** Write one primary question and 3–5 sub-questions, each with the story or decision it feeds. Search for existing studies on the same question. If a recent, credible one exists, change the population, the angle or the depth rather than repeating it.
2. **Choose the source and define the population.** In order of strength: aggregated product data (behaviour, not opinion), a survey of a defined group, a public dataset nobody has cut this way. Write down who is in scope, how they were found, the period and the expected sample size. Check the sample-size table in `references/methods-and-numbers.md`: if the planned sample can't support the cuts you want, reduce the cuts or grow the sample now.
3. **Write the analysis plan before looking at the data.** List the metrics, the segments to compare, the comparisons that would count as a finding and the minimum group size. This stops the hunt for whichever cut looks most dramatic.
4. **Collect or receive the data,** and record fieldwork dates, the total collected, sources and any incentive offered.
5. **Clean and log every exclusion.** Remove duplicates, out-of-population respondents, speeders (completed in under a third of the median time), straight-liners on grid questions and failed attention checks. For product data, drop test accounts and internal users. Record each rule and how many it removed. Never drop records because their answers are inconvenient.
6. **Analyse.** Start with counts and percentages for every question, each with its base ("of 412 respondents who use AI tools"). Then the planned cuts. Report a difference between groups only when it passes the test in the reference file; otherwise say the groups are similar. Don't report percentages for groups under 30; flag groups of 30–99 as directional. One survey wave shows a snapshot, not a trend; correlation is written as "teams that do X also tend to Y", never "X causes Y".
7. **Pick the headline.** Score candidate findings on four things: surprising to the audience, defensible (sample, margin, wording), relevant to the reader's work, and sayable in one sentence. Choose one headline stat and 3–5 supporting findings. Word numbers honestly: 38% is "more than a third", never "nearly half"; "most" means over 50%.
8. **Write the report.** Summary first (the headline and supporting findings with numbers), then one section per finding with a heading that states the takeaway, a chart and one sentence saying what to notice. Choose charts by the job: bars for comparing groups, lines only for real time series, stacked bars for scale questions. Then the methodology section, a copy-ready stat box with the citation link, and the full data tables in an appendix. Use the templates in the reference file.
9. **Disclose.** State who ran and paid for the study, the sample and how it was found, dates, weighting, exclusions, the margin of error (or why there isn't one) and limits. If the company sells in the category it studied, say so.
10. **Prepare the cuts and the record.** One-line stats for social and sales, a 150-word summary for the newsletter, and the "last updated" date. Save the cleaned dataset, the analysis plan and the exclusion log with the report so every number can be reproduced.

## Output

```markdown
# <Report title: topic, population, period>
Last updated <date>. Method: <n> <population>, <fieldwork dates>. [Methodology](#methodology)

## Summary
- Headline: <stat, with base>
- <3–5 supporting findings, each with its number and base>

## <Finding stated as a takeaway>
<chart> <one sentence on what to notice> <2–4 short paragraphs>

## Methodology
Who, how found, n, dates, weighting, exclusions (with counts), margin or why none, sponsor and conflicts, limits.

## Stats you can cite
- "<sentence with number>" Source: <Company>, <report name>, <year>, <URL>

## Appendix: data tables
| Question | Answer | % | n |
```

Before data exists, deliver the study plan instead: question, sub-questions, population, source, sample target, analysis plan, timeline and risks.

## Quality checks

- Every percentage shows or links to its base and n; no percentage reported for a group under 30.
- Every comparison called a difference passed the significance check; the rest are described as similar.
- The analysis plan was written before the data was examined, and any extra cut is labelled exploratory.
- Exclusions are listed with rules and counts; nothing was dropped for its answers.
- No number is estimated, interpolated, synthetic or taken from memory.
- Wording matches the number (no "nearly half" for 38%).
- The methodology names the sponsor and any conflict of interest.
- Product data is aggregated so no customer can be identified (each group meets the agreed minimum size).

## Common mistakes

- **Leading questions or a hand-picked sample** that make the headline foregone. Fix the method before fieldwork; analysis can't repair it.
- **Cherry-picking cuts.** Testing twenty segments guarantees one dramatic difference by chance. Stick to the plan and label extras exploratory.
- **Hiding the method.** A report without n, dates and recruitment won't be cited by anyone careful.
- **Calling one wave a trend** or a correlation a cause.
- **Margins for opt-in samples presented as exact.** Say the figure is approximate, or explain why there is no margin.
- **Burying the finding.** Readers and journalists read the summary and the stat box; put the headline there in one sentence.

## Related skills

- `survey-designer`: write the questionnaire before fieldwork.
- `survey-analysis`: code open-text answers into themes with counts.
- `digital-pr-data-story`: choose the press angle and pitch the finished study.
- `infographic-brief`: turn the headline findings into a visual.
- `content-repurposing`: cut the report into posts, emails and threads.
- `content-to-cms-publisher`: publish the report page.
