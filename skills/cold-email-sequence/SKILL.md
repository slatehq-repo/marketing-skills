---
name: cold-email-sequence
description: "Writes a cold email sequence of three to five plain-text emails, each under 100 words with one ask, opened by a real and dated trigger (or an honest problem-led line when there is none), with send days, threading, exit rules, an opt-out line in every email and a compliance check for the US, EU, UK and Canada. Use when someone asks for a cold email, an outbound sequence, cold outreach to a list, follow-ups for a cold email, a prospecting cadence, or why nobody replies to their cold emails."
license: MIT
compatibility: "Any AI agent. The audience, the offer and one proof point are enough to start; web search and fetch help to verify each trigger at its source. Sending needs the team's own email or outreach tool."
metadata:
  title: "Cold email sequence"
  category: "Sales enablement, ABM and outbound"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_sheet, edit_sheet_rows (Slate MCP); Brand Kit, Web research, Sheets, Knowledge Base and Outreach in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/cold-email-sequence"
  author: "Slate"
  version: "1.0.0"
---

# Cold email sequence

Three to five short emails a stranger might actually answer: each under 100 words, plain text, one ask, and a first email that opens with something true and recent about the reader's company, checked at its source. Every follow-up adds a new angle instead of "just bumping this", every email carries an opt-out, and the sequence stops the moment someone replies. Generic prompts produce 200-word pitches with invented compliments; this skill produces the email a careful salesperson would write, and the rules that keep it legal and out of the spam folder. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write a cold email to …", "build an outbound sequence for heads of finance", "follow-ups for this cold email", "nobody replies to our cold emails", "rewrite our outbound copy".
- A new segment, a new offer, or a sequence whose reply rate has dropped.
- Not for emails to people who signed up or asked for something: use `email-sequence`.
- Not for opening lines researched one by one across a big list: use `personalization-at-scale`, then drop the lines into this sequence.
- Not for LinkedIn steps: use `linkedin-outreach-campaign`.
- Not for answering replies: use `outreach-reply-handler`.

## What you need

Required:
- **Who**: one segment per sequence, as role + company type + situation ("finance leads at 100–1,000 person logistics companies that are hiring in accounts payable").
- **The offer and one proof point**: what you sell in a sentence, and one result you're allowed to cite (customer, number, period).
- **The ask**: a reply to a question (default), a resource, or a short call.
- **Where recipients are**: countries decide the legal rules in step 7.

Ask for, or assume and state:
- **The trigger** per company or for the whole segment (step 2). If none, write the problem-led version.
- **The sender**: a real person's name, role and the company's postal address.
- **Where the list came from**: a source you can name. No source, no sending.
- **Length**: four emails by default; three when the tool caps follow-ups at two.

## Data and tools

- **In Slate:** Brand Kit gives the product, audiences with their pains and objections, and calls to action; it holds no proof points, so ask for the result you may cite, or find a case study in the Knowledge Base (app only). Web research reads the page behind each trigger (news item, careers page, launch post) so the date and facts are checked. Sheets keep one row per prospect with the trigger, its source and its date. Outreach (app only) can send the sequence once you approve it: it sends from a separate address it helps set up and warms up gradually, writes each person's emails from your instructions, sends a first email plus up to two follow-ups, and stops on reply.
- **With the Slate MCP server:** `get_brand_context` for product, audience and calls to action; `web_research` with `action: "google_search"` to find triggers and `action: "scrape"` to read the source page; `create_sheet` and `edit_sheet_rows` to keep the trigger per prospect. Sending isn't available through MCP.
- **Without Slate:** paste your positioning and proof; the agent's web search and fetch verify triggers; send from the team's sequencing tool.

## Procedure

1. **Fix the segment and the problem.** One sentence each. If two problems compete, write two sequences.
2. **Find a real trigger.** A trigger is a dated, checkable event that makes the problem likely now. In order of strength: open roles tied to the problem (their careers page, open now); a new leader in the buying team (company announcement, last 6 months); funding, acquisition or expansion (last 6 months); a launch or a move into a new market (last 6 months); a regulation or deadline that applies to them. Open the source and record URL and date. Older than the window, not on the source page, or about a namesake: no trigger. Never use tracking (site visits, email opens) as a trigger, and never imply you know something you don't.
3. **No trigger? Go problem-led.** Open with an honest, segment-level observation ("Finance teams at companies of <Company>'s size often approve invoices from a shared inbox"). Never fake a personal detail to fill the gap.
4. **Shape the sequence.**

   | Email | Day | Thread | Job | Words |
   |---|---|---|---|---|
   | 1 | 0 | new | Trigger → likely problem → one proof → one question | 50–90 |
   | 2 | 3 | same | A second angle: the cost of the problem, or a sharper insight | 40–70 |
   | 3 | 8 | new subject | A resource or a short customer story, offered, not attached | 40–80 |
   | 4 | 15 | same as 3 | Close the loop politely; leave the door open | 25–50 |

   Three emails: drop email 2, or in a tool limited to two follow-ups send them 3 and 5 days apart. Five emails: add a referral ask at day 11 ("Is someone else the right person for invoice approvals?") only for buying committees with several roles. Never more than five.
