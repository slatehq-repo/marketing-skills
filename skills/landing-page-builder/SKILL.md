---
name: landing-page-builder
description: "Builds a landing page on Slate CMS and publishes it only after the user approves: writes a short brief, picks a saved template, a structured page or a custom design, outlines the sections around one conversion, writes the copy from true facts, places on-brand assets, builds a draft, validates and previews it on desktop and phone, asks for approval, publishes, then checks the live page, its links and its tracking. Use when someone asks to build or launch a landing page, a campaign page for ads, a webinar or download page, a page variant for a test, or a new page on their Slate site. Requires Slate (slatehq.com): Slate CMS for building, hosting and publishing the page."
license: MIT
compatibility: "Needs a Slate workspace with a Slate CMS site, used in the Slate app or through the Slate MCP server from any MCP client. Brand Kit and Images in the Slate app make the page faster to build and on-brand."
metadata:
  title: "Landing page builder"
  category: "CRO and experimentation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "cms_read, cms_generate, cms_edit, cms_template, cms_publish, get_brand_context, screenshot_page, query_pages (Slate MCP); Slate CMS, Brand Kit, Images, Screenshot, and Pages and site analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/landing-page-builder"
  author: "Slate"
  version: "1.0.0"
---

# Landing page builder

Takes a campaign idea to a live, tracked landing page on Slate CMS: a brief, an outline built around one action, copy from true facts, on-brand assets, a draft that is validated and previewed on desktop and phone, and a publish that happens only when the user says yes. Page generators stop at "here is some HTML". This skill also checks the parts that decide whether the page works once traffic arrives: the headline matches the ad, the button goes to the right place, the conversion is tracked, search indexing is a deliberate choice, and the live page is checked after publishing.

> **Requires Slate.** This skill runs on Slate CMS (page building, hosting and publishing) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Build a landing page for …", "make a campaign page for our ads", "a page for the webinar", "a download page for the guide", "spin up a variant of this page for a test", "publish a new page on our Slate site".
- Paid search and paid social campaigns, events, launches, lead magnets, partner pages.
- Not for setting up a Slate CMS site, domain or hosting: use `slate-cms-site` first.
- Not for writing copy for a page on another CMS: use `landing-page-copy`. Not for publishing articles to WordPress, Webflow, Sanity or Strapi: use `cms-publisher`.
- Not for reviewing a page that already exists: use `page-cro-audit`.

## What you need

Required:
- **The goal**: the one action the page asks for, and where the button goes (sign-up URL, form, calendar, download).
- **The audience and traffic source**, with the ad, email or post that will send people, so the headline can mirror its promise.
- **The offer**: what the visitor gets and on what terms.
- **The Slate CMS site** and the address (slug) the page should have.

Ask for, or assume and state:
- **Proof you can use**: approved quotes with names, logos with permission, results with their context.
- **Images**: existing assets, or new ones to make.
- **How to build it**: from a saved template, as a structured page, or as a custom design. The user decides; recommend one.
- **Search indexing**: a campaign page that repeats another page is usually kept out of search; a page meant to rank needs a title, description and indexing on.
- **Tracking**: the conversion event and any UTM parameters to pass along.
- **Who approves** the publish, and when it should go live.

## Data and tools

- **In Slate:** Slate CMS builds the page as a draft, validates and previews it, keeps saved templates of proven layouts, and publishes after approval. Brand Kit supplies voice, products, differentiators and CTAs. Images makes on-brand images for the page. Screenshot captures the live page. Pages and site analytics give GA4 sessions and key events for the page once traffic arrives.
- **With the Slate MCP server:**
  - Start: `cms_read` with `action: "agent_context"` (optional `site_id`, `page_type`) as the first CMS call; if the target site isn't clear, ask. `get_brand_context` for voice, products and CTAs.
  - Build from a saved template: `cms_template` with `action: "instantiate"` and `template_key`, `site_id`, `title`, `slug`, `data_payload`.
  - Build a structured page: `cms_generate` with `action: "structured_page"` and `site_id`, `title`, `slug`, `sections` (optional `components`, `description`, `metadata_json`). For a larger page, first `action: "plan"` with `site_id` and `prompt`, show the plan, and after the user agrees run `"approve_plan"` and `"apply_plan"` with the `generation_run_id` and `approval_notes`.
  - Build a custom design: `cms_generate` with `action: "artifact_page"` and `site_id`, `title`, `slug`, `files` (the HTML and CSS).
  - Images: `cms_read` with `action: "resolve_asset"` (`query`) or `"assets"`; use only the public URL it returns.
  - Check: `cms_generate` with `action: "validate_page"` (`page_id`), then `cms_read` with `action: "preview"` (`page_id`).
  - Edit: `cms_read` with `action: "structure"` (`page_id`) to find the section, then `cms_edit` with `action: "update_section"`, the `section_id` and the `page_id` (a draft is prepared before the edit).
  - Publish: `cms_publish` with `action: "publish_page"` (`page_id`) only after the user's explicit approval. Never use `delete_page`.
  - After launch: `screenshot_page` with `screenshot_type: "aboveTheFold"` on the live URL; later `query_pages` with `view: "list"` and `search` set to the slug.
  - Creating new images, and setting up sites and domains, aren't available through MCP; use the Slate app.
