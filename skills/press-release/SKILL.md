---
name: press-release
description: "Writes a press release a reporter can actually use: first tests whether the news is news, then drafts an AP-style release with a factual headline, dateline, a lead that stands on its own, proof, one or two quotes that say something, availability, boilerplate and media contact, plus a fact sheet with a source for every number and a distribution and timing note. Quotes are drafted for the named person to approve, never presented as said. Use when someone asks for a press release, a news release, a launch, funding, partnership, acquisition or executive hire announcement, wire copy, an embargoed release or a release for the newsroom page."
license: MIT
compatibility: "Any AI agent. Web search and fetch help to check facts against the company's own pages and earlier coverage; nothing else is needed."
metadata:
  title: "Press release"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Web research, Knowledge Base and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/press-release"
  author: "Slate"
  version: "1.0.0"
---

# Press release

Writes a release as a reference document for journalists: the facts of one event, in the order a reporter needs them, in AP style, short enough to read in two minutes. Before drafting it checks that there is a dated event and a reason anyone outside the company would care, and says so plainly when the answer is a blog post instead. Every number goes into a fact sheet with its source, and every quote is marked as a draft until the named person approves it word for word. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write a press release for …", "announce our funding round", "launch announcement", "partnership release", "we hired a new CMO", "news release for the wire", "embargoed release", "release for our newsroom page".
- Launches and major versions, funding, acquisitions, named partnerships, senior hires, original research, awards won, a customer milestone with a named customer, events.
- Not for getting a journalist to write about it: use `journalist-pitch`. The release travels with the pitch, never instead of it.
- Not for choosing who receives it: use `media-list-builder`.
- Not for the whole launch (blog, email, social, in-app): use `feature-announcement-kit` or `launch-plan`.
- Not for a statement during an incident: use `crisis-comms-plan`.

## What you need

Required:
- **The news**: what happened or will happen, and the date and time it becomes public.
- **The facts**: numbers with their source, names, prices, availability, regions, links.
- **Who is quoted**: name and title of one or two people (an executive, and optionally a customer, partner or investor), and whether each has agreed to be quoted.

Ask for, or assume and state:
- **Embargo**: lift date, time and time zone. Default: for immediate release.
- **Dateline city**: where the company is based or where the event happens.
- **Audience**: trade press in the buyer's industry (default), business press, local press, or investors.
- **Boilerplate**: the standard "About" paragraph. If none exists, draft one from the Brand Kit or homepage and mark it for approval.
- **Media contact**: a named person with an email and phone who answers the same day.
- **Third-party approvals**: every named customer, partner or investor approves the text and usually supplies its own quote and boilerplate.

## Data and tools

- **In Slate:** Brand Kit gives the description, products, audience, competitors and voice for the boilerplate and the "why it matters" line. Web research checks each fact against your own pages and finds what has already been published about the company. Knowledge Base (app only) holds decks, research and past releases, so numbers and the boilerplate match what was said before. Artifacts keep the approved release as the canonical copy.
- **With the Slate MCP server:** `get_brand_context` for positioning; `web_research` with `action: "scrape"` to read the product, pricing or study page the release links to, and `action: "google_search"` with the company or product name to see earlier coverage and similar announcements; `create_artifact` to save the draft and, later, the approved version.
- **Without Slate:** ask for the positioning document or homepage copy and the last release, and use the agent's web search and fetch for the fact checks.

## Procedure

