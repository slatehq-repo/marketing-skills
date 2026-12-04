# Layouts, theme and checks

## Layout menu

| Layout | Use for | Rules |
|---|---|---|
| Title | The opening slide | Headline is the deck's promise or key message, not the company name; brand image or colour field |
| Section divider | Every 5–7 slides in a long deck | Section name plus one line on what it answers; strong background colour |
| Big number | One result or fact | The number very large, a short label, the source in small type |
| Statement | One idea that should land | One sentence, large, lots of space; no bullets |
| Two columns | Text plus a supporting visual, or two related points | Left-aligned text; the visual carries half the slide |
| Image and text | A product screen, a photo, a customer | Image bleeds to one edge or sits in a consistent frame; text on the other side |
| Chart with takeaway | Any trend, comparison or share | Headline states what the chart shows; one highlighted series; labels on the data |
| Comparison table | Options, before and after, us vs the old way | Three to five rows; the winning column tinted, not boxed in heavy borders |
| Process or timeline | Steps, phases, a roadmap | Three to six steps; numbers or dates; one line under each |
| Card grid | Three or four parallel points (features, pillars, team) | Same structure in every card: icon, short title, one line |
| Quote | Customer or expert voice | Exact words, name, title, company; a photo only with permission |
| Closing | The ask | One action, one link or QR code, contact; nothing else |

Choose by the message: a single result is a big number, a sequence is a process, a choice is a comparison, a trend is a chart. When two layouts fit, choose the one with less text.

## Theme spec

```markdown
Theme: <name>
Colours
- Background: #<hex> (light slides) / #<hex> (dark title and section slides)
- Text: #<hex> on light, #<hex> on dark
- Primary: #<hex> (about 60–70% of the colour on a slide)
- Accent: #<hex> (emphasis only: the key number, the highlighted series)
- Chart series: #<hex>, #<hex>, #<hex> (+ muted grey #<hex> for the rest)
Fonts
- Titles: <font>, bold
- Body: <font>
- Fallbacks if not installed: <font> / <font>
Type scale (16:9, live deck)
- Slide title 32–44 pt · section header 20–24 pt · body 18–24 pt · captions and sources 10–12 pt
Logo: <title and closing slides only / small, bottom corner of every slide>
Motif: <one repeated element: rounded image frames, numbered circles, a corner shape>
Spacing: margins at least 0.5 in; gaps between blocks 0.3 or 0.5 in, used consistently
```

Without a brand: pick a palette that suits the topic rather than default blue, give one colour clear dominance, add one sharp accent, and use dark backgrounds for title and section slides with light content slides, or one dark theme throughout. Show the theme on two sample slides before building the rest.

## Chart rules

- Bar charts start at zero; sort bars by value unless the categories have a natural order.
- Label values on the bars or points; drop the gridlines and the legend when the labels do the job.
- One highlighted series in the accent colour; the rest muted.
- No 3D, no pie charts with more than five slices, no dual axes unless the audience reads them every day.
- Title states the finding; a source line sits under the chart with the date.
- Keep charts native and editable so numbers can be updated.

## Text fit

- Live deck: at most four bullets, about 12 words each; one idea per slide; detail in the notes.
- Read-alone deck: full-sentence headline plus two to four short sentences or bullets.
- Left-align body text and lists; centre only titles and statements.
- Leave inner padding in mind when aligning text with shapes or icons.
- Bullets come from the list format, never a typed bullet character.

## Visual check (every rendered slide)

- [ ] No text overflows or is cut off at a box or slide edge (check first).
- [ ] No overlaps: text through shapes, lines through words, stacked elements.
- [ ] Margins at least about 0.5 in; gaps even and not cramped.
- [ ] Columns and repeated elements align across the slide and across slides.
- [ ] Text and icons contrast clearly with their background.
- [ ] Every chart has a takeaway title, labels and a source; its numbers match the source.
- [ ] No placeholder text, sample names or leftover template content.
- [ ] Fonts rendered as intended; if a font was substituted in the render, sizes were left with spare room.
- [ ] Speaker notes are present where the deck is presented live.

Look at the images as a viewer would, not while thinking about the code that made them. After a fix, re-render only the changed slides and look again.
