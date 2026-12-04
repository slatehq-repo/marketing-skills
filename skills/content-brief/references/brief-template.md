# Brief template, field by field

Read this when you assemble the brief (step 9 onwards) and when you audit it (step 13). Every field must change what the writer does. If deleting a field wouldn't change the draft, delete it.

## Part 1: the brief

### 1. At a glance
A two-column table, one value per row. Final values only; the evidence lives in Part 2.

| Field | Example (illustrative) |
|---|---|
| Primary keyword | `<keyword>` |
| Volume / difficulty | `<volume>` / `<KD>` (Semrush, US, `<date>`), or "not available" |
| Supporting keywords | 5–12 that share the primary's results page |
| Content type | How-to article |
| Funnel stage | Middle |
| Reader | RevOps manager at a 100–500 person B2B SaaS company, comfortable with CRM admin |
| Target length | 1,600 words (benchmark 1,450, range 1,100–2,300) |
| Angle | One sentence |

### 2. Angle and scope
One or two sentences on the point of view, then two short lists: what this piece owns, and what it leaves to other pages (with their URLs when they exist). If a direct competitor holds a top position, say in one line that outranking it is worth more than the traffic alone; keep the evidence in Part 2.

### 3. Outline
Article H2s, with H3s only where a section has at least two. For each H2:

- **What to cover**: two or three points, in the reader's words.
- **Evidence**: the source, data point, example or screenshot to use.
- **Format**: steps, table, list, prose, comparison.
- **Words**: a budget. Budgets sum to the target.
- **Emphasis tag** where useful: *answer first* (where the search intent lands; precise and skimmable), *differentiator* (invest words here), *credibility* (proof, method, sources), *product* (problem first, then how the product helps, then proof).

Also specify: the intro direction (what the first two sentences must answer), the TL;DR (4–6 bullets, written last, placed first), the conclusion (a specific next step, not a recap) and where the FAQ sits (after the conclusion).

Give the answer-engine instruction once, here: every question H2 opens with a self-contained 40–60 word answer that names its subject in full (no "it" or "this tool" that needs the previous paragraph), followed by depth. Comparisons go in tables. Definitions are one sentence that could stand alone.

Weights by content type:

| Type | Outline shape |
|---|---|
| Cluster article (1,000–2,000 words) | One question answered well; 3–5 H2s; a link up to the pillar page is required |
| Pillar or ultimate guide | Chapter-style H2s that each stand alone; a jump-link summary in the TL;DR; links to every cluster page |
| How-to | Prerequisites first; one action per step; a troubleshooting section with known failure points |
| Listicle | Selection criteria stated; the same fields for every item; a summary table above 7 items; the count in the title matches the items |
| Comparison (X vs Y) | Verdict up front tied to the reader's situation; a criteria table; "choose X if… choose Y if…"; fair and sourced on both sides |
| Opinion or thought leadership | The thesis in one sentence at the top; 3–5 arguments; the strongest counter-argument answered; a named author |

### 4. Entities
Three groups: required, standard, gap. One line each: the entity, why it matters to this reader, where it goes and how deep. See `research-rules.md` for tiering.

### 5. FAQ
Five questions, no answers. Label each **Observed** (exact wording seen in People Also Ask, an AI answer, a forum or a support ticket; name where) or **Derived** (your phrasing of a need you saw). Don't call something People Also Ask unless you saw it there.

### 6. Internal links
A table: anchor text (2–6 words, descriptive, never "click here"), destination URL (confirmed live), section, one-clause reason. Then 1–3 existing pages to update with a link to this one after it's live, each with a suggested anchor. Never link the primary keyword to another page: that tells search engines a different page is the answer.

### 7. External sources
3–5 rows: source name, URL, the exact claim or statistic it supports. Prefer original research, official documentation, government and regulator data, standards bodies and named experts' own work over roundups that quote them. A direct competitor is never a source for a claim.

### 8. Metadata
Title (60 characters or fewer, primary keyword near the start), meta description (155 or fewer: the answer or outcome plus a reason to click), H1 (may differ from the title), slug (short, lowercase, hyphenated, no dates unless the site uses them), schema type. Show each character count. A slug is a recommendation, not a claim the URL exists.

### 9. Claim boundaries
Three lists: **confirmed** capabilities and facts (with where you confirmed them), **must not say** (restricted claims, sibling products' features, guarantees), **needs confirming** (each with what to confirm and who to ask). The writer stays inside the first list.

### 10. Writer notes
Voice in one line plus a pointer to the full voice rules. Words and patterns to avoid. The CTA text and destination, exactly as the brand uses them. Success measures with dates: "position 1–5 for the primary keyword by day 90; cited in at least one tracked AI answer for the main question; 20 demo clicks from the page per month" (illustrative). Pre-publication tasks: anything the writer must verify or collect.

## Part 2: the research record

Compact, never longer than Part 1:

- **Inputs**: each value marked Supplied or Derived, with the evidence for derived ones.
- **Existing-page check**: queries searched, pages read, route chosen and why.
- **Results table**: position, URL, page type, class (competitor / reference / out of scope), included in the length benchmark or excluded and why.
- **Length calculation**: included pages, their counts, the formula, the average, the chosen target and any adjustment.
- **Keywords**: source, market, date; selected terms and the ones dropped (and why).
- **AI answers**: engine, date, what it said, sources cited.
- **Limits**: failed reads, missing metrics, unverifiable claims, anything swapped for a fallback.

If a correction arrives after the brief is written, update the record first, then every value in the brief that depends on it, and bump the version.

## Failure list (run before handing off)

| Symptom in the draft brief | Fix |
|---|---|
| Keyword, word count and deadline only | Fill the outline, angle, entities, links and claim boundaries, or mark a field "writer's call: defend the choice in the draft" |
| Four pages of background around a short outline | Cut what doesn't change the draft; link to research instead of pasting it |
| Format differs from what ranks, with no reason | Match the results page or write the reason |
| No angle, or the angle is "better" or "more complete" | Return to the entity gaps and first-party inputs |
| No internal links, or links invented from URL patterns | Use only URLs you confirmed |
| FAQ questions all labelled Observed with no place named | Relabel the ones you phrased yourself as Derived |
| Success measures that can't be checked ("drive awareness") | Name a position, a citation or a conversion and a date |
| Two writers would produce two different pieces | Tighten the voice note and the avoid list with examples |

## The handoff

1. Deliver the brief with every field filled or explicitly left to the writer.
2. The writer asks questions before drafting; answers go into a new version of the brief, not a chat thread.
3. The writer restates reader, format, length and success measures in three lines.
4. The draft comes back with a note: which fields it met, which it couldn't and why.
5. The editor reviews against the brief: "the brief said X; the draft did Y".
