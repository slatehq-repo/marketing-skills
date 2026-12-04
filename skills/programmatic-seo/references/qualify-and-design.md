# Qualify and design

## The five tests

The default answer is no. Run every test and write the result down.

### 1. Real data per page

Each page needs facts that differ from its siblings and that a reader would value on their own: prices, specs, counts, ratings, steps, examples, measurements. As a working guide, 15 or more fields per row makes a competent page and 30 or more a deep one, but population matters more than count: 25 fields filled for 90% of rows beat 50 fields filled for 30%.

Test: pick one row and ask whether a reader who sees only that page learns something useful. If not, the set is filler.

### 2. Real demand

Individual searches can be small (10–100 a month) if the total across the set is meaningful. Sample 20–50 instances of the pattern and pull their volume.
- As a working rule, if the 20 biggest instances total under about 5,000 searches a month, the set rarely repays the build, unless each visit is valuable (B2B integrations, high-ticket services).
- Check that the searches are real: open the results page for a few sampled instances. If the top results don't match the pattern at all, the "volume" is a keyword-tool artefact.

### 3. Intent the data can answer

Pages win when the searcher wants facts presented well: "[software] pricing", "[template type] template", "[city] average rent". They lose when the searcher wants judgement or advice the data can't give: "should I…", "why is A better than B". For judgement-heavy patterns, write editorial pages for the top few instances instead.

### 4. A refresh cadence you can staff

Match the plan to how fast the data changes: prices and availability weekly or daily, statistics quarterly, fixed facts never. If volatile fields can't be refreshed on time, either drop them from the template or don't build the set.

### 5. Review capacity

Someone must read sampled pages, fix failures and run refreshes, in budgeted hours. As a rough guide from teams that run large sets: about half a person to one person per 10,000 pages for ongoing review and fixes, more for volatile data. No owner, no program.

### Verdict

- All five pass: go.
- One fails: narrow the scope until it passes (fewer rows with deeper data, only the instances with demand, only the stable fields).
- Two or more fail: recommend against, with the editorial or smaller alternative.

## Data sources, strongest first

| Source | Why it holds up | Watch for |
|---|---|---|
| First-party (your product, transactions, customers' public outputs) | Nobody else has it; it grows as the business runs | Consent and privacy in how it was collected |
| Expert-curated (your team tests, reviews or measures) | The curation is the moat | Scales only at expert speed |
| Licensed datasets | Exclusive licences are hard to copy | Licence terms on redistribution |
| Combined sources (several datasets joined into a view nobody else offers) | The join logic is the value | Pipelines break when a source changes |
| Public or scraped data, enriched | Only the enrichment is yours | Legal review of terms; easy to copy |

Rewritten public text (encyclopedia entries, competitor copy) with no added data is the pattern that fails first.

## Designing the dataset

- **Required vs optional fields.** Define the minimum set a row needs before it gets a public page. Every optional field has a render rule: show the section when filled, hide it when empty.
- **Computed fields.** Averages, ranks within a category, comparisons with the category median, price bands. They add analysis to every page without new source data.
- **Related-row fields.** The 5–15 most similar rows by attribute, computed once; they power sibling links.
- **Update tags.** Static, slow or volatile per field, so refreshes touch only what changes.
- **Field documentation.** Source, update tag and population rate per field, kept with the Sheet.

## Template patterns

- **Answer first.** The first 100–200 words give the specific answer for this row: the number, the verdict, the steps. Search engines and AI answers both quote the top of the page. Cut "Welcome to our page about…" openings.
- **Consistent H2s.** The same section set on every page, each filled from data, each opened by a 40–60 word summary paragraph a search engine could quote.
- **Variable density.** Sparse rows hide empty sections (never "N/A" walls or empty headings); rich rows collapse secondary detail.
- **Distinct titles and descriptions.** Use a distinguishing field ("…from <price>", "…<count> examples") rather than the name alone, so titles aren't clones.
- **Structured data from the same fields** that render the page (Product, SoftwareApplication, Article, FAQPage only for real questions, BreadcrumbList), validated on a sample.
- **Link slots.** Breadcrumb; hub; 5–15 sibling links from the related-row field, with varied anchor text; 3–5 related editorial pages; a link to the money page that fits the intent.
- **Trust signals.** Sources for factual claims, a visible updated date, an author or owner where the topic needs one.

## The three-page test

Render three rows from different parts of the dataset and read them side by side. If you can't tell them apart on substance (only the names differ), surface the fields that vary most in the opening and the H2s, or accept that the data can't support the set.
