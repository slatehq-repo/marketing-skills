# Gate checklists, verdict rules and finding format

Read this while running gates 1–3, 5–7 and when deciding the verdict. Gate 4 has its own file, `ai-tell-audit.md`.

## Gate 1: brief adherence

| Check | Pass when | Severity if it fails |
|---|---|---|
| Reader | Vocabulary, examples and assumed knowledge fit the briefed reader | Halt |
| Format and intent | The piece is the briefed type (how-to, list, comparison) and answers the briefed query | Halt |
| Angle | The briefed angle appears in the opening and is developed in the section the brief named | Revise |
| Outline | Briefed H2s present in order, or each deviation flagged with a reason | Revise |
| Primary keyword | In the title, H1, first 100 words and at least one H2, in natural phrasing | Auto-fix |
| Required entities | Present at the briefed placement and depth, not only mentioned | Revise |
| Internal links | Briefed destinations present, anchors close to the briefed ones, all live | Auto-fix (missing) or revise (wrong destination) |
| Avoid list | None of the brief's banned topics, phrases or claims | Halt for a restricted claim; otherwise revise |
| Length | Within 20% of the target, or the writer explained the difference | Revise |
| CTA | The briefed text and destination, exactly | Auto-fix |

Finding format: "The brief said <X> (section <n>); the draft <did Y> at <location>. Fix: <Z>."

## Gate 2: facts and claims

### What to extract
Every sentence that could be wrong: statistics and percentages, money, dates and durations, named studies and reports, quotes, named people and their roles, customer names and outcomes, product capabilities, integrations and pricing, competitor features and pricing, "first", "only", "largest", "leading", "#1", legal and regulatory statements, statements about how a platform behaves ("Google ranks…").

### How to check each
1. Open the cited source. Does it exist, and does it say this, in matching context: same year, region, population, definition and unit?
2. Is it the original? A blog citing a survey is not the survey. Trace to the original and cite that.
3. No citation: search for the original. Found: add it. Not found: the claim is unsupported.
4. Product claims: check the product's own pages, docs or approved proof. Roadmap items must be labelled as such or cut.
5. Competitor claims: the competitor's current pages, with the date checked. Never from a third-party roundup alone.
6. Quotes: a transcript, recording or the person's own published words.

### Patterns that signal invention
- A precise figure (decimals, odd percentages) credited to a named firm, where the report can't be found or doesn't contain it.
- A quote attributed to a real person that appears nowhere else.
- A customer story about a company with no public trace, or a real company with an outcome it never published.
- A link that returns 404, redirects to a homepage, or loads a page on another topic.
- "Studies show", "research suggests", "experts agree" with no study named.
- A feature, integration or price the product's own site doesn't list.
- A date or version number that doesn't match the vendor's changelog.

Any of these is a halt until the claim is sourced, corrected or removed. "The writer is sure" is not a source.

### Source quality
Prefer original research with a stated method, official documentation, government and regulator data, standards bodies, and named experts' own published work. Content-marketing pages that cite those are leads to the original, not sources. A direct competitor is never cited as an authority. Sources older than about three years on fast-moving topics need a newer one, or a note on why the old one still holds.

For more than about ten claims, or any regulated topic, hand the list to `fact-checker` and copy its verdicts into this gate.

## Gate 3: structure and clarity

- **Opening.** Search content answers the query in the first 100 words. Long-form states its thesis by word 250. Fails: welcome-to-our-blog openings, history first, a tour of what the article will cover, a definition copied from a dictionary.
- **Order.** Read the H2s alone as a list of questions. Do they come in the order the reader would ask them? If the answer the reader came for is in H2 4, move it up.
- **Section openers.** Each section's first sentence answers its heading.
- **Balance.** No section more than three times another with similar work to do; no section that's a heading and 80 words. Either develop it, merge it or cut it. Imbalance that reflects real importance stays, and the structure should make that visible.
- **Flow.** Each paragraph extends or turns the one before. Disconnected paragraphs are bullets pretending to be prose.
- **Specifics.** Every "many teams", "significant results" or "industry leaders" becomes a named example or number, or goes.
- **Ending.** A next step, a decision or a sharpened claim. Not a recap and not "the future is bright". A CTA comes after the ending, not instead of it.
- **FAQ.** Answers stand alone and don't repeat the body word for word.

