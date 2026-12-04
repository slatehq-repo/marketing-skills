---
name: awards-and-speaking
description: "Finds the awards and speaking slots worth the effort and writes entries and talk proposals that get accepted: programs and calls for speakers checked on their own pages (deadline, fee, categories, eligibility, judging, past winners or accepted talks), pay-to-play and everyone-wins programs flagged, a dated calendar with owners and approvals, then award entries answered against the judging criteria with sourced, approved evidence, and talk proposals with a specific title, abstract, three takeaways, outline and speaker bio. Use when someone asks which awards to enter, to write an award entry or nomination, find speaking opportunities, submit to a call for papers or speakers, write a conference talk proposal or abstract, or plan the awards and events calendar."
license: MIT
compatibility: "Any AI agent with web search and fetch to find programs and check deadlines and fees on their own pages. Without web access it can still write entries and proposals from the details the user pastes."
metadata:
  title: "Awards and speaking"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, get_brand_context, create_artifact (Slate MCP); Web research, Brand Kit, Knowledge Base and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/awards-and-speaking"
  author: "Slate"
  version: "1.0.0"
---

# Awards and speaking

Two kinds of third-party credibility that work the same way: find the few programs and stages your buyers respect, check them properly, then write the submission the judges or the program committee are looking for. Discovery comes from live pages, never memory, because deadlines and fees change every cycle. Entries answer the published criteria in the judges' own words, with numbers that have a source and customer names that have written approval. Talk proposals sell what the audience will learn, not the product, because that is what committees reject first. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- Awards: "which awards should we enter?", "write our entry for <award>", "nominate our CEO for <list>", "awards calendar for next year", "is this award worth paying for?"
- Speaking: "find conferences we could speak at", "write a talk proposal for <event>", "CFP abstract", "speaker bio", "plan our speaking calendar".
- Not for choosing events to sponsor or attend: use `event-playbook` or `sponsorship-evaluator`.
- Not for podcast appearances: use `podcast-guest-pitching`.
- Not for analyst reports and review-site grids, which aren't entered like awards: use `analyst-relations`.

## What you need

Required:
- **What you can show**: customer outcomes with numbers (and whether the customer can be named), product milestones, growth, people achievements, culture or community work.
- **Speakers**: who can speak, on which topics, with first-hand experience, and any past talks (with video links).

Ask for, or assume and state:
- **Budget**: total for entry fees and event costs, and a cap per entry. If none is given, rank without a cutoff and say so.
- **Capacity**: how many entries and proposals the team can write well this cycle. Default: 4 to 6 awards and 6 to 10 proposals a year.
- **Markets and industries** where recognition matters.
- **Approvals**: who signs off customer names, numbers and quotes.

## Data and tools

- **In Slate:** Web research searches for programs and calls for speakers and reads each program's own pages to confirm dates, fees, categories and rules. Brand Kit gives positioning, products and audiences. Knowledge Base (app only) holds case studies, metrics and decks to draw evidence from. Calls (app only) find customers who described their results in their own words, so you know whom to ask for an approved quote.
- **With the Slate MCP server:** `web_research` with `action: "google_search"` and queries such as `"<industry>" awards entries deadline` or `"call for speakers" <topic> <region>`, then `action: "scrape"` on each program's entry or call page (`extract_mode: "json"` with a `prompt` such as "deadline with time zone, entry fee, categories, eligibility, judging criteria, judges, past winners link"); `get_brand_context`; `create_artifact` for the calendar and drafts.
- **Without Slate:** the agent's web search and fetch; the user supplies case studies and metrics.

## Procedure

