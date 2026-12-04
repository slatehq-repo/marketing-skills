# Preflight checks and stop rules

Run the preflight on every row before the first write. It reads, fetches and compares; it never writes to the CMS. Record each failure in the row's `error` column in plain words ("slug taken by /blog/pricing-guide"), not a code.

## Preflight checks, per row

| Check | Fails when | Notes |
|---|---|---|
| Approval | No approval recorded, or the row was edited after its approval date | Ask the approver; never publish on a guess. |
| Required fields | A field the target marks required is empty | Read required fields from the collection or schema, not from memory. |
| Title | Empty, or longer than the site's pattern (often 60–70 characters for SEO titles) | The page title (H1) and the SEO title can differ; check both columns. |
| Meta description | Empty, or outside 120–160 characters | A missing one lets search engines pick a snippet. Flag, don't block, unless the team requires it. |
| Slug format | Uppercase, spaces, accents, trailing slash, or more than about 6 words | Follow the site's existing pattern; check two live pages. |
| Slug unique in batch | Two rows share a slug | Both rows fail until someone decides. |
| Slug free on the site | An item with that slug exists (Webflow items view, Sanity documents view) or the URL returns anything but 404 | For update batches the reverse applies: the item must exist. |
| Placeholders | `TK`, `[VERIFY]`, `{{`, `}}`, `lorem`, "insert link", to-do markers, bracketed editor notes | Search the body and every text field. |
| Body converts | Markdown or HTML that doesn't convert cleanly: unclosed tags, raw Markdown symbols left in HTML, an H1 inside the body | The title is the only H1; body headings start at H2. |
| Links | Any unique link that doesn't return 200 (fetch each unique URL once for the whole batch) | Internal links should point to live canonical URLs, not staging, preview or redirecting URLs. |
| Images | Image URL not publicly reachable, wrong format, missing alt text | Image fields need a public URL; Sanity needs assets uploaded by a person. |
| References | Author, category, tag or reference item that doesn't exist on the target | Map names to existing IDs; new categories need the site owner's yes. |
| Duplicates of live content | Title or body near-identical to an existing page | Two pages competing for the same query hurt both; ask before publishing. |
| Language and locale | Row's language doesn't match the target collection or locale | Common in translation batches. |

**Batch-level rule:** if more than 10% of rows fail the same check, stop the preflight report there. Fix the source (the export, the generation workflow, the field map) and rerun the whole preflight.

## Error patterns during writes

Classify each write error before deciding what to do. Quote the exact message in the log.

| Pattern | Typical message | What it means | Action |
|---|---|---|---|
| Authentication | 401, "unauthorized", "token expired", "reconnect" | The connection lost access | Stop the run. Ask the owner to reconnect. Resume from the first `pending` row. |
| Permission | 403, "insufficient permissions", role errors | The connected user can't do this action | Stop. A CMS admin changes the role or a person publishes. |
| Rate limit | 429, "too many requests" | Writes too fast | Stop, wait, resume slower. Never loop retries. |
| Server error | 500, 502, 503, timeout | The CMS or the connection failed; the write may still have happened | Check whether the item exists before anything else. Stop if it happens twice. |
| Schema mismatch | "unknown field", "invalid field type", "validation failed" on a field every row uses | The field map is wrong or the collection changed | Stop. Re-read the fields, fix the map, re-pilot one row. |
| Revision conflict | "revision mismatch", "expected revision" | Someone edited the item since you read it | Skip the row, re-read it, show the change, ask. |
| Slug conflict | "slug already exists", or a returned slug ending in `-2` | Another item holds the slug | Mark the row; don't rename on your own. |
| Row data | Bad image URL, a reference ID that doesn't exist, a value outside an option list, only on this row | A problem with this row's content | Mark the row `error` and continue. |

**Stop rules, in order:**
1. Any authentication, permission, rate-limit or schema error: stop at once.
2. The same error message on two rows: stop. It is a pattern, not bad luck.
3. Two server errors in the run: stop and check what was written.
4. Otherwise mark the row and continue.

When you stop, report the last row written, the rows still `pending`, the error with its exact message, and what has to change before resuming.

## Resuming a stopped run

1. Re-read the log. Rows with `draft`, `queued` or `live` are done; leave them alone.
2. For every row with `error`, check whether the item exists on the target (by slug). If it does, record its ID and status and treat it as written.
3. Fix the cause, then pilot one `pending` row before continuing with the rest.

## Live groups

- Default group: 10 rows. Smaller (5) for pages with heavy templates or a new collection; larger only after two clean groups.
- After each group: fetch every URL in it. Status 200, intended slug, canonical pointing to itself, no `noindex`. One failure in a group pauses the next group until it's understood.
- Webflow: after the site publish, check a sample of URLs from every group before reporting any of them live.
- Sanity: wait for the site's rebuild or revalidation before checking; a 404 straight after publishing is often the rebuild, so check again after the usual rebuild time before calling it a failure.
