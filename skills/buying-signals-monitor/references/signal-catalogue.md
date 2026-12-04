# Signal catalogue, sources and guards

Read this when picking signals (step 1), capturing them (step 3) and qualifying them (step 4). Strengths and windows are starting points, not measured benchmarks: adjust them to what preceded your own won deals.

## Signals

| Signal | Strength | Window | Where to find it today | Why it can create a need |
|---|---|---|---|---|
| Hiring the role that buys or uses your product (for example a first head of content, a RevOps lead) | Strong | 60 days | Careers page, public job board | A new owner with a budget and a mandate, often choosing tools in the first months |
| First-of-its-kind role ("first", "founding", "build the team", "0 to 1") in your area | Strong | 60 days | Careers page, job board | A function starting from scratch |
| New leader in the buying team (VP, head, director) | Strong | 90 days | Newsroom, press, team page, Google search | New leaders often review tools and agencies |
| First-party activity: a new contact from the account's domain (signup, form, demo request) | Strong | 30 days | HubSpot sync (app only) or a CRM export | Someone at the account is already looking |
| Public tender or request for proposals in your category | Strong | Until the deadline | Google search, procurement portals | A defined purchase with a date |
| Stated tool change: "moving off", "replacing", a job post that names a tool you replace | Strong | 90 days | Job descriptions, blog, newsroom | A switch is already planned |
| Funding round | Medium | 90 days | Newsroom, press release, Google search | Budget for growth plans, often hiring first |
| Expansion: new country, region, language site or office in a market you serve | Medium | 120 days | Newsroom, regional site, job locations | New market work your product supports |
| Launch of a product line or segment that needs what you sell | Medium | 60 days | Changelog, blog, newsroom | New go-to-market work |
| Acquisition completed (they bought someone) | Medium | 120 days | Newsroom, Google search | Teams, sites and tools to combine |
| Job posts naming a complementary tool you integrate with | Medium | 90 days | Job descriptions | The stack your product fits into |
| Several open roles in the team you serve (three or more) | Medium | 60 days | Careers page | The team is growing |
| General headcount growth outside your area | Weak | 60 days | Careers page | Growth, little more |
| Awards, conference talks, events | Weak | 30 days | Newsroom, Google search | A talking point, not a need |
| Content about the problem you solve (their blog, podcast) | Weak | 60 days | Blog, Google search | Awareness of the problem |

## Negative signals (score apart)

| Signal | Window | Suggested change |
|---|---|---|
| Layoffs or restructuring | 120 days | Pause outbound; account owner checks in only if there is a relationship |
| Hiring freeze stated | 120 days | Pause; watch for roles reopening |
| Acquisition announced (they are being bought) | Until closed, then 90 days | Pause new outbound; find out which side decides |
| Your champion leaves | 60 days | Find the successor; follow the champion to their new company as a new account |
| Budget cuts announced | 120 days | Move to a lower-cost offer or wait |

## Public job-board feeds

Most companies post roles on their careers page first. When the page is built on one of these systems, the public feed lists every role with its description:

| System | Careers address looks like | Feed |
|---|---|---|
| Greenhouse | `boards.greenhouse.io/<board>` or `job-boards.greenhouse.io/<board>` | `https://boards-api.greenhouse.io/v1/boards/<board>/jobs?content=true` |
| Lever | `jobs.lever.co/<board>` | `https://api.lever.co/v0/postings/<board>?mode=json` |
| Ashby | `jobs.ashbyhq.com/<board>` | `https://api.ashbyhq.com/posting-api/job-board/<board>` |

Other systems (Workable, SmartRecruiters, Personio, Teamtailor) have public listing pages: read them as pages. A company with no careers page posts on job-board aggregators, which aren't in Slate yet: mark it "not checked".

## Search queries for news

Run two or three per account per run, and read the date on each result page:
- `"<company name>" funding OR raises OR "series"`
- `"<company name>" appoints OR hires OR joins OR "new chief"`
- `"<company name>" launches OR expands OR acquires OR opens`

Add the domain or the city to the query when the name is common.

## Guards, in order

1. **Right company.** The source names the account's domain, or the name with context that can't be another company. Homonyms go to "to check".
2. **Dated.** The event date (posted, published, effective) is on the page and inside the window. Undated goes to "to check".
3. **Explicit.** A line on the page states it; quote it. A reading between the lines isn't a signal.
4. **New.** Not in the last run's snapshot, not an evergreen role (open more than 90 days or reposted with a new date), not the same event from a second source.
5. **The account is the buyer.** A recruiting agency posting for an unnamed client, or the account posting a role for one of its own clients, goes to "to check".
6. **Not excluded.** Customers, open deals, competitors and partners leave the outbound list.

## Freshness and score

- Freshness: 1 in the first half of the window, 0.5 in the second half, 0 after.
- Signal points: strength (3, 2, 1) times freshness.
- Account score: the two highest signals added, so many weak signals can't outrank one strong one.
- Act now: 3 or more. Watch: 1.5 to 2.9.
- Example: a strong hiring signal posted 10 days ago (3 × 1 = 3) is "act now"; a funding round 70 days ago (2 × 0.5 = 1) alone is not on the list.
