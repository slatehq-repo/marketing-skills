---
name: linkedin-outreach-campaign
description: "Sets up, launches and runs a LinkedIn outreach campaign in Slate's Outreach: one measurable goal, who to contact and the honest reason to contact them, email plus LinkedIn or LinkedIn only, a connection note and a follow-up message that read like a person wrote them, the approval level, spending limit and length, a sample approved before launch, then a daily check with an update and a final summary. Keeps volume modest and stops on every reply. Use when someone asks to run LinkedIn outreach, a LinkedIn campaign, connection requests to a list, LinkedIn prospecting, to add LinkedIn to an email campaign, or how a LinkedIn campaign is doing. Requires Slate (slatehq.com): Outreach, with a LinkedIn account connected through the workspace's outreach provider."
license: MIT
compatibility: "Requires Slate's Outreach in the Slate app, with a LinkedIn account connected through the workspace's LinkedIn outreach provider. Not available through the Slate MCP server. Without Slate, the method (targeting, copy, pacing, stop rules) works in any outreach tool or by hand."
metadata:
  title: "LinkedIn outreach campaign"
  category: "Sales enablement, ABM and outbound"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Outreach, Brand Kit, HubSpot sync and Knowledge Base in the Slate app; get_brand_context (Slate MCP) for drafting only"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/linkedin-outreach-campaign"
  author: "Slate"
  version: "1.0.0"
---

# LinkedIn outreach campaign

A LinkedIn campaign a busy person would accept and answer: the right people, a reason that is true for each of them, a connection note with no pitch and a follow-up that asks one easy question. In Slate's Outreach, Cowork sets the campaign up with you, launches it only on your go-ahead and checks it every morning. This skill covers the decisions that decide the result: who, why now, what the messages say, how much to spend, and when to stop.

