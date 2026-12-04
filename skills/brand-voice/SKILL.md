---
name: brand-voice
description: "Defines how a brand sounds in writing: three to five voice attributes, each with the line it must not cross, tone shifts for every context the brand writes in, vocabulary and grammar calls, and a library of off-voice and on-voice example pairs, tested on a real brief before anyone adopts it. Use when someone asks to define or document the brand voice, tone of voice, how we should sound, voice guidelines for writers or an AI assistant, why our copy sounds generic or inconsistent, or to refresh the voice after a repositioning."
license: MIT
compatibility: "Any AI agent. Web fetch helps to read existing copy; writing samples can also be pasted. In Slate the approved voice is saved to the Brand Kit so later work uses it."
metadata:
  title: "Brand voice"
  category: "Brand and positioning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, update_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Web research and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/brand-voice"
  author: "Slate"
  version: "1.0.0"
---

# Brand voice

Turns the way a brand already writes, or has committed to write, into a voice system that a writer or an AI assistant can apply without the author in the room: attributes with guardrails, a tone map by context, vocabulary calls and paired examples. Generic voice guides list adjectives every company claims. This one pins each attribute to real sentences, tests it against a competitor's copy, and proves the whole system on a fresh brief before it's adopted. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning, and saves the approved voice there so later work inherits it.

## When to use

- "Define our brand voice", "tone of voice guidelines", "how should we sound", "write a voice guide for our writers", "teach our AI assistant our voice", "our copy sounds generic", "everything sounds like AI", "the team all writes differently".
- A first voice definition, tightening a vague one, or a refresh after a repositioning, rebrand or move to a new audience.
- Not for checking one draft against an existing voice: use `editorial-qa`.
- Not for stripping AI patterns from a draft: use `humanizer`.
- Not for what the brand says (core message, pillars, proof): use `messaging-framework`.
- Not for logo, colour and type rules: use `brand-guidelines-pack`.

## What you need

Required:
- **Writing samples**: 5–10 pieces the team considers most like itself, about 1,500 words or more in total. Mix types: homepage, a product email, a few posts, a support reply, something the founder wrote. Writing the team produced itself beats agency-written pages.
- **Positioning and audience**: who the brand serves and what it stands for, in a paragraph each.

Ask for, or assume and state:
- **Reference voices**: two or three brands or writers to learn from (and the one thing each does well), plus one to avoid and what grates about it.
- **Contexts**: where the brand writes. Default: homepage, product pages, onboarding, product UI, error messages, pricing, sales email, newsletter, social, support, cancellation, incident notices.
- **Hard lines**: humour, profanity, emoji, exclamation marks, opinions on competitors.
- **A real upcoming brief** for the stress test, and the **owner** who approves the voice.

No samples at all: run in build mode (step 2) and label the voice provisional until real copy exists.

## Data and tools

- **In Slate:** Brand Kit gives positioning, ideal customer profile, competitors and any recorded voice notes, author persona and CTAs, so don't ask for those. Web research reads your pages and competitors' pages for samples. Artifacts holds the voice document for review. Once approved, the voice goes into the Brand Kit and every later piece of work in the workspace starts from it.
- **With the Slate MCP server:** `get_brand_context` for the brand, ICP, competitors and current writing style; `web_research` with `action: "scrape"` (markdown) for your homepage, About page, posts and competitor pages; `create_artifact` for the voice document. After explicit approval, `update_brand_context` with `writingStyle.authorPersona` set to the short version of the voice (see Output) and `writingSample.urls` set to two to five of your most on-voice pages. Fields you leave out of `writingStyle` stay as they are; a list you send replaces the stored list, and the read doesn't show the current writing sample, so confirm its URLs with the user before replacing them.
- **Without Slate:** samples pasted or read with web fetch. Save the approved voice as a Markdown file the team and its agents load before writing, next to any `product-marketing-context` file.

## Procedure

