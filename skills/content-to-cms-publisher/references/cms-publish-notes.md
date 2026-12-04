# CMS publish notes

How a new item gets from approved draft to live page in each CMS through Slate, what the connection can and can't set, and the traps to check. When something can't be set through the connection, hand the person the exact value and say which field it goes in.

## WordPress

Through the Slate MCP server (`publish_wordpress_post`):

- **Scope**: standard posts. Pages and custom post types aren't reachable through MCP; in the Slate app, Publishing reaches the post types the connection allows.
- **Images first**: `action: "uploadMedia"` with `image_url` (a publicly reachable image), `filename`, `alt_text` and optionally `media_title`. It returns the media ID and the image's WordPress URL. Use the URL in the body's `<img>` tags and the ID as `featured_media_id`.
- **Create the draft**: `action: "createPost"` with `post_title`, `content` (HTML), `excerpt`, `slug`, `categories` (comma-separated names or IDs of existing categories), `featured_media_id`, `author_id` and `post_status: "draft"`.
- **Author**: `author_id` must be an existing WordPress user ID. There's no author lookup through MCP: leave it out (the post is attributed to the connected user), take the ID from the user, or have the editor set the author on the draft before it goes live. Say which in the publish sheet.
- **SEO fields**: SEO plugin fields (title, meta description, social image) aren't writable through the connection. Hand over the values to paste into the plugin's box on the draft.
- **Go live**: `action: "updatePost"` with the post's `slug` and `post_status: "publish"`. The lookup finds drafts as well as published posts. Send only the status (and any field the approver changed), not the whole post again.
- **Trap: status on updates.** Through MCP, `post_status` defaults to `draft` on every update. An update to a live post that leaves it out takes the post offline. Always set it explicitly.
- **New version of a live post**: through MCP there is no staged copy of a published post. The update goes live as soon as it is sent with `post_status: "publish"`, so show every changed field as before and after, get the yes for live, then send only those fields. If the team wants to review it on the site first, they can work on a draft copy in WordPress instead.
- **Trap: slugs.** `updatePost` uses the slug both to find the post and as its slug, so it can't rename a post. Slug changes on live posts happen in WordPress, after the redirect is in place.
- **Scheduling**: there is no scheduled status through MCP. Leave the draft and set the publish date in WordPress, or publish at the agreed time.

## Webflow

Through the Slate MCP server:

- **Scope**: CMS collection items (blog posts, case studies, resources). Static pages built in the Designer aren't reachable; hand over the content instead.
- **Find the structure**: `query_webflow` with `view: "sites"`, then `"collections"` (with `site_id`), `"fields"` (with `collection_id`: field slugs, types, required fields, option and reference values) and `"items"` (to check the slug isn't taken and to find reference item IDs).
- **Create**: `publish_webflow_item` with `action: "createPage"`, `site_id`, `collection_id`, `field_mappings` and `is_draft: true`. Each mapping has `fieldName` (the field slug), `fieldType` and the value in `templateKey`; Option and Reference fields need `valueOptions` from the `fields` or `items` view. Fill every required field. Keep `update_if_slug_exists: false`, so an existing item with the same slug is never overwritten.
- **Images**: map a publicly reachable image URL into image fields. After the draft is created, check that images, including any in the rich-text body, appear and have alt text; set missing alt text in Webflow.
- **Going live**: through MCP, `action: "updatePage"` with `page_slug`, the approved fields and `is_draft: false` puts the item in Webflow's publish queue. It goes live at the next site publish, not at once: tell the person to publish the site, or take the single item live from the Slate app, where Publishing can do that. Don't report it as live until the page loads.
- **Rich text** replaces the whole field. Send the complete body from the approved source.
- **SEO fields**: usually collection fields (SEO title, meta description, open graph image) bound in the collection template. Find them in the `fields` view; if the template builds them from the name and summary instead, say so in the sheet.

## Sanity

Through the Slate MCP server:

- **Find the structure**: `query_sanity` with `view: "content_types"`, then `view: "schema"` with the `document_type` (field types and the `schemaRevision` you must send back), and `view: "documents"` to find references such as the author document. The schema Slate reads is inferred from existing documents, so a field no document uses yet may be missing: confirm required fields with the site's developer when in doubt.
- **Create the draft**: `publish_sanity_document` with `action: "createDocument"`, `document_type`, a stable `document_id` (a new random ID, not one derived from the slug), `schema_revision` and `field_mappings`. The body is a `portableText` field with `sourceFormat: "markdown"` or `"html"`; the slug is a `slug` field; authors and categories are `reference` fields. `is_draft` defaults to true, which writes `drafts.<id>`.
- **Images**: image fields need an asset already uploaded to Sanity, and the connection doesn't upload assets. Have the editor add images to the draft in the Studio, or ask the developer. List each image and its alt text in the handover.
- **Go live**: read the draft with `query_sanity` (`view: "document"`, the `drafts.` ID) to get its `_rev`, then `action: "publishDocument"` with that exact `drafts.<id>` as `document_id` and the `_rev` as `expected_revision`. A revision mismatch means someone edited it since: stop, re-read and show the new version.
- **Rebuilds**: most Sanity sites rebuild or revalidate after a publish. Verify after that, often a few minutes.
- **Nested fields** (an `seo` object) are replaced whole: send the complete object.

## Strapi

Not available through the Slate MCP server. In the Slate app, Publishing creates Strapi entries as drafts and publishes only when you ask for live. Without Slate, use the Strapi admin. The same publish sheet, approval and verification apply.

## Redirects (every CMS)

None of the connections create redirects. When a live item's slug must change:
1. The person who manages redirects adds a 301 from the old path to the new one (a WordPress redirect plugin, Webflow's 301 redirect settings, or the site's redirect configuration for headless setups).
2. Change the slug.
3. Fetch the old URL: it must return 301 to the new URL, which returns 200.
4. List internal links that still use the old URL so they can be updated.
