---
name: digital-pr-data-story
description: "Designs a data study or survey that journalists will cite and link to: finds the story a beat is missing, writes the headlines first, picks the data source (product data, commissioned survey, public data, observed data), sets sample sizes and cuts, checks for bias, and plans the study page, press materials and embargoed launch. Use when someone asks for a digital PR campaign, a data-led PR idea, original research for backlinks, a survey journalists will cover, a link-earning study or an annual report concept."
license: MIT
compatibility: "Any AI agent. Web search helps to read recent coverage and check whether the number already exists; a survey tool or panel, or access to your product data, is needed to run the study itself."
metadata:
  title: "Digital PR data story"
  category: "SEO: links and authority"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, keyword_research, get_brand_context, import_csv_to_sheet, manage_sheet_columns, execute_sheet, create_artifact (Slate MCP); Web research, Live AI search, Semrush, Sheets and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/digital-pr-data-story"
  author: "Slate"
  version: "1.0.0"
---

# Digital PR data story

Plans a study that earns coverage and links because it gives journalists a number they can't get anywhere else. It works backwards from the story: what a beat's writers keep covering, which number is missing from their articles, and which headlines your data could support whichever way the results fall. Only then does it choose the data source, sample, questions and cuts, and plan the page and launch that turn coverage into links. The output is a go/no-go study plan, not a survey dropped into the void. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the study stays close to what you sell.

## When to use

- "Digital PR campaign", "data-led PR", "original research for backlinks", "a survey journalists will cover", "what study should we run", "annual report idea", "we have product data, can we turn it into PR".
- When link building has stalled on outreach alone, or a category has no trusted source for its numbers.
- Not for analysing results and writing the report: use `original-research-report`.
- Not for writing the question set in detail: use `survey-designer`.
- Not for building the press list or writing individual pitches: use `media-list-builder` and `journalist-pitch`.
- Not for comment on today's news: use `newsjacking-planner`.

## What you need

Required:
- **What you sell and to whom**, in two sentences. The study must sit next to it.
- **Data you can access**: product or usage data (and whether your terms allow aggregate use), a customer or newsletter audience, budget for a survey panel, or none.

Ask for, or assume and state:
- **Target outlets**: trade press, national press, regional press or newsletters. Default: trade press first, national as stretch.
- **Budget and time**: default 6–8 weeks from approval to launch.
- **Spokesperson**: who will be quoted and can take interviews.
- **Past studies**: what you've published before and how it performed.

## Data and tools

- **In Slate:** Web research reads recent coverage on the beat and checks whether a number already exists. Live AI search shows what ChatGPT, Perplexity, Google AI Overviews, Claude and Gemini answer to the study's question today and which statistic they cite; an old or weak statistic there is a gap your study can fill. Semrush keyword data shows demand for "<topic> statistics" searches, a sign writers look for sources. Sheets code open-text answers and compute cuts row by row. Brand Kit holds the audience and positioning.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` (`"<topic>" survey`, `"<topic>" statistics`, news results for the beat) and `action: "scrape"` to read articles; `web_research` with `action: "llm_search"` (`query`, optional `platforms`) to see what the engines answer and cite; `keyword_research` with `view: "overview"` and `view: "related"` (`keyword_type: "questions"`) for statistics demand; `import_csv_to_sheet`, `manage_sheet_columns` and `execute_sheet` to code responses; `create_artifact` for the plan.
- **Without Slate:** web search and fetch for the coverage review, each AI assistant asked directly, a spreadsheet for analysis, a survey tool or panel provider for fieldwork.

## Procedure