- **Without Slate:** this skill publishes to Slate CMS. On another CMS, write the page with `landing-page-copy` and build it there.

## Procedure

1. **Write the brief and confirm it.** Eight lines: action and button destination, audience, traffic source and its promise, offer, proof available, site and slug, indexing, tracking. Ask every open question in one message before building.
2. **Choose the build path.** A saved template is fastest and keeps variants consistent, which matters for tests. A structured page is the default: its sections are easy to edit and reuse later. A custom design gives an exact look but is harder to change; use it only when the user needs that look.
3. **Outline around one action.** For a campaign page: a first screen that mirrors the ad's promise with the button; a short proof line; the problem in the visitor's words; three outcomes; how it works in three steps; one specific result with a named customer; three to five real objections answered; a final call to action with a line that removes the last doubt. For webinar or download pages: what you get, who it's for, a preview, the speaker or author, the form. For each section write its purpose, copy, proof and any call to action. Paid pages get a minimal header (logo, no full menu) and the footer's legal links.
4. **Write the copy from facts.** Use only true claims from the Brand Kit, the user or approved sources; mark anything unconfirmed and ask. Use `landing-page-copy` for the full copy method.
5. **Place the assets.** Reuse assets from the CMS library; make new images with Images in the app when needed. Every image gets alt text; large hero images are compressed. Never type an asset URL you didn't get from the CMS.
6. **Build the draft.** Set the title, meta description, slug, sharing image and the indexing choice. Point the button to the agreed destination, carrying UTM parameters if needed.
7. **Validate and preview.** Fix every blocking error and read every warning. Review the preview on desktop and at phone width: first screen, button visible, nothing overflowing. Check every link. Test the form only with the user's permission, since a test entry may create a CRM record. Confirm how the conversion will be tracked.
8. **Ask for approval.** Send the preview link and a summary: live address, title, indexing, button destination, what is tracked, and anything still unconfirmed. Ask plainly: "Publish now?" Publish only on a clear yes in this conversation. If a change would touch a component shared with other pages, ask before making it.
9. **Publish and check the live page.** Open the live address, capture the first screen, click the main button, and confirm the conversion is recorded. Write down the page ID, address and publish date.
10. **Set the review.** After two to four weeks, or once the page has meaningful traffic, read its sessions and key events by channel and run `page-cro-audit`. If the page performs, save it as a template for future campaigns and test variants.

## Output

```markdown
## Landing page: <title>
Brief: <action → destination> · <audience> · <traffic source + promise> · <offer> · <site/slug> · <indexing> · <tracking>
Build path: <saved template / structured page / custom design>

### Outline
| # | Section | Purpose | Copy (headline + key lines) | Proof | CTA |

### Draft
Page ID: <id>. Preview: <link>. Validation: <errors fixed, warnings noted>.
Unconfirmed facts: <list or none>.

### Ready to publish?
Live address: <URL>. Title / description: <…>. Indexing: <on/off>. Button goes to: <URL with parameters>. Tracking: <event>.
→ "Publish now?" (waiting for approval)

### After publish
Published <date>. Live check: first screen ok / button ok / event recorded. Review on <date>.
```

## Quality checks

- Nothing was published without an explicit yes from the user in this conversation.
- Every claim on the page is confirmed or listed as unconfirmed before approval.
- The headline matches the promise of the traffic source.
- One primary action; the button destination was clicked and works.
- Every image came from the CMS asset library or Images, with alt text.
- Validation shows no blocking errors, and the phone preview was checked.
- Indexing and tracking were decided, not left at defaults.

## Common mistakes

- **Publishing straight away.** A draft and a preview cost nothing; a broken live page costs the campaign.
- **Editing the live page directly.** Work on a draft so the live page stays intact until approval.
- **Copying a competitor's page.** Use other pages for structure ideas; never copy their design, copy or images.
- **Invented asset URLs.** Links that weren't returned by the CMS break.
- **Several equal calls to action.** A campaign page asks for one thing.
- **Launching without tracking.** Without the conversion event, nobody can tell whether the page works.

## Related skills

- `landing-page-copy`: the full copy method for the sections.
- `page-cro-audit`: review the page once it has traffic.
- `slate-cms-site`: create the Slate CMS site, domain and hosting.
- `ad-landing-message-match`: check every ad against the new page.
- `ab-test-designer`: plan a test between this page and a variant.
- `lead-magnet-builder`: when the page offers a guide, template or calculator.
