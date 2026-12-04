---
name: thought-leadership-angles
description: "Finds the points of view a founder or expert can own: draws out what they believe that their peers don't, maps the consensus in their field, generates contrarian and reframing angles, and keeps only those that pass belief, evidence, steelman, usefulness and risk tests. Each survivor becomes a thesis card with the one-sentence claim, the consensus it challenges, the proof the expert owns, the strongest counter-argument and the answer to it, where the claim stops holding, and the formats to publish it in. Use when someone asks for thought leadership ideas, a founder's point of view, contrarian takes, hot takes that aren't cringe, what our CEO should write about, or how to stop sounding like every other company."
license: MIT
compatibility: "Any AI agent. Web search helps to map what the field already says; access to the expert (a call, notes or past posts) is what makes the angles real."
metadata:
  title: "Thought leadership angles"
  category: "Content strategy"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, mind_grep, create_artifact (Slate MCP); Brand Kit, Web research, Live AI search, Calls, Knowledge Base and Brain in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/thought-leadership-angles"
  author: "Slate"
  version: "1.0.0"
---

# Thought leadership angles

Finds the positions a founder or expert can defend in public: claims their competitors wouldn't publish, backed by proof the expert actually owns, with the strongest counter-argument already answered. The output is a short set of thesis cards, each ready to become an essay, a talk or a series of posts. It refuses the two counterfeits: best practice dressed up as a hot take, and provocation with nothing underneath. A position that is specific, evidenced and attributable to a named person is also the kind of material other writers and AI answers quote. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Thought leadership ideas for our CEO", "what's our point of view on …", "contrarian angles for LinkedIn", "our founder wants to write but has nothing to say", "we sound like every other vendor", "a keynote thesis".
- Before a founder-led content push, a category launch, a conference talk or a book of essays.
- Not for writing the post or essay: use `linkedin-post-writer` or `long-form-content` with a thesis card from here.
- Not for the company's strategic story (the change in the world, the stakes, the new way): use `category-narrative`.
- Not for reacting to this week's news: use `newsjacking-planner`.
- Not for a founder's overall channel plan: use `founder-brand-strategy`.

## What you need

Required:
- **The expert**: name, role, field, and 30–45 minutes of their time (or their notes, past posts, talks, interviews). Angles built without the expert are guesses; label them so.
- **The field and audience**: who should read this (for example, "heads of growth at Series A–C software companies").

Ask for, or assume and state:
- **Business context**: what the company sells, so angles connect to it without becoming ads.
- **No-go areas**: topics, companies and claims the expert or legal won't touch.
- **Past positions**: things the company already said publicly, to avoid contradicting them.
- **Formats the expert will actually do**: writing, talks, podcasts, video.

## Data and tools

