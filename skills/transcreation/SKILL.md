---
name: transcreation
description: "Adapts marketing content for another market and language so it reads as if it was written there: keeps the promise, facts and claims, and rewrites headlines, idioms, examples, proof, CTAs, formality, number and date formats and search terms for local readers, with back-translations for every rewritten line, a glossary and a layout check for text expansion and Japanese line breaking. Use when someone asks to translate or localise a page, campaign, email, ad or tagline, adapt copy for Japan, Latin America, Spain, France, Germany or Brazil, or fix a translation that reads as translated."
license: MIT
compatibility: "Any AI agent. Works on pasted copy or a URL; web search helps to check local phrasing and examples. A native reviewer should sign off before anything important goes live."
metadata:
  title: "Transcreation"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, keyword_research (Slate MCP); Brand Kit, Web research, Semrush and Ahrefs in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/transcreation"
  author: "Slate"
  version: "1.0.0"
---

# Transcreation

Produces a version of a page, email, ad or campaign for a new market that keeps what the source promises and proves, but says it the way that market says it: local idioms and examples, the right formality, local formats, the words people there actually search, and a layout that survives longer or unspaced text. Every rewritten line comes with a back-translation so a reviewer who doesn't read the language can see what changed. A word-for-word translation keeps the source's idioms, examples and sentence shapes, and breaks layouts in ways nobody notices until launch. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Translate this landing page into Japanese", "localise our campaign for Latin America", "adapt the tagline for France", "Spanish version of this email", "our German page reads like a translation", "transcreate these ads".
- Launching in a new market, or fixing existing translations that underperform.
- Not for researching what people search in the new market: use `international-keyword-research`, then bring its terms here.
- Not for checking hreflang and language tags across a site: use `hreflang-audit`.
- Not for how AI assistants talk about the brand in other languages: use `multilingual-ai-visibility`.
- Not for editing copy within one language: use `copy-editing`.

## What you need

Required:
- **The source content**, final version, pasted or as a URL.
- **Target market and language variant**: country or region plus variant (Spanish for Latin America or Spain, Portuguese for Brazil or Portugal, French for France or Canada). "Spanish" alone isn't enough; ask.

Ask for, or assume and state:
- **Formality**: formal or informal address (usted/tú, vous/tu, Sie/du, Japanese polite or plain style). Default: formal for B2B, the brand's existing choice if it already publishes in that language.
- **What must not change**: product names, feature names, prices, legal text, claims approved by legal. Default: all product and brand names stay in their original form.
- **Existing glossary or translated pages** to stay consistent with.
- **Target search terms** for the market, if `international-keyword-research` has run.
- **Who reviews**: a native speaker in the market. If none, say so in the handover and mark the copy as unreviewed.
- **Layout limits**: character limits for headlines, buttons, ads, subject lines and meta tags.

## Data and tools

- **In Slate:** Brand Kit gives positioning, product names, voice and CTAs to keep consistent. Web research searches Google in the target country to check how local pages phrase the same idea and which examples locals recognise, and reads the source page. Semrush and Ahrefs give search volume for candidate terms in the target country.
- **With the Slate MCP server:** `get_brand_context` for product names, voice and CTAs; `web_research` with `action: "google_search"`, a `query` in the target language and `locale` set to the country code, to see local phrasing and competitors; `web_research` with `action: "scrape"` to read the source or a local reference page; `keyword_research` with `view: "overview"` and `database` set to the target country to compare volumes of candidate terms.
- **Without Slate:** the agent's web search (set to the target country where possible) and fetch; Semrush or Ahrefs for local search volume if available. Without them, choose terms from local competitor pages and label the choice unverified.

## Procedure

1. **Lock the source.** Record the version and date. Mark each part as fixed (product facts, prices, legal text, approved claims, names) or adaptable (headlines, idioms, examples, CTAs, tone devices). If the source is still changing, stop: translating a moving draft doubles the work.
2. **Write a market brief** in five lines: market and language variant, reader and channel, formality, local proof that works (local customers, local currency, local regulations), and anything sensitive (claims regulated in that market, culturally loaded imagery or phrases). Use the per-language notes in `references/market-notes.md`.
3. **Build the glossary first.** For each brand name, product name, feature name and category term, decide: keep in the original, translate, or use a local term. Category terms follow what local people search and local competitors write, not the dictionary. Record each decision; reuse it on every later piece.
4. **Choose a treatment per block.**
   - **Translate** factual sections, specifications, instructions and UI text: same meaning, natural sentences.
   - **Localise** formats, units, currency, examples and references.
   - **Transcreate** headlines, taglines, CTAs, ad copy and wordplay: write 2–3 options per line, each with a back-translation and a one-line reason.
   - **Keep** code, product names and anything legal marked fixed.
   - **Drop or replace** what doesn't apply: offers not available in the market, US-only references, a holiday the market doesn't mark. List every drop.
