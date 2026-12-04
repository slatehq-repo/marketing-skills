---
name: email-sequence
description: "Designs and writes a nurture sequence end to end: the trigger, the goal, who enters and who is kept out, then every email with its send time, its one job, the exit condition, two subject-and-preview pairs, the full copy, a plain-text version and the number it should move. Use when someone asks for a nurture sequence, a drip campaign, follow-up emails after a download, webinar or demo request, a short email course, a lead nurture flow, or what to send leads who aren't ready to buy."
license: MIT
compatibility: "Any AI agent. The offer, the audience and the email platform's name are enough to start; web fetch helps to read the signup page and every page the emails link to."
metadata:
  title: "Email sequence"
  category: "Email and lifecycle"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_pages, create_artifact (Slate MCP); Brand Kit, Web research, Pages and site analytics and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/email-sequence"
  author: "Slate"
  version: "1.0.0"
---

# Email sequence

Writes a nurture sequence people would choose to keep receiving: one trigger, one goal, and emails that each do one job and stop the moment the goal is reached. Every email comes as a build sheet any email platform can take: when it sends, who skips it, when the reader leaves, two subject-and-preview pairs, the copy, a plain-text version and the metric it is judged on. Generic prompts give five emails on a fixed calendar that keep selling after the reader has bought, branch on opens that Apple Mail inflates, and forget the unsubscribe line. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write a nurture sequence for people who download <asset>", "follow-up emails after the webinar", "a drip for demo requests that never booked", "turn this guide into a five-day email course", "what do we send leads who aren't ready".
- Prospects or subscribers who opted in but haven't bought. B2B or B2C.
- Not for new users of the product: use `onboarding-emails`. Not for trial users near the end of a trial: `trial-to-paid-emails`.
- Not for inactive users or former customers: `win-back-campaign`. Not for people who never opted in: `cold-email-sequence`.
- Not for a single newsletter issue: `newsletter-writer`.

## What you need

