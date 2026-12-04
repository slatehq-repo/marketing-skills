# Disposition and depth

Decide the disposition first, then the depth. A page being deleted needs no depth, and a merge is different work from a refresh.

## The disposition flow

Ask these in order and stop at the first answer that settles it.

1. **Does the page have demand?** Real clicks now or in the past year, rankings on page one or two, key events, or a strategic role (a hub, a page that earns links or AI citations). No → delete, or merge if a close sibling exists.
2. **Does another of your pages compete for the same main queries?** Yes → evaluate a merge before anything else. The combined page usually beats both originals.
3. **Is the topic still one the business wants to own?** No → merge into the closest page that is, or delete.
4. **Was it refreshed recently without recovery?** Yes → don't refresh the same way again. Merge, or rewrite with a new angle that matches what the results page now rewards.
5. **What is the cheapest decision that fixes the actual problem?** Refresh feels safest, which is why it gets chosen too often. Merges and deletes are often the cheaper path to the outcome.

| Decision | Use when | Needs approval |
|---|---|---|
| Refresh | Demand exists, the topic matters, a path to recovery exists, no sibling splits the query | Only for high-value stable pages |
| Merge | Two or more pages target the same intent; a clear survivor exists | When a high-value URL is retired |
| Delete (301) | Little traffic, no links worth keeping, off-topic, no merge candidate | Always |
| Monitor | One weak signal; recheck next quarter | No |
| No action | Stable, or decay explained by seasonality or falling demand | No |

### Merge mechanics

1. Pick the survivor: usually the URL with the most clicks, best positions and most referring links.
2. Outline the combined page from scratch: which sections come from which source, and what neither page had.
3. Write it as one page; don't paste sections end to end.
4. Put 301 redirects from the retired URLs live at the same moment the merged page publishes.
5. Point internal links straight at the survivor, not through the redirects.

A merge fails when the pages served different intents (the result serves neither), or when redirects come later and links break in between.

### Delete mechanics

Redirect (301) to the closest sibling, otherwise the relevant hub or category page. Return 410 without a redirect only when the page has no links, no traffic and no close sibling. Update internal links and the sitemap. Log the URL, reason and target so the next audit doesn't ask again.

## Depth for refreshes

| Depth | The work | Use when | Typical effort |
|---|---|---|---|
| Light edit | Update statistics, fix dead links and errors, swap dated examples and product references; structure stays | Stale facts are the main signal; traffic within about 10% of baseline; rankings stable | 30–90 minutes |
| Substantial revision | Light edit plus rewriting the 1–3 sections that aged, a new introduction and close, new sections for subtopics that appeared since | Traffic down 10–25%; specific sections aged; framing still right; still on page one | 2–4 hours |
| Full rewrite | Same URL and topic; new structure, lede and close | Traffic down 25% or more, or decline across several quarters; fell off page one; the results page now rewards a different format; positioning moved on; lighter work already failed | 1–2 days |
| Restructure | Full rewrite plus consolidating siblings, new internal link structure, possible URL changes with redirects | Problems sit at hub or section level, not in one page | A project of 1–3 weeks |

Rules:
- **Match depth to signal.** A light edit on a page that lost its format match changes nothing; a rewrite for three stale statistics wastes a day.
- **Protect what works.** Before rewriting, list the queries the page still ranks for and the sections that answer them, the passages other sites quote or link to, and any section AI engines cite. Keep or improve those; don't drop them for a cleaner outline.
- **Keep section anchors** that other pages link to, or update those links.
- **Stop at scope.** If a light edit keeps growing, either finish at the planned depth and log the extra work for next quarter, or stop and re-plan the depth openly.

## Staged approach for unclear causes

For a high-value page whose cause is unclear: ship a light edit now for stale facts, investigate the results page and queries, then do a substantial revision next quarter if the 90-day check shows no recovery. Don't let "always start light" become the default for pages whose signals already call for more.

## The refresh log

Record every refresh: URL, publish date, triggering signals, decision, depth, hours spent, recovery target, and actual results at 30 and 90 days. After two or three quarters the log shows which depths and signals produce recovery on this site, which is the only reliable way to set next quarter's capacity.
