---
name: outlier-content-research
description: "Finds the posts and videos that beat an account's own typical performance by three times or more on LinkedIn, X, YouTube, TikTok or Instagram, across your own account, competitors and the creators your audience follows; rules out luck and one-off causes (news, collaborations, paid boosts, giveaways); codes what the outliers share that ordinary posts don't (topic, angle, hook, format, length); and turns the repeatable patterns into five to ten ideas for your own account with a test plan. Use when someone asks what's working for a creator or competitor, to find viral or outlier posts in a niche, reverse-engineer a viral post, get video or post ideas from what performs, or model top-performing content. Needs social platform data: connect a scraper or the platforms' APIs, or paste exports."
license: MIT
compatibility: "Needs 30–50 recent posts per account with dates and public view or engagement counts: a scraper, the platforms' APIs where they allow it (the YouTube Data API is free with a key), your own analytics exports, or posts copied by hand. Slate adds YouTube search and video details with transcripts in the app, Brand Kit and Sheets; LinkedIn, X, TikTok and Instagram data are not in Slate yet."
metadata:
  title: "Outlier content research"
  category: "Social media and community"
  requires: "data"
  data-needed: "Social platform data (scraper or API)"
  slate-tools: "get_brand_context, import_csv_to_sheet, manage_sheet_columns, execute_sheet, get_sheet_rows (Slate MCP); Brand Kit, YouTube research and Sheets in the Slate app. LinkedIn, X, TikTok and Instagram data are not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/outlier-content-research"
  author: "Slate"
  version: "1.0.0"
---

# Outlier content research

Finds the posts that did far better than their own account usually does, works out why, and turns what repeats into ideas you can make. Each post is measured against the median of its own account, so a small creator's breakout counts as much as a big brand's, and size stops hiding what works. Outliers explained by luck or outside causes (a news event, a collaboration, a paid boost) are set aside, and the rest are compared with the same accounts' ordinary posts to find what's actually different. A generic attempt lists viral posts and admires them; this one shows the multiple, the evidence for each pattern and a test plan for your account.

> **Needs live data.** Posts and videos with their dates and public view or engagement counts from LinkedIn, X, YouTube, TikTok and Instagram don't come with your AI agent and block plain web fetches. Connect a scraper or the platform's API, or paste an export. For a handful of accounts, copying 30 posts each by hand takes about 15 minutes per account.

## When to use

- "What's working for <creator>?", "find outlier videos in our niche", "why did this post blow up?", "video ideas from what performs", "which of our posts overperformed, and why?", "model the best LinkedIn posts in our space".
- Before planning a quarter of content, starting a new format, or when your own posts have flattened.
- Not for a full benchmark of competitors' cadence, topics and engagement: use `competitor-social-audit`.
- Not for this week's trending sounds and memes: use `tiktok-trend-research`.
- Not for rising topics in search and news: use `industry-trend-report`.

## What you need

Required:
- **Platform**: one per run, because each has its own metric. Keep YouTube long-form and Shorts, and Instagram Reels and feed posts, apart.
- **Accounts**: 5–10. Your own; two to four competitors; two to four creators your audience follows; one account from an adjacent niche with the same audience.

Ask for, or assume and state:
- **Window**: the last 30–50 posts per account, or 90 days, whichever gives more posts up to 50.
- **Goal metric**: views for reach (default), comments for conversation, or shares and saves where your own analytics show them.
- **What you can make**: formats, length, who is on camera, budget. Ideas must fit it.

## Data and tools

- **In Slate:** LinkedIn, X, TikTok and Instagram data aren't in Slate yet. Research (app only) searches YouTube by topic and reads a video's details (views, publish date, channel) and its transcript, which is enough to check a candidate YouTube outlier and read its opening; it doesn't list a channel's uploads, so a channel's median comes from its videos page, the YouTube Data API or a paste. Brand Kit gives your audience and positioning for the ideas. Sheets holds the post log, computes multiples and can code topic, angle and hook with AI columns.
- **With the Slate MCP server:** social platform data and YouTube research aren't available through MCP. `get_brand_context`; `import_csv_to_sheet` to load the post log; `manage_sheet_columns` to add coding columns and `execute_sheet` to run them; `get_sheet_rows` to read results.
- **Without Slate:** the YouTube Data API (free key) for a channel's uploads with views, likes and comments; X's API on a paid tier; Instagram's Graph API reads other business and creator accounts' posts and counts from your own business account; TikTok's Research API is for approved researchers only, so TikTok usually needs a scraper; LinkedIn has no API for other accounts' posts, so use a scraper or copy posts by hand. For your own account, your platform analytics export.

