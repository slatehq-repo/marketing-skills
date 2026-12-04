---
name: newsletter-writer
description: "Writes one newsletter issue with a single clear point: picks the format, gathers and checks every link (fetched, dated, primary source), writes three subject lines, the preview text, an opening worth reading, the sections and one call to action in the brand's voice, then logs what was used so the next issue doesn't repeat itself. Use when someone asks to write this week's newsletter, a monthly customer update, a roundup or curated-links email, a founder letter, an editor's note, or to turn recent posts, product news and industry news into an issue."
license: MIT
compatibility: "Any AI agent. Web search and fetch are needed to source and check links; past issues and click data from the email platform improve it."
metadata:
  title: "Newsletter writer"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_pages, query_artifacts, create_artifact (Slate MCP); Brand Kit, Web research, Pages and site analytics, Knowledge Base and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/newsletter-writer"
  author: "Slate"
  version: "1.0.0"
---

# Newsletter writer

Writes the issue a subscriber would notice was missing: one point the whole issue serves, links someone actually opened and dated, a take on each item instead of a restated headline, and a single ask. It reads the last few issues first so subject lines, openings and links don't repeat, judges past performance by clicks and replies rather than opens, and never includes a page it couldn't fetch. Generic prompts produce a list of links with summaries any feed reader could give you. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write this week's newsletter", "draft the monthly customer update", "roundup of what we published", "curated links issue on <topic>", "founder letter for the list", "turn these three posts and the launch into an issue".
- A recurring send (weekly, fortnightly, monthly) for prospects, customers or a community.
- Not for growing the list (referrals, swaps, lead magnets): use `newsletter-growth-plan`.
- Not for automated sequences (welcome, nurture, onboarding): use `email-sequence` or `onboarding-emails`.
- Not for turning one article into many channel posts: use `content-repurposing`.
- Not for a product release announcement on its own: use `feature-announcement-kit`.

## What you need

Required:
- **The newsletter's promise**: who it's for and what they get each issue, in one sentence. If it's a first issue, agree this before writing.
- **This issue's material or topic**: posts, launches, customer stories, news, a theme. If nothing is given, gather it (step 3).

Ask for, or assume and state:
- **The last 3 issues** (or their subject lines, openings and links). Without them, say repeats can't be checked.
- **Format**: roundup, single-topic essay, customer or product update, news briefing, or hybrid (see `references/issue-formats.md`). Default: the format of past issues; for a first issue, hybrid.
- **Sender**: a named person. Default: the founder or the content lead, never "The Team".
- **The one action** this issue asks for (read the flagship piece, reply, book a demo, register for an event). Default: click the flagship link.
- **Past performance**: click data per link and replies from the email platform, if available.
- **Length**: default 300–600 words for a roundup or update, 800–1,500 for an essay.
- **Link tagging**: the team's UTM convention for links to its own site.

## Data and tools

- **In Slate:** Brand Kit gives the voice, audience and CTA. Web research reads every linked page, searches Google for this period's news on the topic, and lists a sitemap so you can see what the site published since the last issue. Pages and site analytics shows GA4 traffic per page and traffic by channel, so you can see how much the email channel brings and how the pages past issues linked to did in the days after each send. Knowledge Base and Artifacts hold past issues and notes the team saved.
- **With the Slate MCP server:** `get_brand_context` for voice, audience and CTA; `web_research` with `action: "sitemap"`, `sitemap_url` and `include_string` (for example `/blog/`) to list recent posts; `action: "scrape"` to read each candidate link and confirm its date; `action: "google_search"` with a `query` for news on the issue's topic; `query_pages` for traffic to pages past issues linked to; `query_artifacts` with `view: "repository"` and `q` to find past issues saved as artifacts; `create_artifact` to save this issue.
- **Without Slate:** the agent's web search and fetch (it can also read an RSS or Atom feed URL directly); past issues and per-link click data exported from the email platform and pasted.

## Procedure

