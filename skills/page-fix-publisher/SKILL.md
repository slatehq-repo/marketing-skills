---
name: page-fix-publisher
description: "Applies approved on-page fixes (titles, meta descriptions, H1s, rewritten sections, added internal links) to existing pages in WordPress, Webflow, Sanity or Strapi: maps each change to the right CMS field, shows the exact before and after, writes only after an explicit yes (as a draft first where the CMS allows), checks the live page afterwards and keeps a change log with the old values so any change can be rolled back. Use when someone asks to push SEO fixes live, update titles and meta descriptions in the CMS, apply audit fixes in WordPress or Webflow, publish a refreshed section, or undo a recent page change. Requires Slate (slatehq.com): publishing connections to WordPress, Webflow, Sanity or Strapi."
license: MIT
compatibility: "Needs a write connection to the CMS. Built into Slate: WordPress, Webflow and Sanity through the app or MCP server, Strapi in the app. Without Slate, the change sheet, approval, verification and log steps still apply, with edits made in the CMS itself."
metadata:
  title: "Page fix publisher"
  category: "SEO: on-page and content optimisation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "publish_wordpress_post, publish_webflow_item, publish_sanity_document, query_webflow, query_sanity, web_research, seo_page_audit, create_artifact (Slate MCP); Publishing (WordPress, Webflow, Sanity, Strapi) and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/page-fix-publisher"
  author: "Slate"
  version: "1.0.0"
---

# Page fix publisher

Takes on-page fixes someone has already approved and applies them to the live pages: a new title or meta description, a corrected H1, a rewritten section, added internal links. It maps each change to the right field in the CMS, shows the exact before and after, writes nothing until it gets an explicit yes for that change set, saves a draft first where the CMS allows, then checks the live page and records old and new values so every change can be undone. It never deletes, unpublishes or changes URLs.

> **Requires Slate.** This skill runs on CMS publishing connections (WordPress, Webflow and Sanity; Strapi in the Slate app) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Push these fixes live", "update the titles and meta descriptions in WordPress", "apply the audit changes in Webflow", "publish the refreshed section", "add these internal links", "change the H1 on these pages", "roll back yesterday's title change".
- After `onpage-seo-audit`, `title-meta-rewriter`, `content-refresh` or `featured-snippet-optimizer` produced changes that were approved.
- Not for publishing new articles: use `content-to-cms-publisher`.
- Not for publishing many new pages from a sheet: use `bulk-content-publishing`.
- Not for pages on Slate CMS: use `slate-cms-site`.
- Not for deciding what to change: use the audit skills above.
- Not for URL changes, redirects, deletes or unpublishing: those need a redirect plan and the site owner (see `site-migration-seo-plan`).

## What you need

Required:
- **The approved change set**: for each URL, the field and the exact new value. Refuse vague items ("make it more SEO-friendly"); send them back to the audit skill.
- **The CMS and connection**: WordPress, Webflow, Sanity or Strapi, and which site if there are several.
- **Draft or live**: never assumed. If the request doesn't say, ask.

Ask for, or assume and state:
- **Who approves**: the person whose yes counts. Default: the requester.
- **Where the SEO title and description live**: an SEO plugin, CMS fields, or the page template.
- **How the live site updates**: immediately, after a site publish, or after a rebuild (common with Sanity and other headless setups).

## Data and tools

- **In Slate:** Publishing connects WordPress, Webflow, Sanity and Strapi. Changes are saved as drafts unless you ask for live, and Slate asks you to approve each write. In the app, a WordPress body change can be applied as an exact text replacement inside the post, so a one-paragraph fix doesn't resend the whole post. Web research reads the live page afterwards; Artifacts keep the change log.
- **With the Slate MCP server:** get the connection ID with `list_connections`. **WordPress:** `publish_wordpress_post` with `action: "updatePost"`, the post `slug` and only the changed fields (`post_title`, `excerpt`, `content`); it updates standard posts, not pages or custom post types, and has no SEO-plugin fields. **Webflow:** `query_webflow` with `view` set to `sites`, `collections`, `fields` and `items` to find the collection, field slugs and item; then `publish_webflow_item` with `action: "updatePage"`, `page_slug` and `field_mappings` for the changed fields only; `is_draft: true` (the default) saves the change as a draft; `false` puts the item in Webflow's publish queue, and it goes live the next time the site is published, not at once. CMS items only. **Sanity:** `query_sanity` with `view: "document"` (current values and revision) and `view: "schema"` (field types and schema revision); `publish_sanity_document` with `action: "updateDocument"` writes a draft, then `action: "publishDocument"` with the `drafts.` ID and `expected_revision` publishes it. **Strapi:** not available through MCP yet; use the Slate app. Verify with `web_research` (`action: "scrape"`) and `seo_page_audit`; store the log with `create_artifact`. Field-level details and traps are in `references/cms-field-map.md`.
- **Without Slate:** make the edits in the CMS editor or through its own API, using the change set from step 5. The approval, verification and log steps still apply.