Required:
- **The trigger**: the one action that puts someone in the sequence (downloaded X, registered for Y, requested a demo and didn't book). One trigger per sequence.
- **The goal**: the one action that ends it (book a demo, start a trial, buy, reply).
- **The promise made at signup**: what the form or page told people they would get. The sequence must keep it.

Ask for, or assume and state:
- **Offer, proof and assets**: what is sold, prices an email may name, proof the team may use (customer names, results, quotes with permission), and posts or case studies to link. Default: no claim beyond the website; without assets, the emails teach in the body.
- **Sender**: a named person with a reply-to someone reads. Default: the founder at an early-stage company, otherwise the specialist the reader would trust. Never "noreply".
- **Email platform** (to write conditions in its terms) and **other email the reader gets** in the same weeks (to set a frequency cap).
- **Where readers are**: consent rules follow the recipient's country. Default: the strictest of the places named.
- **Past results**: click and conversion rates of earlier sequences, if any.

## Data and tools

- **In Slate:** Brand Kit gives voice, audience, pains, products and CTAs, so don't ask for them. Web research reads the signup page that made the promise and every page the emails will link to. Pages and site analytics shows GA4 sessions and key events from the email channel per landing page, so you can see which linked pages turn readers into leads. Artifacts holds the sequence for review.
- **With the Slate MCP server:** `get_brand_context` for voice, audience, products and CTA; `web_research` with `action: "scrape"` for the signup page and each linked page; `query_pages` with `view: "list"` and `filters.channel_group: ["Email"]` for email-driven sessions and key events per page; `create_artifact` to save the sequence document.
- **Without Slate:** paste the positioning (or a `product-marketing-context` file); the agent's web fetch reads the pages; click and conversion data come from the email platform's export.

## Procedure

1. **Write the brief in six lines**: trigger, goal, reader, promise made at signup, offer, sender. Put every open question in one message and confirm anything you inferred.
2. **Check consent and the law before writing.** In the EU and UK (GDPR with the ePrivacy rules and PECR) and Canada (CASL), marketing email needs consent or a narrow existing-customer exception, with a record of it; a form that only said "get the guide" covers sending the guide, not a nurture. In the US (CAN-SPAM), no prior consent is needed, but every marketing email needs honest headers and subject lines, a postal address and an opt-out honoured within 10 business days. If the basis is unclear, say so and stop at the plan.
3. **Pick the shape from the reader's distance to the goal.** Starting blueprints are in `references/sequence-blueprints.md`. Rules:
   - Close to the goal (demo requested, event attended): 3–4 emails over 5–10 days.
   - Further away (guide download, newsletter signup): 5–7 emails over 2–4 weeks.
   - Email 1 goes within minutes of the trigger and delivers what was promised.
   - Gaps widen as the sequence goes: day 0, 2, 4, 7, 11, 16, 21 is a starting point. B2B: weekdays, morning in the reader's time zone. B2C: test evenings and weekends.
   - The number of emails equals the number of distinct jobs. Stop when there is nothing new to say.
4. **Give every email one job**, in the order the reader needs to believe things before acting: deliver the promise → a quick win they can use today → the problem behind the problem → the approach that solves it (the product as one way, not the only way) → one specific customer story → the objection that stops most readers (price, effort, switching, risk) → a direct ask with a reason to act now that is true. Write the job and the one action for each email before any copy.
5. **Set the logic.**
   - **Exit**: the goal event removes the person at once, checked before every send, not only at the end.
   - **Branch on clicks, replies and product or CRM events, never on opens.** Example: clicked pricing in email 3 → skip to the direct ask; replied → stop and route the reply to a person.
   - **Suppress**: unsubscribed, bounced, complained, existing customers, anyone with an open deal, anyone in a higher-priority flow (onboarding, trial).
   - **Frequency cap**: at most one marketing email a day and about three a week per person across all flows, as a starting point; adjust from unsubscribe data.
   - **Re-entry**: once per 90 days per trigger, or never.
6. **Write each email.**
   - **Subject**: what the email gives, in plain words, about 50 characters or fewer so it fits a phone. Two variants that test one idea (a number against a question, the outcome against the topic). No fake "Re:" or "Fwd:", no capitals for shouting, no deadline that isn't real, nothing the body doesn't deliver.
   - **Preview text**: 40–90 characters that add to the subject, not repeat it. Without it, inboxes show the email's first line, often "View in browser".
   - **Body**: open with the reason you're writing. One idea. 60–200 words for most emails, up to 350 for a teaching email. Short paragraphs. One main link or button, repeated at most once. Signed by the named sender.
   - **Plain-text version**: the same words with links written out. Send HTML plus plain text; a note from a person (founder email, direct ask) often reads best as plain text alone.
   - **Personalisation**: only fields every contact has, each with a fallback ("Hi there").
   - **Footer**: who sent it and why ("You're getting this because you downloaded <asset>"), a postal address, and an unsubscribe link that works in one click without logging in. Bulk senders to Gmail and Yahoo also need the one-click unsubscribe header; confirm the platform adds it.
   - **Claims**: every number, quote and customer name comes from the user or a page read in this session. Otherwise write a `[placeholder]` and list it.
7. **Tag links** to your own site with UTMs: `utm_source=<platform>`, `utm_medium=email`, `utm_campaign=<sequence-name>`, `utm_content=<email-number>`, or the team's existing convention.
8. **Write the measurement plan.** Per email: click rate on delivered, unsubscribe rate, spam complaint rate. Per sequence: the share of entrants who reach the goal within 30 days, against a 5–10% holdout once more than about 1,000 people enter a month. Act on: unsubscribes above 0.5% on one email (rewrite or cut it), complaints above 0.1% (pause; check consent and frequency), clicks far below the other emails (change the email's job, not just its subject).
9. **Run the quality checks**, then hand over.

## Output

One sequence document in Markdown (or a sheet if asked). A filled-in example is in `references/worked-example.md`.

```markdown
## <Sequence name>
Trigger: <event> | Goal: <event> | Enters: <who> | Suppressed: <who>
Exit: <goal event, checked before every send> | Re-entry: <rule> | Cap: <rule>
Sender: <name, from address, reply-to> | Platform: <tool> | Consent basis: <basis, regions>

| # | Sends | Job | Action asked | Skip or branch | Judged on |
|---|-------|-----|--------------|----------------|-----------|

### Email 1: <job>
Sends: <delay after trigger, time window> | Only if: <...> | Exit if: <...>
Subject A / preview A: "<...>" / "<...>"
Subject B / preview B: "<...>" / "<...>"
Body: <copy>
Button or link: <text> → <URL with UTMs>
Plain text: <copy, links written out>
Judged on: <metric and target or baseline>

### Measurement plan
### Open items
- [placeholder]: <what is needed, from whom>
```

## Quality checks

- Every email has one job, one main action, a send time relative to the trigger, and the exit rule.
- The goal event stops the sequence before every send.
- No branch, score or "resend to non-openers" step depends on opens.
- Two subject-and-preview pairs per email; no subject promises more than the body gives; no fake reply or forward prefix; no invented deadline.
- Every email has a plain-text version with links written out.
- Footer on every email: sender, reason for receiving, postal address, working unsubscribe.
- Every claim, number, quote and customer name traces to the user or a page read this session; the rest are listed placeholders.
- Every link was fetched and works; UTMs follow one pattern.
- The consent basis and the regions are written down.

## Common mistakes

- **Calendar-only sequences.** The reader books on day 3 and gets "still thinking it over?" on day 10. Exit on the goal.
- **Branching or judging on opens.** Apple Mail preloads images and some inboxes block them, so opens are inflated in one place and missing in another. Use clicks, replies and goal events.
- **Selling in email 1.** The reader came for what the form promised. Deliver it first.
- **Every email about the product.** Teach, then prove, then ask.
- **Fake urgency and "Re:" subjects.** They lift one send, raise complaints and can break consumer-protection rules on misleading subject lines.
- **One sequence for every lead.** A demo request and a guide download are at different distances from buying. One sequence per trigger.
- **Replies going nowhere.** A nurture that sends from "noreply" teaches readers not to answer the one email that matters.

## Related skills

- `onboarding-emails`: the sequence for people who signed up for the product.
- `trial-to-paid-emails`: the emails around the end of a trial.
- `win-back-campaign`: inactive subscribers, users or former customers.
- `lifecycle-map`: where this sequence sits among every other flow, and which one wins when two overlap.
- `email-deliverability-audit`: check authentication and list health before a new sequence goes live.
- `lead-magnet-builder`: the asset that feeds the sequence.
- `newsletter-writer`: the regular issue readers move to after the sequence ends.