1. **Read the last three issues.** Note their subject lines, opening moves, formats and links. If a format document exists (promise, sections, length, CTA type), follow it; otherwise write one now in five lines and reuse it.
2. **Decide the point.** Write one sentence: "This issue is about <idea> because <why this reader cares now>." Everything included should serve it or be clearly secondary. If the material has no common thread, lead with the strongest item and make that the point.
3. **Gather candidates.** Own content published since the last issue, product changes, a customer story, events, and outside items: news, research, tools, discussions. For each, record the URL you fetched, its publish date, whether it is a primary source or a write-up of one, one line on why it matters to this reader, and whether every other newsletter in the niche will carry it.
4. **Select ruthlessly.**
   - Only pages you fetched, with a date inside the issue's window (or clearly marked as older and still relevant).
   - Link the primary source (the study, the announcement, the changelog), not the article summarising it.
   - Apply the forward test: would a reader send this link to a colleague? Cut items that are merely fine, even if the issue gets shorter.
   - An item everyone else covers earns its place only with a take nobody else will have.
   - Keep own-content links to half or fewer in an editorial newsletter, so it doesn't read as a promotion; a product update is the exception.
   - Respect the format's item count.
5. **Write the body.** Open with the most interesting true thing in the issue, in the first two sentences: a number, an observation, a decision, a question the reader already has. No "Welcome to this week's issue". Each item: a bold lead line, 2–4 sentences with the take (what it means for the reader, what to do with it), and a link on descriptive words. Write as the sender, first person, in the brand's voice.
6. **Place one call to action.** Make it the flagship link or one clear ask, near the top and once at the end. Mention other actions only in passing.
7. **Write the subject line and preview text.** Three subject lines, each using a different approach (the specific finding, the question the reader has, a clear claim the issue backs up), roughly 30–50 characters so they fit on phones. None repeats the structure and topic of a recent subject. The preview text adds to the subject instead of repeating it. The first lines of the body must deliver what the subject promised.
8. **Edit.** Cut 10–20%, mostly from the middle of items. Paragraphs of 1–3 sentences, a heading or break every 150–250 words, bold only the one phrase per section that matters. Check it reads as a plain-text email too.
9. **Check before handover.** Every link opens without a login and returns the right page; own-site links carry the team's UTM tags; dates and names are correct; no claim beyond what the source says; images have alt text and nothing essential sits only in an image.
10. **Log the issue.** Save the subject lines, the point, the links and the opening move, so the next issue can avoid repeating them. After the send, judge it by clicks per link and replies; open rates are inflated by privacy features in mail apps and don't show what readers wanted.

## Output

```markdown
## Issue <number or date>: <working title>
Point: <one sentence>. Format: <…>. Sender: <name>. Ask: <the one action>.

Subject options:
1. <…> (<n> chars): <approach>
2. <…>
3. <…>
Preview text: <…>

---
<Full issue body: opening, sections, CTA, sign-off>
---

### Sources
| Item | URL (fetched <date>) | Published | Primary source? |

### Send notes
- Test subject lines on clicks, not opens.
- Links to own site tagged: <utm convention>.
- Not checked / to confirm: <…>
```

## Quality checks

- The issue has one point, stated in the notes and visible in the opening.
- Every link was fetched for this issue, carries a date and goes to the primary source where one exists.
- No item is a restated headline: each has a take for this reader.
- One call to action; other asks are passing mentions at most.
- Subject lines don't repeat the structure and topic of the last three issues; the body delivers what the subject promises.
- Voice matches the Brand Kit or past issues; the sender is a person.
- Nothing in the issue is made up: no invented stats, quotes or "readers told us" without the replies to show it.

## Common mistakes

- **A link dump.** Ten links with one-line summaries give readers no reason to open the next issue. Fewer links, each with a point of view.
- **Throat-clearing openings.** The first two sentences decide whether the rest gets read.
- **Linking the summary instead of the source.** Go one click further.
- **Several competing asks.** Pick one; the rest dilute it.
- **The same opening every week.** Keep the sections fixed and vary how each issue starts.
- **Judging by opens.** Use clicks per link and replies to decide what to do more of.

## Related skills

- `newsletter-growth-plan`: grow the list this issue goes to.
- `content-repurposing`: turn the issue's flagship idea into social posts.
- `copy-editing`: a second pass on a draft someone else wrote.
- `editorial-calendar-builder`: plan themes and dates for the next issues.
- `linkedin-post-writer`: a founder post built on the issue's point.