> **Requires Slate.** This skill runs on Outreach from [Slate](https://slatehq.com), the AI marketing platform, with a LinkedIn account connected through your workspace's LinkedIn outreach provider. It runs inside the Slate app (Outreach isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Run a LinkedIn outreach campaign", "send connection requests to these 200 people", "LinkedIn prospecting for heads of content", "add LinkedIn to our email campaign", "how is the LinkedIn campaign doing?"
- Not for picking the accounts: use `abm-target-list`.
- Not for email-only outbound: use `cold-email-sequence`.
- Not for answering the replies: use `outreach-reply-handler`.
- Not for posts on the sender's profile: use `linkedin-post-writer`. Not for paid LinkedIn: use `linkedin-ads-plan`.

## What you need

Required:
- **The goal** in one sentence with a number and a deadline: "8 meetings with heads of content at B2B software companies of 50–500 staff in 30 days". Plus what counts as a win (a positive reply, a meeting booked).
- **The offer**: the one thing people get for replying (a short audit, a benchmark, a conversation with a peer, a trial). Start from Brand Kit's products and calls to action when they're set.
- **The sender**: whose LinkedIn account sends. A real person whose profile backs up what the messages say.

Ask for, or assume and state:
- **People**: your own list (a CSV or a CRM list), people Outreach finds, or your list first and then more. Default: your list first.
- **Channels**: email and LinkedIn (default) or LinkedIn only.
- **Approval**: approve every first message (default for a first campaign or a new persona), approve every message and reply, or approve a sample and let it run.
- **Length and spending limit**: default 30 days; the limit comes from the forecast in step 6.

## Data and tools

- **In Slate:** Outreach runs the campaign. Cowork saves the goal and brief as you answer; imports your list (people under your do-not-contact rules are never added, people contacted recently wait) or finds people who match and checks their work emails; writes the messages from your instructions; forecasts how many people the goal needs and what it will cost; and launches after you approve. LinkedIn steps go out through the LinkedIn outreach provider connected to your workspace, from a LinkedIn account the team connected there, paced within that provider's daily limits. With email and LinkedIn together the order is fixed: the email on day 0, a LinkedIn invite on day 3 to people who haven't replied, an email follow-up on day 5, and a LinkedIn message once the invite is accepted. People without an email start on LinkedIn, a bounced email moves the person to LinkedIn, and a reply on either channel stops the other. The campaign stops by itself at the goal, the last day or the spending limit. Brand Kit gives products, audiences and calls to action; a result you may cite comes from you or the Knowledge Base. HubSpot sync shows who is already a customer or in an open deal.
- **With the Slate MCP server:** Outreach isn't available through MCP yet; use the Slate app. `get_brand_context` can supply products, audiences and calls to action while drafting.
- **Without Slate:** any outreach tool, or by hand from the sender's own account. The method is the same; you do the pacing, the stop-on-reply and the daily review yourself.

**Ground rules.** Keep volume modest and messages personal, and stop at the first warning from LinkedIn. Never state, guess or promise a number of invites a day. Use the sender's real account, never a made-up profile, and never scrape LinkedIn. The people are identifiable individuals: contact them only about their work, and treat "not interested" as final.

## Procedure

1. **Write the goal and the win.** One sentence each, with a number and a date. If the goal is "awareness", push back: outreach is measured in replies and meetings.
2. **Define the people and the reason.** One persona per campaign: a title family, a company type and one situation. Write the reason to contact in one line that is true for every person on the list ("you run content at a B2B software company, and buyers now ask AI assistants for vendor shortlists"). If it's true for only some, split the list.
3. **Bring in the people.** Your own list: before going on, note how many have no email, how many are on do-not-contact, how many were contacted recently; take out customers and open deals unless their owner agrees. People Outreach finds: describe them in words (role, company type, size, region), then check the first ten by hand. If fewer than eight of ten fit, tighten the description before finding more.
4. **Choose channels.** Email and LinkedIn for most B2B lists. LinkedIn only when most people have no known work email or the persona lives on LinkedIn (founders, recruiters, creators).
5. **Write the texts.**
   - **Connection note** (optional): one or two sentences, under 280 characters, no link, no pitch. Who you are and the honest reason. A blank invite beats a generic or salesy note.
   - **Message after acceptance**: three short sentences in plain text. Context, one thing useful to their role, one question they can answer in five seconds. No link unless they asked. The same offer as the email.
   - **Placeholders**: first name plus at most one other (job title or company). A placeholder the campaign can't fill blocks the launch.
   - **Never**: "loved your post", "came across your profile and was impressed", anything implying you read or watched something nobody did, mentions of profile views or site visits, invented deadlines.

   Example note: "Hi {FIRST_NAME}, I work with content leads at B2B software companies on how their brand shows up in AI assistants' answers. Would be good to connect."
   Example message: "Thanks for connecting, {FIRST_NAME}. We put together a one-page check of which sources AI assistants cite when buyers ask about <category> tools. Want me to send the one for {COMPANY}?" Offer a per-company asset only if the campaign really produces one.
6. **Set approvals and limits.** For a first campaign or a new persona, approve every first message; once a campaign has shown the messages are right, the next one can run on an approved sample. Read the forecast (people, spend, weeks) and set the spending limit and end date. If the forecast says the goal won't fit, change one thing (more people, more days or a smaller goal) instead of launching and hoping. If you choose to approve only a sample, replies go out on their own too, except ones about money or commitments, legal or hostile replies, questions about whether they're talking to an AI, and unsure cases, which wait for you; decide whether that suits this audience.
7. **Review the sample** against the quality checks, on a phone-sized screen. Approve only messages you'd be glad to receive.
8. **Launch on your go-ahead**, and only then.
9. **Read the daily update.** Cowork posts what it did, what happens next and anything waiting for you. Rules of thumb, judged only after enough volume:
   - Acceptance under 20% after 100 invites: the persona or the sender's profile doesn't fit. Check targeting and the profile headline before rewriting.
   - Replies under 5% of accepted connections after 50 messages: the message or the offer. Change one thing.
   - More than one reply in a week asking how you got their details or calling it spam: pause and review the list and the copy.
   - The sender's LinkedIn disconnected: LinkedIn steps wait while email continues. Reconnect it with the provider; don't switch to someone else's account.
10. **Close out.** Read the final summary: which people and which messages got replies, and one change for next time. Confirm wins yourself; a polite "thanks, not now" is not a win.

## Output

```markdown
## LinkedIn campaign: <name>
Goal: <N> <wins> from <persona> in <N> days · Win = <definition> · Sender: <name>'s LinkedIn
Channels: <email + LinkedIn / LinkedIn only> · Approval: <level> · Limit: <amount> · Stops: goal, <date> or limit

### People
<N> people from <source>. Removed: <N> customers or open deals, <N> do-not-contact, <N> contacted recently.
Reason to contact (true for everyone): "<line>"

### Messages
Connection note (<N> characters): "<text>"
After acceptance: "<text>"
Email and follow-up: <subject> / <body>

### Weekly read
| Week | Invites | Accepted | Replies | Positive | Wins | Change made and why |
```

## Quality checks

- The goal has a number, a deadline and a win definition.
- The reason to contact is true for every person on the list.
- The note is under 280 characters with no link and no pitch; the message is three sentences or fewer and asks one question.
- Placeholders: first name plus at most one other, all fillable.
- No fake familiarity, no tracking mentions, no claims or numbers without a source.
- The sender is a real person whose profile supports the message.
- Customers, open deals and do-not-contact people are out.
- A spending limit and an end date are set; a reply on any channel stops the sequence.

## Common mistakes

- **Pitching in the connection note.** It reads as spam and gets ignored or reported.
- **"Thanks for connecting! We help companies like yours…"** the minute someone accepts. Start a conversation instead.
- **Volume over fit.** Huge lists bring ignored invites and a poor reputation; a smaller right list gets more replies.
- **Four personas in one campaign.** One reason can't be true for all of them.
- **Counting acceptances.** An accepted invite is permission to message, not interest.
- **Promising a daily invite number.** The provider and LinkedIn set the pace.
- **Changing three things at once.** Then nobody knows what worked.

## Related skills

- `abm-target-list`: decide which accounts the people come from.
- `account-research-brief`: research tier 1 accounts before reaching out.
- `cold-email-sequence`: the email half of the campaign.
- `personalization-at-scale`: a sourced first line for each person.
- `outreach-reply-handler`: classify and answer the replies.
- `linkedin-post-writer`: posts that make the sender's profile worth accepting.
