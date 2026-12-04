---
name: case-study-writer
description: "Writes a customer case study from an interview, a call transcript or account-team notes: a before-and-after story told from the customer's side, with one or two verified numbers, exact quotes, an honest account of what made it hard, short versions for sales and social, and an approval sheet the customer can sign off line by line. Use when someone asks for a case study, customer story, success story, win story, proof for the website or a sales deck, an anonymised case study, or to turn a customer call or interview into content."
license: MIT
compatibility: "Any AI agent. Needs the user's interview or call transcript (or detailed notes) and the customer's results; web fetch helps to read the customer's website."
metadata:
  title: "Case study writer"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact, share_artifact (Slate MCP); Calls, Knowledge Base, HubSpot sync, Brand Kit and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/case-study-writer"
  author: "Slate"
  version: "1.0.0"
---

# Case study writer

Turns a customer conversation into a case study a skeptical buyer believes: the customer's situation in their own words, the moment it nearly went wrong, what changed, and one or two numbers the customer has signed off. Generic prompts produce a feature tour with rounded-up results and paraphrased "quotes"; this skill grades every number by its source, keeps quotes verbatim, and ships an approval sheet so the draft gets through the customer's review instead of stalling there. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write a case study about <customer>", "turn this call into a customer story", "success story for the website", "we need proof for the pricing page", "a win story sales can send", "anonymise this customer win".
- After a renewal, an expansion, a quarterly business review or a customer interview where results came up.
- Not for collecting many stories to reuse later: use `story-bank`.
- Not for short praise pulled from reviews and calls: use `testimonial-finder`.
- Not for whitepapers, guides and other long-form pieces: use `long-form-content`.
- Not for planning a research interview: use `jtbd-interview-guide`.

## What you need

Required:
- **Source material**: a transcript of a customer interview or call (best), or detailed notes from the account team. Quotes come only from a transcript or the customer's own written words, never from notes.
- **Customer facts**: company, industry, size band, region, products used, start date.
- **Naming permission**: named with logo, named without logo, or anonymised. If unknown, draft it named and mark every identifying detail for sign-off.

Ask for, or assume and state:
- **Results**: each with a baseline, an after value, a period and where it came from (dashboard, report, the customer's statement). If there are none, write a story without a number and say so; don't ask anyone to estimate.
- **Reader and placement**: which buyer it should persuade (persona, segment) and where it runs (web page, sales PDF, deck slide, social). Default: a web page plus a sales one-liner.
- **Length**: default 600–900 words for the web version.
- **Call to action**: from the Brand Kit or the user.

If the transcript lacks the hard part or the results, use the questions in `references/interview-guide.md` for a 20-minute follow-up with the customer.

## Data and tools

- **In Slate:** Calls finds customer quotes in recorded customer calls, each linked to the moment it was said. Names in those quotes are redacted, so confirm who said each line before attributing it; open the call for the full context. Knowledge Base holds uploaded interview transcripts, review decks and results exports. HubSpot sync gives the company's industry, size and deal dates for the at-a-glance box. Brand Kit gives product names, positioning and the CTA. Artifacts keep the draft and the approval sheet and share them for comments.
- **With the Slate MCP server:** `get_brand_context` for product names, audience and CTA; `web_research` with `action: "scrape"` on the customer's website for how they describe themselves; `create_artifact` to save the draft and approval sheet, `share_artifact` with `action: "create"` to share them for comment. Calls, Knowledge Base and HubSpot aren't available through MCP yet: paste the transcript or use the Slate app.
- **Without Slate:** paste the transcript (most call recorders and meeting tools export one) and any results data; the agent's web fetch reads the customer's site.

## Procedure

1. **Build an evidence sheet before writing.** From the source, pull out: the situation before, the trigger (why now), what they tried first, what was hard or nearly failed, what they did (steps, timeline, who was involved), results, unexpected benefits and the best quotes. Note where each item sits (timestamp, page, line).
2. **Grade every result.**
   - **Verified**: from the customer's data or a report, with a period.
   - **Customer-stated**: said by the customer, not checked. Publishable only after sign-off.
   - **Our estimate**: calculated by your team. Never published as the customer's result without their sign-off.
   - **Directional**: no number ("the team stopped working weekends").
   Use at most two headline numbers, Verified or Customer-stated. Keep the exact figure (1.7x stays 1.7x, not "nearly double"), keep the customer's unit and period (3 hours a week doesn't become 150 hours a year unless they said it), and claim cause only as far as the customer did ("helped", "contributed to" when other things changed too).
