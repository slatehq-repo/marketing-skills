---
name: ugc-video-ad-scripts
description: "Writes creator-ready scripts and shot lists for UGC and short video ads: one concept cut to 15, 30 and 60 seconds, five hooks that land in the first two seconds with the sound off, timed beats as talking points with on-screen text and B-roll, a 9:16 filming spec, and creator rules that keep the ad honest: real experience only, the paid relationship disclosed, no invented results or fake testimonials. Use when someone asks for a UGC script, a TikTok or Reels ad script, a creator brief for a paid video, hooks for video ads, a 15-second video ad, or a script for a customer video."
license: MIT
compatibility: "Any AI agent. Works from the brief, the product page and the customer words the user can share; web fetch helps to read the product page and offer terms."
metadata:
  title: "UGC video ad scripts"
  category: "Paid media"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit, Web research, Calls, Research and Short video in the Slate app"
  homepage: "https://slatehq.com/skills/ugc-video-ad-scripts"
  author: "Slate"
  version: "1.0.0"
---

# UGC video ad scripts

Writes the brief a creator films from: one concept cut to 15, 30 and 60 seconds, five hooks that land in the first two seconds with the sound off, timed beats written as talking points rather than lines to recite, on-screen text, B-roll and a filming spec for vertical video. It also writes the rules that keep the ad honest and approvable: the creator says only what is true for them, the paid relationship is disclosed, and no result, review or customer is invented. Generic scripts sound like an ad read aloud; these give the creator a situation, proof to show and room to sound like themselves. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience, products and voice.

## When to use

- "UGC script for our app", "TikTok ad script", "Reels ad", "creator brief for a paid video", "hooks for video ads", "15-second video ad", "script for a customer testimonial video".
- Once a concept is chosen and a creator, customer or team member is ready to film.
- Not for narrated product or launch films built from your site and screens: use `short-video`.
- Not for finding creators: use `influencer-discovery`.
- Not for briefing creators on organic content: use `creator-brief`.
- Not for choosing the concept: use `meta-ads-creative-concepts`.
- Not for a full claims and policy review: use `ad-claims-compliance-check`.

## What you need

Required:
- **Product and offer**, with the terms that must be said or shown (price, trial length, discount end date).
- **Audience and situation**: who watches, and the moment they would want this.
- **Who is on camera**: a customer, a paid creator who has used the product, an employee or the founder. This decides what they may say.
- **Platforms**: Meta (Reels, Stories, Feed), TikTok, YouTube Shorts, or several.

Ask for, or assume and state:
- **Concept or angle.** Default: the strongest situation in the brief, stated for approval.
- **Proof the creator can show**: the product in use, a real screen, their own result (with their permission).
- **Customer words**: reviews, call notes, support tickets.
- **Lengths.** Default: 15, 30 and 60 seconds.
- **Brand rules and mandatory lines**: words to avoid, disclaimers, legal lines.
- **Usage**: where and for how long the brand will run the video, and whether it runs from the creator's account (Meta partnership ads, TikTok Spark Ads) or the brand's.

## Data and tools

- **In Slate:** Brand Kit gives audience, products, voice and CTAs. Web research reads the product and landing pages for the offer and its terms. Calls (app only) and Research (app only: Reddit threads, YouTube transcripts) give the words customers use. Short video (app only) makes narrated product videos from your site and screens when no creator is involved. Slate doesn't recruit creators or publish ads.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` for the product page and offer terms. Calls, Research and Short video aren't available through MCP yet; use the Slate app.
- **Without Slate:** the brief and brand facts pasted by the user; reviews and call notes for customer words; the agent's web fetch for the product page.

## Procedure

