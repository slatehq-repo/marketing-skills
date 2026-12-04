# Domain walkthrough and launch checklist

Read this when connecting a custom domain (step 3), building a page's metadata (step 5) and before the first publish (step 8).

## Connecting a custom domain

1. **Pick the exact hostname.** `example.com` (the root), `www.example.com`, or a subdomain such as `go.example.com` for campaign pages. Ask which one visitors should see; if the root and `www` should both work, decide which is primary and which redirects to it.
2. **Enter it in Slate first.** Set the site's hosting to the custom domain in the Slate app. Slate then shows the DNS record the domain needs.
3. **Copy the record exactly as Slate shows it**: type, host (name) and value (target). Give it to the user in a small table. Never type a record from memory or from another site's setup.

| Type | Host | Value | TTL |
|---|---|---|---|
| <as Slate shows> | <as Slate shows> | <as Slate shows> | provider default |

4. **Check for conflicts at the DNS provider.** An existing record on the same host (an old A, AAAA or CNAME pointing at the previous site) must be replaced, not duplicated. Leave every email record (MX, SPF and DKIM TXT records, DMARC) untouched; changing them can stop email.
5. **Root domain caveat.** Many DNS providers can't place a CNAME on the root domain. If Slate's record is a CNAME and the user wants the root, either use the provider's root-level alias feature (often called ALIAS, ANAME or CNAME flattening) or serve the site on `www` and redirect the root there.
6. **Wait, then re-check in Slate.** DNS changes often show within minutes but can take up to a day or two. When the user says the record is added, re-check the domain in Slate.
7. **Report two things separately**: DNS verified (yes/no) and HTTPS active (yes/no). The domain is live only when Slate confirms both.

### If the domain serves another site today

- Export the current site's URLs (its sitemap, or a crawl) before switching.
- Map each old URL to its new Slate CMS page, or to the closest relevant page.
- Agree where the redirects will run and test them right after the switch; old URLs that return 404 lose their links and rankings. Use `site-migration-seo-plan` for a full migration.

## Page metadata defaults

| Field | Rule |
|---|---|
| Slug | Short, lowercase, words joined by hyphens, no dates or stop words unless they matter (`/pricing`, `/webinar-ai-search`) |
| SEO title | Up to 60 characters, main topic first, brand at the end only if it fits |
| Meta description | 140 to 160 characters, says what the page offers and who it's for |
| H1 | Exactly one, close to the SEO title in meaning |
| Canonical | The page's own URL, unless the user names another |
| Robots | Index, follow, unless the page is a test, thank-you or private page |
| Social image | 1200 × 630, readable at small size, with the page's message |
| Images | From the asset library, descriptive file names, alt text that says what the image shows |

## Launch checklist (first publish of a page or site)

Content
- [ ] All copy is the approved version; no dummy text or editor notes.
- [ ] Facts, prices and claims match the current offer.

Links and media
- [ ] Every internal link points to a published page; every external link opens.
- [ ] Every image loads from the asset library and has alt text (empty only for decoration).

Search
- [ ] Metadata follows the table above; one H1; canonical to itself; no noindex on public pages.

Behaviour
- [ ] Forms submit to the right place and show a confirmation.
- [ ] Buttons and calls to action go where they say.
- [ ] Page reads well at phone width (check the preview at a narrow width).

Site (first launch only)
- [ ] Domain: DNS verified and HTTPS active, both confirmed in Slate.
- [ ] Old URLs redirected if the domain served another site.
- [ ] Analytics or tag manager present if the team uses one.

After publishing
- [ ] The public URL shows the new version (allow for caching).
- [ ] Title, description and canonical are correct in the page source.
- [ ] Note the publish in the report: page, time, who approved.
