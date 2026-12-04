---
name: editorial-qa
description: "Runs a pre-publish quality gate on a draft and returns one verdict (ship, ship with fixes, revise or halt) with every finding located and tied to the rule it breaks: brief adherence, facts and claims, structure and clarity, an AI-tell audit with counts, brand voice sampled from the start, middle and end, search and answer-engine basics, and mechanical fixes. Use when someone asks to review, QA, proof or check a draft before publishing, asks whether a piece sounds like us, wants an AI content audit, asks if a post is ready to go live, or wants to know why sloppy work keeps shipping."
license: MIT
compatibility: "Any AI agent. Web access is needed to open cited sources and check links; without it those checks are reported as not run, never as passed."
metadata:
  title: "Editorial QA"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, seo_page_audit, mind_grep, create_artifact (Slate MCP); Brand Kit, Web research, Page audit, Brain and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/editorial-qa"
  author: "Slate"
  version: "1.0.0"
---

# Editorial QA

Checks a draft against what it promised (the brief), what's true (its sources), how it reads (structure, AI tells, voice) and what search and answer engines need, in that order, so a draft that fails an early gate goes back before anyone spends time polishing it. The result is one verdict and a short list of findings, each with a location, the rule it breaks and the fix: "the brief said X; the draft did Y", never "I'd prefer". Unverified claims never pass, and a check that couldn't run is reported as not run. In [Slate](https://slatehq.com) it also reads your Brand Kit, so voice is judged against your rules rather than the reviewer's taste.

## When to use

- "Review this draft", "QA this before it goes live", "is this ready to publish", "does this sound like us", "AI content audit", "proofread this beyond typos".
- AI-drafted, agency or freelance content before publication; a batch of programmatic pages.
- "Sloppy work keeps shipping": set the gate up and find which upstream step lets failures through.
- Not for rewriting the piece: findings go back to the writer, and AI-tell findings go to `humanizer`.
- Not for verifying every claim in depth: use `fact-checker`; this gate spot-checks and halts on failures.
- Not for a live page's technical and on-page SEO: use `onpage-seo-audit`.
- Not for line edits on copy that's already sound: use `copy-editing`.

## What you need

Required:
- **The draft**: pasted, a file, or a staging URL.

Ask for, and say which gates can't run without them:
- **The brief.** Without it, gate 1 is "not run" and the review says so.
- **Voice rules**: the brand's voice guide or two or three pieces the team considers on-voice. Without them, voice is judged against the surface's usual register and labelled as such.
- **Product facts and restricted claims**: what the product does today, what must not be said.
- **The surface and reader**: blog, docs, landing page, email; who reads it.
- **House style**: spelling variant, dashes, heading case, banned words.

## Data and tools

