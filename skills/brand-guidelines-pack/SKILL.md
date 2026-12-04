---
name: brand-guidelines-pack
description: "Assembles a brand's visual and verbal rules into one shareable guidelines document: logo versions, spacing and misuse, the colour palette with hex and RGB values and checked text-contrast pairs, typography with fallbacks and a type scale, imagery, icons and charts, the voice in brief with examples, and do and don't rules for the assets the team actually makes, in a full version and a two-page essentials sheet, with every undecided item marked instead of invented. Use when someone asks for brand guidelines, a brand book, a style guide, a brand kit document for an agency or freelancer, or rules for our colours, fonts and logo."
license: MIT
compatibility: "Any AI agent. Needs the brand's logo files, colour values and font names from the team or its design files; web fetch helps to see what the live site uses. Contrast ratios are computed, so a code tool or contrast checker helps."
metadata:
  title: "Brand guidelines pack"
  category: "Brand and positioning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, screenshot_page, create_artifact, share_artifact (Slate MCP); Brand Kit, Web research and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/brand-guidelines-pack"
  author: "Slate"
  version: "1.0.0"
---

# Brand guidelines pack

Most brand books are either a 60-page PDF nobody opens or a page of swatches with no rules. This skill documents what the brand has already decided, checks it (text contrast, font fallbacks, which logo files exist), and writes rules for the assets people actually make: social posts, slides, ads, documents and web pages. It delivers a full guide and a two-page essentials sheet that a freelancer can follow on day one, and it marks anything undecided as a proposal rather than inventing an official-looking value. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning, voice or brand colours.

## When to use

- "Create brand guidelines", "brand book", "style guide", "a brand kit document for our agency", "what fonts and colours do we use", "rules for using our logo", "onboard a freelancer to our brand".
- After a visual refresh, before a campaign with outside partners, when assets look different every time someone new makes them.
- Not for designing a new visual identity from scratch. This skill documents decisions; where none exist it can propose a starter palette or type pairing, labelled as a proposal.
- Not for defining the voice: use `brand-voice`, then summarise it here.
- Not for checking live profiles and pages against the rules: use `brand-consistency-across-channels`.
- Not for producing on-brand images: use `on-brand-images`.

## What you need

Required:
- **Logo files** or links, and which versions exist (full, horizontal, stacked, icon, one-colour).
- **Brand colours** as hex values, or a design file or site to read them from.
- **Fonts**: names, weights in use, and licence terms (who may install them).

Ask for, or assume and state:
- **Voice**: an existing voice guide or the Brand Kit's voice summary.
- **Existing guidelines**, even outdated ones, and examples of assets the team likes.
- **Who reads it**: internal team, agencies, partners, press. This sets the depth.
- **What gets made most**: social posts, slides, ads, documents, emails, web pages, packaging, events.
- **Print**: whether print matters. CMYK and Pantone values come only from a designer or printer; never convert and present them as official.

## Data and tools

