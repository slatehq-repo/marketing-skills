---
name: on-brand-images
description: "Makes featured images, in-article illustrations, social visuals and web graphics that look like the brand. It plans the set from the content (a featured image plus at most three section images that explain something), writes a brief and a 60–150-word prose prompt per image, steers every call with the brand's colours, logo and two or three reference images, looks at every result before delivery, and fixes one thing at a time on the closest result instead of regenerating the set. Use when someone asks for a blog header, a featured image, images for an article, a social graphic, an Open Graph image, a website illustration or on-brand visuals. Requires Slate (slatehq.com): image generation in your brand's style."
license: MIT
compatibility: "Requires the Slate app: Images (generation and editing in the brand's style) and Brand Kit. Image generation isn't available through the Slate MCP server yet. Without Slate, the briefs and prompts work with any image model that accepts reference images."
metadata:
  title: "On-brand images"
  category: "Video, podcast and creative"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Images, Brand Kit, Web research, Screenshot, Artifacts and Publishing in the Slate app; get_brand_context, web_research, screenshot_page (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/on-brand-images"
  author: "Slate"
  version: "1.0.0"
---

# On-brand images

Makes images for articles, social posts and web pages that look like they came from the brand's own designer: the same colours, the same line and style, one clear idea per image. It plans the set from the content first, writes a short brief and a full prose prompt for each image, passes the brand's references on every call, and looks at every result before anyone else does. An image model left alone fills every gap with the average (a generic office, a blue gradient, a smiling stock person); this skill answers the model's questions before it has to guess.

> **Requires Slate.** This skill runs on image generation in your brand's style (Brand Kit colours, logo and reference images) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (image generation isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Make a featured image for this post", "images for this article", "a header for the blog", "a LinkedIn graphic for this", "an OG image for the page", "an illustration for the homepage section", "make our images look on brand".
- A new article before publishing, a refresh of old posts that have stock photos, a set of visuals for a launch post.
- Not for ad images in every placement size: use `ad-creative-generator`.
- Not for charts, data graphics or infographics: models garble numbers; use `infographic-brief`.
- Not for slide decks: use `presentation-designer`.
- Not for briefing a human designer on a campaign: use `creative-brief`.

## What you need

Required:
- **The content or the job**: the article (URL or text), or for a one-off, where the image goes and what it must do.
- **Brand Kit** with colours as hex values and the logo file. If it's missing, ask for the hex values; don't guess them from a screenshot.

Ask for, or assume and state:
- **References**: 2–3 images that look right (past headers, illustrations, the site's hero). Default: Brand Kit only, and say the style may drift across the set.
- **Medium**: flat illustration, editorial photo style, 3D render, or the brand's own style. Default: whatever the references show; without references, flat illustration for B2B software.
- **Headline space**: whether a designer or template will put text on top. Default: leave clean space on one side of featured images.
- **Real assets**: product screens, product photos or logos that must appear. They come in as references, never drawn from memory.
- **Scope**: default for an article is one featured image plus up to three section images.

## Data and tools

- **In Slate:** Images (app only) generates and edits images in the brand's style from Brand Kit colours and logo plus the reference images attached to the job; edit a chosen result instead of starting over. Brand Kit holds colours, logo and voice. Web research reads the article from its URL. Screenshot captures public product pages as true-to-life references. Publishing places the finished images in the CMS post; Artifacts holds the plan and the set for review.
- **With the Slate MCP server:** image generation isn't available through MCP yet; use the Slate app. `get_brand_context` for colours and logo; `web_research` with `action: "scrape"`, the `url` and `extract_mode: "markdown"` to read the article and its headings; `screenshot_page` with the `url` for product references.
- **Without Slate:** an image model that accepts reference images, given the hex colours, the logo file and the references on every call; a design tool to place exact text and logos when the model gets them wrong.

## Procedure

1. **Read the content.** For an article, read it whole and list the H2s. Choose sections by how much an image would explain (an abstract idea, a process, a before and after, a comparison), not the first three headings. For a one-off, write the purpose and placement in one line.
2. **Write the brief for each image.** Purpose and placement; the one idea a viewer should get in one second (an image that says two things says nothing); the archetype (concept metaphor, process scene, product in context, people at work, brand pattern); the aspect ratio from the placement (`references/prompts-and-checks.md`); where the headline space goes; any text in the image (short quoted labels only, never sentences); which real assets and references it needs.
3. **Show the plan before spending.** One table: image, placement, one-line idea, archetype, ratio, references. Add the image count and what the run will use. Ask once for a go-ahead; a routine single image needs no ceremony.
4. **Write each prompt** as one paragraph of 60–150 words, in this order: image type and medium; the subject in concrete, material-level detail; the setting; composition, framing and where the empty space is; light and mood; style and palette, with brand colours by hex; any text as an exact quoted string with its position; what to take from each reference. Describe what you want rather than what you don't, keep one focal subject, prefer concrete nouns to adjectives, and leave out quality boilerplate ("4K, ultra-detailed, masterpiece").
5. **Generate.** One image per utility placement; up to two candidates for a featured image or hero. Pass the references on every call. For a consistent set, pass the first accepted image as a reference for the rest; there's no seed to reuse.
6. **Look at every result before delivering it**, at full size and at thumbnail size, against the checklist in the reference: the idea reads in one second; the empty space is where the headline goes; any text is spelled exactly; no extra fingers, warped logos, duplicated objects or melted edges; the palette matches the hex values; the medium and tone match the references.
7. **Fix one variable per retry.** Change only the subject detail, the composition, the light or the style, keep the rest of the prompt identical, and edit the closest result rather than generating fresh. For an edit, say only what changes and what must stay exactly as it is. Stop after three rounds and report what the model couldn't do, with the best result attached.
8. **Place and deliver.** The featured image goes in the CMS featured field or under the title; section images go just below their H2. Every image gets alt text that says what it shows and why it's there, in under 125 characters, and a descriptive file name (`<post-slug>-<idea>.png`). Never change the article's text while placing images. Use the hosted URLs the image tool returns in the CMS and the review document.

## Output

```markdown
## Images: <article title or job>, <date>
References used: <list>. Brand Kit: <colours, logo version>. Medium: <...>.

| # | Placement | Idea (one line) | Ratio | File / URL | Alt text | Rounds | Notes |
|---|---|---|---|---|---|---|---|
| 1 | Featured | | 3:2 | | | 1 | headline space left |
| 2 | Below "<H2>" | | 3:2 | | | 2 | |

### Prompts
1. <the final prompt for image 1>

### Not delivered
- <image>: <what the model couldn't do; what's needed instead: a real photo, a designer pass, a chart>
```

## Quality checks

- Every image was looked at, full size and as a thumbnail, before delivery.
- Each image carries one idea, and you can state it in a sentence.
- Colours match the Brand Kit hex values; the set looks like one family.
- Any text in an image is a short label, spelled exactly as quoted.
- Products, screens and logos match their references; none was drawn from memory.
- No real person's likeness, no copyrighted character, no living artist's style by name, no implied testimonial.
- Every image has alt text and a descriptive file name; the article text is unchanged.

## Common mistakes

- **Prompting with keywords** ("cloud, savings, modern, blue, 4k"). Write the brief to an illustrator who can't ask questions.
- **Decorating instead of explaining.** A section image should make the section easier to understand, not just break up text.
- **Asking the model for data.** Charts and numbers come out wrong; build them as charts.
- **Regenerating the whole set to fix one image.** Edit the closest result, one change at a time.
- **Changing everything between retries.** You can't tell which change helped.
- **Skipping references.** Without them, each image drifts toward the model's house style and the set stops looking like one brand.

## Related skills

- `ad-creative-generator`: static ads in every placement size.
- `infographic-brief`: data graphics and infographics.
- `brand-guidelines-pack`: when the brand's visual rules aren't written down yet.
- `seo-article-writer`: the article these images go into.
- `content-to-cms-publisher`: publishing the post with its images.
- `carousel-writer`: slide-by-slide social carousels.