- **In Slate:** Brand Kit gives voice, products, audience and CTAs. Web research opens every cited source and the staging or live URL. Page audit checks a published or staged URL's title, meta description, headings and structured data. Brain holds the team's past editorial decisions and corrections, which stay binding. Artifacts keeps the full report.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` (`url`) for sources and the draft's URL, and `action: "google_search"` (`query`) to trace an uncited claim to its origin; `seo_page_audit` with `url` for a staged page; `mind_grep` to search past editorial decisions; `create_artifact` for the report.
- **Without Slate:** the voice guide and product facts pasted in; the agent's web fetch to open sources and test links; a manual on-page checklist for title, meta and headings.

## Procedure

1. **Set the scope.** List what you have and which gates can run. Note the surface, reader and house style. For a batch of more than about 30 pages, review a sample instead of pretending to cover everything: 10% or at least 30 pages, spread across templates and generation dates. If more than 5% of the sample fails a halt gate, recommend pausing generation and fixing the source.
2. **Gate 1, brief adherence (halts).** Check the primary keyword in the title, H1, first 100 words and one H2; the format and reader the brief named; the outline followed or each deviation flagged; required entities at the briefed placement and depth; the briefed internal links and anchors; the brief's avoid list; the angle visible in the intro; length within 20% of the target unless the writer explained why. A wrong reader, format or intent halts the piece. Write each finding as "the brief said X; the draft did Y".
3. **Gate 2, facts and claims (halts).** List every checkable claim: statistics, quotes, named studies, dates, customers, product capabilities, competitor facts, "first", "only" and "leading". Open every cited source and confirm it says the same thing for the same year, place and population. Check product statements against the product's own pages, and competitor facts against the competitor's current pages, dated. Watch for the patterns in `references/gate-checklists.md`: a precise figure from a report you can't find, a quote you can't trace, a customer with no public trace, a dead link, "studies show", a feature the product doesn't have. Any unsupported claim halts until it's sourced or cut. For a long or number-heavy piece, run `fact-checker` and use its table here.
4. **Gate 3, structure and clarity (flags).** The opening answers the query within the first 100 words (search content) or states the thesis within 250 (long-form). H2s follow the order of the reader's questions. Each section opens with its answer. No section is more than three times the length of another doing similar work, and none is an 80-word placeholder. Paragraphs connect. Abstractions ("many companies struggle") become specifics or get cut. The ending gives a next step, not a recap.
5. **Gate 4, AI-tell audit (flags; returns at the threshold).** Sample the first 200 words, two paragraphs from the middle 60% and the last 200 words, and count the countable tells across the whole piece: dashes per 1,000 words, "not X but Y" contrasts, one-line closers, bold-label lists, stock vocabulary, chatbot leftovers. Three or more different strong tells in the samples, or any chatbot leftover, sends the piece to `humanizer` with each tell located. Checklist, counts and thresholds: `references/ai-tell-audit.md`.
6. **Gate 5, voice (flags).** Judge four things against the voice rules: vocabulary (preferred and forbidden terms, product names exactly as the brand writes them), rhythm, stance (does it commit where the brand commits, or drift to "there are good arguments on both sides"), and register for the surface. Sample start, middle and end; drafts usually hold the voice at both ends and lose it in the middle. A finding names the rule and gives a concrete fix, never "make it sound more like us".
7. **Gate 6, search and answer-engine basics.** Title 60 characters or fewer, meta description 155 or fewer, one H1, no skipped heading levels, a self-contained answer under every question heading, FAQ answers that stand alone, descriptive alt text, internal links live with descriptive anchors, structured data (if any) matching the visible text. Length and placement problems are auto-fixes; a missing answer is a flag.
8. **Gate 7, mechanics (auto-fix).** Typos, spelling variant for the market, product-name capitalisation, broken links, duplicated words, leftover flags such as `[VERIFY]` or `[NEEDS INPUT]`, placeholder text, dashes and quotation marks per house style, banned words. List each fix; apply it only if the user asked you to edit.
9. **Final read and verdict.** Read once end to end for anything the gates missed. Then apply the verdict rules in `references/gate-checklists.md`: **halt** for a failed brief or facts gate, a restricted claim or copied passages; **revise** for structural, voice or AI-tell problems beyond inline repair; **ship with fixes** when only auto-fix items remain; **ship** when nothing is open. If a humanizer pass runs after this gate, any line where it changed a claim, number or link gets rechecked.
10. **Report and look for patterns.** Give the verdict and the top findings in chat; put the full list in a document when it runs past a screen. When the same failure class appears in three or more of the last ten pieces, recommend a process fix (a brief field, a writer note, a prompt change) instead of another per-piece note.

## Output

```markdown
## Editorial QA: <title>
Verdict: HALT | REVISE | SHIP WITH FIXES | SHIP
Reviewed <date> · brief: <yes | no> · voice rules: <source> · sources opened: <n of n>

| Gate | Result | Findings |
|---|---|---|
| 1 Brief adherence | pass / fail / not run | <n> |
| 2 Facts and claims | ... | ... |
| 3 Structure and clarity | ... | ... |
| 4 AI tells | <n strong tells in samples; dashes per 1,000 words> | ... |
| 5 Voice | ... | ... |
| 6 Search and answer basics | ... | ... |
| 7 Mechanics | ... | ... |

### Findings (halts first)
| # | Gate | Severity | Location | Rule broken | Finding | Fix |

### Auto-fixes (applied | to apply)
### Not checked, and why
### Pattern note (only when a failure class repeats across pieces)
```

## Quality checks

- Every finding has a location, the rule it breaks (brief field, source, voice rule, structure principle) and a concrete fix.
- Every cited source was opened in this review; any that couldn't be reached is listed and its claim is not passed.
- Voice was sampled from the middle of the piece, not only the ends.
- Gates that couldn't run say "not run" with the reason; nothing is marked pass by default.
- The verdict follows the rules: no ship with an unsupported claim or an open `[VERIFY]` flag.
- No finding rests on taste alone.

## Common mistakes

- **Polishing before checking facts.** Voice edits on a draft that gets halted for a made-up statistic are wasted time. Run the gates in order.
- **Checking only the opening and closing.** Drift lives in the middle third of long pieces.
- **Taste notes.** "Feels flat" gives the writer nothing to do. Name the rule and the fix.
- **Trusting citations without opening them.** A link to a real page that says something else is the most common hallucination that ships.
- **A 50-item checklist nobody finishes.** Cut any check that hasn't caught a real problem in three months.
- **Fixing the same failure piece by piece.** Three pieces with the same problem is a brief or prompt problem.

## Related skills

- `fact-checker`: claim-by-claim verification with a source table.
- `humanizer`: fixes the AI tells this gate finds.
- `copy-editing`: clarity and line edits once the piece passes.
- `content-brief`: the brief this gate checks adherence against.
- `seo-article-writer`: drafts that arrive with their own QA record.
- `onpage-seo-audit`: technical and on-page checks on the published URL.
- `brand-voice`: write the voice rules this gate judges against.
