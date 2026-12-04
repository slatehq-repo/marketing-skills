---
name: copy-editing
description: "Edits existing marketing copy for clarity, concision, voice, proof and 'so what' without changing what it says: tightens sentences, fixes tone drift, connects features to what the reader gets, flags claims with no evidence instead of inventing proof, and proofreads, then returns the clean edited text with a log of every change and the questions only the author can answer. Use when someone asks to edit, tighten, proofread, polish, line-edit, punch up or review copy (a landing page, email, ad, blog post, one-pager), or asks whether a line works."
license: MIT
compatibility: "Any AI agent. Works on pasted copy; web fetch helps when the copy is on a live page. A brand voice guide improves the voice pass."
metadata:
  title: "Copy editing"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit and Web research in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/copy-editing"
  author: "Slate"
  version: "1.0.0"
---

# Copy editing

Improves copy someone already wrote, in separate passes for clarity, concision, voice, "so what", proof and correctness, while keeping the meaning, the argument and the author's voice. Anything that would change a claim, a number, a promise or legal wording becomes a question for the author, not an edit. The result is clean copy ready to paste, plus a short log that explains each change, which beats a generic "make this better" rewrite that drifts from the facts and sounds like nobody in particular. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Edit this", "tighten this up", "proofread", "polish before we ship", "line-edit the landing page", "punch up the email", "does this headline work", "make it clearer without changing it".
- After a first draft, before `editorial-qa` signs it off.
- Not for writing new copy from a brief: use `landing-page-copy` or `seo-article-writer`.
- Not for removing machine-sounding patterns across a whole piece: use `humanizer`.
- Not for checking every fact and number against sources: use `fact-checker`.
- Not for the full pre-publish gate (brief, structure, facts, voice): use `editorial-qa`.

## What you need

Required:
- **The copy**, pasted or as a URL.

Ask for, or assume and state:
- **The edit level** (see Decision rules). Default: infer from the wording of the request.
- **Goal and reader**: what the copy should get someone to do, and who that someone is. If missing, infer from the copy and state your reading at the top of the log.
- **Voice**: a voice guide, Brand Kit or two samples the team likes. Without one, keep the copy's current voice and make it consistent.
- **House style**: US or UK spelling, serial comma, headline case, number style, product name spelling. Default: follow whatever the copy does most often.
- **Constraints**: character limits (ads, meta descriptions, buttons), words that legal requires, terms that must stay.

## Data and tools

- **In Slate:** Brand Kit gives the voice, approved product names, banned terms, audience and CTA text. Web research reads the page when you're given a URL.
- **With the Slate MCP server:** `get_brand_context` for voice, products and CTAs; `web_research` with `action: "scrape"` to read a live page's copy.
- **Without Slate:** ask for the voice guide or a `product-marketing-context` file, and have the copy pasted. Nothing here needs outside data.

## Procedure

1. **Read the whole piece once without editing.** Write one sentence each for: the job of the copy, the reader, the single action it asks for. If the copy is trying to do two jobs, note it as a structural issue; don't fix it silently. Then pick the edit level from the Decision rules below: a point edit works only on the named part, a proofread runs only pass 7, a full edit runs every pass.
2. **Clarity pass.** One idea per sentence. Keep subject and verb close. Replace abstract nouns with the concrete thing ("optimise your workflow" to the actual task). Define or remove jargon and acronyms the reader may not know. Fix unclear pronouns. Flag sentences over 30 words; aim for an average of 15–20 on the web.
3. **Concision pass.** Cut throat-clearing openers, filler ("really", "just", "actually"), redundant pairs ("each and every"), hedges that protect nothing, and sentences that repeat the one before. Turn hidden verbs back into verbs ("make a decision" to "decide"). For a draft, expect 10–20% shorter; never cut a fact, a proof point or a required term to get there.
4. **Voice pass.** Check register, person ("we/you" against "the company/users"), contractions and sentence rhythm against the voice guide. Fix drift: a casual opening that turns corporate, or a stray joke in a serious piece. Replace banned or off-brand words with the brand's own vocabulary.
5. **"So what" pass.** For every feature or claim, ask what the reader gets from it. Where the copy stops at the feature, add the consequence if the copy or Brand Kit already states it ("Exports to CSV, so your finance team can use the numbers without a login"). If the consequence isn't known, add a query instead of guessing one.
6. **Proof pass.** List each claim that needs support: superlatives ("best", "leading", "fastest"), numbers, customer counts, results, comparisons with competitors. If proof sits nearby, check the claim matches it. If not, flag it `[PROOF: …]` with what would support it, and offer a softer true wording. Never invent a statistic, testimonial, customer name or award.
7. **Correctness pass.** Spelling to house style, grammar, punctuation, capitalisation of product and brand names, consistent terms (one name per feature), numbers and units, dates, link text that describes the destination, character limits. Check headings, buttons and captions too; they are where typos survive.
8. **Re-read the edited version top to bottom** as the reader. Make sure later passes didn't undo earlier ones, the call to action is clear and appears where the reader is ready for it, and the copy still says what the author meant.
9. **Write the log.** Record substantive changes one per row. Count pure proofreading fixes instead of listing each, unless asked. List queries and proof flags first so the author sees them.

