# Market notes for transcreation

Working notes per language. They are starting points for the brief and the layout check, not a substitute for a native reviewer. Anything legal or regulatory here is a prompt to ask someone qualified in that market, not advice.

## Formats at a glance

| Market | Number | Price | Date | Quotes |
|---|---|---|---|---|
| US English | 1,234.56 | $49 | MM/DD/YYYY | "…" |
| UK English | 1,234.56 | £49 | DD/MM/YYYY | '…' or "…" (house style) |
| Japan | 1,234.56 | 1,000円 or ¥1,000 | YYYY年M月D日 or YYYY/MM/DD | 「…」 |
| Mexico | 1,234.56 | $49 MXN (write US$ for dollars) | DD/MM/YYYY | "…" or «…» |
| Argentina, Chile, Colombia | 1.234,56 | $49 local pesos (write US$ for dollars) | DD/MM/YYYY | "…" or «…» |
| Spain | 1.234,56 | 49 € | DD/MM/YYYY | «…» |
| France | 1 234,56 | 49 € | DD/MM/YYYY, or 3 décembre | « … » |
| Germany | 1.234,56 | 49 € | DD.MM.YYYY | „…“ |
| Brazil | 1.234,56 | R$ 49 | DD/MM/YYYY | "…" |

Several Latin American currencies use the "$" sign for pesos, so a bare "$49" is ambiguous there: write US$ or USD for dollar prices.

## Text length

Rules of thumb for the layout check, measured against English:
- Spanish, French and Portuguese often run 15–30% longer; German 10–35%.
- Short strings grow most: a two-word button can double in length.
- Japanese uses fewer characters, but each is full-width and there are no spaces, so a line doesn't get much shorter on screen and can't wrap at word boundaries.

Check on a phone width: hero headline, navigation, buttons, cards with fixed heights, pricing tables, banners, form labels and error messages. A box sized to fit one line of English needs to grow on the translated pages.

## Japanese

- **Register**: polite form (です・ます) for most marketing and B2B. Plain form appears in some editorial headlines. Very formal honorific phrasing suits customer communications and announcements. Don't mix within a page.
- **Line breaking**: browsers may break Japanese between almost any two characters. Strict line-breaking rules (CSS `line-break: strict`) stop small kana and closing punctuation starting a line. For headings, `word-break: auto-phrase` breaks between phrases where the browser supports it.
- **Long katakana words**: a loanword compound longer than about 7 characters can only break inside the word, which looks broken on a phone heading. Separate its parts with a middle dot (コンテンツ・エンジニアリング) or rephrase.
- **Spaces**: there are none between words. Templates that join two fields with a space (a heading and its highlighted part) should drop the space for Japanese.
- **Text effects**: animations that split text into single characters can break Japanese line rules; switch them off on Japanese pages.
- **Generated IDs**: anchors, form field names or URLs built from text have no Latin letters to work with; give them a fixed or numbered fallback, and keep slugs in ASCII.
- **Numbers**: large figures are often expressed in 万 (10,000) and 億 (100 million): 1.2万 is 12,000. Don't convert a figure in a way that changes its precision.
- **Prices**: consumer prices in Japan are generally shown tax-inclusive; B2B prices are often shown tax-exclusive and labelled. Confirm with whoever owns pricing.
- **Fonts**: Latin web fonts have no Japanese glyphs; make sure the font stack falls back to Japanese system fonts.
- **Content**: readers often expect more detail before the ask (specifications, process, support hours in Japan time, Japanese customer examples). Add, don't pad.

## Spanish (Latin America)

- **Variant**: for a page serving the whole region, write neutral Latin American Spanish; for one country, use that country's usage. Google's hreflang has no code for "Latin America": use `es` for a region-wide page, or country codes (`es-MX`, `es-AR`) for country pages.
- **Address**: no "vosotros" (Spain only); "ustedes" for any plural. Many software brands use "tú"; finance, legal and enterprise copy often uses "usted". Pick one per brand.
- **Vocabulary**: computadora (Spain: ordenador), celular (Spain: móvil). Some everyday Spanish verbs are vulgar in parts of Latin America ("coger" is the usual example): check with the reviewer.
- **Punctuation**: opening ¿ and ¡ on questions and exclamations.
- **Numbers and currency**: separators differ by country (see the table). State the currency for every price.

## Spanish (Spain)

- "Vosotros" for informal plural address; "usted/ustedes" for formal.
- Vocabulary differs from Latin America (ordenador, móvil, coche).
- Euro after the number with a space: 49 €.

## French (France)

- **Address**: "vous" for B2B and most brands; "tu" only for brands that already speak that way.
- **Typography**: a non-breaking space before : ; ! ? and % and inside « », so they never start a new line. Headings use sentence case.
- **Language rules**: consumer-facing advertising in France is expected to be in French, with French equivalents for English terms. Flag English slogans and terms for review.
- **Canada**: Canadian French differs in vocabulary and rules; treat it as a separate market (`fr-CA`), not a copy of France.

## German

- **Address**: "Sie" for B2B and enterprise; "du" for many startups and consumer brands. Be consistent, including buttons and error messages.
- **Long compounds**: enable hyphenation for German (`hyphens: auto` with `lang="de"`) so long nouns don't overflow on phones.
- **Inclusive language**: some brands use gender-neutral forms or a gender star; follow the brand's policy and apply it everywhere.
- **Site requirements**: German sites usually need an Impressum and privacy wording that refers to the GDPR (DSGVO). Flag for the site owner.

## Portuguese (Brazil)

- "Você" for most marketing.
- Vocabulary differs from Portugal (tela vs ecrã for screen, celular vs telemóvel). Use `pt-BR`, not `pt`, when Portugal is also served.
- Prices as R$ 1.234,56.

## English (UK and US)

Treat it as a market too: spelling (-ise/-ize, -our/-or), date order, vocabulary (holiday vs vacation), currency, and examples that only one side recognises.

## Reviewer brief (send with the draft)

- The market brief and the glossary.
- The back-translation table for every transcreated line and every claim.
- What must not change, and why.
- Questions you couldn't resolve.
- What to check: meaning, register, natural phrasing, local examples, formats, and anything that would embarrass the brand.
