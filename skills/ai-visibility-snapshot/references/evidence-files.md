# The three evidence files

Write for the person who owns the brand: strongest conclusion first, short paragraphs, tables where they help, retrieved URLs cited in the text. No raw tool output, no internal ids. Each file must make sense if it is the only one read.

## File 1: <Brand> brand dossier

```markdown
# <Brand> brand dossier
Researched <date> from <n> pages and <n> searches.

## What <Brand> sells
<2–3 sentences.> Label each claim: observed / company-claimed / third-party / inferred.

| Fact | Value | Label | Source URL |
| Sells | | | |
| Audience | | | |
| Pricing model | | | |
| Proof (customers, numbers) | | | |
| Category the site uses | | | |

## Competitor candidates
| Name | Domain | Why it's a candidate | Source |
Grouped as: business competitor (sells the same thing), alternative (buyers weigh it), adjacent.

## Contradictions and unknowns
<audience, product, proof or pricing that pages disagree on; what couldn't be found>
```

## File 2: <Brand> AI-search visibility scan

Sections, in order:

1. **What buyers hear today**: one paragraph. Named in x of y completed answers; who was named instead and how often; which engines couldn't be checked. Say it is a live probe, not a trend.
2. **The ten prompts**: one row per prompt: exact text, buyer job, named on which engines (with position), competitors named, the most-cited sources. Name one proposed tracking topic for the set.
3. **Where the answers come from**: by exact URL: times cited, prompt numbers, engines, and the page-read result (names the brand / doesn't / unread). Then the domain roll-up and whether the brand's own site is among the cited domains.
4. **What engines get wrong**: from the three branded prompts: the quoted statement, the engine, the correct fact with its source, and the owned page that should carry it. "None observed" when nothing was wrong.
5. **Search demand** (only if keyword data was pulled): keyword, volume, intent, source and date.
6. **What this means**: two to four observations, each tied to a prompt, a URL or a keyword above.
7. **Unknowns**: facts that could change the result, and every prompt with fewer than three completed answers.
8. **Evidence ledger**: per engine attempted / succeeded / failed / not triggered, the date, the country, and every URL cited.

## File 3: <Brand> opportunity brief

```markdown
# <Brand> opportunity brief
## Where you stand
<the facts that decide the ranking; the focus, user-confirmed or inferred; what was and wasn't probed>

## Opportunities at a glance
| # | Move | Type | Evidence (why now) | Confidence | Effort | First step |

## First 30 days for the top two or three
For each: target buyer and job, refresh or new page, the answer shape the engines use, proof needed, smallest useful release.

## More candidates
| Candidate | What was seen | Why it isn't a move yet |

## What would change the ranking
<missing facts; rejected alternatives and why>
```

## Evidence floors for a move

A candidate becomes a move only when it clears its floor. Otherwise it goes under "More candidates" with the exact reason ("only two completed answers", "page couldn't be read, absence unproven").

| Move type | Floor |
|---|---|
| Refresh an owned page that should win a prompt | The prompt has 3+ completed answers, the brand is absent from 2+, and an owned page already covers that buyer job. |
| Get onto a cited third-party page | The exact URL was cited 3+ times across 2+ prompts, and a completed read shows the brand is not on it. At most two URLs per domain. |
| Correct a wrong statement | A wrong or stale statement quoted from 1+ completed branded answer, plus the owned page that should state the truth. |
| Build a comparison page | 3+ competitors named on a comparison or alternatives prompt and no owned comparison page exists. |
| Create a page for an uncovered job | Competitors named in 2+ completed answers for a job no owned page covers. |
| Track an extra prompt | A buyer question the ten didn't cover, or a prompt where competitors appear in 2+ answers; never a near-duplicate of the ten. |

Limits: one move per target page or URL (merge evidence when two types land on the same target); at most four moves of one type; at most ten moves in total; never let the top five all be one type.

Confidence: high when the floor is cleared on 3+ engines, medium on 2, low on 1. Effort: low (copy change on an existing page), medium (new section or outreach), high (new page or program).
