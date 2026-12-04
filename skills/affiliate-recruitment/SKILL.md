---
name: affiliate-recruitment
description: "Finds affiliates who already reach your buyers and pitches them one by one: partner profiles built from where buyers research, a long list from review and comparison articles, best-of lists, YouTube reviews, newsletters, communities, agencies and competitors' affiliates, a fit score with evidence for each (audience, buying intent of their content, reach, activity, affiliate readiness, brand safety), a tiered shortlist, personal pitches that reference their actual work, two follow-ups and a recruitment funnel from identified to first paying customer. Use when someone asks to find affiliates, recruit affiliate partners, find bloggers, YouTubers or newsletters to promote the product, build an affiliate outreach list, write an affiliate pitch, or grow an affiliate program that has few active partners."
license: MIT
compatibility: "Any AI agent with web search and page reading. Traffic estimates for publishers need an SEO tool (Semrush or Ahrefs); YouTube numbers come from YouTube pages or its Data API. The affiliate program itself (rate, terms, tracking) must exist first."
metadata:
  title: "Affiliate recruitment"
  category: "Events, partnerships and affiliates"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_citations, competitor_research, import_csv_to_sheet, execute_sheet (Slate MCP); Brand Kit, Web research, Research, AI Tracker, Sheets and Outreach in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/affiliate-recruitment"
  author: "Slate"
  version: "1.0.0"
---

# Affiliate recruitment

