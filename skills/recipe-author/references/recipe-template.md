# Recipe template and worked example

Read this at step 5 (drafting steps) and step 7 (review gates). In Slate, copy the document structure from an existing recipe (`query_recipes` with `view: "detail"`); the wording patterns below go inside each step.

## Step template

Every step uses the same three parts.

```markdown
## Objective
<One or two lines: what this step achieves, and what it works from: the inputs <input name> and the documents <document name> written by earlier steps.>

## What to do
### 1. <First action>
- <Instruction with a concrete rule: which data, which tool, which threshold.>
- <What to do when the data is empty or a tool returns nothing.>
### 2. <Second action>
- ...

## Output
Write <what> to <document name>.
```

Rules of thumb:
- Name the tool where it is used ("Search Google for the target keyword with web research"), not in a list at the top.
- Put numbers in the rules: "the top 5 organic results", "pages updated in the last 12 months", "flag any claim without a source".
- End the last step with the deliverable's exact structure (headings or table columns), so every run produces the same shape.

## Input design

| Input | Type | Required | Default | Help text (what the runner sees) |
|---|---|---|---|---|
| Target keyword | text | yes | — | The search the page should rank for, as people type it |
| Country | select | no | the Brand Kit's main market | Market for search data |
| Content type | select (guide, comparison, landing page) | no | guide | Shapes the outline |
| Notes for this run | long text | no | empty | Anything unusual: a product launch, a claim to avoid |

Input types available: text, long text, URL, number, yes/no, select (with options), date, file, Brand Kit, JSON. Keep required inputs to what the runner actually knows; everything else gets a default.

## Review gate wording

A gate pauses the run until a person approves. Tell the reviewer exactly what to check:

```text
Review before publishing: check the title and meta description lengths, that every statistic has a source link, and that no competitor is named in a claim. Approve to create the CMS draft; reject with a note to stop here.
```

Put gates before: publishing or creating CMS drafts, sending messages, changing tracked prompts or topics, and any step whose output a client will see unedited.

## Graceful degradation wording

Add to any step that reads first-party data or an earlier step's document:

```text
If <the data> is empty or unavailable, write one line saying what is missing and why it might be, then continue with <the fallback evidence>. Only stop if nothing at all can be produced, and say so plainly.
```

## Worked example: content brief recipe (structure only)

Inputs: target keyword (required), country (optional, default from Brand Kit), content type (optional, default guide).

| # | Step | Reads | Tools | Writes | Gate |
|---|---|---|---|---|---|
| 1 | Research the results page and AI answers | target keyword, country | Web research (Google results, page scraping), live AI answers | research notes | no |
| 2 | Size the topic | target keyword, research notes | Semrush or Ahrefs keyword data | keyword map | no |
| 3 | Find internal links | keyword map | Pages (Search Console metrics per page) | link list | no |
| 4 | Write the brief | research notes, keyword map, link list, Brand Kit | — | content brief (final) | yes: editor checks angle and outline before it goes to a writer |

What makes it better than a generic prompt: step 1's rules name what to extract from each top result (page type, H2s, word count, questions answered, freshness), step 2 sets which keywords make the cut (same intent as the target, not a competitor brand term), and step 4 fixes the brief's sections so every brief looks the same.

## Before publishing

- Run the draft once with the real example's inputs and put the result next to the past deliverable.
- Every section of the past deliverable appears in the new one, or the recipe says why it was dropped.
- The run finished without waiting on missing data.
- The input form makes sense to someone who wasn't in the conversation.
