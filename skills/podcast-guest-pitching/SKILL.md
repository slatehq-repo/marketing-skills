---
name: podcast-guest-pitching
description: "Finds podcasts whose listeners match your buyers and pitches a guest to them: a show list built from podcast directories, YouTube, where peers and competitors have been guests, and what customers actually listen to; each show checked for activity, guest format, guest level and audience fit from its recent episodes; then a pitch under 150 words to the host with three episode ideas tied to the show, a guest one-sheet, one follow-up, and a prep and promotion plan once booked. Use when someone asks to get on podcasts, book podcast appearances, plan a podcast tour, pitch our founder as a guest, find podcasts in our niche or write a podcast pitch."
license: MIT
compatibility: "Any AI agent with web search and fetch. Podcast RSS feeds can be read with a plain fetch. A podcast database API (such as Listen Notes) speeds up discovery but isn't required."
metadata:
  title: "Podcast guest pitching"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "web_research, get_brand_context (Slate MCP); Research (YouTube search and transcripts), Web research and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/podcast-guest-pitching"
  author: "Slate"
  version: "1.0.0"
---

# Podcast guest pitching

Gets one guest onto the shows their buyers listen to. It ranks podcasts by how closely the audience matches, not by download claims, because 500 listeners who are all buyers beat 50,000 who aren't. Each show is checked against its last ten episodes before anyone writes: is it still publishing, does it take outside guests, at what level, on which topics. The pitch then reads like it came from a listener: a specific episode, three ideas the host hasn't covered, and proof the guest can deliver them. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Get our CEO on podcasts", "podcast tour for the launch", "find podcasts in <niche> that take guests", "write a podcast pitch", "which shows do our buyers listen to?", "follow up with this host".
- A quarterly guesting plan for a founder or expert, or one pitch to one show.
- Not for starting your own podcast: use `podcast-launch-plan`.
- Not for show notes for your own episodes: use `podcast-show-notes`.
- Not for pitching journalists: use `journalist-pitch` and `media-list-builder`.
- Not for conference talks: use `awards-and-speaking`.

## What you need

Required:
- **The guest**: name, role, what they've done first-hand, and 3 to 5 topics they can speak on with a story or number behind each.
- **The listener you want**: buyer role, industry or consumer segment, and region.

Ask for, or assume and state:
- **Goal**: brand and trust with buyers (default), links and AI-citable transcripts, recruiting, or launch support.
- **Shows customers mention**: ask sales and customer success, or a few customers, which shows they listen to. This is the strongest signal; if unavailable, say so.
- **Past appearances**: links, to show hosts the guest can talk.
- **Volume**: default 15 to 20 qualified shows a quarter and 6 to 10 pitches a month.
- **Exclusions**: shows the guest won't do, and whether paid guest spots are acceptable (default: no).

## Data and tools

- **In Slate:** Research (app only) searches YouTube for video podcasts on a topic and pulls episode transcripts, so you can see what a host asks and what past guests said. Web research searches for shows and guest appearances and reads show websites, guest application pages and RSS feeds. Brand Kit gives products, audiences and their pains, so episode ideas match what buyers care about.
- **With the Slate MCP server:** `web_research` with `action: "google_search"` and queries such as `"<competitor founder>" podcast interview` or `<topic> podcast guest`, and `action: "scrape"` on a show's website, guest form or RSS feed URL (`extract_mode: "json"` with a `prompt` such as "list the last 10 episodes with title, date, guest name and guest title"); `get_brand_context`. YouTube search and transcripts are in the app only.
- **Without Slate:** the agent's web search and fetch; Apple Podcasts and Spotify search pages; a podcast database API such as Listen Notes; the user pastes transcripts or episode notes.

## Procedure

