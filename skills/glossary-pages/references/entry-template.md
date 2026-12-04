# Glossary entry template

One template for every entry. Approve it on three hand-written entries before any bulk run. Lengths are defaults; a metric with a formula needs more room than a plain concept.

## Fields

| Field | Rule | Length |
|---|---|---|
| `term` | The form people search, singular, sentence case. Aliases go in their own field. | 1–5 words |
| `aliases` | Synonyms and abbreviations, comma-separated. Each appears once in the body. | — |
| `slug` | Lowercase, hyphens, no stop-word removal that changes meaning (`cost-per-lead`). | — |
| `definition` | Starts with the term: "<Term> is …". One idea, no jargon the reader would have to look up. Quotable on its own. | 40–60 words |
| `why_it_matters` | What changes in the reader's work when they understand or track it. Name the role ("for a demand gen manager …"). | 60–120 words |
| `example` | A concrete case with numbers labelled as an example. For metrics: show the calculation step by step. | 60–150 words |
| `formula` | Only for metrics and ratios. Plain text, units stated, plus what counts in the numerator and denominator. | 1–3 lines |
| `confusions` | The term people mix it up with and the difference, in one or two sentences each. | 40–120 words |
| `product_relation` | How the product measures, uses or fixes this, factually. Leave empty when there is no real link. | 0–50 words |
| `related_terms` | 3–6 slugs from the set, same family first. | — |
| `questions` | 2–3 real questions (from question keywords or the results page), each answered in 1–3 sentences. | 40–120 words |
| `meta_title` | "<Term>: definition, formula and examples" or similar; 60 characters or fewer. | — |
| `meta_description` | The definition shortened to 150 characters or fewer. | — |

Total body: 300–700 words for most entries.

## Writer workflow, in outline

Inputs: `term`, `aliases`, `family`, `questions`, `related_terms`, `product_page`, `results_notes`, plus brand context (voice, product facts, words to avoid).

Steps:
1. Read the top three results for the term (Google results, then scrape) and note what they all cover and what they miss. Never copy their sentences.
2. Draft every field above to its rule and length.
3. Self-check: the definition starts with the term; no claim about the product that isn't in the brand context; every related slug is in the input list; the example's numbers add up.
4. Return the fields as JSON with the same keys, so the sheet can map them to columns.

Checker column (a second workflow): takes the entry JSON and returns `pass` or a list of faults: definition over 60 words, missing example, unverifiable claim, a related slug not in the set, duplicate of another term's definition, banned words from the style rules.

## Link rules

- Link the first mention of a related term in the body, not every mention.
- 3–6 links out per entry; at least one link in from another entry or the index.
- One link to a product or feature page only when `product_relation` is filled.
- Anchor text is the term itself, not "click here" or the product name.
- The index page lists every entry A–Z and by family, each with its one-line definition.

## Structured data

Use `DefinedTerm` inside a `DefinedTermSet` for the glossary. Google shows no rich result for it; it tells machines what the page defines. Add `FAQPage` markup only when the questions are visible on the page, and don't expect a rich result from it.

```json
{
  "@context": "https://schema.org",
  "@type": "DefinedTerm",
  "name": "<Term>",
  "alternateName": ["<alias>"],
  "description": "<definition field>",
  "url": "https://<site>/glossary/<slug>",
  "inDefinedTermSet": {
    "@type": "DefinedTermSet",
    "name": "<Brand> glossary",
    "url": "https://<site>/glossary"
  }
}
```

## Review checklist for the pilot

- Would a buyer learn something here they couldn't get from the dictionary definition?
- Is every number either sourced or labelled as an example?
- Does each entry read differently from its neighbours, or are they the same shape with the term swapped?
- Do the links make sense to a reader, not just to a crawler?