1. **Test the news.** Write one sentence: what changed, for whom, since when. It is release-worthy when there is a dated event plus at least one of: a named customer, partner or investor; a number a reader can't get elsewhere; a price or availability change that affects buyers; a senior person joining; a verifiable first. A minor feature, an "improvement" or news only current users care about is a changelog entry or blog post. If it fails, say so and offer that outline instead.
2. **Pick the reader and the angle.** Name the one fact that matters to the audience's readers, not to the company. Search recent coverage of similar announcements in the category; if three competitors announced the same thing this quarter, lead with what differs (a number, a customer, a price).
3. **Build the fact sheet.** List every claim with its source (internal data with the date pulled, a public page, a signed agreement). Mark anything unverified `[confirm]`. "First", "only", "leading" and "largest" need written evidence next to them or they go.
4. **Headline and subhead.** Headline: company name, a present-tense verb and what happened, 8 to 14 words, no hype words. Optional subhead: the single most useful number or fact.
5. **Dateline and lead.** Dateline in AP style: city in capitals, the AP state abbreviation unless the city stands alone (NEW YORK, SAN FRANCISCO, LONDON), then the date (`Dec. 3, 2026`; March to July spelled out). Lead: who, what, when and why it matters, 25 to 40 words. If an editor cut everything after it, the story should survive.
6. **Body, in order of importance.** Paragraph two: what it is and who it's for, in plain words. Paragraph three: proof (a customer result, data, the problem measured, each with a source). Executive quote: a reason, an opinion or what happens next, two or three sentences. Optional customer or partner quote: their outcome in their words, taken from something they said or wrote and approved. Then availability: price, date, regions, link.
7. **Style pass.** Apply the AP rules in `references/release-format-and-examples.md`: numbers, titles, months, percentages, "said", no trademark symbols, third person outside quotes, no exclamation marks.
8. **Boilerplate, contact, end mark.** Boilerplate of 50 to 80 words, identical in every release: what the company does, for whom, one proof point that is already public, website. Media contact block. End with `###`.
9. **Length and links.** 400 to 600 words. Two or three links at most, to your own site, with the brand name or the URL as anchor text; links in syndicated releases earn no ranking credit and keyword anchors in them count as link spam under Google's policies.
10. **Distribution and timing.** Publish on your newsroom page first. Then choose: newsroom only (a dated record), a low-cost wire (syndicated copies and branded search results), or a major wire (public-company or material news, with legal review). Journalists get a pitch, under embargo when there is one; the release crosses when the embargo lifts. Send Tuesday to Thursday, morning in the main market's time zone, a few minutes off the hour.
11. **Approval route.** Quoted people approve their quotes word for word; named partners and customers approve the full text; legal reviews funding, financial figures, regulated claims and anything at a public company.

## Output

The release, the fact sheet and the plan, in one document.

```markdown
## Press release: <event>. Draft v<n>, <date>
Status: draft for approval. Approvers: <name, what they approve>.
Release-worthy because: <one line>. Embargo: <none / date, time, time zone>.

FOR IMMEDIATE RELEASE   (or: EMBARGOED UNTIL <Mon. D, YYYY, time, TZ>)

<Headline>
<Subhead>

<CITY, State> — <Mon. D, YYYY> — <Lead, 25–40 words>

<Detail paragraph>
<Proof paragraph>

"<Quote>," said <Name>, <title> of <Company>.   [draft for approval by <Name>]

<Availability: price, date, regions, link>

About <Company>
<Boilerplate, 50–80 words>

Media contact
<Name> · <email> · <phone>

###

### Fact sheet
| Claim in the release | Source | Date | Verified / confirm |

### Distribution and timing
Newsroom URL: <…>. Wire: <none / which tier, why>. Send: <day, time, TZ>.
Pitches: <who gets it before lift, under what terms>.
```

## Quality checks

- The headline names the company and the event; facts, not adjectives, carry it.
- The lead works alone and is under 40 words.
- Every number and superlative is in the fact sheet with a source and date; nothing is estimated.
- No quote is presented as said until the person approved it; each drafted quote is marked.
- Every named third party is on the approval list.
- AP style holds: dateline, month abbreviations, numerals, lowercase titles after names, "said".
- 400 to 600 words, third person outside quotes, no exclamation marks, no trademark symbols.
- The media contact is a real person who will answer that day; the embargo time has a time zone.

## Common mistakes

- **A release for non-news.** A small feature dressed up as an announcement trains reporters to ignore you. Put it in the changelog.
- **Quotes that say nothing.** "We are thrilled to announce" is skipped by every editor. Give a reason, a view on the market or what comes next.
- **Invented quotes.** Never attribute words to a customer, partner or executive who didn't say or approve them. Draft for approval, or quote something they already wrote, with permission.
- **History before news.** Founding story in paragraph one; the event in paragraph four. Lead with the event.
- **Unprovable claims.** "Leading", "first" and "only" without evidence invite corrections and, in regulated markets, complaints.
- **Treating the wire as coverage.** A syndicated copy on a news site's release section isn't an article by that outlet. Don't use its logo in an "as featured in" strip.

## Related skills

- `journalist-pitch`: the short email that gets a reporter to cover the news; send it with or before the release.
- `media-list-builder`: who should get the pitch and the release.
- `feature-announcement-kit`: blog, email, social and in-app copy for the same launch.
- `launch-plan`: dates, owners and assets for the whole launch.
- `crisis-comms-plan`: statements when something has gone wrong.
- `brand-facts-page`: the canonical facts page the boilerplate and fact sheet should match.
