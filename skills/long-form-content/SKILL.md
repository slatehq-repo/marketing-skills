---
name: long-form-content
description: "Plans and writes long-form flagship pieces (whitepapers, research reports, definitive guides, long case studies, manifestos and ebooks) that earn their length: the format chosen by what the reader is investing time to get and whether the team can supply what that format demands, one structural spine, section budgets weighted by argument, a thesis inside the first 250 words, every claim sourced, and a closing that leaves the reader something specific. Also restructures a padded or sagging long draft. Use when someone asks for a whitepaper, research report, definitive guide, ebook, manifesto, flagship or anchor piece or a long case study, or says a 3,000-plus word draft feels padded."
license: MIT
compatibility: "Any AI agent. Web search helps to source claims and see what has already been published; the original material (data, interviews, customer facts, the team's position) comes from the team."
metadata:
  title: "Long-form content"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Web research, Knowledge Base, Calls and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/long-form-content"
  author: "Slate"
  version: "1.0.0"
---

# Long-form content

Plans and writes the pieces a content programme is judged by: the whitepaper, the research report, the definitive guide, the long case study, the manifesto. Each format makes a promise to the reader and demands something only the team can supply (original data, real names and numbers, a position someone could argue with), so the skill checks that before drafting and recommends a different format when the team can't supply it. Section lengths follow the argument, the thesis arrives in the first 250 words, and every section has to pass one test: would cutting it weaken the argument, or only make the piece shorter? In [Slate](https://slatehq.com) it also reads your Brand Kit, so the piece carries your positioning and voice without a pasted brief.

## When to use

- "Write a whitepaper on …", "turn our survey results into a report", "a definitive guide to …", "an ebook", "a manifesto for our category", "a long case study on <customer>", "our flagship piece for the quarter".
- A 3,000-plus word draft feels padded, saggy or repetitive and needs restructuring.
- Not for an article aimed at one search query: use `seo-article-writer`.
- Not for a customer story built from an interview or call: use `case-study-writer`.
- Not for planning, running and analysing a survey or data study: use `original-research-report`.
- Not for step-by-step product tutorials: use `how-to-guide-writer`.
- Not for turning the finished piece into posts and emails: use `content-repurposing`.

## What you need

Required:
- **Topic and reader**: who the piece is for, in a role and a level, and what they should be able to do or decide after reading.
- **The job of the piece**: leads (gated), reach and links (ungated), sales enablement, or a position in the category.
- **The source material the format needs**: data with its method for a report; named customers, numbers and permission for a case study; the team's position and evidence for a whitepaper or manifesto; access to a subject-matter expert for a guide.

Ask for, or assume and state:
- **Format and length**: decided in step 2 unless supplied.
- **Delivery**: web page, PDF or both; gated or not.
- **Voice and past flagship pieces**: the new piece shouldn't repeat their angle, structure or lines.