1. **Write the guest's angles.** For each topic: one counterintuitive or specific claim, the story or number behind it, and who it helps. Drop any topic the guest can only speak about in general terms.
2. **Build the candidate list (40 to 80 shows).** Sources, in order of strength: shows customers named; shows where peers, competitors' founders and adjacent experts were guests in the last year (search their names with "podcast"); directory and YouTube searches on the buyers' problems, roles and industry; shows linked from industry newsletters. Note how each show was found.
3. **Qualify each show from its own feed and recent episodes.** Keep when: an episode was published in the last 30 days; at least half of the last 10 episodes have outside guests; past guests are at a level similar to yours (titles, company size); at least 3 of the last 10 topics match the buyers' problems. Drop shows that are on hiatus, host-only, or far off-topic. Put shows that charge guests in a separate list labelled paid placement.
4. **Estimate reach honestly.** Use public signals only: ratings counts, YouTube views per episode, chart placements, social following of the host. Label them as signals, not audience size. Never state downloads you haven't been given.
5. **Tier.** Tier 1: the audience is the buyer, even if small. Tier 2: adjacent audience (the buyer's boss, peers, or an adjacent industry). Tier 3: broad business or startup shows, for reach and reuse. Spend most effort on Tier 1.
6. **Research each Tier 1 and 2 show.** Listen to, or read transcripts of, the two most recent relevant episodes. Note the format (interview length, segments, recurring questions), what the host believes, which topics they've already covered with other guests, and the booking route (guest form, booking email, producer's name, or the host's stated preference).
7. **Write the pitch, under 150 words.** Subject: the show's name and the best idea. Open with a specific episode and what it left open. Offer three episode ideas, one line each, each with an angle and a proof point. One line on why this guest. The ask, and a link to the one-sheet and one past appearance. Never "I'd love to come on your show" as the opening.
8. **Prepare the one-sheet.** Bio at 50 and 100 words, headshot link, 3 to 5 topics with a one-line takeaway each, 2 to 3 past appearances with links, what the guest will do to promote the episode (newsletter, social, clips), and contact details.
9. **Follow up once.** After 7 to 10 days, with a new angle or a timely hook. Then stop for at least three months.
10. **Once booked.** Write a prep brief: format, host style, likely questions from past episodes, three messages to land, two stories, one number, and a single call to action URL. After it airs: share clips and the episode, add it to the press or media page, and record the air date to watch for "heard you on" in sales conversations.

## Output

```markdown
## Podcast plan: <guest>, <quarter>
Listener: <role, industry, region>. Goal: <…>. Shows found: <n>; qualified: <n>; paid placements: <n> (listed separately).

### Shows
| Tier | Show | Host | Found via | Last episode | Guest share (last 10) | Topic fit (of last 10) | Reach signals (source) | Booking route | Episode to reference | Best idea | Status |

### Pitch: <show>
Subject: <…>
<Body, under 150 words>
Follow-up (send <date> only with <new angle>): <2–3 sentences>

### One-sheet
<bio 50 / 100, topics with takeaways, past appearances, promotion commitment, contact>

### Prep brief (after booking)
<format, host style, likely questions, three messages, two stories, one number, CTA URL>
```

## Quality checks

- Every qualified show published in the last 30 days and takes outside guests, checked from its own feed or page.
- Each pitch names a real recent episode and stays under 150 words.
- The three ideas are specific to that show, not copied across pitches.
- Reach figures are labelled as public signals with a source; no invented download numbers.
- Paid guest spots are listed separately and never treated as earned.
- One follow-up at most, with something new.

## Common mistakes

- **Chasing big shows.** Top-chart podcasts rarely book unknown guests and seldom reach a niche buyer. Start where the audience is exactly right.
- **Pitching without listening.** Hosts spot generic pitches at once. Name an episode and build on it.
- **Topics instead of ideas.** "AI in marketing" isn't an episode. "Why our best-converting page has no AI-written copy" is.
- **The product as the topic.** Hosts book guests who teach. The company comes up naturally when the guest is useful.
- **No call to action.** Send listeners to one memorable URL, not a homepage and three social profiles.
- **Not promoting the episode.** Hosts invite back, and recommend, guests who share their episode.

## Related skills

- `journalist-pitch`: the same discipline for reporters.
- `founder-brand-strategy`: the themes and channels the guest appearances support.
- `thought-leadership-angles`: sharper points of view to pitch.
- `video-to-content`: turn the episode into posts, clips and articles.
- `awards-and-speaking`: conference stages and talk proposals.
