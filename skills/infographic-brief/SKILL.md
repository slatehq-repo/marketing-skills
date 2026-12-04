---
name: infographic-brief
description: "Writes the brief a designer or a charting tool needs to build an infographic: the one takeaway that becomes the headline, the data with a source and date for every number, the structure that fits the data (big numbers, comparison, process, timeline, ranking, part of a whole, change over time), a top-to-bottom wireframe with every word of copy, chart specs, brand direction, sizes per channel, alt text and the source footnote. Use when someone asks for an infographic, a visual for a statistic or a study, a stat graphic, a process or timeline graphic, a data visual for a blog or LinkedIn, or to turn a report, survey or article into a shareable graphic."
license: MIT
compatibility: "Any AI agent. Web search helps to verify numbers and find primary sources. The graphic itself is made by a designer, a design tool or a charting tool from the brief."
metadata:
  title: "Infographic brief"
  category: "Video, podcast and creative"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Web research, Images and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/infographic-brief"
  author: "Slate"
  version: "1.0.0"
---

# Infographic brief

Writes the brief that turns data into a graphic people understand in a few seconds and trust enough to share: one takeaway, numbers that each have a source and a date, a structure chosen from the shape of the data, and every word of copy written before anyone opens a design tool. A designer can build from it without a follow-up call, and a charting tool can plot from its data table. Generic requests produce a tall poster of loosely related stats with no source line; this brief cuts to the numbers that support one point and shows where each came from. In [Slate](https://slatehq.com) it also reads your Brand Kit, so colours, fonts and logo are already in the brief.

## When to use

- "Make an infographic from this report", "a visual for this stat", "turn our survey results into a graphic", "a process graphic for the blog", "a timeline of the category", "a LinkedIn data visual", "something shareable for the PR pitch".
- After a study, survey or report is finished; for a blog post with a process or a comparison; for a linkable asset or a press pitch.
- Not for illustrations and featured images without data: use `on-brand-images`.
- Not for slide decks: use `presentation-designer`.
- Not for planning the study itself: use `original-research-report`.
- Not for pitching the data story to journalists: use `digital-pr-data-story`.

## What you need

Required:
- **The source content**: the report, survey results, article or data table.
- **Where it will live**: blog, LinkedIn, Instagram, a press pitch, a sales leave-behind, a landing page. This sets the size and the text budget.

Ask for, or assume and state:
- **What the viewer should do**: share it, click through, cite it, remember one fact. Default: understand one point and click to the full piece.
- **Brand**: colours as hex values, fonts, logo, icon style. Default: Brand Kit.
- **Producer**: a designer, a design tool, a charting tool, or HTML. Default: a designer, with a data table a charting tool can read.
- **Deadline and number of versions** (for example a tall blog version plus a square social cut).

## Data and tools

- **In Slate:** Brand Kit gives colours, fonts, logo and voice. Web research finds and reads the primary sources behind each number. Images (app only) can make the illustration elements (an icon set, a hero illustration) in the brand's style, never the charts or numbers. Artifacts holds the brief for the designer.
- **With the Slate MCP server:** `get_brand_context` for colours, fonts and logo; `web_research` with `action: "google_search"` and a `query` to find the primary source for a figure, and `action: "scrape"` with the `url` to read it; `create_artifact` (`title`, `content_text`) for the brief.
- **Without Slate:** take brand colours and fonts from the brand guide; verify numbers with web search or the original files; hand the brief to the designer or charting tool.

## Procedure

1. **Write the purpose and placement.** Where it lives, who sees it, what they should do. A LinkedIn graphic must work in a feed at phone size; a blog graphic can be taller and denser; a press asset needs a source line a journalist can cite.
2. **Write the takeaway.** One sentence the viewer should remember. It becomes the headline, stated as a finding ("Most teams publish less than they plan", not "Content planning statistics"). If the data doesn't support one clear takeaway, say so and propose two smaller graphics or none.
3. **Build and verify the data table.** One row per number: the figure, unit, what it measures, the primary source with a link, the date, the sample or method, and notes. Go back to the original study, not the blog that quoted it. Compare only numbers measured the same way. Show the arithmetic for anything derived (percentage changes, shares). Round consistently. Flag numbers older than about two years. Never fill a gap from memory: mark it `needs source` and leave it out of the design until it has one.
4. **Choose the structure from the data**, not from a template:

   | The data is | Structure | Visual |
   |---|---|---|
   | One to three standout numbers | Big numbers | Large figures with short labels |
   | Two or three options side by side | Comparison | Columns or a table with the winning cells tinted |
   | Steps in order | Process | Numbered flow, three to seven steps |
   | Events over time | Timeline | Dated markers on a line |
   | Values to rank | Ranking | Sorted horizontal bars |
   | Shares of one whole that add to 100% | Part of a whole | One stacked bar, or a donut with five slices or fewer |
   | A measure changing over time | Trend | Line chart |
   | Places that matter to the point | Map | Only when location is the point |

5. **Order the story top to bottom**: the headline, the key visual that proves it, three to six supporting sections, the "so what" line, then the source footnote and brand. Cut any section that doesn't support the takeaway, however interesting.
6. **Write the wireframe and every word.** Section by section: rough height share, the content, the visual type, and the exact copy. Keep each section to about 25 words or fewer; a social graphic usually carries 150 words or fewer in total. The designer should not have to write anything.
7. **Specify each chart**: type, the exact data rows, sort order, axis start (bars start at zero), direct labels instead of a legend where possible, the highlighted value in the accent colour and the rest muted. No 3D, no dual axes, no decorative distortion of proportions.
8. **Set the brand direction**: colour roles by hex, fonts and sizes, icon style (one set), illustration style if any, logo placement, and two or three references with what to take from each.
9. **List the sizes and versions** from `references/sizes-and-example.md`. A tall blog graphic rarely works in a feed; plan a square or 4:5 cut, or split it into a carousel with `carousel-writer`.
10. **Write the accessibility layer**: alt text that states the takeaway and the key numbers; a text version or the data table on the page where the graphic is published; text contrast of at least 4.5:1; never colour alone to carry meaning.
11. **Name the production route.** Charts and numbers are made in a design or charting tool so the figures are exact; an image model may make illustration elements only, because it garbles numbers and text.

## Output

```markdown
## Infographic brief: <working title>
Placement: <where>, <size>. Takeaway (headline): <one sentence>. Viewer action: <…>.
Producer: <designer / charting tool / HTML>. Due: <date>.

### Data (verified)
| # | Figure | Measures | Source (link) | Date | Sample / method | Notes |

### Structure: <big numbers / comparison / …>, because <one line>

### Wireframe and copy
| Section | Height | Content | Visual | Exact copy |
| 1 Headline | 15% | Takeaway | Type only | "<…>" |
| 2 Key visual | 35% | | Bar chart, spec below | |
| … | | | | |
| Footer | 5% | Sources, logo, URL | | "Source: <…>, <year>" |

### Chart specs · Brand direction · Sizes and versions
### Alt text
<one or two sentences: the takeaway and the key numbers>
```

## Quality checks

- One takeaway, stated as a finding in the headline.
- Every number in the copy is in the data table with a primary source, a date and a method; none came from memory.
- Derived numbers show their arithmetic; compared numbers were measured the same way.
- The structure matches the shape of the data (a share of a whole really adds to 100%).
- Every word on the graphic is written in the brief.
- Bars start at zero; nothing is in 3D; colour isn't the only carrier of meaning.
- Alt text and a text or table version are included.

## Common mistakes

- **A poster of every stat found.** Ten unrelated numbers tell no story. Keep the ones that prove the takeaway.
- **Secondary sources.** A number quoted by a blog that quoted a report drifts each time. Go to the original.
- **The wrong chart for the data**: a pie of values that don't add up, a line across categories that aren't in sequence.
- **Leaving the copy to the designer.** Designers lay out words; they shouldn't have to decide them.
- **Generating the data visual with an image model.** The numbers come out wrong. Build charts as charts.
- **No source line.** Nobody can cite or trust a graphic that hides where its numbers came from.

## Related skills

- `original-research-report`: plan and analyse the study the graphic comes from.
- `digital-pr-data-story`: pitch the data story to journalists.
- `linkable-asset-ideas`: decide which assets are worth making.
- `carousel-writer`: split a tall graphic into slides for social.
- `on-brand-images`: illustrations and icons in the brand's style.
- `fact-checker`: verify every number before design starts.