Builds a short list of people who already publish for your buyers, checks each one against evidence, and pitches them with a message that shows you read their work. The best affiliates are rarely looking for programs: they are the reviewers, comparison writers, YouTubers, newsletter authors and consultants your buyers already trust, and some of them already promote a competitor. A generic attempt mass-mails a scraped list; this one ranks every candidate on audience fit and buying intent, spends personal effort on the top twenty, and tracks recruits until they publish and bring a paying customer. In [Slate](https://slatehq.com), web research runs the searches and reads candidates' pages for you, and AI Tracker shows which review and list pages AI engines cite for your category.

## When to use

- "Find affiliates for us", "recruit affiliate partners", "find bloggers or YouTubers who review tools like ours", "build an affiliate outreach list", "write an affiliate pitch", "who promotes our competitors", "our affiliate program has no active partners".
- After the program exists: rate, cookie window, terms and a signup page.
- Not for designing the commission, terms or tracking: use `affiliate-program-design` first.
- Not for paid creator campaigns with flat fees and briefs: use `influencer-discovery` and `creator-brief`.
- Not for a one-off newsletter or podcast placement: use `sponsorship-evaluator`.

## What you need

Required:
- **The product and category** in the words buyers search ("AI visibility tool", "invoicing software for freelancers").
- **The program offer**: commission, duration, cookie window, any launch bonus, what partners get (free account, assets).
- **Who buys**: role, company type, country and language.

Ask for, or assume and state:
- **Competitors**, 3–5, to find their reviewers and affiliates.
- **Partner types wanted**: reviewers and comparison sites, YouTubers, newsletters, consultants and agencies, communities, template or course creators. Default: all, ranked by fit.
- **Capacity**: how many personal pitches a week the team can send and follow up. Default: 20.
- **Exclusions**: coupon and deal sites, topics or partners you won't work with.

## Data and tools

- **In Slate:** Brand Kit gives the audience, positioning and competitors. Web research runs Google searches for reviews, comparisons, best-of lists and "<competitor> affiliate" pages, and reads each candidate's pages, about page and media kit. Research (app only) searches YouTube by topic and reads a video's details and transcript, so you can see whether a creator reviews tools like yours and how they talk about them. AI Tracker lists the URLs and domains AI engines cite for your tracked prompts: the review and list pages buyers' AI answers rely on, which make strong affiliate targets. Semrush and Ahrefs estimate a publisher's organic traffic. Sheets holds the candidate list and scores it with AI columns. Outreach (app only) runs LinkedIn outreach to the shortlist after you approve it.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` (`query`) and `action: "scrape"` (`url`); `query_citations` with `view: "urls"` or `view: "domains"` for the pages AI engines cite; `competitor_research` with `domain` and `view: "overview"` for a publisher's traffic estimate; `import_csv_to_sheet` and `execute_sheet` for the scored list. YouTube research and Outreach aren't available through MCP yet.
- **Without Slate:** the agent's web search and page reading; Semrush or Ahrefs for traffic; YouTube pages or the YouTube Data API for views; a spreadsheet; email and LinkedIn for outreach.

## Procedure

1. **Write 3–5 partner profiles** from where your buyers research: who reviews or compares tools in the category, who teaches the job your product does, which newsletters and communities the buyer reads, which consultants or agencies set up tools like yours for clients. Each profile names the content that would send a buyer to you.
2. **Build the long list**, aiming for 100–200 candidates, with searches like: `best <category> software`, `<competitor> review`, `<competitor> vs`, `<competitor> alternatives`, `<category> tools for <role>`, `"<competitor>" affiliate`, `"this post contains affiliate links" <category>`, YouTube searches for `<competitor> review` and `<category> tutorial`, newsletter directories and `<topic> newsletter`, and agency partner directories of the tools your buyers use. Add the pages AI engines cite for your category, and customers who already recommend you in public. Log URL, name, type, and the specific piece that put them on the list.
3. **Screen out quickly**: coupon and deal sites, content farms, no new content in 90 days, audiences outside your market, brand-safety problems, and anyone posting undisclosed affiliate links (a sign of future trouble).
4. **Score the rest** with evidence, 100 points: audience fit 30 (readers or viewers are your buyers: topics, comments, job titles), buying intent 25 (reviews, comparisons, best-of lists and tutorials beat news and opinion), reach 20 (organic traffic estimate, median views of the last 10 videos, published newsletter size; unknown counts as unknown, not zero), activity 10 (posts in the last 60 days), affiliate readiness 10 (already uses disclosed affiliate links, has a media kit or partner page), brand safety 5. Record the evidence behind each score.
5. **Tier the shortlist.** Tier A (top 10–20): personal pitch from a named person, a free account set up for them, a call offer, and room for a custom bonus or early access. Tier B (next 30–50): personal pitch with a specific opener. Tier C: an invitation to apply. Mark candidates who already promote a competitor: they understand the category and are open to affiliate deals; pitch what's different for their audience, never ask them to drop anyone.
6. **Find the right contact**: the contact page, media kit, newsletter reply address or a business email on their site. Don't guess personal addresses or pull emails from behind logins.
7. **Write each pitch** in 90–140 words with the structure in the template below: a subject that names their work, an opener about one specific piece (what it covered well, or a reader question it left open that you answer), why their audience fits, the offer in one line, what they get to start, and one easy next step. Never promise earnings you can't show, and never ask for a positive review: their opinion stays theirs, with the commission disclosed.
8. **Follow up twice**, about four and ten days later, each adding something new: a data point their audience would care about, a draft angle, an invitation to a partner session. Then stop and log the outcome.
9. **Activate the recruits.** Within two days of joining: a working link, the partner kit, a free account, and one suggested first placement for their format (a comparison row, a tutorial, a newsletter mention). Check in at day 14 if nothing is live.
10. **Track the funnel** weekly: identified, qualified, contacted, replied, joined, first placement live, first paying customer, three or more customers. Most recruits who join never publish, so report activation, not sign-ups. Every month, look at which partner type reaches a first paying customer most often and recruit more of that type.

```text
Subject: Your <piece title> and <product>

Hi <first name>,
Your <piece> on <topic> was the clearest take on <specific point> I've read. One thing readers ask that it didn't cover: <gap>. That's what <product> does: <one line>.
Your readers are <role> dealing with <problem>, which is exactly who we build for.
We pay <rate> for <duration> on customers you refer, with a <n>-day cookie. I've set up a free account for you so you can try it first: <link>.
Worth a look? Happy to answer anything or set up a 15-minute walkthrough.
<name, role>
```

## Output

```markdown
## Affiliate recruitment: <product>, <market>, <date>
Offer: <rate, duration, cookie, bonus>. Capacity: <pitches per week>.

### Partner profiles
1. <type>: <who, where buyers meet them, content that sends buyers>

### Shortlist
| Tier | Name | Type | URL | Piece that qualified them | Fit | Intent | Reach | Activity | Readiness | Safety | Total | Competitor partner? | Contact | Status |

### Pitches (Tier A drafts)
<one per candidate>

### Funnel
| Stage | Count | Change since last week |
```

## Quality checks

- Every shortlisted candidate has a link to the specific piece that qualified them and evidence for each score.
- Reach figures name their source and date; unknown reach is marked unknown.
- No coupon or deal sites, and no one with undisclosed affiliate links, on the shortlist.
- Every Tier A and B pitch mentions a specific piece of the candidate's work and makes one ask.
- No pitch promises earnings, asks for a positive review or asks a partner to drop a competitor.
- Follow-ups are capped at two, each with something new.
- The funnel reports activated partners and paying customers, not sign-ups.

## Common mistakes

- **Mass-mailing a scraped list.** It burns the domain and the best partners ignore it. Personal pitches to fewer people recruit more active partners.
- **Ranking by follower count.** A small reviewer whose readers are mid-purchase sends more customers than a large general audience.
- **Skipping competitors' affiliates.** They already convert your buyers and understand affiliate deals.
- **Recruiting and walking away.** Without a link, a kit and a first-placement idea within two days, most recruits never post.
- **Template openers.** "Love your content" tells them you didn't read it. Name the piece and the point.
- **Counting sign-ups.** Activation and first paying customer are the measures that matter.

## Related skills

- `affiliate-program-design`: the commission, terms and tracking to set up first.
- `influencer-discovery`: vet creators for paid campaigns with flat fees.
- `ai-citation-gap-finder`: the pages AI engines cite where you're absent, another target list.
- `third-party-citation-outreach`: get included in the lists and reviews AI cites, without a commission.
- `cold-email-sequence`: craft follow-up sequences for agencies and consultants.
- `linkedin-outreach-campaign`: run the LinkedIn side of the outreach.
