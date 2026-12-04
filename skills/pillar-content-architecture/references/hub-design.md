# Hub design: roles, anatomy, links and failure patterns

## Pillar, cluster or standalone

- **Pillar**: a broad page anchoring a topic, usually 2,500–5,000 words. Every cluster piece links to it; it links to each cluster piece inside the relevant section.
- **Cluster piece**: covers one facet in depth, usually 800–2,000 words. Links up to the pillar; links sideways only where the reader needs it.
- **Standalone by design**: release notes, customer stories, campaign pages. Fine without a hub.
- **Accidental orphan**: a topical post nothing links to. Most blogs are mostly these.

Decision path for a new piece:
1. Does the topic have 8–15 distinct facets that could each be a piece? If yes, it is a pillar candidate; go on. If no, go to 4.
2. Does the top 10 reward comprehensive coverage (long guides from strong domains)? If no, a cluster piece is probably enough.
3. Will someone maintain it for three years or more (annual refresh, new clusters, a named owner)? If no, don't start a pillar.
4. Does an existing pillar cover the broader topic? If yes, ship the piece as a cluster with its links to that pillar.
5. Is the piece meant to stand alone (release note, story, campaign)? If yes, fine. If no, it will be an orphan: build or choose the pillar first, or rescope.

Hard cases: a 1,800-word piece on a facet that could stand alone ships as a cluster piece (the links are cheap and compound). A 3,500-word piece with only six facets is a long cluster piece under a broader pillar. Five existing posts on one topic: build the pillar and add links to turn the posts into clusters.

## Cluster piece anatomy

- Opens on one question; links to the pillar within the first 200 words ("This guide covers kill switches in depth; for rollout strategy as a whole, see our feature flag rollout guide").
- 4–6 H2 sections, each starting with a short direct answer. Stays in its facet; note tangents as future cluster candidates.
- Closes with a link back to the pillar or on to the next piece a reader at this point needs.
- Over about 2,500 words it is becoming a pillar: split or promote it. Under about 800 words it is usually too thin to rank: deepen, merge or demote it to a section.

## Link rules

**Pillar to cluster (top-down).** One contextual link per cluster piece, placed in the section that maps to it, after the section's short answer and before the detail. Two only if the piece maps to two sections. No "related reading" dumps in the footer.

**Cluster to pillar (bottom-up).** At least two links: one in the first 200 words, one in the closing. Early links set the context for readers and crawlers; the closing link catches readers who want the wider view.

**Sideways (cluster to cluster).** 0–3 per piece, only where the reader would use it. A piece at the centre of the topic may justify up to 5. Everyone linking to everyone dilutes the signal.

**Anchors.** Descriptive and varied: rotate the primary keyword, secondary terms and natural phrases; use the brand or product name sometimes. Never "click here", "read more" or "this article". If 5 or more links to one page share the exact same anchor, vary 2–3 of them.

**Density.** More than about 6 internal links per 1,000 words reads as over-linked; keep the 4–6 most useful.

**Inventory.** The cluster map's link columns are the inventory: source, target, anchor, position (intro, body, closing), direction. It makes the audit mechanical.

## Quarterly link audit (1–3 hours per hub)

1. Broken links between hub pages (usually a renamed URL without a redirect).
2. Every cluster piece links to the pillar in its intro and closing.
3. The pillar links to every cluster piece, including the newest.
4. Anchor repetition (5+ identical anchors to one page).
5. Dead anchors ("click here") that crept in.
6. Pieces linking to 5+ siblings: trim to the 2–3 most useful.
7. Cluster pieces that only the pillar links to: add 1–2 sibling links.
8. References to statistics, products or pages that no longer exist.

## Failure patterns and fixes

- **"Eighty posts, no rankings."** Orphans with no hub. Group posts by topic, pick or build a pillar per group, add the links. Expect four to six hubs, some standalones by design, and the rest pruned with redirects.
- **"Our 8,000-word pillar doesn't rank."** No cluster behind it. Plan 10–12 pieces, ship 3–5 within eight weeks, add each link to the pillar as they go.
- **"We launched the pillar and never built the cluster."** Commit to the remaining waves or fold the hub back into fewer pages.
- **"Two cluster pieces target the same keyword."** Merge: keep the stronger URL (rank, links, age), fold in unique content, redirect the other, update the links.
- **"Twelve sections of what-is-X."** Rewrite the outline against the angle list: definition, how-to, comparison, examples, mistakes, costs, alternatives.
- **"The pillar ranks but AI answers never cite it."** Add the 150–250 word summary at the top, an answer paragraph under each H2, an FAQ from real questions, and specific numbers with named sources.
- **"We rank but competitors get cited."** The hub repeats consensus. Add at least one specific, defensible position per piece, backed by evidence.
- **"Nobody owns the hub any more."** Name a new owner, re-check the results pages, update statistics, prune dead sections, repair links, set the annual refresh.
- **"Twenty-five clusters and it's chaos."** Prune to 12–15: retire pieces outside the top 30 after 12 months and a refresh, with no remaining demand, duplicating another piece, or about something that no longer exists. Redirect to the closest piece or the pillar, never to the homepage.
- **"Traffic but no conversions."** Give every cluster piece a next step beyond another article (trial, demo, template, subscription). Conversion paths are separate work; name the gap.

## Annual pillar refresh

Re-read the current top 10; verify every number and replace stale ones; add sections for facets that emerged (a section that grows past about 700 words becomes a new cluster piece); prune sections that no longer matter; add links to pieces published since; rewrite the summary; change the "updated" date only for real changes.

Refresh a cluster piece between cycles when its main keyword drops 5 or more positions within 30 days, a new sub-topic appears in its facet, its links break, AI citations of it fall month over month, or customer-facing teams report a question it doesn't answer. Cap a hub at about 20 cluster pieces; facets with little demand and no commercial signal become sections of existing pieces.