1. **One concept, one promise.** Write the sentence the viewer should remember, the situation it starts from, and the proof that will be on screen. If nothing visible proves the promise, narrow the promise.
2. **Check what this person may say.** The script puts in their mouth only what is true for them: their own use, how long they've used it, their opinion, their results. A creator who hasn't used the product doesn't film a testimonial. An actor or AI avatar never plays a customer with experiences nobody had; label any dramatisation on screen. An employee or founder is identified as one. A result most buyers won't get either comes out or is shown next to what buyers typically get.
3. **Plan the disclosure.** A paid, gifted or affiliate relationship must be impossible to miss: the platform's paid partnership or branded content label when the ad runs from the creator's account, plus a spoken or on-screen line early in the video ("Paid partnership with <brand>") and "#ad" at the start of the caption. Platform labels alone may not be enough; the disclosure belongs in the video itself. Running from the brand's account doesn't remove the need when a creator speaks for the brand.
4. **Write five hooks** for the first two seconds. In each, the picture, the spoken words and the on-screen text (eight words or fewer) say the same thing. Use different types: result first, the situation, a contrarian line, a visible problem, a callout of who it's for. Never ask the viewer about a personal trait ("Struggling with acne?"); describe the situation instead. No fake notifications, play buttons or interface overlays.
5. **Write the 30-second master as timed beats** (templates in `references/script-templates.md`): 0–2 s hook; 2–8 s situation; 8–18 s the product in use, showing the promise; 18–25 s proof or result and one objection answered; 25–30 s offer and call to action. Budget about 2.5 spoken words a second: 15 s holds about 35 words, 30 s about 70, 60 s about 140. Write talking points, not lines, except for the hook, the offer terms and the disclosure.
6. **Cut the 15 and build the 60.** The 15 keeps the hook, one demo moment and the CTA. The 60 adds context, a second proof, the main objection and a second demo.
7. **Write the shot list per beat**: shot type (selfie to camera, over-the-shoulder screen, product close-up, hands only, green screen over a web page), setting, props, on-screen text and captions. Filming spec: 9:16 at 1080 × 1920; facing a window for light; a quiet room; phone at eye level; three takes of every hook; ten seconds of extra B-roll per beat; on-screen text kept out of the top 15% and bottom 35% of the frame.
8. **Write the creator rules and usage terms**: say only what's true for you; keep the disclosure; no claims beyond the approved list; no health, money or results promises; no competitor names unless approved; music only from the platform's commercial library; nobody else and no other brand in shot without permission. Usage: platforms, duration, paid use, and permission to run from the creator's account.

## Output

```markdown
## UGC brief: <brand>, <concept>, <date>
Promise: <one sentence>. On camera: <who; relationship to the brand>. Platforms: <list>.
Disclosure: <platform label> + <spoken or on-screen line, timing>.

### Hooks (first 2 seconds)
| # | Type | On screen | Said | On-screen text (≤ 8 words) |

### 30-second master
| Time | Beat | Talking points | Shot | On-screen text | Proof shown |

### 15-second cut and 60-second version
<same table for each>

### Shot list and filming spec
| Shot | Beat | Type | Setting and props | Notes |

### Creator rules and usage terms
- …

### Claims used
| Claim | Source | Approved by |
```

## Quality checks

- Every claim in the script is in the claims table with a source; nothing is invented for the creator.
- The disclosure is planned early in the video, plus the platform label where the ad runs from the creator's account.
- Each hook's picture, words and on-screen text match and work with the sound off.
- Word counts fit each length at about 2.5 words a second.
- Every beat shows something on screen, not only a person saying it.
- The 15, 30 and 60 share one promise.

## Common mistakes

- **Scripting every word.** It sounds read. Give talking points; fix only the hook, the terms and the disclosure.
- **Fake testimonials.** An actor saying "this changed my life" is a fabricated endorsement: against advertising law and platform rules.
- **Hiding the disclosure.** "#ad" at the end of a row of hashtags isn't disclosure.
- **A slow open.** Logo, greeting, then the point: the viewer has gone before the point.
- **Telling, not showing.** If the benefit isn't visible, it's just a claim.
- **One edit for every length.** Squeezing a 60-second story into 15 loses the demo; cut by beats.

## Related skills

- `meta-ads-creative-concepts`: choose the concept and angle first.
- `creator-brief`: briefs for organic creator content.
- `influencer-discovery`: find creators who fit the audience.
- `short-video`: narrated product films without a creator.
- `ad-claims-compliance-check`: claims, endorsements and platform policy before launch.
- `paid-social-test-plan`: test hooks and cuts with clean cells.
