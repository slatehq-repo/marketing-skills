---
name: presentation-designer
description: "Turns an outline or a draft into a designed slide deck in the brand's theme. It fixes the storyline first (one message per slide, headlines that state the takeaway), sets a theme from the brand's colours and fonts, picks a layout for every slide from a fixed menu, turns numbers into labelled, editable charts, writes speaker notes, builds the .pptx (or a spec for the user's slide tool), then renders and checks every slide for overflow, contrast and alignment before handing it over. Use when someone asks to design a deck, make slides from an outline or document, turn a doc into a presentation, apply the brand to a deck, or make a sales, launch, webinar, conference or board presentation look professional."
license: MIT
compatibility: "Any AI agent. Building the file needs an agent that can write .pptx files, or the user's slide tool (Google Slides, Keynote, PowerPoint) working from the slide spec. The visual check needs the slides rendered to images, for example with LibreOffice."
metadata:
  title: "Presentation designer"
  category: "Video, podcast and creative"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_artifact (Slate MCP); Brand Kit, Images and Artifacts in the Slate app, where the agent can also build the .pptx file"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/presentation-designer"
  author: "Slate"
  version: "1.0.0"
---

# Presentation designer

Turns an outline into a deck that looks designed and reads clearly: the story checked first, a theme taken from the brand, a deliberate layout on every slide, charts people can read from the back of the room, and a final pass on the rendered slides, not the code that made them. Generic slide generation puts every point on the same title-and-bullets slide in a default blue; this skill decides what each slide must say, then picks the layout that says it fastest. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the colours, fonts and logo come in without pasting.

## When to use

- "Design this deck", "make slides from this outline", "turn this doc into a presentation", "put our deck in our brand", "make this look professional", "a sales deck", "slides for the webinar", "the board deck needs design".
- An outline, a written draft, notes or an old deck exists and needs to become finished slides.
- Not for deciding what an agency client's quarterly review says: use `client-qbr-deck`.
- Not for a one-page sales leave-behind: use `sales-one-pager`.
- Not for social carousels: use `carousel-writer`.
- Not for single images or illustrations: use `on-brand-images`.

## What you need

Required:
- **The content**: an outline, a draft, notes or an existing deck.
- **The setting**: presented live by a speaker, or read alone (sent as a file or a link). It changes how much text each slide carries.
- **The audience and the one thing** they should do or decide after the deck.

Ask for, or assume and state:
- **Brand**: colours as hex values, fonts, logo; or a template file. Default: Brand Kit; without one, a theme built from the topic, shown before building.
- **Length**: default about one slide per minute for a live talk, 10–15 slides for a sent deck.
- **Format**: 16:9 (default) or 4:3.
- **Assets**: product screenshots, photos, customer logos with permission, data files for charts.
- **Output**: .pptx (default), or a slide-by-slide spec for Google Slides or Keynote.

## Data and tools

- **In Slate:** Brand Kit gives colours, fonts, logo and voice. In the Slate app the agent can write the .pptx itself from the outline and the theme. Images (app only) makes on-brand illustrations and backgrounds for title and section slides. Artifacts holds the outline and the slide spec for review.
- **With the Slate MCP server:** `get_brand_context` for colours, fonts, logo and voice; `create_artifact` (`title`, `content_text`) for the outline and slide spec. Building the file happens in the agent you run, or in the Slate app.
- **Without Slate:** any agent that can write .pptx files, or the user's slide tool working from the slide spec; brand colours and fonts from the brand guide or the user; a converter such as LibreOffice to render slides to images for the check.

## Procedure

