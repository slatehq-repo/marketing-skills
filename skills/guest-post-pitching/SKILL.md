---
name: guest-post-pitching
description: "Finds publications your buyers actually read that publish outside contributors, screens out link farms and pay-to-post sites, researches what each one has already covered, and writes a tailored pitch per publication with two or three original angles, an outline and the author's credentials. Use when someone asks for guest post opportunities, guest blogging, contributor or byline pitches, where to write as a guest, sites that accept guest posts, or a guest post pitch email."
license: MIT
compatibility: "Any AI agent with web search and web fetch. Traffic and authority checks for each publication are better with Semrush or Ahrefs data but not required."
metadata:
  title: "Guest post pitching"
  category: "SEO: links and authority"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, competitor_research, query_citations, get_brand_context, import_csv_to_sheet, save_task (Slate MCP); Web research, Semrush, AI Tracker, Brand Kit and Outreach in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/guest-post-pitching"
  author: "Slate"
  version: "1.0.0"
---

# Guest post pitching

Gets an expert from your team published on sites your buyers read. The aim is reach and credibility with the right audience; a link in the author bio is a side effect, not the point. The skill builds a shortlist of real publications (with editors, standards and readers), cuts the sites that sell posts or publish anything on any topic, reads what each one has already published so the pitch fills a gap instead of repeating it, and writes a short pitch per editor. In [Slate](https://slatehq.com) it also reads your Brand Kit, so the angles match your positioning and the author's real expertise.

## When to use

- "Find guest post opportunities", "where should our CEO write", "sites that accept contributors in <industry>", "pitch a guest article", "byline strategy", "write a guest post pitch".
- When you have someone with real expertise and an opinion, and want to reach an audience you don't own.
- Not for pitching news or data to journalists: use `journalist-pitch` (and `digital-pr-data-story` for the study).
- Not for podcasts: use `podcast-guest-pitching`.
- Not for finding a point of view worth publishing: use `thought-leadership-angles` first.
- Not for buying sponsored posts: that's advertising and needs a sponsored link and disclosure.

## What you need

Required:
- **The author**: name, role, what they know first-hand (years, numbers, projects), and anything they've already published.
- **The audience**: who you want to reach (role, industry, company size, country).

Ask for, or assume and state:
- **Topics**: 3–5 the author can write on with authority. If missing, derive them from the author's role and the brand's positioning.
- **Goal**: reach a buyer audience (default), build the author's profile, or earn a referring link to a specific page.
- **Volume**: how many pieces a month the author can actually write. Default 1–2.
- **Publications to skip**: competitors, outlets that covered you badly, any with a pay-to-publish model.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience and voice. Web research finds publications and reads their guidelines and recent posts. Semrush gives each publication's authority and organic traffic. AI Tracker shows which domains AI engines cite for your topics; publications that appear there carry your expertise into AI answers too. Outreach (app only) can run approved pitches as a LinkedIn campaign through the connected outreach provider when an editor is easier to reach there.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` for the search patterns in step 2, and `action: "scrape"` to read contributor guidelines, recent articles and author pages; `competitor_research` with `view: "overview"` for each publication's authority score and traffic; `query_citations` with `view: "domains"` for publications AI engines cite on your prompts; `import_csv_to_sheet` for the tracker; `save_task` for follow-up dates.
- **Without Slate:** the agent's web search and fetch for discovery and research. Traffic and authority need Semrush or Ahrefs; without them, judge by signs of a real readership (comments, social shares, newsletter size, named editors) and say the check was qualitative.

## Procedure

1. **Brief.** Write the author's expertise in three lines and the audience in one. Confirm topics, goal and volume in one message.
2. **Find publications.** Collect 40–80 candidates from:
   - Searches: `"<topic>" "contributor guidelines"`, `"<topic>" "submit an article"`, `"<topic>" intitle:"write for us"` (expect noise), `"guest post by" "<topic>"`.
   - Where peers write: search the names of well-known people in your field with "author" or "contributor" to find outlets that publish outsiders.
   - Industry publications, association blogs, partner and vendor blogs your buyers use, and newsletters that take contributed pieces.
   - Domains AI engines cite for your topics.
3. **Screen out bad sites.** Cut any site that: publishes on every topic (crypto, casino, health and SaaS side by side); sells posts or "sponsored" slots with a price list; has no named editor; shows little sign of readers; links out from posts with keyword anchors to unrelated businesses; hasn't published a contributor piece in six months. Note the reason for each cut.
4. **Score the rest** 1–3 on: audience match, editorial quality (edited, original, cited), reach (traffic or readership), and fit with the author's topics. Keep the top 10–20; 10–12 points is a priority, 7–9 a maybe.
5. **Research each shortlisted publication.**
   - Read the contributor guidelines: format, length, exclusivity, link policy, how to pitch, response time.
   - Read the last 10 articles: tone, depth, formats (how-to, opinion, case study, data).
   - Search the site for your topic (`site:<publication> <topic>`) to see what's already covered.
   - Find the right editor: the guidelines, masthead or bylines on contributor pieces.
6. **Write 2–3 angles per publication.** Each angle is new for that site, specific ("How we cut month-end close from <n> days to <n>" beats "Tips for faster closing"; fill in the author's real numbers only), drawn from the author's first-hand experience, and in a format the site publishes. Never pitch the same angle to two publications at once.
7. **Write the pitch** (for the user to approve and send):
   - Subject: the working headline.
   - Line 1: why it fits their readers, naming a recent piece it builds on or a gap it fills.
   - The angle in two sentences, plus a 3–5 bullet outline.
   - Why this author: one line of credentials and links to 1–2 published pieces.
   - Logistics: original and exclusive, word count from their guidelines, a delivery date.
   - Under 200 words; one follow-up after 7–10 days.
8. **Set the link rules** for the piece: follow the publication's policy; a branded link in the author bio; at most one in-body link, only where it genuinely helps the reader; never ask for keyword-rich anchors. Paying for placement makes it an ad: it then needs `rel="sponsored"` and a disclosure.
9. **Track** each pitch: publication, editor, angle, sent, follow-up, outcome, publish date, link check. After 20 pitches, compare acceptance by publication type and adjust the list.

## Output

```markdown
## Guest post plan: <author>, <date>
Audience: <…>. Topics: <…>. Capacity: <n> pieces a month.

### Shortlist
| Publication | Audience match | Authority / traffic (source) | Accepts contributors (evidence) | Link policy | Editor | Score |

### Cut (and why)
- <site>: <reason>

### Pitches
**<publication>** — editor: <name> (verified?)
Angles: 1. <…> 2. <…>
Subject: <…>
<pitch draft>

### Tracker
| Publication | Angle | Sent | Follow-up | Status | Published URL | Link (bio / in-body, follow / nofollow) |
```

## Quality checks

- Every shortlisted site shows evidence it publishes contributors (a recent contributed piece or published guidelines).
- No pay-to-post or anything-goes site is on the shortlist.
- Every angle was checked against the publication's existing articles and is not a repeat.
- Every claim about the author's results uses numbers the user supplied; none are invented.
- Each pitch names the editor and a real recent article from that publication.
- Nothing is sent without the user's approval.

## Common mistakes

- **Chasing domain rating.** A mid-authority trade site your buyers read beats a high-authority general blog they never see.
- **"Write for us" lists.** Most sites found that way sell posts or publish anything; screen hard.
- **Pitching a topic, not an angle.** "I'd like to write about email marketing" gets no reply; a specific headline with an outline does.
- **Recycled articles.** Editors want original, exclusive pieces; republishing your blog post wastes the slot.
- **Keyword anchors in the bio and body.** Google treats them as link spam in guest posts; use the brand name.
- **Pitching more than the author can write.** Accepted pitches that never arrive burn the relationship.

## Related skills

- `thought-leadership-angles`: points of view worth a byline.
- `journalist-pitch`: pitch news and data to reporters.
- `podcast-guest-pitching`: guest spots on podcasts.
- `link-gap-analysis`: sites that link to competitors, including the ones that publish contributors.
- `long-form-content`: write the accepted piece.
- `offpage-authority`: where guest articles fit in the link plan.