Line-level patterns with before-and-after examples are in `references/line-edit-patterns.md`; use it during passes 2–5.

## Decision rules

Pick one level before touching anything:

| Level | Triggered by | What changes |
|---|---|---|
| **Point edit** | "Fix this line", "does this headline work", one sentence or section | Only that part; return 2–3 options with a one-line reason each |
| **Proofread** | "Proofread", "check for typos", "final check" | Spelling, grammar, punctuation, consistency, broken formatting; no rewording beyond fixes |
| **Full edit** | "Edit", "tighten", "polish", "improve", "review" | All passes in the procedure |

Meaning guard (every level): an edit may not change a claim, a number, a price, a promise, a scope ("all" to "most"), a legal or compliance phrase, a quote, or the call to action's destination. Each of those becomes a `[QUERY: …]` for the author.

## Output

Return the edited copy first, clean and ready to paste (no tracked-change marks inside it except `[QUERY]` and `[PROOF]` flags), then the notes.

```markdown
## Edited copy
<the full edited text>

## Notes
Reading: <job of the copy> · <reader> · <action>. Level: <point edit / proofread / full edit>.

### Questions for the author
1. [QUERY] <where>: <question>
2. [PROOF] <claim>: <what would support it>; softer option: "<…>"

### Changes
| # | Original | Edited | Why |
| 1 | "<…>" | "<…>" | Clarity: two ideas split |

Also fixed: <n> spelling, <n> punctuation, <n> consistency issues.

### Not changed (structural)
- <issue the author should decide, e.g. the page asks for a demo and a trial with equal weight>
```

For a point edit, return only the options and their reasons.

## Quality checks

- Every claim, number, price, promise and quote reads the same as in the original, or is raised as a query.
- No new facts, figures, testimonials or customer names were added.
- The voice matches the guide, or is consistent with the original when there is no guide.
- Product names, required terms and legal phrases are intact.
- Character limits are met where they apply.
- The log explains each substantive change; questions are listed first.
- The edited copy contains no leftover editing marks other than the query and proof flags.

## Common mistakes

- **Rewriting instead of editing.** If the author wouldn't recognise their piece, you replaced it. Keep their argument, order and strongest lines.
- **Smoothing claims into different claims.** "Cuts reporting time in half" is not a safer version of "saves hours every week"; it is a new claim. Query it.
- **Fixing proof gaps with invented proof.** Flag the gap and offer a true softer line.
- **One pass for everything.** Clarity, voice and proof problems hide each other; separate passes catch more.
- **Editing out the voice.** Contractions, short fragments and a distinctive word choice are often deliberate. Check the guide before "correcting" them.
- **Ignoring the small text.** Buttons, captions, alt text and form labels are copy too.

## Related skills

- `humanizer`: strip machine-sounding patterns after the edit.
- `fact-checker`: verify each claim and number against live sources.
- `editorial-qa`: the full pre-publish gate for articles.
- `brand-voice`: create the voice guide this skill edits against.
- `cta-optimizer`: rework the call to action itself.
- `headline-generator`: new headline options when the current one can't be saved.
