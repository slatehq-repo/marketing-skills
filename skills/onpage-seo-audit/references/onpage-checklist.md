# The eight on-page checks

Score each check Pass, Needs work or Fail. Quote the current value as evidence, and for anything below Pass write the specific fix, never "improve this".

## 1. Title

| Pass | Needs work | Fail |
|---|---|---|
| Unique on the site; target query (or a close variant) in the first few words; says what the page offers and why to click; about 50–60 characters with the key words in the first 50 | Query present but buried after the brand or filler; generic wording that could fit a sibling page; over 60 characters with the key words late | Missing, duplicated across pages, a CMS default ("Home", "Blog", "Untitled"), stuffed with repeated keywords, or promising something the page doesn't deliver |

Also check: brand added twice (written in the title and appended by the template); a different title shown in Google results for the query, which usually means Google rewrote it from the H1 or anchor text because the title was long, generic or out of line with the page.

## 2. Meta description

| Pass | Needs work | Fail |
|---|---|---|
| Unique; states what the reader gets, backs it with one specific (number, scope, proof) and says what happens next; uses the query naturally; about 140–160 characters | Accurate but flat ("Learn about X"); too short to explain value; reads as a keyword list | Missing, duplicated, copied from the title, or describing something the page doesn't contain |

The description isn't a ranking factor; it competes for the click. Google often writes its own snippet from the page when the description doesn't match the query, so it has to be true to the body.

## 3. Headings

| Pass | Needs work | Fail |
|---|---|---|
| One H1 that states the page's topic in the searcher's terms; H2s cover the main sub-questions; H3s only under an H2 with real sub-points; a reader could navigate by headings alone | Vague headings ("Overview", "More info"); a key sub-question answered with no heading; skipped levels (H2 straight to H4) | No H1, several competing H1s, or an H1 about a different topic from the title |

## 4. Body content

| Pass | Needs work | Fail |
|---|---|---|
| The first 100 words answer the query or state the offer; depth matches or beats the ranking pages on the points that matter; facts are current and sourced; paragraphs short enough to scan on a phone; something the ranking pages lack (own data, examples, product detail) | Answer arrives late; thinner than ranking pages on one or two key subtopics; some dated facts | Doesn't address the query's intent; wrong page type for what ranks; thin (a few sentences where ranking pages have full sections); keyword stuffing; obvious factual errors |

Judge depth by coverage of what the searcher needs, not word count. A deep gap list belongs to `content-gap-vs-top-results`.

## 5. Internal links

| Pass | Needs work | Fail |
|---|---|---|
| 2 or more contextual links out to closely related pages; 2 or more relevant pages link in; descriptive anchors (2–6 words that say what's on the other side); links go straight to the final URL | Few links in or out; generic anchors ("click here", "learn more", "this article"); links through redirects | No body links in either direction (an orphan), or broken internal links |

Count links in the body only; navigation and footer links don't tell the reader or the crawler much about this topic.

## 6. Images and media

| Pass | Needs work | Fail |
|---|---|---|
| Meaningful images have alt text that describes the image; decorative images have empty alt; descriptive file names; width and height set; above-the-fold images load eagerly, the rest lazily; modern formats where the stack allows | Some alt text missing or stuffed with keywords; camera file names (IMG_4032.jpg); oversized files | Text or key information only inside images; the main (above-the-fold) image lazy-loaded; most images without alt text |

## 7. URL

| Pass | Needs work | Fail |
|---|---|---|
| Lowercase, hyphenated, short, readable, contains the topic | Long, or includes a date or number that will age ("/2021/…", "/7-ways-…") | Parameters, session IDs, random hashes, or a topic unrelated to the page |

Changing a live URL costs more than it gains unless the URL is a Fail. If it changes: a 301 from the old URL, internal links updated to the new one, sitemap updated, all in the same release.

## 8. Schema

| Pass | Needs work | Fail |
|---|---|---|
| A type that matches the page (Article or BlogPosting, Product, SoftwareApplication, Organization, BreadcrumbList on nested pages) with required properties filled; matches what is visible; validates | Valid but thin (missing author, dates or image on an article); BreadcrumbList missing on a deep page | Invalid; describes content not on the page (reviews, prices or FAQs that aren't visible); wrong type for the page |

Confirm schema in the raw source or the Rich Results Test; text extraction often drops it. FAQ and HowTo markup rarely produce rich results now, so recommend them only when the content is genuinely that format.

## The 30-minute version

When there's only time for the highest-yield fixes on an underperforming page:

1. Rewrite the title for the query and the click.
2. Rewrite the meta description.
3. Fix a missing, duplicated or off-topic H1.
4. Add 2–3 contextual links to the page from related pages that already get traffic.
5. Add alt text to meaningful images that lack it.

## Push back before delivering

- **"Add the keyword more times."** Repetition isn't a ranking lever; coverage and clarity are.
- **A page that serves no real query.** No tag work will make it rank; decide its purpose or merge it.
- **Two pages for one query.** Decide which page should own it before optimising either (`keyword-cannibalization-check`).
