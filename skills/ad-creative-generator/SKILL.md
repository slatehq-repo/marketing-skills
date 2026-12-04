---
name: ad-creative-generator
description: "Turns approved ad concepts into finished on-brand static ad images: a reviewed master per concept, test variants that change one thing at a time, and every size the placements need (Meta Feed 4:5, Stories and Reels 9:16, LinkedIn and Google 1:1 and 1.91:1), each checked for brand colours, exact on-image text, safe zones and policy problems, with a review sheet and upload-ready file names. Use when someone asks to make ad images, create Facebook, Instagram or LinkedIn ad creatives, resize an ad for Stories, make variants of a winning ad, or produce static ads for a launch. Requires Slate (slatehq.com): image generation in your brand's style from Brand Kit."
license: MIT
compatibility: "Requires the Slate app: Images (image generation and editing in the brand's style) and Brand Kit. Image generation isn't available through the Slate MCP server yet. Without Slate, use an image model that accepts reference images, plus a design tool for exact text and logos."
metadata:
  title: "Ad creative generator"
  category: "Paid media"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Images, Brand Kit, Web research, Screenshot and Artifacts in the Slate app; get_brand_context, screenshot_page, web_research, create_artifact (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ad-creative-generator"
  author: "Slate"
  version: "1.0.0"
---

# Ad creative generator

Turns approved ad concepts into finished static ad images for Meta, LinkedIn and Google display placements. It writes one brief and prompt per concept, generates and reviews a master image, makes test variants that change one thing at a time, then produces every size the placements need, each checked for brand colours, exact on-image text, safe zones and policy problems. Real products, screens and logos come in as references, never drawn from memory. The result is a reviewed set with a sheet that pairs each file with its copy and landing page, ready to upload.

> **Requires Slate.** This skill runs on image generation in your brand's style (Brand Kit colours, logo and reference images) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (image generation isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Make ad images for this campaign", "create Facebook and Instagram ad creatives", "LinkedIn ad images", "resize this ad for Stories", "variants of our best ad", "static ads for the launch".
- After the concepts and copy are approved, before the test round.
- Not for deciding what the ads say: use `meta-ads-creative-concepts` (Meta) or `linkedin-ads-plan` (LinkedIn) first.
- Not for blog, social post or website images: use `on-brand-images`.
- Not for video ads: use `short-video` for brand films or `ugc-video-ad-scripts` for creator videos.
- Not for search ad text: use `responsive-search-ads`.

## What you need

Required:
- **The concepts**: per ad, the one idea, the exact on-image text (a hook and at most one proof line), the CTA and the copy it runs with. If these aren't settled, run `meta-ads-creative-concepts` first.
- **Platforms and placements**: Meta Feed, Stories and Reels; LinkedIn; Google Demand Gen or display; others.
- **Brand Kit** with colours as hex values and the logo file.

Ask for, or assume and state:
- **References**: 2–3 past ads or brand visuals that look right. Default: Brand Kit only, and say the style may drift.
- **Real assets**: product photos, app screens, customer logos used with permission. Default: screenshots of the public product pages.
- **Variants**: how many per concept and what changes. Default: the master plus two variants.
- **Landing page** per ad, for visual continuity between ad and page.

## Data and tools

- **In Slate:** Images (app only) generates and edits images in the brand's style from Brand Kit colours and logo plus the reference images attached to the job, and edits a chosen result instead of regenerating the set. Brand Kit holds colours, logo, voice and products. Web research reads the landing page for the offer and its terms; Screenshot captures the landing page and public product pages as true-to-life references. Artifacts share the review sheet with the team.
- **With the Slate MCP server:** image generation isn't available through MCP yet; use the Slate app. `get_brand_context` for colours and logo; `screenshot_page` for product and landing page references; `web_research` with `action: "scrape"` for the offer; `create_artifact` for the review sheet.
- **Without Slate:** an image model that accepts reference images, given the hex colours, logo file and references on every call; a design tool to place exact text and logos when the model garbles them.

## Procedure

1. **Lock the brief per concept**: the one idea a viewer gets in a second, the exact on-image text, the subject, the real assets it needs and where the text space goes. Mark anything you guessed.
2. **Decide how each element is made.** Scenes, illustrations and backgrounds: generated. Products, app screens and logos: real files passed as references or placed on top, never drawn from memory. Text: generated only when it is a few words; longer lines are placed in a design tool. Charts and tables: built as charts, not generated.
3. **Plan the size set** from the placements; `references/sizes-and-checks.md` lists ratios, pixel sizes and safe zones. Generate the master in the ratio that will carry the most spend (usually 4:5 for Meta, 1:1 or 1.91:1 for LinkedIn), with the subject on one third and clean space for the text.
4. **Write the prompt** as one paragraph of 60–150 words, in this order: image type and medium; the subject in concrete detail; setting; composition, framing and where the empty space is; light and mood; palette by hex value; any on-image text as an exact quoted string with its position; what to take from each reference. Describe what you want, not what you don't, and leave out quality boilerplate ("4K, ultra-detailed").
5. **Generate the master** (one or two candidates per concept) and **review it before anything else** against the checklist in the reference: idea readable at thumbnail size, text spelled exactly, logo and product true to the reference, palette on brand, no distorted hands or faces, no fake interface elements, text inside the safe zones. Fix one thing per edit, on the closest result. Stop after three rounds and report what the model couldn't do, with the best result attached.
6. **Make variants that test one thing.** Hold everything else fixed and change only the hook text, the visual subject or the background treatment. Give each a variant ID that says what changed.
7. **Make the sizes.** Recompose each approved master for every ratio by editing (extend the background, move the text block), never by stretching or by cropping off text. Recheck safe zones and legibility on a phone screen.
8. **Package.** Name files `<campaign>_<concept>_<variant>_<ratio>_<yyyymmdd>`. Build the review sheet: thumbnail, variant ID, what changed, on-image text, the primary text and headline it pairs with, landing page, checks passed. Note which images are AI-generated and follow each platform's labelling rules for AI content where they apply. Never present a generated image as a photo of the real product, a real customer or a real result.

## Output

The image files plus a review sheet (an artifact or a sheet), in this shape:

```markdown
## Ad images: <campaign>, <date>
Concepts: <n>. Placements: <list>. References used: <list>. Brand Kit: <colours, logo version>.

### Set
| File | Concept | Variant (what changed) | Ratio | On-image text | Pairs with copy | Landing page | Checks |

### Not delivered
- <concept / size>: <what the model couldn't do; what's needed instead: a real photo, a designer pass>
```

## Quality checks

- Every image was looked at, full size and at thumbnail size, before delivery.
- On-image text matches the approved text letter for letter, and no extra words appeared.
- Products, screens and logos come from real references and match them.
- Each placement has its own ratio, and text sits inside the safe zones.
- Variants change one thing each, and the sheet says what.
- No implied testimonials, real-person likenesses, fake buttons or before-and-after bodies.

## Common mistakes

- **Generating before the brief is fixed.** Most weak ad images come from a vague idea, not a weak model.
- **Long text in the image.** Models garble it and feeds shrink it. Keep a hook and one proof line; the rest goes in the copy.
- **Drawing the product from memory.** It comes out subtly wrong. Pass the real photo or screen as a reference.
- **Stretching one image to every size.** Recompose per ratio and check the vertical safe zones.
- **Regenerating the whole set to fix one flaw.** Edit the closest result, one change at a time.
- **Variants that change everything.** The test can't tell you which change mattered.

## Related skills

- `meta-ads-creative-concepts`: the concepts and copy these images carry.
- `linkedin-ads-plan`: LinkedIn audiences, formats and copy.
- `on-brand-images`: images for blogs, social posts and web pages.
- `ad-claims-compliance-check`: policy and claims on the copy and the on-image text.
- `paid-social-test-plan`: how to test the variants.
- `brand-guidelines-pack`: when the brand's visual rules aren't written down yet.
