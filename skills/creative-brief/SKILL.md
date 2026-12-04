---
name: creative-brief
description: "Writes a creative brief a designer, video team or agency can execute without a follow-up call, on one or two pages: the business problem and objective, the audience and the one insight about them, a single-minded proposition tested against five rules, the proof that makes it believable, tone with this-not-that examples, mandatories, every deliverable with its channel, specs, quantity and due date, references, budget, timeline, approvers and how success will be judged. Use when someone asks for a creative brief, a design brief, an agency brief, a brief for a campaign, a video, a brand refresh or a set of assets, or says creative work keeps coming back off-target."
license: MIT
compatibility: "Any AI agent. Audience, positioning and proof come from the user or a product-marketing context file; web search helps to look at competitors' creative."
metadata:
  title: "Creative brief"
  category: "Video, podcast and creative"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, screenshot_page, create_artifact (Slate MCP); Brand Kit, Calls, Web research, Screenshot and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/creative-brief"
  author: "Slate"
  version: "1.0.0"
---

# Creative brief

Writes the brief that sits between marketing strategy and creative work: one page (two at most) that tells a designer, a video team or an agency what problem the work solves, for whom, the one thing it must say, why anyone should believe it, and exactly what to deliver by when. Most off-target creative comes from a brief that said five things, named no decision maker or listed "a few social assets" as a deliverable. This skill forces one proposition, ties it to evidence about the audience, and turns every deliverable into a line with specs and a date. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the audience, voice and proof points are already there.

## When to use

- "Write a creative brief for …", "brief the agency", "a design brief for the launch assets", "brief for the brand video", "brief the designer on the campaign", "the work keeps coming back wrong".
- Before kicking off a campaign, a launch, a brand refresh, a video or any batch of design work with an outside team or an internal designer.
- Not for briefing a writer on an article: use `content-brief`.
- Not for briefing creators or influencers: use `creator-brief`.
- Not for generating ad concepts and copy yourself: use `meta-ads-creative-concepts`.
- Not for planning the whole campaign across channels: use `integrated-campaign-plan`, then brief the creative from it.

## What you need

Required:
- **The project**: what's being made and why now (a launch, a campaign, a refresh, a problem with current creative).
- **The business objective**: what should change, measurably, and by when.
- **The audience**: who the work is for.

Ask for, or assume and state:
- **Proof**: customer results, data, reviews, awards, demos. Default: Brand Kit and the website; mark anything unproven.
- **Deliverables**: the assets, channels, sizes or durations and quantities. If the user says "some social assets", turn it into a list and confirm it.
- **Mandatories**: logo use, legal lines, offer terms, claims to avoid, accessibility needs.
- **Budget, timeline and approvers**: one decision maker by name; feedback rounds included.
- **References**: work they like and dislike, with why.
- **Competitors' creative**: default is to look at three competitors' current ads and pages.

Ask everything you can't find in one message; `references/questions-and-example.md` has the question list.

## Data and tools

- **In Slate:** Brand Kit gives the profile, audience, products, competitors, voice and CTAs. Calls (app only) give customer language and objections for the insight: real words beat an invented persona. Web research reads competitors' pages and ads; Screenshot captures them as references. Artifacts holds the brief so the team and the agency read the same version.
- **With the Slate MCP server:** `get_brand_context` for audience, positioning, voice and CTAs; `web_research` with `action: "scrape"` and a `url` to read a competitor's page; `screenshot_page` with the `url` for visual references; `create_artifact` (`title`, `content_text`) for the brief. Recorded calls aren't available through MCP yet: paste quotes from calls or reviews.
- **Without Slate:** take audience and positioning from the user or a product-marketing context file; paste customer quotes from calls, reviews or surveys; collect references with screenshots.

## Procedure

