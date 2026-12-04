# Format modules

Read this at step 2. Pick one format, show the choice and the reason in the outline, and apply its flow and checks. The flows are defaults: adapt them to what the reader is trying to do, and say when you do.

## Detecting the format

Priority: the type the user named, then the approved brief, then the keyword pattern, then the dominant page type in the top results. If nothing matches, use the default flow and flag it.

| Keyword pattern | Format | Usual stage |
|---|---|---|
| what is, meaning, definition, explained | What-is article | Early |
| how to, steps, process, guide to | How-to article | Early or middle |
| tips, examples, ideas, ways to, mistakes | Standard listicle | Early |
| complete guide, everything about, broad head terms | Ultimate guide | Early or middle |
| best practices, framework, strategy, checklist | Framework article | Middle |
| for <industry>, for <role>, use cases | Use-case article | Middle |
| best <category> software, top <category> tools | Tools listicle | Late |
| X vs Y | Comparison page | Late |
| X alternatives, X competitors | Alternatives page | Late |
| <category> software, platform, pricing | Product landing page | Late |

When the pattern says one thing and the results show another (a "how to" keyword whose results are all tool lists), follow the results if they serve the same reader, and write why in the outline.

## Default flow (no format matched)

Problem, why it matters, what causes it, how to solve it, how to put it in place, examples, practices that hold up, where the product fits, next step. Draft in three parts, roughly 30/40/30 by words.

## What-is article

- **Flow:** definition in the opening, how it works, why it matters, types or parts, examples, benefits, limits, how to start, FAQ.
- **Must have:** a 40–60 word definition near the top that answers the query on its own and names the subject in full. A comparison table when the term is often confused with a neighbour.
- **Checks:** the definition stands alone; neighbouring terms are told apart.

## How-to article

- **Flow:** what the reader will achieve and who it's for, what they need first, numbered steps, common mistakes, how to tell it worked, FAQ.
- **Must have:** one action per step, each with the outcome the reader should see. A checklist or template when it saves the reader effort.
- **Checks:** the steps are in working order and each one is something the reader can do. If the steps happen inside a product's screens, switch to `how-to-guide-writer`, which plans screenshots and tests each step.

## Standard listicle

- **Flow:** a short intro with the selection logic, numbered items with the same sub-structure, how to apply them, FAQ.
- **Must have:** the same fields for every item; a summary table above seven items; the number in the title equals the number of items.
- **Checks:** no padding items. If an item can't carry the same depth as the others, cut it.

## Ultimate guide

- **Flow:** the default flow at greater depth, with chapter-style H2s that each stand alone.
- **Must have:** jump links in the TL;DR, a self-contained answer at the top of each chapter, links out to every related cluster page.
- **Drafting:** one part per two or three chapters, each drafted with all earlier chapters in view.

## Framework or best-practices article

- **Flow:** the problem the practices solve, the framework at a glance, each practice (what, why, how, an example), how to prioritise, how to measure, FAQ.
- **Must have:** a table or diagram of the framework; a first-party example per practice where one exists.

## Use-case or industry article

- **Flow:** the industry's specific problem, why generic advice falls short there, use cases (situation, workflow, result), what to look for, proof, next step.
- **Must have:** the industry's own terms, regulations and examples, checked for the target market.

## Tools listicle ("best X software")

- **Extra inputs:** the category, the number of tools (including yours, if you sell one), the competitor list with URLs, and the criteria. Propose them in the outline if not given.
- **Extra research per tool:** read its homepage and pricing page, capture an above-the-fold screenshot, note the pricing model, free plan or trial, what it's best for, and 3 strengths and 3 limits with a source for each. Review-site ratings only when read from the page itself, with the date; otherwise write "not verified". Never fill a rating from memory.
- **Flow:** TL;DR, a short intro, an at-a-glance table (tool, best for, standout capability, pricing model, trial), a methodology box (criteria, sources, date checked, and a disclosure if you sell one of the tools), one section per tool with the same fields, a buyer's checklist, how to choose, FAQ.
- **Budget:** fix the shared sections first and split the remainder evenly across tools. Eight tools at full depth often exceed 6,000 words; cut the tool count before you thin every section.
- **Checks:** every tool section has the same fields; competitor copy is neutral and sourced; your own product's section follows the same format and admits its limits.

## Comparison page (X vs Y)

- **Flow:** a verdict up front tied to the reader's situation ("choose X if…, choose Y if…"), an at-a-glance table, head-to-head by criterion, who each is best for, pricing (with the date checked), switching notes, FAQ.
- **Checks:** both sides have facts from their own current pages; a verdict needs at least two facts on each side; no "X wins" without conditions.

## Alternatives page

- **Flow:** why people look for alternatives (from real reviews and community threads, cited), what to look for, the alternatives with the same fields, a comparison table, how to switch, FAQ.
- **Checks:** reasons for switching are sourced, not imagined; no disparagement; the original product's strengths are stated fairly.

## Product landing page

- **Flow:** an outcome headline and sub-head, the problem, how the product solves it, key capabilities, approved proof, integrations, FAQ, CTA.
- **Must have:** a CTA in the first screen and at the end; proof only from approved, sourced material.
- **Checks:** every capability statement maps to the product's documentation. For a full conversion page, use `landing-page-copy` instead.