5. **Write the target version** sentence by sentence for meaning, not word by word. Rebuild sentences in the target language's natural order. Keep paragraph-level meaning and the order of the argument unless the market expects a different order (for example, more context before the ask).
6. **Localise the details.** Numbers, decimal separators, dates, currency, units, phone and address formats. Examples and statistics: replace with local ones only when you can source them; otherwise keep the original and scope it ("in the US, …"). Legal and regulatory references: flag for review, don't swap one law for another on your own.
7. **Carry the search layer.** Title tag, meta description, H1, image alt text and anchor text use the market's terms from the glossary. The slug can stay the same as the source or use the local term; for scripts without Latin letters, keep an ASCII slug. Internal links point to the translated page where one exists, otherwise to the original-language page.
8. **Check the layout.** Expect longer text in many languages (see the notes); check every fixed-size element: buttons, navigation, cards, banners, headlines on phones. For Japanese: no spaces between words, so a narrow box breaks anywhere; long katakana compounds need a separator; two fields joined with a space in a template need the space removed. Anchors or form field names generated from text need a fallback when the text has no Latin letters.
9. **Review.** Back-translate every transcreated line and every claim. Ask a native reviewer to check meaning, register, natural phrasing and local fit; send them the glossary and the back-translations. Record their changes in the glossary.
10. **Hand over** with publishing notes: the page lives under its own language path (for example `/ja/…`), carries `hreflang` links to the other versions plus `x-default`, and the site never redirects visitors by browser language or location; offer a link to the local version instead.

## Output

```markdown
## <Content name>: <source language> to <target language-market>
Source version: <date>. Formality: <…>. Reviewer: <name or "not yet reviewed">.

### Adapted copy
<full target-language text, in the source's structure>

### Rewritten lines (with back-translations)
| Source | Target | Back-translation | Why |

### Glossary decisions
| Term | Decision (keep / translate / local term) | Target term | Note |

### Changes and drops
- <example replaced, offer removed, stat scoped>

### SEO fields
Title: <…> (<n> chars) · Meta: <…> · H1: <…> · Slug: <…> · Alt text: <…>

### Layout and review flags
- <element>: <risk> (for example, the hero button text is 40% longer than the English)
- Open questions for the reviewer
```

## Quality checks

- Every fixed item (names, prices, legal text, approved claims) matches the source exactly.
- No claim was made stronger or broader in translation; back-translations confirm it.
- Formality is consistent from headline to footer.
- Numbers, dates and currency follow the target market's format.
- Every replaced example or statistic has a source; unsourced ones were scoped, not invented.
- Search terms come from the glossary and, where available, local keyword data.
- Every fixed-size element was checked against the target text length; Japanese pages were checked on a phone width.
- The handover says whether a native speaker reviewed it.

## Common mistakes

- **Translating the keyword list.** The term locals search is often not the translation of the English one. Research it in the market.
- **Literal headlines.** Wordplay and idioms rarely survive; write new lines that do the same job and show the back-translation.
- **Mixed formality** (formal address in the body, informal on the buttons).
- **Swapping in local "equivalents" without checking.** A local law, brand or statistic that only looks similar can make the copy wrong. Source it or scope the original.
- **Forgetting the layout.** Text that fits in English overflows buttons in German and breaks mid-word in Japanese.
- **Redirecting by browser language.** It hides pages from search engines and annoys travellers; link to the local version instead.

## Related skills

- `international-keyword-research`: find the terms the market searches before you start.
- `hreflang-audit`: check the language tags once the pages are live.
- `multilingual-ai-visibility`: see how AI assistants describe the brand in that language.
- `copy-editing`: polish the adapted copy with a native reviewer.
- `content-to-cms-publisher`: publish the localised page.
