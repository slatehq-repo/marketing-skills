# Publish checklist

Rules for the metadata, images, links and body that go into the publish sheet, and the checks to run on the live page. Follow the site's existing conventions where they differ; look at two recent posts to learn them.

## Metadata

| Field | Rule |
|---|---|
| Title (H1) | The approved headline, unchanged. One H1 per page. |
| SEO title | Up to 60 characters, primary term near the start, brand suffix only if the site adds one and it fits. Never the brand twice. |
| Meta description | 140–160 characters, says what the reader gets, no quotation marks that could break the tag. |
| Slug | Lowercase, hyphens, 3–6 words, the primary term, no dates or stop words unless the site's pattern uses them. Fixed once live. |
| Excerpt | One or two sentences; some themes show it on listing pages and in feeds. |
| Author | A real person with an author page. Never "Admin" or the CMS default. |
| Categories and tags | Existing ones only. A new category or tag needs the site owner's yes. |
| Publish date | Today, or the date agreed. Don't backdate. |
| Canonical | The page itself, unless the piece first ran elsewhere (then point to the original, by agreement). |
| Social image | The featured image, or a dedicated 1200×630 image; no text baked in that the page title already says. |

## Images

- Source recorded for each image: your own, licensed (with the licence), or generated. No images taken from search results.
- Uploaded into the CMS, never hotlinked from another site.
- Descriptive filename (`ai-visibility-report-example.png`, not `IMG_2041.png`).
- Alt text: what the image shows or what it proves, in under about 125 characters; charts state the takeaway ("Bar chart: 38% of respondents use…"). Empty alt only for pure decoration.
- Size: featured image at the theme's ratio (often 1200×630); body images no wider than the content column needs; compressed (a few hundred KB at most for photos).
- Captions and credits where the licence requires them.

## Links

- Internal links point to the live canonical URL: no staging, preview, `?utm` or redirecting URLs.
- 3–5 internal links for a typical 1,500-word article, to pages that help the reader next (rule of thumb; follow the plan in the brief if there is one).
- Source links go to the primary source and open with status 200.
- Anchor text describes the destination; no "click here".
- External link attributes (`nofollow`, `sponsored`) follow the site's policy; paid or affiliate links are marked.
- Every link fetched once, status recorded in the sheet.

## Body

- Headings start at H2 and don't skip levels.
- Lists, tables, quotes and code survive conversion; check them on the draft.
- No inline styles, empty paragraphs or leftover Markdown symbols.
- Embeds (video, social posts) use the platform's official embed code, after the paragraph that discusses them.
- No editor notes, placeholders or flags left in the text.

## Live-page checks

Run after the site's update path (cache clear, site publish or rebuild):

- [ ] URL returns 200 and is the intended slug.
- [ ] `<title>` and meta description match the sheet exactly.
- [ ] One H1, matching the approved headline.
- [ ] Author byline and date show.
- [ ] Featured image and body images load, with alt text in the HTML.
- [ ] All links work; internal links don't redirect.
- [ ] Canonical points to the page itself; no `noindex` in the robots meta tag.
- [ ] Structured data (Article or BlogPosting) present if the site's template adds it.
- [ ] Tables and images readable at phone width (screenshot).
- [ ] For a new version of an existing page: the old URL still works, or redirects with 301 if the slug changed.

Record each as pass, fail or not yet visible, with the time checked. A "not yet visible" after the expected rebuild time is a failure to report, not to wait out silently.

## Handover

Tell the person, in one list:
- Values they must paste (SEO plugin fields, Webflow alt text, Sanity images).
- Anything waiting on them (site publish in Webflow, scheduling in WordPress, a redirect).
- Next steps: request indexing for the URL in Search Console, add links to it from related older posts, and share it through the planned channels.
