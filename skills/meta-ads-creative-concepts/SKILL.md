---
name: meta-ads-creative-concepts
description: "Builds a slate of four to six Facebook and Instagram ad concepts that differ in idea, not wording: each pairs a real buyer situation with an angle, a format and the proof that makes it believable, then gives three hooks, short and long primary text, a headline, visual briefs for Feed and for Stories and Reels, and the result that would kill it. Use when someone asks for Meta ad ideas, Facebook or Instagram ad concepts, new angles because ads are fatigued, hooks for Reels ads, or what to test next on Meta."
license: MIT
compatibility: "Any AI agent. Works from the brief, the landing page and any proof the user has; an Ads Manager export of past results makes it sharper. Web fetch helps to read the landing page."
metadata:
  title: "Meta ads creative concepts"
  category: "Paid media"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, screenshot_page (Slate MCP); Brand Kit, Web research, Screenshot, Calls and Research in the Slate app"
  homepage: "https://slatehq.com/skills/meta-ads-creative-concepts"
  author: "Slate"
  version: "1.0.0"
---

# Meta ads creative concepts

Builds a slate of four to six Facebook and Instagram ad concepts that differ in idea, not wording. Each concept pairs a real buyer situation with an angle, a format and the proof that makes it believable, then gets three hooks, primary text, a headline, a visual brief for Feed and for Stories and Reels, and the result that would kill it. With broad targeting, Meta leaves much of the targeting to the creative, so every concept says who it is for in its first line or frame. A generic prompt returns ten rewordings of one benefit; this returns distinct bets you can test. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience, offers and voice.

## When to use

- "Ideas for Facebook ads", "Instagram ad concepts", "new angles, our Meta ads are tired", "hooks for Reels ads", "what should we test next on Meta", "creative for the launch on Meta".
- Before a new testing round or a launch, or when frequency rises and results fall on the same concepts.
- Not for producing the images: use `ad-creative-generator`.
- Not for creator video scripts and shot lists: use `ugc-video-ad-scripts`.
- Not for test cells, budgets and stop rules: use `paid-social-test-plan`.
- Not for researching what competitors run: use `competitor-ad-intelligence` first and feed its report in.
- Not for LinkedIn: use `linkedin-ads-plan`.

## What you need

Required:
- **Offer and conversion event**: what the ad sells or gives away, and what counts as a result (purchase, trial, demo request, lead form).
- **Audience and market**: who buys, in one or two sentences; country and language.

Ask for, or assume and state:
- **Proof on hand**: customer quotes you may use, numbers with their source and date, ratings, notable customers, guarantees. Default: only what the website shows; everything else is "needs proof".
- **Past results**: an Ads Manager export at ad level for the last 60–90 days (ad name, spend, impressions, frequency, link clicks, link CTR, results, cost per result, purchase value for ecommerce). Default: none, so this is a first round.
- **Assets that exist**: product photos, screen recordings, a founder or customer willing to be on camera, reviews with photos. A concept that needs footage you don't have is marked "needs production".
- **Category**: a regulated product or a special ad category (housing, employment, financial products and services, social issues, elections or politics) changes both targeting and wording.
- **Brand rules**: words, claims or visuals to avoid.

## Data and tools

- **In Slate:** Brand Kit gives audience, products, competitors, voice and CTAs. Web research reads the landing page and product pages for the offer, its terms and the proof shown; Screenshot keeps the landing page's first screen for the match note. Calls (app only) and Research (app only: Reddit threads, YouTube transcripts) supply buyers' own words. Meta Ads Manager and the Meta Ad Library aren't connected to Slate: past results come from an export, competitor ads from the Ad Library website or `competitor-ad-intelligence`.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` and `extract_mode: "json"` for the landing page (the default fields include calls to action, proof points and pricing signals); `screenshot_page` with `screenshot_type: "aboveTheFold"`. Calls and Research aren't available through MCP yet; use the Slate app.
- **Without Slate:** the user pastes the brand basics; the agent's web fetch reads the landing page; reviews, call notes and support tickets pasted for buyer language; an Ads Manager CSV for past results.

## Procedure