1. **Set up.** Write down the setting (live or read alone), the audience, the one action, the length and the format. Live decks carry little text and put detail in the speaker notes; read-alone decks need full-sentence headlines and a short body so they make sense without a speaker.
2. **Fix the storyline before any design.** Write the deck's key message in one sentence. Then write every slide's headline as a full-sentence takeaway ("Setup time fell from two weeks to two days", not "Results"). Read the headlines alone, in order: they must tell the whole story. One message per slide; split any slide that carries two. Pick the spine that fits: situation, complication, resolution for a recommendation; problem, shift, product, proof, how it works, ask for a sales deck; answer first, then the evidence, for an update. If the storyline changed the user's outline, show the new headline list before building.
3. **Set the theme.** From Brand Kit, the brand guide or the template: colours by role (background, text, primary, one accent, and three to five chart colours that are distinguishable), a title font and a body font, a type scale, the logo's place, and one visual motif repeated across slides. Use fonts the presenter's machine will have, or embed them; a missing font reflows every slide. Without a brand, build a theme from the topic and show it first. The theme spec is in `references/layouts-and-qa.md`.
4. **Pick a layout for every slide** from the menu in the reference: title, section divider, big number, statement, two columns, image and text, chart with takeaway, comparison table, process or timeline, card grid, quote, closing. Match the layout to the message: a single result is a big number, a sequence is a process, a choice is a comparison. Vary layouts; never three of the same in a row. Every slide gets a visual element (a chart, a real screenshot, an image, an icon set, a big number), not text alone.
5. **Make the visuals.** Charts are native and editable, not pictures: the title states the takeaway, values are labelled on the data, the key series is in the accent colour and the rest are muted, and a source line sits under it. Product screenshots are real and cropped to the part that matters. Icons come from one set in one style. Illustrations come from the brand's style (`on-brand-images`), not generic stock.
6. **Fit the copy.** At most four bullets on a live slide, each about 12 words or fewer; body text large enough to read at the back of the room (at least about 18 pt for a live deck). Numbers are copied exactly from the source and every chart's data matches it. Detail goes in the speaker notes, written as what the speaker will say, not a copy of the slide.
7. **Build the file.** Apply the theme as the deck's master or template so every slide inherits it; when the user gave a template, use its layouts instead of drawing new ones. Put speaker notes in the notes field, never in a text box on the slide.
8. **Render and check every slide** as an image, with fresh eyes: text overflowing or cut off (check first), overlaps, cramped or uneven gaps, edges closer than about half an inch, low contrast, misaligned columns, leftover placeholder text, charts without labels. Fix in the source, re-render the changed slides, and stop when a pass finds nothing new. If you can't render the slides, say the visual check wasn't done.
9. **Hand over** the file, the outline with headlines, and a short note on the theme and anything you couldn't do (a missing logo file, a chart that needs real data).

## Output

The deck file plus this summary:

```markdown
## Deck: <title> (<n> slides, <live / read alone>, 16:9)
Key message: <one sentence>. Audience: <who>. Ask: <the one action>.
Theme: <primary #hex, accent #hex, title font / body font>, motif: <…>.

| # | Headline (the takeaway) | Layout | Visual | Notes |
|---|---|---|---|---|
| 1 | | Title | brand illustration | |
| 2 | | Big number | | source: <…> |

Checks: rendered and reviewed <yes / not possible: why>. Open items: <…>.
```

## Quality checks

- The headlines alone tell the story in order; each slide has one message.
- Every slide has a visual element, and no layout repeats three times in a row.
- Colours and fonts match the brand's theme; one accent colour, used for emphasis only.
- Every chart is native, titled with its takeaway, labelled, and sourced; its numbers match the source.
- No text overflows its box, and contrast is readable on every slide.
- Speaker notes are in the notes field.
- Every slide was looked at as a rendered image, or the summary says the visual check wasn't possible.

## Common mistakes

- **Designing before the story works.** Pretty slides can't fix a headline list that doesn't add up.
- **Topic headlines.** "Q3 results" makes the audience do the work; "Q3 signups beat plan, led by the free tool" doesn't.
- **The same layout on every slide.** It reads as a document pasted into slides.
- **Decorative filler**: accent stripes, thin lines under titles, generic stock photos. Use space, a real screenshot or a chart instead.
- **Charts pasted as images.** Nobody can update them, and they blur when projected.
- **Checking the code instead of the slides.** Overflow and overlaps only show up in the render.

## Related skills

- `client-qbr-deck`: the content and numbers for an agency's quarterly review.
- `sales-one-pager`: a single page instead of a deck.
- `on-brand-images`: illustrations and backgrounds for title and section slides.
- `infographic-brief`: one complex data visual that needs a designer.
- `messaging-framework`: when the deck's message itself isn't settled.
- `brand-guidelines-pack`: when the brand's colours and fonts aren't written down yet.
