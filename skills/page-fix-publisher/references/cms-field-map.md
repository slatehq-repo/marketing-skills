# CMS field map

Where common on-page fixes live in each CMS, what Slate's connections can change, and the traps to check before writing. When a field can't be changed through the connection, hand the user the exact value to paste and say where it goes.

## Which field holds what

| Fix | WordPress | Webflow | Sanity | Strapi |
|---|---|---|---|---|
| Title tag | SEO plugin title (Yoast, Rank Math, AIOSEO) if set; otherwise the theme builds it from the post title | The collection's SEO title field bound in the template's page settings; otherwise the item name | Usually a field in an `seo` object; otherwise the template builds it from `title` | Usually an SEO component on the entry |
| Meta description | SEO plugin field; some setups fall back to the excerpt | The collection's meta description field bound in page settings | Usually in the `seo` object | Usually the SEO component |
| H1 | Post title on most themes | Usually the item name or a title field | Usually `title` | A title field |
| Body text and links | Post content | A rich text field | A Portable Text field | A rich text or blocks field |
| URL | Post slug | Item slug | `slug` | A slug or UID field |

Confirm the mapping on one page before changing many: compare the field's stored value with what the live page shows.

## WordPress

Through the Slate MCP server (`publish_wordpress_post`, `action: "updatePost"`):
- Identifies the post by `slug`. Standard posts only; WordPress pages and custom post types aren't reachable this way.
- Writable: `post_title`, `content`, `excerpt`, `slug`, `categories`, `featured_media_id`, `author_id`, `post_status`.
- Not writable: SEO plugin fields. Give the user the new SEO title and description to paste into the plugin box in the editor.
- `content` replaces the whole body. Send it only with the complete current body HTML (copied from the editor's code view by the user) with the approved change applied.
- `post_status` defaults to `draft`, and the update applies it. On a published post, an update without `post_status: "publish"` takes it offline. On a published post there is no staged draft through this route: an approved update with `post_status: "publish"` is live at once.
- No read tool for WordPress through MCP: snapshot current values from the live page, and ask the user to confirm the stored value for anything the page doesn't show.

In the Slate app, Publishing reaches pages and custom post types the connection allows, and can apply a body change as an exact text replacement, which is safer than resending the body.

Revisions: WordPress keeps post revisions for content and title, which helps roll back the body. SEO plugin fields usually aren't in revisions, so the change log is the record.

## Webflow

Through the Slate MCP server:
- Find the target with `query_webflow`: `view: "sites"`, then `"collections"` (with `site_id`), `"fields"` (with `collection_id`, to get field slugs and types) and `"items"` (to confirm the item's slug).
- Update with `publish_webflow_item`, `action: "updatePage"`, `page_slug`, and `field_mappings` listing only the changed fields (`fieldName` is the field slug, the value goes in `templateKey`). Each field sent replaces that field's whole value; for rich text, send the complete field with the change applied.
- `is_draft: true` (default) saves the change as a draft. `is_draft: false` puts the item in Webflow's publish queue: it goes live at the next site publish, not at once (the tool's own description says "live"; the backend queues it). Use false only after the yes for live, and tell the user the change appears when the site is next published.
- CMS collection items only (blog posts, case studies, other collections). Static pages (home, pricing, most landing pages) keep their title and description in the Designer's page settings: hand over paste-ready values.

Revisions: CMS items have no field history through the API, so the change log's old values are the rollback.

## Sanity

Through the Slate MCP server:
- Read first: `query_sanity` with `view: "document"` and the `document_id` returns current values and the `_rev` revision; `view: "schema"` with the `document_type` returns field types and the schema revision.
- Write a draft: `publish_sanity_document` with `action: "updateDocument"`, `document_type`, `document_id`, `expected_revision` (the `_rev` you read), `schema_revision` and `field_mappings` for the changed fields. `is_draft` defaults to true, which writes `drafts.<id>`.
- Publish: `action: "publishDocument"` with the exact `drafts.<id>` and its current `expected_revision`, only after the yes for live.
- A revision mismatch means someone edited the document since you read it: stop, re-read, show the new version.
- Nested fields: a field you send replaces the whole field. To change `seo.title`, send the whole `seo` object with only the approved values changed.
- The live page usually updates after the site rebuilds or revalidates, often a few minutes. Verify after that.

Revisions: Sanity keeps document history, so a published change can also be restored from the Studio.

## Strapi

Not available through the Slate MCP server yet. In the Slate app, Publishing can update Strapi entries; otherwise use the Strapi admin. The same approval, verification and log steps apply.

## Verification checklist (every CMS)

- [ ] The page returns 200 and is still indexable (no new `noindex`, canonical unchanged).
- [ ] `<title>` and meta description in the page source match the approved text exactly.
- [ ] The H1 matches.
- [ ] Changed body text appears once, in the right place, with formatting intact.
- [ ] New links resolve and use the intended anchor text.
- [ ] Nothing else on the page changed (compare with the snapshot or a screenshot).
- [ ] For cached or rebuilt sites, recheck after the cache or rebuild window before marking "differs".

## Rollback

1. Take the old values from the change log.
2. Show them as a new change set ("roll back <field> on <URL> to <old value>") and get a yes.
3. Write, verify and log the rollback like any other change.