Ask in one message. If the material doesn't exist yet, say which format it rules out before anyone writes.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience, products and voice. Web research finds and reads sources and the pieces already published on the topic. Knowledge Base (app only) holds the company's research, decks and interview notes. Calls (app only) holds recorded customer calls, the raw material for case-study facts and quotes. Artifacts keeps the outline and the draft.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` (`query`) and `action: "scrape"` (`url`) for sources and existing coverage; `create_artifact` (`title`, `content_text`) for the outline and draft. Knowledge Base and Calls are not available through MCP yet: use the Slate app, or ask for the files and transcripts.
- **Without Slate:** the team pastes data, transcripts and documents; the agent's web search and fetch find sources and existing coverage.

## Procedure

1. **Confirm the assignment.** Reader, job, source material, delivery. Write it in five lines and confirm anything you inferred.
2. **Choose the format.** Match what the reader is investing 30 minutes or more to get (specifics, original analysis, original data, complete coverage, conviction, a sequence of chapters) to a format, then check the team can supply what that format demands. No primary data means a whitepaper or guide, not a "research report". No real numbers or customer permission means a lessons-learned article, not a case study. No position the team will defend means an explainer, not a manifesto. Contracts, demands and lengths: `references/formats.md`.
3. **Read what already exists.** Find and read 5–8 leading pieces on the topic. Write down the consensus, what's missing, and what the team's material adds. If the piece would add nothing the existing ones don't, say so and name the input that would change that.
4. **Pick one spine.** Problem to solution ("tell me how"), narrative ("tell me what happened"), layered argument ("convince me"), map of categories ("show me the whole field"), or comparison ("help me choose"). Borrow at most one second pattern for variety; three patterns fragment the piece.
5. **Outline with weighted budgets.** Give each section a word budget proportional to the work it does, using the weight profile for the format. Two sections doing similar work shouldn't differ by more than three times unless the difference is deliberate and visible. Mark a restatement of the thesis at the 40–60% point, sharper than the first time, not a recap. Plan a visual every 600–1,000 words only where it carries something prose can't: the data, the framework, the comparison. Share the outline and wait for a go-ahead.
6. **Write the opening and a target closing first.** State the thesis or central question by word 250, using one of the opening patterns in `references/ledes-and-closings.md`. Draft a closing that answers what the opening promised and leaves the reader a specific call, a sharpened claim or a real open question. Revisit the closing after the body.
7. **Draft the body in parts.** Draft each part with the outline and the earlier parts in view. Alternate tight argument with illustration, keep one primary register, vary sentence length. Cite every falsifiable claim to its original source, never to a marketing page that quotes it, and refresh or date any source older than about three years on a fast-moving topic. Where a number, quote or customer detail is missing, write `[NEEDS INPUT: what, from whom]`; never invent one.
8. **Audit the draft.** For each section, ask whether cutting it would weaken the argument or only shorten the piece, and cut the second kind. Check for drift into abstraction: the last third should be as specific as the first; if it isn't, the material ran out, so cut to the depth where specifics hold. Check that the closing pays off the opening.
9. **Finish and deliver.** Run `fact-checker` on the claims and `humanizer` on the prose. Deliver the piece with its sources, any methodology section, visual briefs and open flags. Note the distribution decisions that follow from the format: gated or ungated, a refresh date for any data, and sections planned to work as standalone excerpts for `content-repurposing`.

For a padded draft, start at step 4: name the spine the draft is trying to use, rebuild the outline with budgets, then cut and move sections before rewriting any sentence.

## Output

```markdown
# <Title>
<subtitle: who it's for and what they get>

Format: <whitepaper | report | guide | case study | manifesto | ebook> · Spine: <…> · <n> words
Thesis: <one sentence>

[Executive summary: whitepapers and reports, 150–250 words]
<Opening: thesis by word 250>
## <Section> … (budgeted; thesis restated at the midpoint)
<Closing: specific call, sharpened thesis or open question>
[CTA, after the closing, visually separate]

---
Sources            claim | source | date | URL
Methodology        reports: sample, dates, method, limits
Visual briefs      section | type | what it shows | data source | alt text
Open flags         flag | location | owner
Distribution notes gated or not · refresh date · sections ready to excerpt
```

## Quality checks

- The format's demand is visibly met: original synthesis, data with method, real names and numbers, or a position someone could argue with.
- The thesis or central question appears by word 250; no throat-clearing, dictionary definition or tour of the contents.
- No two sections doing similar work differ by more than three times without a visible reason.
- The midpoint restates the thesis with new framing; it isn't a recap.
- The closing is specific and isn't a summary or a bare CTA.
- Every falsifiable claim has an original, dated source; no invented statistic, quote or customer detail.
- The last third is as specific as the first.

## Common mistakes

- **Borrowing a format's authority.** A summary of other people's surveys labelled "research report" breaks the reader's trust on page one.
- **Even sections.** Seven H2s of 700 words each means length was treated as a quota.
- **A quarter of the piece spent warming up.** Cut the introduction in half and lead with the thesis.
- **The recap closing.** "In this paper we covered…" wastes the most-read paragraph after the opening.
- **A hedged manifesto.** "Both sides have merit" is a position paper; commit or change the format.
- **Anonymised to meaninglessness.** "A leading enterprise saw 3x growth" can't be checked or believed.
- **Padding to a length.** Length follows the material; a shorter piece that holds is better.

## Related skills

- `original-research-report`: plan and analyse the survey or data study before writing it up.
- `case-study-writer`: a customer story from an interview or call.
- `seo-article-writer`: search articles aimed at one query.
- `fact-checker`: verify every claim before publication.
- `humanizer`: the final prose pass.
- `content-repurposing`: excerpts, posts, emails and scripts from the finished piece.
- `pillar-content-architecture`: the hub of pages around a definitive guide.
