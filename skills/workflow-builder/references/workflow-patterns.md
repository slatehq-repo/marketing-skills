# Workflow patterns

Read this when writing the spec (step 2), choosing the shape (step 4) and configuring steps (step 5). Block names below are the step types Slate uses; confirm each one with `get_block_schema` before using it, because the list in your workspace is the one that counts.

## Spec template

Write this before building. Paste the goal line into the workflow description when you save.

```markdown
# <Workflow name>
goal: <one sentence: what this produces, for whom>
trigger: by hand | per sheet row (published) | on a schedule (published)
inputs:
  - <key> | <type> | required/optional | <what it is, example value>
output: <exactly what the last step returns; keys verbatim if the user named them>
sources: <steps and data this calls; flag any connection the workspace lacks>
steps:
  1. <title>: <what it does, which input or step it reads>
definition of done:
  1. <a checkable statement> [check: save receipt | saved config | test run]
open questions: <at most two, or none>
```

Input types: short text, long text, number, single select (with options), JSON, a CSV, text or media file, and a Brand Kit selector. Input keys are lowercase with underscores (`target_keyword`, `competitor_domain`).

## Shapes

| Shape | Use when | Example |
|---|---|---|
| Linear | One item in, one result out | Keyword in → top results scraped → content brief written |
| Loop | The same steps repeat over a list | Sitemap URLs → for each URL: page audit → one-line verdict → combined table |
| Loop + aggregate | Per-item results feed one summary | For each competitor: homepage scrape → positioning notes; then one comparison |
| Condition | Two genuinely different paths | Score at or above 70 → write the brief; below → log "skip" with the reason |
| Loop with condition | Per-item decisions | For each prompt: AI answer → mentions the brand? yes: record the citation; no: record the competitor cited |

Start linear. Add a loop only for a real list, and a condition only when both branches do different work.

## Step families

| Family | Typical steps | Watch out for |
|---|---|---|
| AI | `llm` (analyse, classify, write), `contentHumanizer` | State the output format in the prompt; size the token limit to the job (classification small, long drafts large); a cheaper model for row-by-row extraction |
| Web | `googleSearch`, `webScrape`, `siteMapUrl`, `webResearch`, `llmSearch` (answers from AI engines with citations) | Scraped pages can be empty (blocked, script-rendered); set continue on error inside loops |
| SEO data | `semrushKeywordOverview`, `semrushRelatedKeywords`, `semrushOrganicResults`, `semrushDomainOrganicKeywords`, `ahrefsOrganicKeywords`, `ahrefsKeywordMetrics` | Bare domains only; pick the right country database; each call can use credits |
| Slate data | `getBrandKit`, `aiTrackerInsights`, `pages`, `seoPageAudit`, `screenshotFromUrl` | Brand Kit categories are a list even with one value |
| Flow | `loop`, `condition`, `humanReview` | Condition values are compared as text: write `"70"`, not `70` |
| Code and format | `codeBlock`, `liquid`, `htmlMarkdownConversion` | Use for reshaping only; read earlier steps with bracket access |
| Publishing | `wordpress`, `webflow`, `sanity`, `strapi`, `slateCms`, `googleSheets` | Always behind a `humanReview` step; draft by default |

## References between steps

Steps are numbered `step_1`, `step_2` … in run order.

| You want | Write |
|---|---|
| A run input | `{{ input.target_keyword }}` |
| A step's whole output | `{{ step_2.output }}` |
| A field or list item | `{{ step_2.output.title }}`, `{{ step_2.output[0] }}` |
| The current item inside a loop named `step_1` | `{{ step_1.element }}` |
| The same in a code step | `input['target_keyword']`, `step_2['output']`, `step_1['element']` |

A reference must point to a step that runs earlier. After a loop, `{{ step_N.output }}` (the loop's own name) holds the last body step's output for every item, which is why multi-step loops end with a code step that returns one object per item. After a condition, read the condition step's own output rather than a step that ran on one branch only. Check the saved config (`get_workflow` with `include_config: true`) to see the references exactly as stored.

## Prompts in AI steps

- Put the upstream data in the prompt explicitly: "Here are the top 5 pages for {{ input.target_keyword }}: {{ step_2.output }}".
- Say what to return and in what shape: "Return a Markdown table with columns Page, Angle, Gap. No preamble."
- Say what to do when data is missing: "If the input is empty, return exactly NO_DATA."
- For per-row workflows, return one compact value or a small JSON object the sheet can show.
- Keep brand voice in one place: a Brand Kit step early, referenced by the writing step.

## Test checklist

Run only when the user asks; a test can use credits.

1. Use the user's example input first, then one edge case (an unusual domain, a keyword with few results).
2. Read every step's output in the run, not only the final result.
3. Fail the test if any step returned empty output, an error, a truncated answer, or text that ignores its input.
4. Fix one thing at a time and test once more. Never repeat an identical failing test.
5. Record in the report: inputs used, each step's result in one line, and what still isn't covered.

## Failure classes

| What you see | Usual cause | Fix |
|---|---|---|
| Step error naming a field | Missing or invalid required field | Read the block schema; set an allowed value |
| Empty output from an SEO step | Wrong country database, `https://` in the domain, or a domain with no data | Bare domain, right database; add a fallback |
| Output cut off | Token limit too low for the job | Raise the limit or ask for less |
| Next step can't read the result | Format mismatch (text where JSON was expected) | Tighten the format instruction or add a code step |
| Row blocked in a sheet | A workflow input not bound to a column | Bind every required input |
| Run queued, no steps done | Waiting for a free run slot | Nothing to fix; report the wait |
| Run paused at human review | Waiting for a person | Tell the reviewer; nothing to fix |
| Connection or credential error | Setup, not the workflow | User reconnects the integration |