- **In Slate:** Brand Kit gives positioning, competitors and voice. Web research finds and reads the pages, reports and posts that define the consensus. Live AI search shows the standard advice ChatGPT, Perplexity, Gemini and others give on the topic today, a fair proxy for consensus. Calls (app only) surface patterns across customer conversations that can back a claim. Knowledge Base (app only) holds internal research and decks. Brain holds positions the team has already taken.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "llm_search"` and a `query` such as "what is the best way to <do the thing>" (optionally `platforms`) to capture the consensus answer, `action: "google_search"` for the top pages and reports, and `action: "scrape"` to read a competitor's or analyst's piece; `mind_grep` with a `query` to find positions recorded earlier; `create_artifact` for the thesis cards. Calls and Knowledge Base aren't available through MCP.
- **Without Slate:** the agent's web search, each AI engine run by hand with the same question, and the expert's own material.

## Procedure

1. **Interview the expert** (or mine their material) with questions like these, asking for a specific story or number behind each answer:
   - What do you believe about your field that most of your peers don't?
   - Which common advice is wrong, outdated, or right only for a different kind of company?
   - What did you change your mind about in the last few years, and why?
   - What do you see in your data or your customers that others can't?
   - What would you never do, even though competitors do it?
   - Where do you disagree with the vendors in your own category, including yours?
2. **Map the consensus.** For the 3–5 topics that came up, write down what the field says: the top results, two or three industry reports, what AI engines answer, what competitors' founders post. List 5–10 consensus claims in one line each, with sources.
3. **Generate candidate angles** against that consensus with these moves:
   - **Reverse**: the opposite holds under a stated condition.
   - **Reframe**: the field is answering the wrong question.
   - **Narrow**: true only for a segment, a stage or a size.
   - **Expired**: it was true; something changed.
   - **Hidden cost**: the best practice works and costs more than people count.
   - **Sequence**: the right things, in the wrong order.
   - **Name it**: a pattern everyone feels and nobody has named.
   - **Prediction**: where the field goes next, with the reasoning.
4. **Test every candidate.** Keep it only if it passes the first three; the rest are reasons to sharpen or drop:
   - **Belief**: the expert holds it and would defend it live, on a podcast, against a smart critic.
   - **Evidence**: at least one proof the expert owns (first-party data, a repeated customer pattern, direct experience with specifics). Outside sources can support facts; they can't be the whole case.
   - **Steelman**: you can state the strongest opposing view fairly and answer it.
   - **Narrowness**: at least two of the three closest competitors would decline to publish it.
   - **Usefulness**: a reader would do something differently next week.
   - **Business fit**: it connects to what the company does without being a pitch, and doesn't contradict the product.
   - **Risk**: no punching down, no claims about named companies or people you can't prove, no regulated claims without review, clearly labelled as opinion where it is opinion.
5. **Write a thesis card for each survivor** (template below). The claim is one sentence, unhedged, that someone could disagree with. Add the boundary: where the claim stops holding. A stated boundary makes a strong claim credible.
6. **Plan the derivation.** A flagship (essay, talk or long post) plus 3–5 shorter pieces, each a different way in (the story, the data, the counter-argument answered, the practical "what to do instead"). List the proof still to gather and who gathers it.
7. **Rank the cards** by evidence strength and fit with the company's positioning; deliver 5–8, not 30.

## Output

Thesis cards (artifact or document), ranked.

```markdown
## Thought leadership angles: <expert>, <date>
Consensus map: <claims, each with source>.

### 1. <Claim, one sentence>
- Challenges: <consensus claim> (source)
- Why we believe it: <the expert's proof: data, pattern, experience, with specifics>
- Strongest counter-argument: <stated fairly>
- Our answer: <…>
- Where it stops holding: <boundary>
- Tests: belief yes / evidence <type> / steelman yes / narrowness <which competitors wouldn't say it> / risk <notes>
- Formats: flagship <essay/talk>, then <posts, newsletter, podcast talking points>
- Proof to gather: <what, who, by when>

### Dropped angles
- <angle>: failed <test> because <reason>.
```

## Quality checks

- Every card's claim is one sentence a reasonable expert could disagree with.
- Every card cites proof the expert owns; outside facts carry a source.
- Every card states the counter-argument fairly and answers it, and names a boundary.
- No card attacks a named person or company without evidence that would hold up publicly.
- Angles not confirmed by the expert are labelled "draft: confirm with <name>".
- Dropped angles are listed with the test they failed.

## Common mistakes

- **Fake contrarian.** "Content quality matters more than quantity" is consensus in a costume. Run the narrowness test.
- **Provocation without proof.** A naked hot take gets attention once and costs credibility after.
- **Strawmanning the other side.** Readers who hold the other view stop reading; answer the strongest version.
- **Writing for the expert instead of with them.** A position they won't defend live will be abandoned the first time someone pushes back.
- **No boundary.** Absolute claims invite easy rebuttals; a stated limit makes the claim harder to dismiss.
- **Turning the thesis into a pitch.** The point of view earns trust; the product appears as an example, not the argument.

## Related skills

- `category-narrative`: the company-level story these angles can feed.
- `founder-brand-strategy`: where and how often the expert shows up.
- `linkedin-post-writer`: posts built from a thesis card.
- `long-form-content`: the flagship essay or report.
- `original-research-report`: gather first-party data to back a claim.
- `newsjacking-planner`: apply a held position to this week's news.
- `content-strategy`: make the strongest angles part of the pillars.
