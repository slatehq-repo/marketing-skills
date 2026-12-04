# Prompts and checks

## Ratio by placement

| Placement | Ratio | Notes |
|---|---|---|
| Blog featured image, article card | 3:2 (or the CMS's own ratio, often 16:9) | Keep the focal point central; cards crop the edges |
| In-article illustration | 3:2 or 16:9 | One idea per section; explain, don't decorate |
| Website hero, banner, email header | 16:9 or wider | Subject on one third, clean space on the other for the headline |
| Open Graph / link preview | 1.91:1 (1200×630) | Idea centred; previews crop unpredictably |
| LinkedIn or X post | 1:1 or 4:5 | Bold shapes that read at thumbnail size |
| Stories, vertical posts | 9:16 | Leave the top and bottom 15% free of anything important |

Set the ratio as a parameter of the image tool when it has one, not in the prompt text.

## Archetypes (pick one per image)

- **Concept metaphor**: an abstract idea made physical (a cluttered inbox as a stack of paper sliding off a desk).
- **Process scene**: a sequence implied in one frame (three stations on a conveyor, each changing the object).
- **Product in context**: the real product screen or photo, passed as a reference, placed in a believable setting.
- **People at work**: hands, over-the-shoulder views, small figures; faces only when the brand's references use them.
- **Brand pattern**: shapes and colours only, for backgrounds and generic headers.

## The prompt, in order

1. Image type and medium: "flat vector illustration", "editorial photograph", "isometric 3D render".
2. The subject in material detail: what it is made of, its colour, its state.
3. Setting and context.
4. Composition: angle, distance, focus, where the empty space is.
5. Light and mood.
6. Style and palette: brand colours by hex; level of realism; a genre, never a living artist.
7. Text, if any: the exact quoted string and its position. Keep it to one to three words.
8. References: what to take from each ("same line weight and rounded corners as the attached illustrations").

Rules: say what you want, not what you don't ("an empty street at dawn", not "no people"); one focal subject, secondary elements in one clause each or cut; concrete nouns over adjectives; no contradictions ("minimal" and "richly detailed"); no quality boilerplate.

## Worked example

Request: "An image for our post on cutting customer onboarding from two weeks to two days."

Weak: "fast onboarding, SaaS, rocket, modern, purple, 4k".

Stronger (about 110 words): "Flat vector illustration for a B2B software blog header. A wall calendar with fourteen squares, twelve of them peeling away and drifting off to the right as loose paper sheets, leaving two squares highlighted in a soft fill. Clean off-white background with generous empty space on the left third for a headline. Even, shadowless light; calm and orderly mood. Palette: deep ink #1F2340 for outlines, violet #6B4EFF for the two remaining squares, pale lilac #E9E4FF for the drifting sheets; no other colours. Same line weight, rounded corners and flat fills as the attached reference illustrations. No text in the image."

(The colours above are an example, not a real brand.)

## Editing a result

State only what changes and what must stay:

"Replace the background with a plain warm grey (#EDEBE8). Keep the calendar, its colours, line weight and position exactly as they are."

One change per edit. If two things are wrong, make two edits.

## Review checklist (every image, before delivery)

- [ ] The one idea reads in one second at thumbnail size.
- [ ] The empty space is where the headline will go.
- [ ] Text, if any, is spelled exactly as quoted; no stray letters elsewhere.
- [ ] No extra fingers, warped hands, melted edges or duplicated objects.
- [ ] Logos and products match their references exactly.
- [ ] Colours match the hex values; nothing off-palette dominates.
- [ ] Medium and tone match the references and the rest of the set.
- [ ] Nothing looks like a fake interface, a real person or a customer quote.
- [ ] People shown look like the real audience, without stereotypes.

## Guardrails

- Never ask for a real person's likeness, a copyrighted character or artwork, or a logo drawn from memory. Write "a person in their thirties in a navy jacket" and "a plain unbranded laptop"; bring real logos and products in as references.
- Never present a generated product image as a photo of the real product unless it was made from references and checked against them.
- Charts, tables and dense diagrams are not image-model work: build them as charts or in a design tool and place them as a layer.
- Follow each platform's rules on labelling AI-generated images where they apply.