1. **Read what exists.** Brand Kit or context file, any old voice guide, the positioning. Ask for everything missing in one message before starting.
2. **Pick the mode.** *Extract*: 1,500+ words of writing the team stands behind. *Build*: no usable samples; ask four questions only: what the brand believes that competitors wouldn't say out loud, which brand it must not sound like and why, which voices it admires and for what, and how its audience talks. *Refresh*: an existing guide plus recent content that drifted.
3. **Audit the samples.** Read each once for the overall impression, then for patterns: what sounds like the brand, what any company could have written, recurring moves (how pieces open, how they close, how they address the reader). Copy 10–20 verbatim **exhibits** (a sentence to a short paragraph), numbered E1, E2 … with their source. When sources disagree, prefer what the team wrote itself over agency copy and note the conflict.
4. **Define the attributes.** Draft 5–8 candidates as "we are X, not Y", then choose 3–5 with the user. The "not Y" is the guardrail that stops writers overshooting: confident becomes swagger, direct becomes curt. Keep an attribute only if it passes three tests: *competitor test* (score a competitor's homepage 1–5 on it; 4 or more means it doesn't distinguish you), *usefulness test* (a writer could change a sentence because of it), *honesty test* (an exhibit shows it, or the team commits to it, labelled "intended"). Then set the four sliders and, if it helps, an archetype: `references/voice-framework.md`.
5. **Map tone by context.** Voice stays constant; tone shifts with what the reader is doing and feeling. For each context, write how the voice flexes (energy, formality, length, humour allowed or not) and one example line. Always cover errors, pricing, cancellation and incidents, where a one-size voice does the most damage.
6. **Make the vocabulary and grammar calls.** Words the brand uses, avoids (with the reason) and has redefined; the jargon call; contractions, sentence length, pronouns, heading case, numbers, exclamation marks and emoji. Record only the calls that distinguish this brand, not universal style rules.
7. **Write the example pairs.** 10–15 content types the brand actually ships; for each an off-voice version a competent generic writer would plausibly produce, the on-voice version, and one line on what changed. Construction rules: `references/examples-and-testing.md`.
8. **Stress-test.** Give a fresh writer (or a new agent session) only the voice document and the real brief. If the result doesn't sound right to the people who know the brand, fix the attributes or examples, not the sample. Score the result 1–5 per attribute; below 3 on any means the definition is incomplete.
9. **Deliver and get approval.** Share the document, summarise the attributes and the hardest calls, and list open questions, each with your recommendation so the user can confirm or override.
10. **Save, only on approval.** Write exactly the text the user approved to the Brand Kit or the context file, then read it back and confirm. Set review triggers: once a year, after a repositioning, or when writing produced from the guide stops sounding right.

## Output

A voice document (Markdown), plus a short version for prompts and the Brand Kit.

```markdown
# <Brand> voice, v<n>, <date>
Owner: <name>. Mode: <extract/build/refresh>. Evidence: <n> samples, ~<words> words, <source types>.

## The voice in one paragraph

## Attributes
| We are | Not | What it looks like in a sentence | Exhibit | Confidence (seen / intended) |

## Calibration
Funny–serious <0–100> · Formal–casual <0–100> · Respectful–irreverent <0–100> · Matter-of-fact–enthusiastic <0–100>
Archetype (optional): <primary> with <secondary>

## Tone by context
| Context | How the voice shifts | Do | Don't | Example line |

## Vocabulary and grammar
Use: … | Avoid (why): … | Redefined: … | Jargon: … | Grammar calls: …

## Example pairs
| Content type | Off-voice | On-voice | What changed |

## Stress test
Brief: … Result: pass/fail. Changes made after it: …

## Open questions
- <question> Recommendation: <…>

## Short version (for prompts and the Brand Kit, under 300 words)
```

## Quality checks

- 3–5 attributes, each with a "not", at least one exhibit or an "intended" label, and a competitor-test score.
- Every exhibit is verbatim and has a source; nothing is paraphrased into a quote.
- The tone map covers errors, pricing, cancellation and incidents.
- At least 10 example pairs; every off-voice line is plausible, not a strawman.
- The stress test ran on a real brief and passed, with the date.
- Contradictions between existing copy and recorded voice notes were shown to the user, not averaged away.
- The short version fits in a prompt and matches the full document.
- Nothing was written to the Brand Kit or a shared file without approval of the exact text.

## Common mistakes

- **Filler attributes.** "Friendly, professional, innovative" fits every company and guides no sentence. If a competitor scores high on it, replace it.
- **No guardrail.** An attribute without its "not" drifts to the extreme within a month.
- **Rules without examples.** Writers and models copy examples; they don't apply adjectives. The pairs are the most-used part of the guide.
- **Cartoon contrasts.** "We're SO excited!!!" vs a perfect line teaches nothing. The useful gap is subtle.
- **One tone everywhere.** A joke that works in a launch post hurts in a cancellation flow.
- **Aspirational fiction.** A voice nobody on the team writes in gets ignored. Mark commitments as intended and plan how to get there.
- **Assuming AI output will follow.** Generated copy drifts back to a generic register unless every prompt carries the short version and two or three on-voice paragraphs as anchors.

## Related skills

- `brand-guidelines-pack`: put the voice next to logo, colour and type rules in one shareable document.
- `messaging-framework`: what the brand says; this skill decides how it sounds.
- `editorial-qa`: check a draft against the voice before it ships.
- `humanizer`: remove AI patterns from a draft while keeping this voice.
- `ux-microcopy`: product, onboarding and error copy in this voice.
- `brand-kit-setup`: fill the rest of the Brand Kit around the voice.
