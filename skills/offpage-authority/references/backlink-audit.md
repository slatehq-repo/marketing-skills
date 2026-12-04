# Backlink audit method

A profile is only as healthy as its weakest dimension. Judge each one against competitors, not against an absolute number.

## The five dimensions

| Dimension | What to look at | Healthy | Flag |
|---|---|---|---|
| Referring-domain quality | Who links: topic match, country, whether the linking site has organic traffic of its own, authority spread | A long tail of relevant, established sites across authority levels | Most links from sites with no traffic, off-topic sites or the wrong country |
| Link velocity | New and lost referring domains per month across the window | Steady growth, losses below gains | A month with more than three times the median new domains (paid campaign or attack); sustained losses above 5% a month (dying sites, removed content, broken redirects) |
| Anchor mix | Branded, bare URL, generic ("this guide"), partial-match, exact-match, image | Branded and bare URL make up most anchors; exact-match is a small minority | Exact-match commercial anchors concentrated on one page, or above about 10% of anchors with no brand-keyword overlap to explain it |
| Link types | Followed vs nofollow, sponsored or UGC tags, in-content vs footer or sidebar, editorial vs directory or comment | Editorial, in-content links from relevant pages dominate | One domain supplying more than 10% of all backlinks (sitewide link); a profile built mostly of directories, profiles and comments |
| Competitive gap | Domains linking to two or more competitors and not you; competitors' most-linked pages | The gap shrinks quarter on quarter | A widening gap, or competitors earning links with a format you don't have |

Read velocity with the calendar: a spike in the month of a launch, a data study or press coverage is expected. A spike nobody can explain is the one to investigate.

## The disavow bar

Recommend a disavow only when at least one of these is true:
1. Search Console shows a manual action for unnatural links.
2. The site bought followed links or ran a link scheme and is cleaning it up.
3. There is clear evidence of a negative-SEO attack (a sudden flood of spam links) and rankings fell at the same time.
4. Due diligence on an acquisition finds a toxic history.

Outside these cases, leave links alone and say so. Search engines discount most low-quality links without help; disavowing links that were helping costs rankings.

## Toxic signals

One signal is a reason to look closer; several together are a reason to act.

| Level | Strong signals | Weaker signals |
|---|---|---|
| Site | Part of a known link network; exists only to host links; auto-generated or spun content; deindexed; parked or for sale | No organic traffic; unrelated language or country; mass-registered domain patterns |
| Page | Hacked page or malware; hidden links | A links page with hundreds of unrelated outbound links; a page not reachable from the site's navigation |
| Link | Exact-match commercial anchor that reads unnaturally in context; paid without a sponsored tag | One footer link among hundreds; sitewide placement |

## Triage at scale

For profiles with thousands of referring domains, sort in three passes:
1. **Keep without review:** relevant sites with real authority, news, education and government sites, linking pages that get organic traffic.
2. **Flag:** no authority and no traffic, spam-pattern domains, known network footprints, sites linking out to thousands of unrelated properties.
3. **Review by hand:** everything in between, using the signal table.

A typical healthy profile ends up with most domains kept, a small share for review and only a few flagged. If flagged domains exceed about a fifth of the profile, the site has a structural problem that a disavow file alone won't fix: the link-building practice behind it has to stop.

## Before and after a disavow

- **Ask for removal first** for links you can trace to a person (a past vendor, a partner): one polite request, a follow-up after 14 days, then disavow after 30 days without a reply. Keep a log; a reconsideration request after a manual action needs evidence of cleanup effort.
- **Domain-level entries** (`domain:example.com`) by default; a URL-level entry only for one bad page on an otherwise good site. URL entries break when the linking page moves.
- **Annotate every entry** with a `#` comment saying why it is there.
- **Submit in Search Console**, then wait 4–8 weeks before judging the effect. Don't resubmit weekly. Removing a line and resubmitting reverses it.

## Reclamation

Recovered links are the cheapest links available. Classify each lost or broken link by cause:

| Cause | Recoverable? | Fix |
|---|---|---|
| Your page was removed or moved and now returns 404 | Yes | 301 redirect to the closest live page; no outreach needed |
| Redirect chain or loop after a migration | Yes | Point the old URL straight to the final page |
| The linking page still exists but the link was edited out | Sometimes | One short note if the link was editorial and still useful to their readers |
| The linking page or site is gone | No | Drop it |
| The link now points to an outdated page of yours | Yes | Ask for the updated URL, or redirect |

Rerun reclamation after every site migration or URL change: migrations lose more links than most outreach campaigns win.

## Common audit errors

- Treating one backlink index as complete. Every index misses links; check Search Console's Links report before consequential moves.
- Auditing once. Profiles drift; review active sites quarterly.
- Judging a profile without a competitor benchmark.
- Reading "nofollow" as worthless. Nofollow links from cited, high-traffic pages still send visitors and feed AI answers.