1. **Gather in one go.** Read what exists (Brand Kit or the positioning doc, the website, any campaign plan) and send one message with every question you still need answered, each with the default you'll use if there's no answer.
2. **Write the problem and the objective as a chain.** The business objective (measurable, dated: "200 qualified demo requests from mid-market finance teams in Q2") → the communication objective (what the audience should think, feel or do after seeing the work) → the creative task (what this work does toward it). If the objective isn't measurable, say what would make it so.
3. **Define one audience.** Who they are, what they believe now, what they should believe after, and where they'll meet the work (in a feed, in an inbox, at an event, on a sales call). One primary audience; secondary audiences only if the deliverables really differ.
4. **Find the insight.** One truth about the audience, related to the problem, that the work can use. It comes from evidence (calls, reviews, surveys, search questions), not from the product. Test: the audience would say "that's exactly it"; it's about them, not about a feature; it's not obvious to every competitor.
5. **Write the single-minded proposition.** One sentence the audience should take away. Test it: one idea, no "and"; true and provable with the proof you have; matters to this audience; a competitor couldn't say it as easily; short enough to remember. Write three, test each, keep one.
6. **List the reasons to believe.** Two to four proofs, each with its source: a customer result, a number, a demo moment, a guarantee, a third-party rating. Unproven claims are marked and kept out of the work.
7. **Describe the tone and look.** Three adjectives, each with a "this, not that" pair ("confident, not boastful"). Two to four references the team likes and two they don't, each with what to take or avoid. Point to the brand guidelines rather than restating them.
8. **List the mandatories and constraints.** Logo and colour use, required lines (legal, offer terms, disclosures), the CTA and its URL, claims to avoid, accessibility (captions on video, contrast, alt text), platform rules.
9. **Turn deliverables into a table.** Every asset with channel, format, size or duration, quantity and variants, copy status (supplied, to be written by the creative team, or to be approved), priority and due date. "A few social assets" is not a deliverable.
10. **Write the logistics.** Budget, milestones (kickoff, first concepts, revisions, final files), the one decision maker, who gives feedback and how (consolidated, by a set date), the number of revision rounds, the file formats and where to deliver them.
11. **Define success.** The metric that shows the work did its job, how and when it will be measured, and any test plan (what's being tested against what).
12. **Tighten and sign off.** Cut everything that doesn't change the work. One page is the target, two the limit; link deeper research instead of pasting it. Get the decision maker to approve the brief before kickoff; changes after kickoff go back through the brief.

## Output

```markdown
# Creative brief: <project>
Owner: <name>. Decision maker: <name>. Date: <date>. Version: <n>.

**Background:** <two or three sentences: the situation and why now>
**Business objective:** <measurable, dated>
**Communication objective:** <what the audience should think, feel or do>
**Audience:** <who; what they believe now → what they should believe>
**Insight:** <one truth, with its evidence>
**Single-minded proposition:** <one sentence>
**Reasons to believe:** <2–4 proofs with sources>
**Tone:** <adjective, not …> · <…> · <…>
**References:** like <link: what to take> · avoid <link: why>
**Mandatories:** <logo, legal, CTA + URL, claims to avoid, accessibility>

| Deliverable | Channel | Format / size / length | Qty / variants | Copy | Priority | Due |

**Budget:** <…>. **Milestones:** <kickoff, concepts, revisions, final>. **Feedback:** <who, how, rounds>.
**Success:** <metric, when and how measured>.
```

## Quality checks

- The proposition is one sentence with one idea, and it passes all five tests.
- The insight is about the audience and has evidence behind it.
- Every reason to believe has a source; unproven claims are marked and excluded.
- Every deliverable has a channel, specs, quantity, copy status and a due date.
- One named decision maker, a feedback process and a set number of revision rounds.
- The objective is measurable, and success says how it will be measured.
- The brief fits on one or two pages.

## Common mistakes

- **Five messages in one brief.** The work will say none of them. One proposition; the rest goes to other assets or other briefs.
- **A feature as the insight.** "Our tool has AI scheduling" is a product fact. The insight is about the person ("they plan on Sunday night and dread Monday's first hour").
- **Vague deliverables.** "Some social assets" produces arguments later. List sizes, lengths and counts.
- **Adjectives without examples.** "Bold and modern" means something different to everyone. Use this-not-that pairs and references.
- **No decision maker.** Feedback from five people with no owner turns into rework.
- **Changing the brief by email after kickoff.** Update the brief, version it and re-share it.

## Related skills

- `creator-brief`: briefs for creators and influencers.
- `content-brief`: briefs for writers.
- `meta-ads-creative-concepts`: ad concepts and copy to brief from.
- `integrated-campaign-plan`: the campaign the brief serves.
- `brand-guidelines-pack`: the brand rules the brief points to.
- `ad-creative-generator`: produce the static ad images once the brief is approved.
