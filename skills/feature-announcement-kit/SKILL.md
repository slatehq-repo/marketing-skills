---
name: feature-announcement-kit
description: "Turns one shipped feature into a matched announcement kit: the story (who benefits, before and after, proof), one core message and headline options, then a blog post, customer email, company and founder social posts, in-app message, changelog entry, sales and support note and a visuals list, each sized to the launch tier and to each channel's limits. Use when someone says we shipped a feature and need to announce it, asks for a feature announcement, launch email, product update post, in-app announcement or social posts for a new feature."
license: MIT
compatibility: "Any AI agent. Works from the spec, release notes or a description of the feature; web fetch helps to read the product's live pages. Screenshots or a short screen recording from the product team make the kit complete."
metadata:
  title: "Feature announcement kit"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, screenshot_page, create_artifact (Slate MCP); Brand Kit, Images, Short video and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/feature-announcement-kit"
  author: "Slate"
  version: "1.0.0"
---

# Feature announcement kit

A release note says what changed; an announcement makes the right people want to use it. This skill finds the story in the spec (who benefits most, what they did before, what they do now, what proves it), settles one message, and writes every channel's version from it: blog post, email, social posts, in-app message, changelog entry and a note for sales and support. Each piece fits its channel's limits and the size of the launch, so a small improvement gets a tooltip and a changelog line, not a press push. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the voice, audience and CTA are already set.

## When to use

- "We shipped X, help us announce it", "feature announcement", "launch email for the new feature", "product update post", "in-app announcement", "LinkedIn post for the release", "what do we send customers about this".
- One feature, integration or improvement that is live or about to be.
- Not for planning owners, dates and the whole launch: use `launch-plan` (this kit is one part of it).
- Not for a release's full list of changes: use `release-notes-writer`.
- Not for the weekly changelog and its roundup: use `changelog-to-marketing`.
- Not for a standalone landing page: use `landing-page-copy`.

## What you need

Required:
- **What shipped**: the spec, PRD, release note or a plain description, ideally with a demo or screenshots.
- **Who benefits most**: the role or segment whose work changes. "Everyone" isn't an answer; ask who asked for it.

Ask for, or assume and state:
- **The tier** from the launch plan (1 flagship, 2 targeted, 3 changelog-level). Default: decide it in step 2.
- **Proof**: beta quotes (with permission), usage numbers, measured time saved, the number of customers who requested it.
- **Availability**: plans, platforms, regions, rollout dates.
- **Channels in use**: blog, email lists and segments, social accounts, in-app messaging tool, changelog page.
- **The CTA destination**: a deep link to the feature in the product, or the docs page.

## Data and tools

- **In Slate:** Brand Kit gives voice, audiences, differentiators and the default CTA. Images (app only) makes social and blog visuals in the brand's style; Short video (app only) makes a 15–60 second feature film. Artifacts keeps the kit and shares it for review.
- **With the Slate MCP server:** `get_brand_context` for voice, audience and CTA. `screenshot_page` with `url` and `screenshot_type: "aboveTheFold"` for public pages the kit links to (a screenshot of the logged-in product has to come from the team). `create_artifact` with `title` and `content_text` to save the kit. Images and Short video aren't available through MCP; use the Slate app.
- **Without Slate:** a voice guide or `product-marketing-context` file, screenshots or a screen recording from the product team, and the team's email and in-app tools. Nothing here needs outside data.

## Procedure

1. **Extract the story** into five lines, and confirm it before writing copy:
   - *Capability*: what the user can do now, in plain words.
   - *Before*: what they did until today, with the cost (steps, time, a workaround, another tool).
   - *After*: what they do now.
   - *Moment*: the situation where it matters most ("the Friday report", "a customer asks for an export").
   - *Proof*: the strongest evidence you have, with its source. None is acceptable; invented is not.
