---
name: journalist-pitch
description: "Writes a short pitch, under 150 words, for one named journalist, built on what that writer has published in the last 90 days: reads their recent articles and stated preferences, finds the follow-up or gap your story fills, picks the right ask (exclusive, embargo, interview, data, expert comment or contributed article), writes a subject line that reads like their next headline, and plans one follow-up that adds something new. Use when someone asks to pitch a journalist, write a media pitch, email a reporter, offer an exclusive, pitch a story to a publication, answer a reporter's source request or follow up on a pitch."
license: MIT
compatibility: "Any AI agent with web search and fetch to read the journalist's recent articles. Without web access, paste the articles; the pitch is only as good as that reading."
metadata:
  title: "Journalist pitch"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, get_brand_context (Slate MCP); Web research, Brand Kit and Calls in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/journalist-pitch"
  author: "Slate"
  version: "1.0.0"
---

# Journalist pitch

Writes one pitch for one person. It starts by reading what the journalist has actually published lately, finds the specific article your story extends, and offers something they can use this week: news under embargo, data nobody else has, a customer willing to talk, or a quotable expert on a story they're already covering. The email stays under 150 words, makes one clear ask, and only offers what is ready. A generic attempt pitches the company; this pitches the reader's story and gives the writer a reason to reply. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Pitch this to <journalist>", "write a media pitch", "email this reporter", "offer TechCrunch an exclusive", "pitch our data study to trade press", "a reporter asked for sources on <topic>", "follow up on my pitch".
- Any proactive pitch: a launch, funding, data, a customer story, an op-ed idea, a comment on breaking news.
- Not for finding who to pitch: use `media-list-builder` first, then one pitch per person here.
- Not for the release itself: use `press-release`.
- Not for podcast hosts: use `podcast-guest-pitching`.
- Not for deciding whether to react to a news story at all: use `newsjacking-planner`.

## What you need

Required:
- **The story** in one or two sentences, and what is new about it.
- **The journalist**: name and outlet (or an author page URL). One person per pitch.
- **What you can offer**, and confirmation it's ready: the spokesperson's availability, the data or study, a customer who has agreed to talk, assets.

Ask for, or assume and state:
- **Timing**: embargo or launch date with time zone; whether this is reactive (hours matter) or planned (weeks).
- **Exclusivity**: whether this outlet is being offered first or alone.
- **Sender**: who signs, with title and phone. Pitches from the founder or a named person beat a generic press address.
- **Past contact** with this journalist, if any.

## Data and tools

- **In Slate:** Web research reads the journalist's author page and recent articles and searches for what they've covered on the topic. Brand Kit gives the description, products and the audience's pains, so the "why readers care" line matches how you sell; proof points come from the user. Calls (app only) finds customers who described the outcome in their own words, so you can ask the right customer to go on record.
- **With the Slate MCP server:** `web_research` with `action: "scrape"` and the author page URL (`extract_mode: "json"` with a `prompt` such as "list each article with headline, date and link") and then each relevant article in `markdown`; `action: "google_search"` with the journalist's name plus the topic to catch pieces the author page doesn't list; `get_brand_context` for positioning.
- **Without Slate:** the agent's web search and fetch, or the user pastes the last five articles. Without them, say the pitch can't be tailored and stop.

## Procedure

