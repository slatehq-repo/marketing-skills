# CMS field map: per-CMS notes

Read this at step 2 (the account), step 5 (mapping) and step 8 (reading the test back). Confirm every field name against the live structure; the names below are typical, not guaranteed.

## WordPress

**Account.** A dedicated user with the Editor role, so it can create drafts and upload media but can't change plugins, themes or settings. Connect with Slate's WordPress sign-in or an application password for that user. The site needs HTTPS and the REST API switched on; some security plugins block the API or application passwords, which shows up as an authorisation error.

| Slate field | WordPress field (connection parameter) | Notes |
|---|---|---|
| Title | Post title (`post_title`) | Plain text |
| Slug | Slug (`slug`) | WordPress adds `-2` if the slug is taken; check the read-back |
| Body | Content (`content`) | HTML; the title is the H1, body headings start at H2 |
| Excerpt | Excerpt (`excerpt`) | Plain text; not the same as the meta description |
| Status | `post_status` | `draft` for every test |
| Categories | `categories` | Existing names or IDs, comma-separated |
| Featured image | `featured_media_id` | Upload first (`uploadMedia` with `image_url`, `alt_text`, `filename`), then use the returned media ID |
| Author | `author_id` | The WordPress user ID of a real author |
| SEO title, meta description | SEO plugin fields (Yoast, Rank Math, others) | Often not writable over the REST API; expect "by hand" unless the read-back shows them set |
| Tags | Not a parameter of the MCP tool | Check in the Slate app; otherwise by hand |

Traps: an update sent without a status sets the post to draft and takes a live post offline; caching plugins and CDNs can show the old page for a while after publishing; in-body images must point to uploaded copies, not third-party URLs.

## Webflow

**Account.** A site API token for the one site, with read access to the site and read and write access to its CMS. Enter it in the Slate app.

Read the structure with `query_webflow`: `sites`, then `collections`, then `fields` for the blog collection. Each field has a slug, a type and a required flag. Every collection has `name` and `slug`; anything else marked required must be in a create.

| Slate field | Typical Webflow field | Type | Notes |
|---|---|---|---|
| Title | `name` | PlainText | Never HTML |
| Slug | `slug` | PlainText | Lowercase, hyphens |
| Body | e.g. `post-body` | RichText | HTML |
| Excerpt | e.g. `post-summary` | PlainText | |
| SEO title, meta description | Whatever fields the collection page's SEO settings are bound to | PlainText | Ask the site designer which fields the template uses; unmapped means the template falls back to the title |
| Featured image | e.g. `main-image` | Image | Test whether the field accepts the image URL the connection sends |
| Category | e.g. `category` | Option or Reference | Option values and referenced items are IDs: read them with the `items` view of the referenced collection |
| Author | e.g. `author` | Reference | Item ID from the authors collection |

Each `field_mappings` entry is `fieldName` (the field slug), `fieldType`, and `templateKey` (the value). Use `update_if_slug_exists: false` on tests so a test can never overwrite an existing item.

Going live: `is_draft: true` keeps a draft. `is_draft: false` queues the item for the next site publish; it isn't live until someone publishes the site, and a site publish also releases any other queued changes. Write down who publishes the site.

## Sanity

**Account.** A robot token with write access (Editor role) to the one project, plus the project ID and dataset name. Enter them in the Slate app.

Read the structure with `query_sanity`: `content_types`, then `schema` for the document type (it returns the `schema_revision` every create needs), and `documents` to see real examples. Slate infers fields from existing documents, so a field no document uses yet can be missing; Sanity Studio's schema is the authority.

| Slate field | Typical Sanity field | Field type | Notes |
|---|---|---|---|
| Title | `title` | string | |
| Slug | `slug` | slug | |
| Body | `body` | portableText | Set `sourceFormat` to `markdown` or `html`; headings, lists, links and bold come through; custom blocks (tables, embeds) need their own mapping and are rejected rather than dropped |
| Excerpt | `excerpt` | text | |
| SEO title, meta description | Fields inside an `seo` object, if the schema has one | object | Test whether the nested fields are set |
| Category, author | `categories`, `author` | reference | Document IDs of existing documents |
| Images | `mainImage` | image | Image assets aren't uploaded by the connection; expect "by hand" unless the test shows otherwise |

Drafts: a create with `is_draft: true` makes a `drafts.` document. Publishing later needs the exact `drafts.` ID and its current revision. Never send fields that start with `_`. Going live usually also needs the front end to fetch or rebuild; record the webhook or deploy step.

## Strapi (Slate app)

**Account.** An API token with custom permissions: create and update on the collections Slate writes to, plus upload if images are in scope. Strapi version 5 is expected.

| Slate field | Typical Strapi field | Notes |
|---|---|---|
| Title, slug, excerpt | Text and UID fields | A unique field (usually the slug) identifies the entry for later updates |
| Body | Blocks or rich text | Sent from Markdown, HTML or JSON |
| SEO fields | Fields or a shared SEO component | Check the collection's schema; components may need their own mapping |
| Category, author | Relations | Existing entries only |
| Images | Media fields | Test; otherwise by hand |

Draft is the default; publishing is a separate, explicit step. Headless front ends need a rebuild or fetch to show published entries.

## Read-back checklist for the test draft

- [ ] Title, slug and excerpt exactly as sent (watch for a `-2` slug).
- [ ] Body: heading levels, lists, links, bold, tables and the in-body image render in the CMS preview.
- [ ] SEO title and meta description present where the site reads them, or marked "by hand".
- [ ] Featured image attached with alt text, or marked "by hand".
- [ ] Category and author point at existing values; no new terms created.
- [ ] Status is draft and the URL isn't public.