3. **Find the tension.** A story needs something at stake: what nearly went wrong, what they tried before, what doing nothing cost. If the source has none, ask the user one question about it. If there is still none, write a short proof snippet instead of a full story and say why.
4. **Pick one angle for one reader.** Choose the buyer the story should persuade and the problem they share with this customer. The headline names who got which result: "<Customer> cut <metric> from <before> to <after> in <period>". Leave out results that don't serve this angle; they can go in another story.
5. **Draft from the customer's side.** The customer is the subject of most sentences; your product appears where it did the work, not in every paragraph. Use this order: summary line with the headline number, at-a-glance box, the situation, why they changed, what they did, the hard part, results, what's next, closing quote, CTA. Use 2–4 quotes. Remove filler words and false starts; mark any cut inside a quote with an ellipsis, and never change a word that carries meaning.
6. **Anonymise when needed.** Replace the name with lasting attributes ("a 200-person logistics software company in Germany"), move size to a band, keep the industry and the problem, drop unique details (product names, exact dates, named people) and attribute quotes to a role. Test it: could a peer or competitor identify them from three details in the story? If yes, generalise one more detail. Don't bleach it to "a mid-sized company improved efficiency".
7. **Cut the short versions** from the same verified facts: a two-sentence sales one-liner, a deck slide (headline, three bullets, one quote), a social post (hook, number, link) and two pull quotes.
8. **Build the approval sheet.** One row per claim the customer must approve: company description, each number, each quote, use of name and logo, any photo. Give a fallback wording for each number in case they decline it.
9. **Save and hand over** the draft, short versions and approval sheet, with the open questions listed first.

## Output

```markdown
# <Customer or descriptor> <did what> <by how much> in <period>
<One-sentence summary with the headline number>

**At a glance**: Company <…> · Industry <…> · Size <band> · Region <…> · Product <…> · Result <…>

## The situation
## Why they changed
## What they did
## The hard part
## Results
## What's next
> "<closing quote>" (<name>, <role>, <company>)

<CTA>

## Short versions
- Sales one-liner: <…>
- Deck slide: <headline> / <3 bullets> / <quote>
- Social post: <…>
- Pull quotes: <…>

## Approval sheet (for the customer)
| # | Item | Exact wording | Source | Fallback if declined | Approved / edit |
| 1 | Result | "<…>" | <report, page> | "<…>" | |

## Evidence notes (internal)
| Claim | Grade | Source | Still needed |
```

## Quality checks

- Every number has a baseline, an after value, a period, a source and a grade; none above two in the headline.
- No Customer-stated or Our-estimate number is marked ready to publish without sign-off.
- Every quote is verbatim from a transcript or the customer's writing, with its location recorded.
- Nothing about the customer is invented: size, industry, team names and dates all trace to a source.
- Product claims match the Brand Kit or product facts the user gave.
- The story has a hard part, and the customer, not the product, is the subject.
- An anonymised version passes the three-detail test.
- The approval sheet lists every claim that appears in the draft and the short versions.

## Common mistakes

- **A feature tour with a logo on it.** Buyers look for their own situation; lead with the customer's problem and keep features to what did the work.
- **Too many numbers, or inflated ones.** A page full of metrics reads as invented. Two clean numbers beat eight rounded ones.
- **Paraphrase inside quote marks.** If the customer didn't say it, it isn't a quote. Write it as narrative instead.
- **A straight line from problem to success.** The wobble in the middle is what makes it believable.
- **Anonymising by deleting everything interesting.** Keep the industry, the scale and the problem; drop only what identifies.
- **Publishing before written approval.** One unapproved number can lose the customer and the story.

## Related skills

- `story-bank`: file this story and its quotes for reuse in other content.
- `testimonial-finder`: find short praise in reviews and calls instead of a full story.
- `call-insights`: pull patterns and quotes across many calls before choosing a customer.
- `content-repurposing`: turn the finished case study into posts, emails and scripts.
- `sales-one-pager`: a leave-behind that uses this story as proof.
- `content-to-cms-publisher`: publish the approved case study to the website.
