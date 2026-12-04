# Column design and pilot rubric

Read this at step 2 (cleaning), step 4 (designing each AI column) and step 7 (checking the pilot).

## Normalising the key column

Normalise into a new column and keep the original as typed. De-duplicate on the normalised value.

| Key type | Rule | Example (illustrative) |
|---|---|---|
| Domain | Lowercase; strip `http://`, `https://`, `www.`, any path, query string and trailing slash | `https://www.Example.com/pricing?utm_source=x` → `example.com` |
| URL | Lowercase the host; drop tracking parameters (`utm_*`, `gclid`, `fbclid`); drop the fragment and a trailing slash; keep the path | `https://Example.com/Blog/Post/?utm_medium=y#top` → `https://example.com/Blog/Post` |
| Keyword | Trim spaces, collapse double spaces, lowercase; keep word order | ` CRM  Software ` → `crm software` |
| Company name | Trim; drop legal suffixes (Inc, Ltd, GmbH) only in the matching key, not in the display column | `Acme, Inc.` → match key `acme` |

Invalid rows: empty key, a key that isn't the right type (an email address in a domain column), or an obvious test value. List them in the report; don't silently drop rows the user may want back.

## One workflow per AI column

Shape: input from the key column → evidence step → AI step that answers from the evidence → compact result.

| Question type | Evidence step | Answer format |
|---|---|---|
| Does the site have X (pricing page, free trial, API docs)? | Scrape the homepage, or read the sitemap and match URL patterns | `yes` / `no` / `NOT_FOUND`, plus the URL that proves it |
| What category is this keyword or page? | The keyword's top results, or the page scraped | One value from a fixed list |
| How big is this domain in search? | Semrush or Ahrefs domain overview | A number with its unit and the database used |
| What does the page say about X? | Scrape the page | Up to 25 words, quoted or paraphrased, with the URL |
| Is the brand mentioned in AI answers for this prompt? | Live answers from AI engines | `mentioned` / `not mentioned`, the engine, and the cited URLs |

Prompt pattern for the AI step (write it in your own words for the question):

```text
You are filling one cell in a spreadsheet.
Question: <the single question>.
Use only the evidence below. Do not use prior knowledge.
Evidence: {{ step_1.output }}
Return JSON only: {"answer": <one of: …>, "source_url": "<URL from the evidence>", "note": "<max 15 words>"}
If the evidence does not answer the question, return {"answer": "NOT_FOUND", "source_url": "", "note": "<why>"}.
```

Give two or three short examples of correct answers in the prompt when the categories are subtle. Keep one question per workflow; two questions in one prompt make both answers worse and the retry rules messy.

If the team wants the answer and the source in separate columns, split the JSON into data columns afterwards with a bulk edit. That costs nothing and doesn't re-run the workflow.

## Pilot rubric

Score each AI column on the pilot rows. The thresholds are starting points; agree them with the user before the pilot and keep them in the report.

| Check | How | Pass (starting point) |
|---|---|---|
| Format-valid | Count cells that match the format exactly | Every cell |
| Filled | Cells with an answer, among rows where an answer should exist | 8 in 10 or better |
| Not found vs error | Errors are recorded as errors, not as `NOT_FOUND` | No mix-ups |
| Spot check | Open the source for 5 answers and confirm each | 5 of 5; any invented fact fails the column |
| Source present | Every factual answer has a source URL that opens | Every answer |
| Credits per row | Credits used on the pilot divided by rows | Within the user's budget for the full list |

A column that fails goes back to step 4: improve the evidence step first (most wrong answers come from thin evidence), then the prompt. Re-pilot the same rows so the comparison is fair.

## Cost statement before the full run

Write it as plain arithmetic, with the pilot as the source:

```text
Pilot: <n> rows used <credits> credits (<credits per row> per row) across <n> AI columns.
Remaining: <n> rows × <credits per row> ≈ <credits> credits.
Time: rows run one after another; the pilot took <minutes> for <n> rows.
Reply "yes" to run the remaining <n> rows.
```

Never estimate credits you didn't measure; if the pilot didn't show credit usage, say the cost is unknown and ask whether to run a larger batch first.