5. **Write each email.**
   - Under 100 words in the body, not counting signature and opt-out line.
   - Plain text: no images, no attachments, no tracking pixel, at most one link, none in email 1.
   - Subject: two to four lowercase words that look like an internal note ("ap hiring"). No fake "Re:" or "Fwd:", no first name, no urgency.
   - First line about them, not you. More "you" than "we".
   - One ask per email, answerable in one line. No 30-minute meeting request in email 1.
   - Every number is one you can source; every customer named has agreed.
   - Stands alone: someone who reads only email 3 still understands it.
   - Banned: "I hope this finds you well", "I came across your profile", "loved your post", "just following up", "quick question" as an opener.
6. **Add the footer to every email.** Sender's name and role, company, postal address, and an opt-out line: "Not relevant? Reply 'no' and I won't email again." For EU and UK recipients, add where you got their details or a link to a privacy notice that says so.
7. **Check the rules where recipients are.** A checklist, not legal advice:

   | Recipients in | Minimum |
   |---|---|
   | US (CAN-SPAM) | Truthful From and subject; don't disguise a sales email; postal address; an opt-out that works for at least 30 days, honoured within 10 business days |
   | EU (GDPR and national rules) | Legitimate interest written down (why this role, why relevant, why they'd expect it); say where you got their details at first contact; stop at the first objection. Some countries, Germany among them, require prior consent even for business addresses: leave them out unless counsel says otherwise |
   | UK (PECR, UK GDPR) | Allowed to company addresses with identification and an opt-out; sole traders and some partnerships need consent |
   | Canada (CASL) | Consent needed; implied consent can cover an address the person published openly, with no "no marketing" note, when the email concerns their role; unsubscribe works for 60 days, honoured within 10 business days |

   Work addresses only. No scraped personal addresses, nothing taken from LinkedIn, no bought list without a stated source and legal basis. Verify every address before sending.
8. **Set exit rules.** Any reply stops the sequence for that person; an out-of-office with a return date pauses it. "Not interested" and "stop" end it for good and go on the suppression list. A bounce removes the address. A meeting booked by anyone at the account stops the others there.
9. **Set the test.** Judge replies, not opens. Wait for 150–200 people per version before deciding, change one thing at a time, and stop the sequence if bounces pass 2% or anyone complains about spam more than once a week.

Two full worked sequences (trigger-led and problem-led) and a before-and-after rewrite are in `references/sequence-examples.md`. Read it before writing the first draft.

## Output

```markdown
## Cold sequence: <segment>, <offer>
Trigger: <type> (window <N> months) · Ask: <…> · Recipients: <countries> · Sender: <name, role>
Exit: reply stops · opt-out suppresses · bounce removes · meeting at account stops others

### Email 1 · day 0 · new thread · <N> words
Subject: <…>
<body>
<signature, postal address, opt-out line>

### Email 2 · day 3 · same thread · <N> words
…

### Per-prospect fields
| Name | Company | Trigger | Source URL | Date | Merge check |

### Compliance
<country>: <what was checked>
```

## Quality checks

- Each body is under 100 words, plain text, with one ask.
- Every trigger has a URL and a date inside its window; no row uses a trigger that failed the check.
- Every email has the sender's name, postal address and an opt-out line.
- No invented compliment, statistic, customer or deadline.
- Each email makes sense on its own; no "just following up".
- Subjects are short and honest; no fake reply prefixes.
- The country rules in step 7 were checked and excluded recipients are removed.
- Merge fields render correctly in five sample rows.

## Common mistakes

- **The 200-word pitch.** Nobody reads a stranger's paragraph three. Cut to the trigger, the problem, one proof and one question.
- **Fake personalisation.** "Loved your recent post" when nobody read it gets the email deleted and the sender remembered.
- **Old triggers.** Congratulating a funding round from last year tells the reader the email is automated.
- **Five follow-ups saying the same thing.** Each one needs a new angle, or it's noise.
- **No opt-out.** Illegal in most markets and the fastest way to spam complaints.
- **Measuring opens.** Privacy features make open rates unreliable; tracking pixels also hurt delivery. Count replies.
- **Sending from the main domain.** A cold campaign that goes wrong can damage the domain your invoices and newsletters use.

## Related skills

- `personalization-at-scale`: a sourced opening line per prospect.
- `account-research-brief`: research for the top accounts before email 1.
- `abm-target-list`: decide which accounts get the sequence.
- `linkedin-outreach-campaign`: add LinkedIn steps alongside the emails.
- `outreach-reply-handler`: what to do with the replies.
- `email-deliverability-audit`: authentication and domain health before the first send.
- `objection-handling-guide`: answers for the objections replies raise.
