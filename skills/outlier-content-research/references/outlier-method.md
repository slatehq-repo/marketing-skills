# Outlier method: metrics, baselines, causes and coding

Read this for steps 3–9 of the procedure.

## 1. Metric per platform

One metric per platform, used for every post of every account in the run.

| Platform | Metric | Notes |
|---|---|---|
| YouTube long-form | Views | Keep Shorts in a separate run. Exclude videos under 14 days old. |
| YouTube Shorts | Views | Exclude Shorts under 7 days old. |
| TikTok | Views | Shares and comments help explain why, not whether. |
| Instagram Reels | Plays | Keep feed posts separate. |
| Instagram feed | Likes + comments | Likes are sometimes hidden: then comments only, and say so. |
| X | Views | Leave out reposts of other people's posts. |
| LinkedIn | Reactions + comments + reposts | No public views for other accounts. Company pages and people separately. |

For your own account, use the metric that matches the goal from your own analytics (shares, saves, profile visits, link clicks) as a second column, but keep the public metric for comparing with other accounts.

## 2. Baselines

- **Median, not mean.** The median of the account's posts in the window.
- **Sample size.** At least 15 posts after exclusions. Under 15: "too few posts", read the posts but compute no multiples.
- **Exclusions.** Posts younger than the age limit above; reposts; ads that appear only as ads. Pinned posts stay in but carry a flag, because pinning keeps adding views.
- **Fast growth.** If an account's followers grew by a third or more in the window (from its profile history or a tracker such as Social Blade), later posts beat an old median just because the audience is bigger. Use a rolling median: the ten posts before and the ten after each post.
- **Multiple** = the post's metric ÷ its baseline, to one decimal place.

| Multiple | Label |
|---|---|
| 3.0 or more | Outlier |
| 2.0–2.9 | Strong |
| 0.34–1.9 | Typical |
| 0.33 or less | Flop (optional, for contrast) |

## 3. Outside causes

Check each outlier for these before it counts. Mark the cause and set it aside.

| Cause | How to spot it |
|---|---|
| News or a cultural moment | The topic was in the news that week; similar posts from many accounts spiked the same days |
| Collaboration or large reshare | Co-author, a guest, a tag of a much bigger account, or a reshare visible in the counts or comments |
| Paid boost | "Sponsored" or "Promoted" label, or the account runs ads with the same creative |
| Giveaway or contest | "Comment to win", "tag a friend", prize in the caption |
| Controversy | Counts far above normal with angry or mocking comments; quote-posts criticising it |
| Platform push | First uses of a new format or feature the platform was promoting at the time |
| Account event | A launch, funding news or a viral moment elsewhere that sent new followers |

An outlier with an outside cause can still teach something (how the account handled the moment), but it doesn't count towards patterns.

## 4. Coding scheme

Code each remaining outlier and ten typical posts from the same accounts. Use one value per field; add new values only when none fits.

- **Topic**: the subject in two to four words.
- **Angle**: how-to; list; story (personal or customer); test or experiment; comparison; contrarian take; data or research; behind the scenes; reaction or commentary; mistake or lesson; prediction.
- **Hook type** (first line, title, or first three seconds): a number or result; a bold claim; a question; a "you're doing it wrong"; a story opening in the middle of the action; a visual surprise; a direct address to a specific person ("If you run a five-person agency…").
- **Format**: text only; text with image; carousel or document; short video under 60 seconds; video one to ten minutes; video over ten minutes; thread; live.
- **Length**: seconds for video, words for text.
- **Packaging**: for YouTube, the title pattern and what the thumbnail shows; for short video, the first frame and on-screen text; for text, the first line.
- **Who appears**: founder or creator on camera; customer; team; no person.
- **Call to action**: none; comment; follow; link; download.
- **Day and time** of posting.

## 5. From codes to patterns

For each code value, count how many outliers have it and how many typical posts have it. A pattern is a value (or a pair of values, such as angle + hook type) that:
- appears in at least three outliers;
- from at least two accounts;
- and is clearly rarer among typical posts (for example, half the outliers against one in ten typical posts).

Write the pattern as a format with blanks, then check it isn't a topic in disguise: "AI tools for agencies" is a topic; "[N] tools for [role], each tested on [one real task]" is a format.

## 6. Idea template

| Field | What to write |
|---|---|
| From pattern | The format with blanks |
| Title or hook | Filled in for your niche |
| What we add | Something the source accounts couldn't: your data, your customers, your access, your expertise |
| Format and length | Matched to the pattern and to what you can make |
| Effort | Under an hour / half a day / more |
| Bar to beat | Twice your own median on the same metric |
| Judge on | Day 7 (day 14 for YouTube long-form) |

## 7. Worked example (illustrative numbers)

Platform: LinkedIn, six accounts, 40 posts each. Metric: reactions + comments + reposts.

One founder's median is 120 interactions (example). A post at 540 is a 4.5x outlier. It wasn't boosted, had no co-author, and its topic wasn't in the news: it counts. Across the six accounts, 7 posts are 3x or more after removing two explained by a funding announcement and one giveaway. Five of the seven open with a specific result in the first line and walk through how it was achieved; one of the ten typical posts sampled does. Pattern: "[Specific result] in [time]. Here's exactly what we did, step by step." Idea for a project-management software company: "We cut our weekly status meeting from 60 to 15 minutes. The four changes, in order." What we add: the real before-and-after from our own team. Bar to beat: twice our own median.