1. **State the story and test it.** One sentence: what is new, and why this outlet's readers would care. There must be a hook: news with a date, a number nobody else has, a conflict or change in the market, a human story, or a fresh view on something already in the news. If there's no hook, stop and suggest `digital-pr-data-story` or `newsjacking-planner`.
2. **Read the journalist.** Collect their last 5 to 10 articles from the past 90 days: headline, date, link, format (news, feature, analysis, roundup, newsletter), who they quote (founders, analysts, customers, data). Check their bio, social profile and the outlet's contact or tips page for stated preferences ("no pitches by email", "DM me", "no embargoes"). Write a four-line profile. Stop and pick someone else if they haven't covered the topic in six months, have left the outlet, or ask not to be pitched.
3. **Find the connection.** Pick one specific article and say how your story extends it: a follow-up, a number that answers a question they raised, a counterexample, the customer they couldn't find, a local angle. Never open with praise that could fit any writer.
4. **Choose one ask.** Use the decision rules below. Write the terms exactly: embargo day, time and time zone; what "exclusive" covers (first, only, or first in a region or format).
5. **Write the subject line.** Under 60 characters, specific enough to predict the headline. Useful prefixes: `Exclusive:`, `Data:`, `For your <beat> coverage:`, `Re: <their headline>`. Never `Press release:` or `Story idea`.
6. **Write the body, under 150 words.** Line one: why you're writing to them, naming their article. Two or three sentences: the story and why their readers care. One line of proof: a number with its source, a customer who will talk, a link to data. The ask, with two time options or the embargo terms. Signature: name, title, phone. No attachments; at most one link (fact sheet, study or press kit). Paste the essentials, never only "see attached".
7. **Run the usefulness test.** Could they write a short news item from this email alone? Is every offer real and ready today (customer agreed, data shareable, spokesperson free)? Cut any word that sells instead of informs.
8. **Plan one follow-up.** Three to five business days later for planned stories, same day for breaking news, and only with something new: a fresh data point, a customer now available, a development in the story. Then stop. Never "just bumping this".
9. **Log it.** Journalist, outlet, date, subject, ask, terms, response. A decline with a reason ("not my beat") updates the media list.

## Decision rules

| Situation | Ask | Notes |
|---|---|---|
| Big news, one outlet clearly best | Exclusive | Offer to one journalist at a time; give a reply deadline (48 hours); if they pass, move on |
| Real news, several fitting outlets | Embargo | Ask "can I share under embargo until <time, TZ>?" and wait for yes before sending details |
| Data or research | Data first look | Offer the full dataset and method, not only the headline number |
| Story already running in the news | Expert comment | Two quotable sentences in the email, plus availability within hours |
| A strong opinion, no news | Contributed article | Pitch the thesis and three points; check the outlet accepts contributed pieces |
| A customer with a sharp result | Customer interview | Only after the customer has agreed to talk on the record |

Answering a reporter's source request (from a source-request service or social post): answer their exact question in the first line, give two or three quotable sentences, one credential line, and contact details. Under 200 words, within hours of the request.

## Output

```markdown
## Pitch: <journalist>, <outlet>
Profile: <beat> · last relevant article: <headline, date, link> · prefers: <format, channel, any stated rules>
Ask: <exclusive / embargo until … / interview / data / comment / contributed article>

Subject: <under 60 characters>
Alt subjects: <two options>

<Body, under 150 words>

Word count: <n>. Offers confirmed ready: <yes, with what>.

Follow-up (send <date> only if <new information>):
<2–4 sentences>

Log row: date · journalist · outlet · subject · ask · terms · status
```

Worked examples for each kind of ask are in `references/pitch-examples.md`.

## Quality checks

- The journalist covered this topic in the last 90 days, and the pitch names that article.
- Under 150 words; the subject line is under 60 characters and specific.
- One ask, with exact terms (time zone included for embargoes).
- Every number has a source the journalist can check.
- Everything offered is ready: no customer, data or spokesperson promised "subject to approval".
- No hype words, no attachments, at most one link, a phone number in the signature.
- The follow-up adds new information or isn't sent.

## Common mistakes

- **Pitching the company, not the story.** "We launched X" is an announcement. "Clinics lose a day a week to rota spreadsheets; here's data from 12 of them" is a story.
- **Fake familiarity.** "Loved your recent piece" with no specifics reads as a mail merge. Name the article and the point you're building on.
- **Spray and pray.** The same email to 200 reporters gets ignored, and burns the next pitch to those writers.
- **Offering what you don't have.** A customer who later declines or data that isn't ready costs the relationship, not just the story.
- **Breaking embargo etiquette.** Sending embargoed details before the journalist agrees to the embargo means there is no embargo.
- **Chasing without news.** "Did you see my email?" follow-ups get filtered. Add something or let it go.

## Related skills

- `media-list-builder`: who to pitch, ranked, with the article to reference for each.
- `press-release`: the reference copy to link once the journalist is interested.
- `digital-pr-data-story`: create data worth pitching when there's no news.
- `newsjacking-planner`: decide whether and how to comment on breaking news.
- `podcast-guest-pitching`: the same discipline for podcast hosts.
- `pr-monitoring`: see whether the pitch turned into coverage.