2. **Size the kit by tier.** Tier 1: every channel below, plus video. Tier 2: blog or changelog post, email to the affected segment, 1–2 social posts, in-app banner, sales and support note. Tier 3: changelog entry and an in-app tooltip. When the feature isn't available to everyone yet, limit email and in-app to the accounts that have it.
3. **Choose the angle.** Draft three: *the moment* ("When a customer asks for …"), *the before and after* ("Ten steps became one"), *the request* ("The feature you asked for most"). Pick the one the proof supports best. Write one core message (one sentence) and five headline options; recommend one.
4. **Write each channel** with the templates and limits in `references/channel-templates.md`:
   - *Blog post* (Tier 1–2): 400–900 words. Open with the moment, show the feature in 3–5 steps with visuals, say who it's for and what it doesn't do, add the proof, availability and one CTA.
   - *Email*: subject 50 characters or fewer, preview text 40–90, body 75–150 words, one button to the deep link. Send to the segment that benefits, from a person.
   - *Company social post*: the hook in the first two lines (they show before "see more"), 80–200 words, one visual. *Founder post*: why it was built or the customer story behind it, 120–250 words. *X*: one post within the character limit plus a visual.
   - *In-app*: modal (Tier 1): headline of 8 words or fewer, body of 25 words or fewer, one button to the feature. Banner (Tier 2): 15 words or fewer. Tooltip (Tier 3): 15 words or fewer, anchored on the new control. Shown once, only to users who can use it.
   - *Changelog entry*: title, label, 1–3 sentence summary, docs link.
   - *Sales and support note*: what it does, who asked for it, how to demo it in 60 seconds, likely questions with answers, limits.
5. **List the visuals:** each with what it shows, the caption, the channel, the size and alt text. Real interface over illustrations; a short GIF or video for anything with motion.
6. **Check consistency.** The same core message, the same feature name (as labelled in the interface), the same availability and the same CTA in every piece. Every claim has its proof; anything unproven is cut or softened.
7. **Hand over** with the send order: in-app and changelog when the feature goes live, then email, then social on the same day, the founder post within the first two days, the blog post as the link target for all of them.

## Output

```markdown
## Feature announcement kit: <feature>, <date>
Tier: <1/2/3>. Audience: <who benefits most>. Availability: <…>. CTA: <action> → <deep link>.
Story: before <…> / after <…> / moment <…> / proof <… (source)>.
Core message: <one sentence>. Headline: <recommended> (alternatives: <…>)

### Blog post
<title, then the post>

### Email (<segment>)
Subject (<n> chars): <…>  Preview (<n> chars): <…>
<body>  Button: <label> → <link>

### Social
Company (<n> words): <…>
Founder: <…>
X (<n> chars): <…>

### In-app (<modal / banner / tooltip>)
<headline> / <body> / <button>

### Changelog entry
**<Label>** <Title>: <summary> [<docs>](<link>)

### Sales and support note
<bullets>

### Visuals
| # | Shows | Caption | Channel | Size | Alt text |

### Send order
<when each piece goes out>
```

## Quality checks

- One core message appears, in substance, in every piece.
- No "we're excited to announce", no superlatives without proof, no claim without a source.
- Character and word counts are within the limits stated for each channel, and shown next to each piece.
- Every CTA points to the same place and the link opens the feature or its docs.
- Email and in-app go only to people who have the feature.
- Every visual has alt text, and the feature name matches the interface.

## Common mistakes

- **Leading with the feature name.** Nobody wakes up wanting "Bulk actions 2.0". Lead with the moment it fixes.
- **Writing for everyone.** A message for all users lands with none. Write for the people who asked, mention the others second.
- **The same text pasted everywhere.** A blog intro makes a poor push notification. Adapt length and hook per channel; keep the message.
- **Tier 1 effort for a Tier 3 change.** Over-announcing small things trains people to skip your emails.
- **Announcing to people who don't have it.** Staged rollouts need segmented email and in-app targeting.
- **Mock-ups instead of the product.** Screenshots of the real interface earn more trust than illustrations.

## Related skills

- `launch-plan`: owners, dates and the go/no-go gate around the kit.
- `release-notes-writer`: the full list of changes in the release.
- `changelog-to-marketing`: weekly announcements across many small changes.
- `linkedin-post-writer`: longer or repeated LinkedIn posts about the feature.
- `on-brand-images`: the visuals in the brand's style.
- `short-video`: a short feature film for social and the blog post.
- `landing-page-copy`: a dedicated page when the feature is big enough to have one.