1. **Read the beat.** List 10–20 target outlets and writers. For each, read what they published in the last three months on your topic: which numbers they quote, from whom, and how old those numbers are. Note recurring arguments ("is remote work killing productivity?") and missing numbers ("nobody knows what mid-size firms spend on X").
2. **Write the headlines first.** Draft 8–10 headlines the study could produce. Keep the ones that are a single specific claim, interesting whichever way the result falls, and relevant to the outlets' readers. A hypothetical "Half of finance teams still close the books in spreadsheets" passes; "Companies value efficiency" fails.
3. **Choose the data source** from the options in `references/study-design.md`: your product data, a commissioned panel, your own audience, combined public data, observed data, or a scored index. Prefer data only you have; it's harder to copy and easier to defend.
4. **Score the concept** 1–5 on newsworthiness, credibility, brand relevance, feasibility and repeatability (can it run every year). Go when the total is 18 or more and credibility is at least 3. Below that, revise the headline set or the source.
5. **Design the measurement.** Map every headline to the question or metric that answers it. Set the sample using the table in the reference: about 1,000 responses for national consumer claims, 300–500 for a B2B audience, at least 100 per subgroup you plan to report. Plan the cuts that create extra stories: region (regional press), industry, company size, role, age group.
6. **Check for bias before fieldwork.** Remove leading and double-barrelled questions, balance answer scales, screen respondents properly, and drop any headline that only works if your product category wins. Pilot with 20–30 respondents or a small data pull and fix what confuses.
7. **Plan the analysis.** Decide in advance what you'll report and how; report findings that cut against you too. Flag any base under 100 and never headline it.
8. **Plan the study page**, the asset that earns the links: key findings first (one sentence and one chart each), methodology (who, when, how many, how recruited, weighting, question wording), charts with embed code and credit line, downloadable data or chart pack, named author, publish date and next update date. Put it on your main domain, linked from relevant product and blog pages.
9. **Plan the launch.** Press release with the strongest finding in the headline; a spokesperson quote with a view, not a slogan; regional or vertical versions for the cuts; an embargoed exclusive to one priority outlet 24–48 hours ahead, then the wider list; one follow-up per writer. After launch, ask outlets that cite without linking for a link (`unlinked-mentions`).
10. **Set the measures:** coverage pieces, linking domains to the study page, mentions without links, AI engines citing the statistic, and referral visits. Check at 2, 6 and 12 weeks.

## Output

```markdown
## Data story plan: <working title>, <date>
Verdict: <go / revise / no-go>, score <n>/25.

### The gap
What the beat covers, which number is missing, evidence (links to recent articles, what AI engines cite now).

### Headlines (ranked)
1. <headline> — metric or question that answers it — target outlets

### Data and method
Source: <…>. Sample: <n>, subgroups <…>, fieldwork <dates>. Margin of error or base-size caveat: <…>.
Bias checks done: <…>.

### Study page outline
<sections, charts, methodology, embed and download plan>

### Launch plan
| Date | Step | Owner |
Embargo and exclusive: <outlet>, <timing>. Regional or vertical versions: <…>.

### Measures
| Measure | Target at 12 weeks | Source |
```

## Quality checks

- Every "missing number" claim is backed by links to recent coverage that lacks it.
- Every headline maps to a specific question or metric, and works whichever way the result falls.
- Sample sizes are stated per subgroup; no headline rests on a base under 100.
- The methodology section names who, when, how many, how recruited and how weighted.
- Product data is aggregated and anonymised, with small groups suppressed, and its use fits your terms and privacy policy.
- No finding is pre-written; illustrative headlines are labelled as hypotheses.

## Common mistakes

- **Starting with the survey.** Questions written before the headlines produce data nobody covers.
- **Self-serving findings.** A headline like "most marketers need better [our category]" is ignored or mocked; journalists check who paid for it.
- **Tiny samples sold as national truth.** 150 responses can't carry a "Britons think" headline.
- **Burying the method.** Editors reject studies without a visible methodology.
- **Launching on a PDF.** Gated reports and PDFs earn fewer links than an open page with embeddable charts.
- **One-off studies.** A yearly series becomes the source writers return to; plan the second edition from the first.

## Related skills

- `original-research-report`: analyse the results and write the report.
- `survey-designer`: write the questionnaire.
- `media-list-builder`: the writers and outlets to pitch.
- `journalist-pitch`: a pitch tailored to one writer.
- `press-release`: the release for launch day.
- `linkable-asset-ideas`: other assets if a study isn't feasible.
- `unlinked-mentions`: turn coverage without links into links.