1. **List what you can enter with.** Write 5 to 10 proof points with numbers, dates and naming status ("approved to name", "anonymised only", "ask"). Write each speaker's 2 to 4 topics as one-line claims they can back with experience. Awards and talks are matched to these, so do this first.
2. **Discover.** Awards: industry associations, trade publications' annual awards, regional and national business awards, people lists (executive, marketer, rising talent), workplace and culture awards. Speaking: conferences your buyers attend, association and user-group events, partner events and webinars, meetups. Search for where competitors and peers won or spoke in the last two years; their wins point to programs that fit. Log every query and program considered.
3. **Verify on the program's own page.** Record the deadline with time zone, entry fee and any extra required costs (gala seats, sponsorship), categories, eligibility (period the work must fall in, region, company size), judging (named judges, published criteria and weighting), past winners. For speaking: event dates and location, audience (roles, size), formats (talk length, panel, workshop), whether slots are reserved for sponsors, and whether speakers' travel is covered. Mark anything you couldn't confirm as unverified, with the date checked.
4. **Screen with fixed rules.** Drop: no published criteria and no named judges; no category that fits your proof; deadline too close to write well (under 10 working days). Flag as pay-to-play: winning requires buying tables, packages or sponsorship, or past winners are mostly sponsors. Flag as everyone-wins: dozens of winners per category or most entrants shortlisted. Label sponsored speaking slots as paid media, not earned.
5. **Score and fit to budget.** Buyer relevance 0 to 3 (do your buyers know and care about it?), credibility 0 to 3 (judging, history, independent coverage of winners), fit 0 to 2 (your best proof matches a category or track), cost and effort 0 to 2 (2 = free and short). Rank, keep a running total of costs, and put anything over budget in a separate list.
6. **Build the calendar.** For each kept program: category or track, the proof or talk to use, owner, approvals needed, internal draft date (10 working days before the deadline), and the submission link from the program's site.
7. **Write each award entry.** Use `references/entries-and-proposals.md`. Answer the questions in the order asked, mirroring the criteria's words. Open with a two-sentence summary a judge could read alone. Show the challenge, what you did differently, and the results with before-and-after numbers, period and source. Use 90 to 100% of the word limit. Name customers only with written approval; otherwise describe them ("a 40-clinic healthcare group"). Supporting quotes must be the person's own approved words.
8. **Write each talk proposal.** Specific title (a promise or a surprising claim, 10 words or fewer); abstract of 150 to 250 words (the audience's problem, the insight, what they'll learn, why to believe it); three takeaways starting with verbs; a timed outline; audience level; why this speaker; bio at 50 and 100 words; past talks with links. Fit the event's tracks and the kind of talks it accepted last year. No product demo unless the event asks for one.
9. **After the decision.** Win: use badges and wording only as the program's rules allow, and tell customers who contributed. Loss: ask for judges' feedback and reuse the material. Accepted talk: confirm, prepare, promote, record and repurpose; rejected: ask why and resubmit elsewhere.

## Output

```markdown
## Awards and speaking plan: <company>, <period>, built <date>
Budget: <total, per-entry cap>. Capacity: <n> entries, <n> proposals.

### Shortlist
| Rank | Program or event | Type | Category or track | Score | Cost | Running total | Deadline (TZ) | Proof or talk | Owner | Approvals | Link | Checked | Flags |

### Over budget or flagged
- <program>: <cost / pay-to-play / everyone-wins / unverified>

### Drafts
- Entry: <program, category>: <file or section>, <words> / <limit>
- Proposal: <event>: <title>
```

## Quality checks

- Every deadline, fee and category was read on the program's own page and has a date checked.
- Pay-to-play, everyone-wins and sponsored slots are flagged, never ranked as earned recognition.
- Every number in an entry has a period and source; nothing estimated.
- Every named customer, quote and employee has written approval recorded.
- Entries answer every question asked, within the word limit.
- Proposals have a specific title, three takeaways and no product pitch.
- Total costs stay within budget.

## Common mistakes

- **Entering everything.** Ten rushed entries lose to three good ones, and each costs fees and customer goodwill.
- **Ignoring the criteria.** Judges score against a rubric; an entry that tells the company story instead of answering it loses points it could have had.
- **Claims without numbers.** "Transformed their marketing" scores lower than a before-and-after figure with its period and source, such as "cost per lead down from $<x> to $<y> in six months (CRM data)".
- **Naming customers without asking.** It damages the relationship and can disqualify the entry.
- **Vendor pitches as talks.** Committees reject them, and audiences remember them for the wrong reason.
- **Missing the window.** Calls for speakers often close three to six months before the event; build the calendar a year ahead.

## Related skills

- `case-study-writer`: turn a customer result into the evidence an entry needs.
- `thought-leadership-angles`: points of view that make talk proposals stand out.
- `event-playbook`: plan the events you attend or sponsor.
- `podcast-guest-pitching`: the audio version of speaking.
- `analyst-relations`: analyst reports and review-site grids.
- `press-release`: announce a win.