## Procedure

1. **Collect the change set**: URL, field, new value, reason, and who approved the change itself. Check each value once more: title and description lengths, no doubled brand, no placeholder text, links pointing to URLs that return 200.
2. **Resolve each URL to its CMS item**: WordPress post slug and type, Webflow collection item, Sanity document ID, Strapi entry. If several items match, ask; never take the first match. If the page isn't editable through the connection (a WordPress page, a Webflow static page, a hard-coded template), say so and hand over paste-ready values instead.
3. **Map each change to a field** and confirm the field holds what the change targets. The SEO title is often not the post title; the H1 may come from the title field; a meta description may sit in an SEO plugin or an `seo` object. See `references/cms-field-map.md`.
4. **Snapshot the current values** from the CMS (or, where the connection can't read, from the live page) into the change log before any write.
5. **Show the change set and ask.** One table per URL: field, current value, new value, character counts, draft or live, and side effects (changing a WordPress post title also changes the H1 on most themes). Ask for an explicit yes for this exact set. If anything changes after the yes, show it again.
6. **Write a draft first** where the CMS allows (Webflow staged item, Sanity draft, a WordPress draft post). Note the WordPress exceptions: an update to a published post goes live at once, and through MCP `post_status` defaults to `draft`, so an update to a live post that leaves it out takes the post offline. Set it explicitly, and only after the yes for live.
7. **Send only the approved fields**, one URL at a time for live changes. A field you send replaces the whole field: send a body or rich-text field only when you hold the complete current value with the change applied, never text rebuilt from a scrape. Stop at the first error and report it exactly; never retry a write that succeeded, and never switch to another item or site to get around an error.
8. **Verify on the live page.** Allow for the site's update path (site publish, rebuild, cache), then fetch the page: title tag, meta description, H1, the changed text, new links resolving, status 200, canonical and robots unchanged. Record each field as verified, differs or not yet visible, with the time checked.
9. **Log every change**: date, URL, CMS item ID, field, old value, new value, approver, draft or live, verification result. Keep the log where the team can find it (an artifact, a sheet or the ticket).
10. **Roll back on request** by running the same flow with the logged old values as the new change set, including the approval step.
11. **Hand over the follow-up**: the date to measure (28 days for titles and descriptions, 30 and 90 days for content), and a reminder that the site owner can request indexing in Search Console for key URLs.

## Decision rules

- **No yes, no write.** A yes covers the change set shown, nothing else. Silence, "looks good overall" or a yes to a different version is not approval.
- **Draft unless told live.** Ambiguous requests get a draft and a question.
- **Smallest write that does the job.** Change only the approved fields; never resend unchanged fields "to be safe".
- **Never destructive.** No deletes, unpublishes, slug changes or redirects in this skill.
- **Content you didn't see isn't published.** If the stored value differs from what the approver saw (someone edited the page since), stop and show the new version.

## Output

Before the write, the change set for approval; after it, the change log.

```markdown
## Change set for approval: <site>, <date>
CMS: <WordPress / Webflow / Sanity / Strapi> (<connection or site>). Mode: draft / live.

### <URL> (CMS item: <slug or ID>)
| Field | Current | New | Chars | Side effects |
| SEO title | "<current>" | "<new>" | 58 | none |
| Meta description | "<current>" | "<new>" | 151 | none |

Reply "yes" to publish exactly this set as <draft/live>.

## Change log
| Date | URL | Item | Field | Old value | New value | Approved by | Mode | Verified (time) |
Rollback: re-apply "Old value" through the same flow.
```

## Quality checks

- Every write had an explicit yes for the exact values shown, recorded in the log.
- Old values were captured before any write.
- Only approved fields were sent; whole-field replacements used the complete current value.
- Live verification was done on the rendered page, not inferred from the CMS response.
- WordPress updates to live posts set the status explicitly.
- Errors are quoted exactly, with no silent retries or target switches.
- Fields the connection couldn't change were handed over as paste-ready values, not skipped silently.

## Common mistakes

- **Editing the wrong field.** Changing the post title when the SEO title lives in a plugin leaves the title tag untouched and changes the H1.
- **Rebuilding a body from a scrape.** Scraped text loses blocks, embeds and formatting; sending it back replaces the real body.
- **Unpublishing by accident.** A default draft status on an update can take a live post offline.
- **Trusting the API response.** A successful write can still not show on the site (caching, rebuilds, a draft left unpublished). Check the live page.
- **Batching live changes without a log.** Without old values there is no rollback.
- **Treating an earlier yes as standing permission.** Each change set needs its own.

## Related skills

- `onpage-seo-audit`: produces the page fixes to apply.
- `title-meta-rewriter`: produces approved titles and descriptions in bulk.
- `content-refresh`: produces refreshed sections and their recovery targets.
- `content-to-cms-publisher`: publish new articles instead of fixing existing ones.
- `bulk-content-publishing`: many new pages from a sheet.
- `seo-regression-monitor`: watch the changed pages for accidental noindex or canonical changes.