## Gate 5: voice

Judge each dimension against the voice rules, using paired examples where the rules have them.

| Dimension | What to look at | Typical drift |
|---|---|---|
| Vocabulary | Preferred and forbidden terms; product and category names as the brand writes them | Industry-default words replace the brand's ("users" where the brand says "customers") |
| Rhythm | Sentence and paragraph length against the brand's samples | Everything settles into medium-length sentences |
| Stance | Three to five places where the draft recommends, warns or judges | Commitment softens into "it depends" and "both have merits" |
| Register | Formality for the surface (blog, docs, landing page, email) | Blog posts that read like whitepapers, or the reverse |

Sampling: first 200 words, two paragraphs from the middle 60%, last 200 words. If the ends pass and the middle fails, report "voice drift in sections <n>–<m>" with three concrete fixes.

Without voice rules, say so, judge against the surface's usual register, and offer to write the rules down (`brand-voice`) once the team confirms them.

## Gate 6: search and answer-engine basics

Title 60 characters or fewer; meta description 155 or fewer; one H1; no skipped heading levels; slug short and readable; primary keyword placed naturally; a 40–60 word self-contained answer under each question heading; FAQ answers of 40–80 words that stand alone; tables for comparisons; alt text that describes the image; internal links live, descriptive, not in headings; structured data, when present, matching the visible content. For a published URL, a page audit gives most of this in one pass.

## Gate 7: mechanics

Typos and grammar; spelling variant matches the market (US or UK, applied consistently); product names capitalised exactly; numbers formatted consistently; no doubled words; no leftover flags (`[VERIFY`, `[NEEDS INPUT`, `[VISUAL`, `[BRIEF DEVIATION`) unless they're listed as open; no placeholder text or bracketed notes to self; no chatbot lines; dashes, quotation marks and heading case per house style; banned words removed; every link resolves.

## Verdict rules

| Verdict | When |
|---|---|
| **Halt** | Any gate 1 failure on reader, format or intent; any unsupported, false or restricted claim; a run of eight or more words copied from another page without quotation and credit; a structure that needs a rewrite rather than an edit |
| **Revise** | No halts, but structure, voice or AI-tell problems beyond quick inline repair: three or more different strong AI tells in the samples, voice drift across a section, missing answers under question headings, a section that needs developing |
| **Ship with fixes** | Only auto-fix items remain (keyword placement, title length, a broken link with a known replacement, typos) |
| **Ship** | Nothing open, every source opened, every gate run or explicitly waived by the editor |

An open `[VERIFY]` or `[NEEDS INPUT]` flag on a published claim blocks "ship". A gate that didn't run is listed under "Not checked"; the verdict can't be "ship" while a halt gate is "not run" unless the editor waives it in writing.

## Writing findings

Good:
- "Facts, halt. Para 2 under 'Why it matters': '62% of B2B buyers…' credits <source>, which reports 26% for a different question (buyers who contacted sales first). Fix: correct the figure and the wording, or cut."
- "Voice, revise. Sections 4–5 switch from 'customers' (voice rule 3) to 'users' 11 times and soften every recommendation to 'it depends'. Fix: restore the term; give the recommendation in the first sentence of each section."
- "Structure, revise. 'How to calculate coverage' is 1,100 words; 'Common mistakes' is 90 words with one item. Fix: split the calculation section at the worked example; give mistakes three items or fold it into the FAQ."

Not useful: "Feels generic." "Could be punchier." "Not sure about the tone here."

## Running the gate as a process

- One named owner per piece makes the call; other reviewers advise.
- Order cheap to expensive: brief, facts, structure, AI tells, voice, final read. Early halts save the most time.
- Rough timing for a 1,500-word article: about 5 minutes on the brief, 10–30 on facts depending on how many claims, about 10 on structure, about 5 each on AI tells and voice, 5 on the final read.
- Keep a log: piece, gate, failure class, fix. Review it monthly. A check that hasn't caught anything real in three months comes out; a failure that reached readers gets a new check.
- When three or more of the last ten pieces fail the same check, write one line: "<n> of the last 10 pieces failed <gate> for <reason>; recommend <brief field / writer note / prompt change>."
