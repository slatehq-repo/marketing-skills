---
name: carousel-writer
description: "Writes slide-by-slide carousels for LinkedIn document posts and Instagram: one idea, a cover that promises the payoff, one point per slide within a word budget a phone screen can carry, a summary slide worth saving, the caption, alt text, and a design spec per slide (layout, visual, text hierarchy) that a designer, a template or an image tool can follow. Use when someone asks for a carousel, a LinkedIn PDF or document post, swipe slides, an Instagram carousel, or to turn a blog post, framework, checklist, case study or report into slides."
license: MIT
compatibility: "Any AI agent. It writes the slide copy and design spec; producing the slides needs a design tool, a template or an image model. Web fetch helps to read a source article."
metadata:
  title: "Carousel writer"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Web research, Images and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/carousel-writer"
  author: "Slate"
  version: "1.0.0"
---

# Carousel writer

Writes carousels that people swipe to the end and save: a cover that hooks and promises a payoff, one point per slide in as few words as a phone screen carries, the strongest point early, a summary slide worth keeping, and a caption that sells the swipe. It also writes a design spec for every slide, so a designer, a template or an image tool can produce it without guessing. A generic prompt pastes paragraphs onto slides and pads to ten; this skill sets the slide count by the material, keeps every claim on a slide sourced, and keeps sentences out of AI-generated images, where models garble text. In [Slate](https://slatehq.com) it also reads your Brand Kit for voice and CTAs, and the Slate app can make the slide visuals in your brand's style.

## When to use

- "Make a carousel about…", "turn this blog post into a LinkedIn carousel", "PDF post for LinkedIn", "Instagram carousel", "swipe post", "slides for this framework", "carousel from our report".
- Teaching content (steps, frameworks, checklists, mistakes), data stories, before/after cases, myth-busting.
- Not for a text-only LinkedIn post: use `linkedin-post-writer`.
- Not for captions, Reels and the grid plan on Instagram: use `instagram-content`.
- Not for a single dense graphic: use `infographic-brief`. Not for a presentation deck: use `presentation-designer`.
- Not for images in general: use `on-brand-images`.

## What you need

Required:
- **The idea or source**: a blog post, framework, checklist, data, case study or notes.
- **Platform**: LinkedIn, Instagram or both.

Ask for, or assume and state:
- **Goal**: saves and authority (the default), followers, leads, signups.
- **Reader**: one role or audience. Default: the Brand Kit's audience.
- **Brand look**: colours, fonts, logo, an existing template. Default: the brand's main colour, one neutral, one font family.
- **Voice**: 3-5 of the account's real posts, for the caption and slide wording.
- **Assets**: real screenshots, photos, charts, data with sources.
- **CTA**: one action. Default: save the carousel.

## Data and tools

- **In Slate:** Brand Kit gives voice, audience, product facts and CTAs. Web research reads the source article. Images (app only) makes slide visuals and backgrounds in the brand's style; it handles short labels, not sentences, so set the slide text in a design tool or template. Artifacts holds the slide copy for review.
- **With the Slate MCP server:** `get_brand_context` for audience, products and CTA; `web_research` with `action: "scrape"` and the `url` to read the source; `create_artifact` (`title`, `content_text`) for the slide copy and design spec. Images isn't available through MCP yet: use the Slate app.
- **Without Slate:** paste the source; build slides in a design tool or slide template (export a PDF for LinkedIn, images for Instagram); use any image model for visuals only.

## Procedure

1. **Name the one idea and its payoff.** "After the last slide, the reader can <do or decide something>." Pick the structure that fits the material: list, steps, before/after, myth vs fact, framework, mini case study or data story. Slide-by-slide spines: `references/slide-patterns.md`.
2. **Set the format for the platform.**
   - **LinkedIn**: a PDF uploaded as a document post. Portrait 4:5 (1080 x 1350 px) takes the most feed space; square works too. The document title shows on the post, so write one.
   - **Instagram**: an image carousel in portrait 4:5, within the app's current slide limit. The profile grid shows a narrower crop of the cover, so keep the cover headline centred. Instagram may show the carousel again starting on slide 2 to people who scrolled past, so slide 2 must also work as an opener.
   - **Both**: design once in 4:5, export images for Instagram and a PDF for LinkedIn.
3. **Set the slide count by the material.** One point per slide. Teaching carousels usually land at 6-10 slides. Fewer than four points: make a single image or a text post instead. Never pad to a round number.
4. **Write three covers.** A headline of about 10 words or fewer that promises the payoff ("7 checks before you raise prices"), a subline that says who it's for or the scope, and a swipe cue (an arrow, "1/8"). It must be readable at thumbnail size. Recommend one.
5. **Put the strongest point on slide 2**, or the problem that makes the rest matter. On Instagram it doubles as a second cover.
6. **Write the body slides.** Each has a headline that states the point (about 8-10 words), at most about 25-30 words of support, and an optional visual: a real screenshot, a chart, an example, an icon. Keep the same layout on every body slide so the eye knows where to look. Every number carries a small source line on the slide. Number the slides to show progress.
7. **Write the summary slide**: the whole carousel on one slide. It's the slide people save and screenshot.
8. **Write the CTA slide**: one ask (save, follow for a named topic, a link in the comments or bio, a specific question) plus the handle. No keyword-gated asks ("comment GUIDE and I'll DM you").
9. **Write the design spec.** Safe margins on every edge; body text no smaller than about 32 px on a 1080 px slide; one font family in two weights; two brand colours plus a neutral; text contrast of at least 4.5:1 (the WCAG level for body text); the handle and slide number in the same spot on every slide. AI images are for backgrounds and illustrations only: set text in the design tool, build charts in a chart tool, use real screenshots, and never generate a fake product screen or a fake customer. Export the LinkedIn PDF with live text where the tool allows, so screen readers can read it.
10. **Write the caption and alt text.** LinkedIn: 2-5 short paragraphs (a hook that doesn't just repeat the cover, why this carousel, one ask), link in the first comment. Instagram: the hook inside the first line or two (about 125 characters show before "more"), context, the ask, and 3-5 specific hashtags if the account uses them. Alt text for every slide, saying what it shows and the text on it.
11. **Run the checks.** Headline test: read only the headlines in order; they should tell the whole story. Phone test: every slide readable at arm's length. Word budget per slide held. Facts sourced.

## Output

```markdown
CAROUSEL: <title> · Platform: <LinkedIn / Instagram / both> · Format: 4:5, <n> slides
ONE IDEA: <sentence> · STRUCTURE: <list / steps / …> · GOAL: <goal>
DOCUMENT TITLE (LinkedIn): <title>

COVER OPTIONS
1. <headline> / <subline>
2. …
3. …
Recommended: <n>, because <reason>.

| # | Role | Headline | Support text | Visual | Notes |
|---|---|---|---|---|---|
| 1 | Cover | | | | |
| 2 | Strongest point | | | | |
| … | | | | | |
| n-1 | Summary | | | | |
| n | CTA | | | | |

DESIGN SPEC: size, margins, fonts and weights, colours (hex), contrast, slide number and handle position, image style
CAPTION (LinkedIn): <text>  · FIRST COMMENT: <link>
CAPTION (Instagram): <text> · HASHTAGS: <3-5>
ALT TEXT: 1. <…> 2. <…>
GAPS TO FILL: <missing sources, screenshots, permissions>
```

## Quality checks

- One idea; the headlines alone tell the story in order.
- The cover promises a payoff the carousel delivers; slide 2 works as a second cover.
- No body slide exceeds about 30 words of support; text is readable on a phone.
- Slide count matches the material; no filler slides.
- Every number on a slide has a visible source; nothing invented; screenshots are real.
- No sentences inside AI-generated images; contrast and type size meet the spec.
- One ask on the CTA slide; caption and alt text written; LinkedIn link in the first comment.

## Common mistakes

- **Paragraphs on slides.** If a slide needs a paragraph, it's two slides or a text post.
- **A title instead of a promise.** "Pricing strategy" is a label. "7 checks before you raise prices" is a reason to swipe.
- **Saving the best for last.** Swipe-through drops slide by slide; front-load.
- **Ten slides for four points.** Readers feel the padding and stop.
- **Text generated inside the image.** Models misspell and warp it. Generate the visual, typeset the words.
- **A new layout on every slide.** Consistency makes it look designed and easier to read.

## Related skills

- `linkedin-post-writer`: when the idea works as a text post.
- `instagram-content`: the wider Instagram plan the carousel sits in.
- `on-brand-images`: the visuals for the slides.
- `infographic-brief`: one dense visual instead of slides.
- `content-repurposing`: turn one long piece into carousels and posts.
- `linkedin-content-calendar`: schedule carousels among the month's posts.