- **In Slate:** Brand Kit holds the logo, icon and brand colours along with the description, voice and CTAs. Web research reads the live site to see what's in use. Artifacts holds the guidelines document and gives agencies a link to it.
- **With the Slate MCP server:** `get_brand_context` for the description, audiences and writing style (it doesn't return the logo or colours, so ask for them or read them in the app); `web_research` with `action: "scrape"` for the site's text and pages; `screenshot_page` to capture how the homepage and key pages look today for the examples; `create_artifact` for the document and `share_artifact` with `action: "create"` for a link. Text extraction doesn't return exact CSS colours or fonts: take them from the design file, or read the computed styles in a browser.
- **Without Slate:** the team's files, the browser's developer tools for computed colours and fonts, and any document tool for the result.

## Procedure

1. **Inventory what's decided.** For each element (logo, colours, type, imagery, icons, voice, templates) mark it *decided* (with its source), *inconsistent* (two versions in use; show both) or *missing*. Ask the owner to settle inconsistencies, and send any missing files, in one message before writing rules on top of them.
2. **Logo.** Versions and when to use each; clear space (expressed with an element of the logo itself, such as the height of the icon); minimum size for screen (pixels) and print (millimetres) if given; allowed backgrounds; 6–8 misuses with a reason each (stretching, recolouring, effects, busy backgrounds, rotating, rebuilding the wordmark); file formats and where to download them.
3. **Colour.** Primary, secondary, neutrals and, if the product uses them, status colours. Each with name, hex and RGB; CMYK and Pantone only when supplied. Suggest proportions, labelled as guidance. **Compute the contrast ratio** of every text and background pair you recommend: WCAG AA needs 4.5:1 for normal text and 3:1 for large text (about 24px, or 19px bold) and for interface elements. List approved pairs, and pairs to avoid with their ratio.
4. **Typography.** Heading and body typefaces with the weights in use; fallback fonts for when the brand font isn't installed (slides, shared documents, email); a type scale for web and documents (if none exists, propose one, such as a 1.25 ratio from a 16px base, labelled proposed); body line length 45–75 characters and line height around 1.5; licence notes for outside partners.
5. **Imagery, icons and charts.** Photo style (real people or not, setting, light, framing), illustration style, icon style (line or filled, stroke weight, corner radius), chart colour order for data series, and what to avoid (generic stock, clichés of the category). Use examples from the brand's own site where possible.
6. **Voice in brief.** From the voice guide: the three to five attributes with their limits, words to use and avoid, three example pairs. If no voice exists, mark the gap and point to `brand-voice`.
7. **Application rules.** For the four to six asset types the team makes most: logo placement, margins, colour use, type sizes and one do and one don't each.
8. **Governance.** Owner, where the files live, how to ask for an exception, version and date, and what triggers an update.
9. **Package two versions.** The full guide and a two-page essentials sheet (logo do and don't, palette with approved pairs, fonts with fallbacks, voice in five lines, links). Follow the outline in `references/guidelines-template.md`. Every proposal is labelled.

## Output

The full guide (Markdown or an artifact, exportable to PDF) and the essentials sheet. Summary block at the top:

```markdown
# <Brand> brand guidelines, v<n>, <date>
Owner: <name>. Files: <link>. Status: <n> decided, <n> proposed, <n> missing.

## Essentials
Logo: <versions, clear space, minimum size, top 3 don'ts>
Colours: | Name | Hex | RGB | Use |
Approved text pairs: | Text | Background | Ratio |
Type: <heading font / body font / fallbacks>
Voice: <attributes in one line each>

## Full guide
<sections from references/guidelines-template.md>

## Open decisions
- <item>: proposal <…> (needs <owner>'s sign-off)
```

## Quality checks

- Every hex value comes from a named source (design file, Brand Kit or the live site's computed styles).
- Every recommended text pair has a computed contrast ratio that passes for its size.
- Each font has a fallback for slides, documents and email.
- No CMYK or Pantone value was converted or guessed.
- Proposed items are labelled; decided items cite their source.
- Logo files are linked, not just described.
- The essentials sheet fits two pages and agrees with the full guide.

## Common mistakes

- **Inventing official values.** A plausible Pantone number in a brand book gets printed. Leave it blank until a designer supplies it.
- **Never checking contrast.** Light grey on white looks elegant and fails half your readers.
- **No fallback fonts.** The first shared slide deck ends up in a default font.
- **Rules for assets nobody makes.** Detailed print rules for a team that only ships web and social waste the reader's time.
- **Too long to use.** If the essentials don't fit two pages, people won't read the rest.
- **Adjective-only voice.** "Friendly and bold" without examples changes nothing; include the pairs.

## Related skills

- `brand-voice`: the voice section's source.
- `brand-kit-setup`: keep the Brand Kit in Slate in step with the guide.
- `brand-consistency-across-channels`: check live profiles and pages against the guide.
- `on-brand-images`: images that follow the imagery rules.
- `ad-creative-generator`: ad variants that follow the colour and type rules.
- `creator-brief`: the short brand rules to give creators.