1. **Write the brief in six lines**: offer and conversion event, audience, awareness stage (default: problem-aware for cold traffic, product-aware for retargeting), market, proof on hand, constraints. Confirm anything you guessed in one message, before writing.
2. **List the proof you may use.** One row per claim: wording, source, date, permission. A claim without a source is "needs proof" and stays out of the copy. A review is quoted word for word or not at all.
3. **List 12–20 buyer situations**: specific moments when someone wants this product ("ops lead rebuilding the same report every Monday", "parent packing lunches at 7am"). Trace each to a source: a review, a call, a support ticket, a search query, an organic post that did well. Keep the buyer's own phrases verbatim.
4. **Read past results by concept, not by ad.** Group ads that share one idea into one concept. A concept counts as read only once it has spent at least twice the target cost per result; below that it is unread, not a loser. Judge on the account's goal metric (cost per result, ROAS or cost per qualified lead), never on CTR alone. Call a concept fatigued when frequency climbs while link CTR falls two weeks running. Don't re-pitch a read loser unless the angle or format changes, and say what changed.
5. **Choose 4–6 concepts.** Concept = situation × angle × format × the proof it shows. Rules: no two concepts share both situation and angle; at least one leads with proof, one demonstrates the product and one names exactly who it is for; at least one is new to the account. Angle list, hook types and the format chooser: `references/angles-and-formats.md`.
6. **Pick the format from the proof.** Something that must be seen working calls for video or a screen demo. A number or a side-by-side suits a static image. Steps, several products or a routine suit a carousel. A real person's experience calls for creator or customer video (hand it to `ugc-video-ad-scripts`). Brief every concept for Feed at 4:5 and for Stories and Reels at 9:16; a square image dropped into a vertical placement looks unfinished.
7. **Write each concept.** Three hooks of different types (the first line of primary text, the first two seconds of video, or the on-image headline). Primary text in two versions: short, where the first ~125 characters carry the whole message because the rest hides behind "more"; and long, 3–6 short lines. A headline of about 25–40 characters. The CTA button. A visual brief: subject, setting, action, the one idea readable in a second, and on-image text kept to a hook and one proof line.
8. **Set the read and kill rule** per concept: the goal metric, the spend at which it gets judged (two to three times the target cost per result) and the result that kills it. Test structure belongs to `paid-social-test-plan`.
9. **Pre-flight.** Remove copy that asserts a personal attribute ("Are you struggling with debt?" breaks Meta's rule; "Debt advice for freelancers" doesn't), before-and-after body images, fake buttons or notification badges, and any promise the landing page doesn't keep. Run claims through `ad-claims-compliance-check` and the page through `ad-landing-message-match`.

## Output

A concept slate plus one card per concept, in Markdown (a sheet when the user wants one).

```markdown
## Meta ad concepts: <brand>, <offer>, <date>
Brief: <six lines>. Past results: <export period, or "none: first round">.

### Concept slate
| ID | Situation | Angle | Format | Proof shown | Best hook | New or iteration of | Needs |

### C1: <short name>
- Hypothesis: <who it is for, why it should work>
- Hooks: 1) … 2) … 3) …
- Primary text, short: …
- Primary text, long: …
- Headline: … | CTA button: …
- Visual brief, Feed 4:5: …
- Visual brief, Stories and Reels 9:16: …
- Proof and source: …
- Landing page: <URL>; match note: …
- Read: <metric>, judged after <spend>; kill if <rule>.

### What to make first
<the two concepts to produce first and why; what is blocked on proof or footage>
```

## Quality checks

- Every claim, number and quote in the copy traces to the proof list with a source; nothing is invented.
- A reader can name each concept's idea in five words, and no two names are the same idea.
- Every concept has a Feed brief and a vertical brief.
- The short primary text works on its own, with the hook in the first line.
- No personal-attribute phrasing, no fake interface elements, no before-and-after bodies.
- Past results were judged by concept, above a spend floor, on the goal metric.
- Concepts needing footage, proof or approvals are labelled, not hidden.

## Common mistakes

- **Cosmetic variants.** Five colour or wording swaps of one idea teach nothing. Change the idea.
- **Adjectives instead of situations.** "Powerful, easy, fast" fits every competitor; a named situation fits only your buyer.
- **Judging on CTR.** Curiosity hooks win clicks from the wrong people. Judge on cost per result or cost per qualified lead.
- **Calling winners early.** A concept that has spent a third of its target cost is unread.
- **Copying a competitor's ad.** Learn the angle and the format. A long-running ad shows persistence, not profit.
- **One square image everywhere.** Vertical placements need their own layout and safe zones.
- **Forgetting the page.** A concept that promises a template and lands on a demo form loses the click it paid for.

## Related skills

- `competitor-ad-intelligence`: what competitors run, as input to step 5.
- `ad-creative-generator`: turn approved concepts into on-brand images in every size.
- `ugc-video-ad-scripts`: scripts and shot lists for the video concepts.
- `paid-social-test-plan`: cells, budgets and stop rules for testing the slate.
- `ad-claims-compliance-check`: claims and platform policy before launch.
- `ad-landing-message-match`: each concept against its landing page.
