---
name: page-cro-audit
description: "Audits one page for conversion: message match with the traffic source, the first screen, value, proof, objections, the call to action, friction, speed and the phone view. Every finding cites evidence from the page or its numbers, every fix is scored by impact, confidence and effort, and each fix gets a decision: ship it, test it, or ship and watch. Use when someone asks for a CRO audit, a landing page review, why a page isn't converting, what to fix first on a page, how to get more signups or demo requests from a page, or whether paid traffic is landing on the right page."
license: MIT
compatibility: "Any AI agent that can read a web page or a screenshot. Analytics numbers (sessions and conversions by device and channel) make the scores sharper; a browser tool helps for the phone view."
metadata:
  title: "Page CRO audit"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "screenshot_page, web_research, query_pages, get_brand_context (Slate MCP); Screenshot, Web research, Pages and site analytics, and Brand Kit in the Slate app"
  homepage: "https://slatehq.com/skills/page-cro-audit"
  author: "Slate"
  version: "1.0.0"
---

# Page CRO audit

Reviews one page the way a buyer meets it, from the ad or search that sent them to the click on the main button, and returns a short list of fixes ranked by impact, confidence and effort. Generic audits produce thirty "add social proof" bullets with no proof that any of them matter. Here every finding points to something visible on the page or a number, every fix says exactly what to change, and each one comes with a decision: ship it now, test it first, or ship it and watch the numbers. In [Slate](https://slatehq.com) it also captures the page and reads its GA4 conversions, so the audit starts from evidence rather than opinion.

## When to use

- "Audit this landing page", "why isn't this page converting", "CRO review", "what should we fix first", "more demo requests from this page", "our paid traffic doesn't convert", "review the page before we scale spend".
- Homepages, campaign landing pages, feature and use-case pages, blog posts with a conversion goal, webinar and download pages.
- Not for the sign-up steps after the click: use `signup-flow-cro`. Not for a lead or demo form on its own: use `form-cro`. Not for the pricing page: use `pricing-page-cro`.
- Not for rewriting the whole page: use `landing-page-copy` after the audit, or `homepage-rewrite`.
- Not for checking a batch of ads against their pages: use `ad-landing-message-match`.

## What you need

Required:
- **The URL** (or screenshots of the full page if it isn't public).
- **The page's one job**: the action that counts as a conversion (demo request, trial start, purchase, download). If there are two, ask which one matters more.

Ask for, or assume and state:
- **Where the traffic comes from**, with one example: the ad, email or search query that sends most visitors. Without it, message match can't be checked; say so.
- **Numbers for the last 28 days**: sessions and conversions, split by device and by channel. Without numbers, the audit ranks by visible friction and confidence scores stay low (see the scoring reference).
- **Who the visitor is** and what they already know (cold, comparing, ready to buy).
- **Anything already tried**, past test results, heatmaps, session recordings, chat logs or sales objections.
- **Constraints**: brand rules, legal copy, what the team can change without engineering.

## Data and tools

- **In Slate:** Screenshot captures the full page and the first screen as a desktop visitor sees them. Web research reads the page copy and the pages of competitors that rank or advertise for the same thing. Pages and site analytics give GA4 sessions and key events (conversions) per page, which you can scope to one channel such as Paid Search. Brand Kit gives the audience, products and positioning, so don't ask for them.
- **With the Slate MCP server:** `screenshot_page` with `screenshot_type: "fullPage"` and again with `"aboveTheFold"` (add `wait_time` for slow pages); `web_research` with `action: "scrape"` for the copy; `query_pages` with `view: "list"`, `search` set to the page path, `date_range: {preset: "30d"}` and `filters.channel_group` for one channel's sessions and key events, then `view: "timeseries"` with that `page_id` to see whether conversions changed on a known date; `get_brand_context` for the brand. Screenshots are desktop captures of public pages only.
- **Without Slate:** the agent's web fetch for the copy, the user's screenshots, and a GA4 or analytics export. For the phone view, ask for phone screenshots or use a browser tool with a viewport about 390 pixels wide.

## Procedure

1. **Set the job and the visitor.** Write three lines: the page's one conversion, who arrives and from where, and the question they arrive with ("Can this replace our spreadsheet without IT?"). Everything below is judged against that question.
2. **Collect evidence before judging.** Capture the full page, the first screen on desktop and the first screen on a phone. Read the copy. Pull the numbers. Give each piece an ID in an evidence log: E1 a screenshot region, E2 a line of copy, E3 a number, E4 a customer quote. Findings later cite these IDs.
3. **Find where the page loses people, if numbers exist.** Compare conversion rate by device: a phone rate under half the desktop rate makes the phone view a suspect (B2B buyers often read on phones and convert later on desktop, so confirm with the phone screenshots before blaming the layout). Compare by channel: a paid rate far below organic usually points to message match or audience quality rather than the page's design. If form starts are tracked, compare starts to submits. Write what the numbers point to before looking at layout.
4. **Run the first-screen test.** From the first screen alone, on both desktop and phone, answer: what is it, who is it for, what do I get, what do I do next. Each question you can't answer is a finding.
5. **Walk the page in order** using `references/checklist.md`: message match, first screen, value and specificity, proof, objections, the call to action, friction, speed and the phone view, trust at the moment of action, and what happens after the click. For each problem write the element, what is wrong, the evidence ID, and the exact change ("replace 'Solutions for modern teams' with 'Close your books in 3 days, not 10'", not "clarify the value proposition"). Also note what works, so nobody "fixes" it.
6. **Decide whether the page is the problem.** If the audience is wrong, the offer is weak or the traffic was promised something else, say so first: page edits won't fix it. Point to `offer-design` or `ad-landing-message-match`.
7. **Score each fix** on impact, confidence and effort (1–5 each) using `references/scoring.md`. Priority = impact × confidence × effort, where effort 5 means least work. Confidence comes from the evidence type, not from how sure you feel.
8. **Give each fix a decision.** Ship: defects (broken links, wrong prices, errors, a call to action missing on phones) and low-risk fixes with strong evidence. Test: changes that are risky or contested and where the page has enough conversions (the rule is in the scoring reference). Ship and watch: everything else, compared before and after with the caveat that it isn't a controlled result. Never send a defect to a test.
9. **Cut the list.** At most seven fixes in "do first". Everything else goes to a backlog with its score. Write the report.

## Output

```markdown
## Page CRO audit: <URL>, <date>
Job: <conversion>. Traffic: <main source + example>. Data: <source, window> or "no numbers: ranked on visible friction".

### Verdict
<2–3 sentences: is the page the main problem, or the traffic or offer? The biggest leak in one line.>

### Do first (max 7)
| # | Element | Problem | Evidence | Change | I | C | E | Score | Decision | Metric to watch |

### Backlog
| Element | Change | Score | Decision |

### Working, leave alone
- <element>: <why, with evidence>

### Couldn't check
- <missing input> → <what it limits>

### Evidence log
E1 <screenshot region> · E2 "<copy>" · E3 <number, source, window> …
```

For every "Test" decision, add one line with the hypothesis and primary metric, and hand it to `ab-test-designer`.

## Quality checks

- Every finding cites at least one evidence ID; nothing rests on "best practice" alone.
- Every change is concrete enough to hand to a designer or writer without a meeting.
- The phone view was checked, and phone findings are marked as such.
- No fix promises a percentage lift; case-study lifts from other sites are not evidence for this one.
- Numbers name their source, date range and channel scope.
- Defects are marked Ship, never Test.
- "Do first" has seven items or fewer and they are sorted by score.
- What you couldn't check is listed, with what it means for the findings.

## Common mistakes

- **Advice without evidence.** "Add testimonials" is not a finding. "The demo button sits 2,400 pixels below the only customer quote (E4)" is.
- **Testing things that are broken.** A form that errors on Safari needs a fix, not an experiment.
- **Testing on pages without the traffic.** Detecting a 20% lift needs roughly 400 conversions per version; a page with 30 a month can't produce a result. Ship and watch instead.
- **Desktop only.** Paid social and many B2C pages are mostly phone traffic; audit the screen most visitors see.
- **Blaming the page for the traffic.** A strong page can't convert people the ad promised something else.
- **Button-colour tests.** Small cosmetic changes rarely move a result you can detect; test the offer, the headline, the proof and the friction first.
- **Thirty recommendations.** Long lists don't get shipped. Rank, cut to seven, keep the rest in the backlog.

## Related skills

- `landing-page-copy`: rewrite the copy once the audit says what's wrong.
- `form-cro`: the form on the page needs its own audit.
- `trust-signal-audit`: proof is the main gap and needs a full inventory.
- `ab-test-designer`: turn a "Test" decision into a plan with sample size and run time.
- `ad-landing-message-match`: check every ad against the page it sends people to.
- `core-web-vitals-triage`: speed is the main problem.
- `cta-optimizer`: button and call-to-action copy for every placement.