## Procedure

1. **Pick the accounts** and write one line on why each is in the set.
2. **Collect the posts** per account: link, date, format, length (seconds or words), title or first line, public counts, and flags for collaboration, paid or boosted, giveaway, and pinned. Leave out posts younger than seven days (14 for YouTube long-form), because their numbers are still moving.
3. **Choose one metric per platform**, the same for every post: views where public (YouTube, TikTok, X, Reels); interactions where not (LinkedIn reactions + comments + reposts; Instagram feed likes + comments). Details: `references/outlier-method.md`.
4. **Set each account's baseline**: the median of its posts in the window. Accounts with fewer than 15 posts are marked "too few posts" and kept only for reading. If an account's audience grew fast during the window, use a rolling median of the ten posts on either side instead.
5. **Compute the multiple** (post metric ÷ baseline) and flag posts at 3 times or more as outliers, 2–3 times as strong. Optionally flag posts under a third of the median, for contrast.
6. **Rule out outside causes** for each outlier: a news event, a collaboration or reshare by a large account, a paid boost, a giveaway, a controversy (high counts, angry comments), or a platform push of a new format. Mark those "explained" and keep them out of the patterns, but list them.
7. **Code the remaining outliers and ten median posts** from the same accounts on the same scheme: topic, angle, hook type, format, length, packaging (title, thumbnail or first frame), who appears, call to action, day and time. For videos, read the first 15 seconds of the transcript where available.
8. **Compare.** For each code, count outliers against median posts ("4 of 6 outliers test something for a set number of days; 1 of 10 median posts does"). A pattern needs at least three outliers from at least two accounts; anything less is an anecdote and is labelled so.
9. **Write each pattern as a format with blanks**: "[Tool A] against [Tool B], tested for [N] days". A format is a structure, never a topic, and never a copy of someone's post.
10. **Turn patterns into 5–10 ideas** for your account. Each names the pattern, a working title or hook, what you add that the original couldn't (your data, expertise, access or customers), the format, the effort, and the bar to beat: twice your own median. Plan to post three to five over three weeks and judge each after seven days (14 for YouTube) against your median.

## Output

```markdown
## Outlier research: <platform>, <accounts>, <window>
Data: <API / scraper / export / by hand>, captured <date>. Posts measured: <n>. Metric: <views / interactions formula>.

### Baselines
| Account | Posts | Median <metric> | Outliers (3x+) | Strong (2–3x) |

### Outliers
| Post (link) | Account | Date | <Metric> | Multiple | Format | Hook | Explained by outside cause? |

### Patterns (3+ outliers, 2+ accounts)
| Pattern (format with blanks) | Outliers with it | Median posts with it | Accounts | Example links |

### Anecdotes (interesting, not yet a pattern)
- <post>: <why it may have worked>

### Ideas for <your account>
| # | From pattern | Title or hook | What we add | Format | Effort | Bar to beat |

### Test plan
<which ideas, when, how they'll be judged>
```

Deliver the post log (CSV or a sheet) with every metric, multiple and code.

## Quality checks

- Every multiple is against the post's own account median, with the sample size shown.
- Posts younger than seven days (14 for YouTube) were left out; Shorts and long-form, Reels and feed were kept apart.
- Each outlier was checked for outside causes, and the explained ones are listed separately.
- Every pattern is backed by counts against median posts and spans at least two accounts.
- No view count, follower count or multiple is estimated; missing numbers are marked.
- Ideas adapt a structure and add something the original lacks; none copies a post.

## Common mistakes

- **Comparing raw views across accounts.** A big account's average post beats a small account's best. Use each account's own median.
- **Averages.** One huge post inflates the baseline and hides the other outliers. Use medians.
- **Judging new posts.** A two-day-old video hasn't finished growing.
- **Crediting the topic** when the hook or format did the work. Compare against median posts on the same topic.
- **One example as a rule.** A single outlier is a story. Wait for three.
- **Copying the post.** Lifting someone's words or video is plagiarism and rarely works twice. Take the structure, bring your own substance.

## Related skills

- `competitor-social-audit`: cadence, topics and engagement benchmarks across competitors.
- `tiktok-trend-research`: trends rising this week on TikTok.
- `youtube-video-script`: script a video from a chosen idea.
- `linkedin-post-writer`: write a post from a chosen idea.
- `x-thread-writer`: write a thread from a chosen idea.
- `content-repurposing`: carry a winning idea across channels.
