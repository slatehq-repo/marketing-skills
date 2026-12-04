---
name: short-video
description: "Makes short product films, 15 to 60 seconds, for launches, teasers, explainers and social posts, from the brand's website, Brand Kit and real product screens. It states the choices it made, writes a one-page brief, a beat-by-beat script and a shot list with the price and the time it will take for one approval, then makes the whole film in one go and delivers a checked 9:16 hero, its 16:9 version, captions and post copy. Use when someone asks for a launch video, a product teaser, an explainer video, a social video, a Reel, a YouTube Short or a TikTok for their product, or to turn their website into a video. Requires Slate (slatehq.com): short video and image generation in your brand's style."
license: MIT
compatibility: "Requires the Slate app: Short video (films made from the site, Brand Kit and product screens) and Images. Not available through the Slate MCP server yet. Without Slate, the brief, script and shot list still work; production then needs a video editor, a recorded or synthetic voice, licensed music and screen recordings."
metadata:
  title: "Short video"
  category: "Video, podcast and creative"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Short video, Images, Brand Kit, Web research, Screenshot and Artifacts in the Slate app; get_brand_context, web_research, screenshot_page (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/short-video"
  author: "Slate"
  version: "1.0.0"
---

# Short video

Makes a short film for a product, 15 to 60 seconds, from what already exists: the website's own words, the brand's colours and voice, and real screens of the product. The work has four stages and one approval: state the choices, write a plan the user approves (the one line, the hook, a beat-by-beat script, the shot list, the price and the time), make the film in one go, then check and deliver it. A generic attempt opens on a logo and reads a feature list aloud; this one opens on the viewer's problem, shows proof in a single frame and ends on the buyer's real next step.

> **Requires Slate.** This skill runs on short video and image generation in your brand's style (Brand Kit colours, fonts and voice, plus real screens of your product) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (short video and image generation aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Make a launch video", "a 30-second teaser for the new feature", "an explainer for the homepage", "a Reel or Short for our product", "turn our site into a video", "something for Product Hunt".
- A launch, a feature release, a homepage or landing page slot, or a social post that needs motion.
- Not for editing footage the user already has (a talk, a webinar, an interview): use `video-to-content` for clips and posts from it.
- Not for long YouTube videos: use `youtube-video-script`.
- Not for creator-style ads filmed by people: use `ugc-video-ad-scripts` and `creator-brief`.
- Not for static ad images: use `ad-creative-generator`.

## What you need

Required:
- **The product**: its website URL, or files (a deck, a one-pager, screenshots) when the site is thin or behind a login. Brand Kit usually has it already.
- **What the film is for**: the launch, feature or message, and where it will be posted.

Ask for, or assume and state:
- **Kind**: launch (default), teaser, explainer or social cut.
- **Path**: real screens and type (default: cheaper, faster and true) or AI motion scenes (more money, more time).
- **Length and formats**: one 9:16 hero of 30–45 seconds and a 16:9 version from the same beats (default). Extra cuts per channel only when asked.
- **Voice**: a narrator chosen from the brand's voice and audience (default); the founder's own voice only when they offer a recording.
- **Claims**: anything the founder insists on or forbids. Default: numbers on screen are real or labelled "Example data".
- **Budget ceiling**: default is the price in the approved plan.

Everything else takes a safe default: the CTA from the pricing page, the brand's fonts (otherwise a clean sans serif).

## Data and tools

- **In Slate:** Short video (app only) makes the film: it reads the site and Brand Kit, captures screens, prices the plan with a time band, and after approval produces the voice, music, captions, both formats and the checks. Images (app only) makes a still only when a scene can't be captured. Brand Kit holds colours, fonts, logo, voice and CTAs. Web research reads the site's pages; Screenshot captures public pages as real screens. Artifacts holds the plan for approval and the finished files.
- **With the Slate MCP server:** Short video and Images aren't available through MCP yet; use the Slate app to make the film. You can still prepare the plan: `get_brand_context` for colours, voice and CTAs; `web_research` with `action: "scrape"` and the page `url` to read the site; `screenshot_page` with the `url` for public screens.
- **Without Slate:** the brief, script and shot list work the same. Make the film with a video editor, a recorded or synthetic voice, licensed music, screen recordings of the product, and an image model only for scenes nobody can film or capture. Price every paid tool before you start and put the total in the plan.

## Procedure

1. **State the choices, don't ask them.** From the request, Brand Kit and the site, settle kind, path, length and formats, and voice. Send them in one short message, each with its reason. Ask only what has no safe default: at most two questions, each with the default you'll take if there's no answer.
2. **Read the business in this order.** The founder's own sentence, if there is one. The home page headings, top to bottom: the pitch they already believe, which the film should sharpen, not replace. The how-it-works pages: usually the film's middle. Pricing, FAQ and security pages: the limits on claims. Docs: the real nouns and the real friction. Blog and changelog: the founder's voice and real numbers.
3. **Write the brief (one page).** Answer the ten questions in `references/brief-and-script.md`. The ones that matter most: the moment of pain in the viewer's own words, the one frame that proves the product, the buyer path, and the claims ledger (every claim with the line it rests on). The villain is a situation or an old way, never a person or a named product. Then pick the shape (proof demo, story film, founder-led, loop, before and after) and the path.
4. **Write the script.** The hook (0–3 s) opens on the problem as the viewer feels it: no logo, no product screen. The product first appears when the viewer has a reason to want it, around 8–12 seconds into a 30–45 second hero. Every beat has one job (feel it, old way, turn, proof, how, trust, payoff, ask). Plan about 100 spoken words per 60 seconds; the pictures need room. Every spoken line gets a caption of six words or fewer. The ask is the buyer path in the site's own words, with the friction said once ("set up in five minutes", "14-day trial" only if the pricing page says so). Write three alternative hooks that swap beat 1 only.
5. **Write the shot list and the estimate.** One row per shot: how it's made (real footage, captured screen, text on brand colours, generated still, motion clip), which formats it serves, and any text on top. Prefer real footage, then captured screens, then generated pictures: each step down costs more and looks less true. Add the price, and a time band from approval to delivery.
6. **Get one approval.** Send the plan as one page: the one line, a four-frame storyboard (type on the brand's colours or real screens, not generated pictures), the beat table, the shot list, a voice sample line when you can make one, the price and the time band. End with "Approve and I'll make it in one go." This is the only stop.
7. **Make it in one go.** Say the time once, then work without mid-way questions. Record the voice first: its word timings are the clock every cut follows. Capture real screens, generate pictures only for the rows that need them, assemble 9:16 first and derive 16:9 from the same beats. Never regenerate an asset that exists, and never spend past the approved price. If a billing or access error stops a step, tell the user; after the fix, resume from the last finished step.
8. **Check and deliver.** Run every item in Quality checks, watch the film at phone size, then deliver. A change after delivery is an edit of the existing assets, not a rebuild.

## Output

The files plus a short delivery note:

```markdown
## Film: <product>, <kind>, <date>
One line: <the founder's framing + what the viewer sees>
Shape: <proof demo / story film / ...>. Path: <real screens / AI motion>. Voice: <narrator>.

### Files
| File | Format | Length | Notes |
| <name>_hero.mp4 | 9:16, 1080×1920 | 0:38 | captions burned in |
| <name>_hero_16x9.mp4 | 16:9, 1920×1080 | 0:38 | |
| captions.srt | | | from the voice timings |
| cover_9x16.jpg, cover_16x9.jpg | | | |

### Post copy
<per channel: caption, pinned comment, link>

### Checks
Spec <pass>, loudness <pass>, safe area <pass>, captions match narration <pass / unverified>, claims sourced <pass>.

### What deviates from the script, and why
### Three things to change next time
### Cost and time: <spent vs approved>, <wall clock>
```

## Quality checks

- 9:16 at 1080×1920 and 16:9 at 1920×1080, 30 fps; loudness around −14 LUFS integrated with true peak at or below −1 dBTP.
- All text, logos and the CTA sit inside the safe area for vertical video (`references/brief-and-script.md`); pictures may run to the edges.
- Every spoken line has a caption, and the captions match what is said. If you couldn't check the transcript, say "unverified".
- Every claim on screen or in the voice is in the claims ledger with the line it rests on. "First", "only" and "fastest" have a source or were softened.
- Numbers are real or labelled "Example data" in the fine print.
- Every product screen is the real product, captured, not drawn by a model. No generated text is meant to be read.
- The ask matches the real buyer path and the site's wording.
- You watched every frame at phone size before calling it done.

## Common mistakes

- **Opening on the logo or the product screen.** Viewers can't value a solution before they feel the problem. Open on the moment of pain.
- **A feature list read aloud.** Three reasons at most, each with the shot that shows it.
- **Generated people and generated text.** Faces and hands drift, and lettering garbles. Use real footage or keep people as hands and silhouettes; set all text as type.
- **Marketing filler** ("revolutionize", "effortless", "the future of"). The founder's own register beats it.
- **A CTA to the wrong path**: a free trial when the founder sells to teams, or "free" when the pricing page says otherwise.
- **Asking questions mid-production.** Settle everything in the plan; after approval, finish.

## Related skills

- `ugc-video-ad-scripts`: creator-style video ads filmed by people.
- `youtube-video-script`: long-form YouTube videos.
- `video-to-content`: clips, posts and an article from footage you already have.
- `launch-plan`: where the film fits in the launch.
- `feature-announcement-kit`: the blog, email and in-app copy that ships with the film.
- `on-brand-images`: stills and covers in the brand's style.
