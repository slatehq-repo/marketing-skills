# House rules for drafting, linking and checks

Read this before drafting (step 5) and again for the measured checks (step 9). The brand's own style guide wins any conflict; record the override once in the package.

## Writing

- **Answer first.** The first two or three sentences of the article answer the query. Each H2 opens with a sentence that answers the heading. Question headings get a 40–60 word answer that makes sense with nothing around it: name the subject in full, no "it", "this" or "as mentioned above".
- **Sentences.** 25 words at most; most between 12 and 20. Vary the length on purpose.
- **Paragraphs.** Two to four sentences. One idea each.
- **Say it once.** A claim appears once at full strength. Later sections build on it; the FAQ answers different questions rather than restating the body.
- **Specific over general.** Numbers with sources, named tools and methods, real roles and outcomes. "Cut reporting from a day to an hour" beats "saves time" only if it's true and sourced; otherwise describe the mechanism.
- **Buyer language.** Use the words buyers use in reviews, forums and calls. Use the product and category names exactly as the brand does, every time.
- **Second person and contractions** unless the brand's voice says otherwise.
- **No em dashes** unless the brand's voice uses them; use a period, comma, colon or parentheses.
- **Positive phrasing** by default; keep negation where the meaning needs it.
- **Hedge honestly.** Use "can", "helps", "is designed to" for product statements that depend on setup. No guarantees the product doesn't make in writing. Keep legal disclaimers exactly as supplied.
- **No emoji or pop-culture references** in B2B copy unless the voice guide allows them.

### The product in the article

Order: the problem, why it happens, what it costs, how the product helps, proof. One or two mentions outside a dedicated section. Never borrow a feature from a sibling product or a roadmap. Link to case studies rather than pasting them.

### Evidence

Every statistic names its source at the figure and links to the original. Prefer original research, official documentation, government and regulator data, standards bodies and named experts' own work. Never cite a direct competitor as an authority. Never round, combine or "update" a number to fit a sentence. A quote must add something a paraphrase can't, and must be real and attributed.

## Flags

| Flag | Use when | Resolved by |
|---|---|---|
| `[VERIFY: claim]` | A claim has no confirmed source yet | The fact check: source it or cut it |
| `[NEEDS INPUT: what, from whom]` | A first-party fact, number or quote is missing | The named person |
| `[BRIEF DEVIATION: reason]` | The draft departs from the approved brief | The editor |
| `[CANNIBALISATION RISK: URL]` | Another page of yours targets the same intent | The editor or SEO lead |
| `[RESTRICTED CLAIM: rule]` | A sentence touches a claim the brand restricts | Rewrite, or the person who owns the rule |
| `[VISUAL: type \| what it shows \| alt text]` | An image, chart or screenshot belongs here | The designer, or a capture |

Editing never removes a flag. Each open flag appears in the package with its location and owner.

## Links

### Internal
- Plan them in the outline: section, destination, anchor, purpose. Discover destinations from the brand's list, then the sitemap, then a site search. Never invent a URL.
- About one per 200–300 words, at the first natural mention in the planned section; never forced.
- Not in headings, the TL;DR or image captions. One link per destination. Never two links in one sentence.
- Anchors: 2–6 descriptive words, varied. Never "click here", "read more" or a bare URL.
- Never link the primary keyword to another page.
- Link up to the relevant pillar page when one exists.
- Each destination should return 200 without redirecting and shouldn't be set to noindex, where you can check.

### External
- A link on every statistic, at the figure or the source's name.
- A 401, 403, 429 or network error means "unverified", not "broken": try again or read the page another way before keeping the link. A 404, 410, 5xx or a redirect to an unrelated page means remove or replace.
- Follow the brand's rules for nofollow and new tabs.

### CTA
Use the brand's CTA text and destination exactly. CTAs are counted separately from internal links. Place them where interest peaks: after the section that shows the problem's cost, and at the end.

## On-page and answer-engine basics

- One H1 (it may differ from the title tag). No skipped heading levels.
- Title 60 characters or fewer, keyword near the start, a year only when the content changes by year.
- Meta description 155 characters or fewer: the answer or outcome plus a reason to click.
- Slug: short, lowercase, hyphenated, keyword-based; no dates unless the site uses them.
- Primary keyword in the H1, the first 100 words and at least one H2, in natural phrasing.
- TL;DR of 4–6 bullets drawn from the article as written, placed after the H1.
- FAQ: H2 "Frequently asked questions", each question an H3 with a self-contained answer of 40–80 words. FAQ structured data, if used, mirrors the visible questions exactly and is generated after the prose is final.
- Comparisons in tables; definitions in one sentence; steps numbered.
- Author, reviewer and updated date from the brand or as placeholders. Never invent a credential.
- Tables written out in full with a caption below. Alt text: one descriptive sentence, no keyword stuffing.

## Measured checks (step 9)

Run each on the final file. Record pass, fail or not run, with the location of every failure.

| Check | How to measure | Pass |
|---|---|---|
| Headings | Count H1s; walk the levels | One H1, no skipped level |
| Title and meta | Count characters | 60 or fewer; 155 or fewer |
| Keyword placement | Search H1, first 100 words, H2s | Present in all three |
| Sentence length | Split on sentence ends; count words | None over 25 |
| Dashes | Search for the em dash and the en dash used as punctuation | Zero, unless the voice allows |
| Banned words | Search the brand's list plus the stock-phrase list in the `humanizer` skill | Zero |
| Links | Request every URL | All 200; unverified ones listed |
| Originality | Compare against every page read in research for runs of 8+ identical words | Zero runs; close paraphrase judged by reading |
| Product mentions | Count outside the product's own section | Within the limit |
| Flags | Search for `[VERIFY`, `[NEEDS INPUT` and the rest | Every one listed in the package |
| TL;DR and FAQ | Count bullets; read answers alone | 4–6 bullets; answers stand alone |

A script, a text editor's search or a careful manual count all work. Say which you used. A check you didn't run is "not run", and the label stays "draft".
