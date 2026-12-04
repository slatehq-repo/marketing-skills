---
name: crisis-comms-plan
description: "Writes the crisis communications plan before it's needed, and runs it when it is: a severity ladder with clear triggers, named roles with backups, the first-hour checklist (confirm facts, pause scheduled posts and ads, one spokesperson, a holding statement with a next-update time), pre-approved holding statements per scenario, the order in which employees, affected customers, partners, regulators and press hear it, channel and approval rules, what never to say, and the close-out and review. Use when someone asks for a crisis comms plan, a crisis playbook, a holding statement, how to respond to an outage, data breach, lawsuit, layoffs, a viral complaint or negative press, or what to say publicly about an incident."
license: MIT
compatibility: "Any AI agent. Web search helps to see how a live story is spreading; nothing else is needed. Legal counsel must review statements about breaches, injuries, lawsuits and regulators."
metadata:
  title: "Crisis comms plan"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, query_sentiment, create_artifact (Slate MCP); Brand Kit, Web research, Live AI search, AI Tracker, Slack and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/crisis-comms-plan"
  author: "Slate"
  version: "1.0.0"
---

# Crisis comms plan

Produces the plan a team opens at 2 a.m. when something has gone wrong: who decides, who speaks, what is said in the first hour, to whom and in what order. It has two modes. Planning mode writes the playbook ahead of time, with holding statements already approved for the incidents most likely to happen to this business. Live mode takes a real situation, sets its severity, and produces the first statements and the next 24 hours of communication. Both follow the same rules: facts before speed, speed before polish, one voice, and a promised next update that is always kept. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- Planning: "write our crisis comms plan", "crisis playbook", "what do we do if we get breached?", "holding statements we can approve now", "who speaks for us in an incident?"
- Live: "our product is down, what do we say?", "draft a holding statement", "a journalist is asking about the lawsuit", "a complaint about us is going viral", "how do we announce layoffs?"
- Not for the internal incident note to staff on its own: use `internal-comms`.
- Not for replying to one angry review: use `review-reply-writer`.
- Not for watching coverage day to day: use `pr-monitoring`; it feeds the triggers here.

## What you need

Required (planning mode):
- **The business**: what it sells, to whom, where, and what customers depend on it for.
- **People**: the executive who approves, the spokesperson and a backup, a comms lead, legal counsel (internal or external), the support lead, and the security or engineering lead.
- **Channels you own**: status page, customer email, in-app messages, social accounts, newsroom, support macros, employee chat.

Required (live mode):
- **What happened**, what is confirmed and what isn't, when it started, who is affected and how many (or "unknown"), what has been done, and what has already been said publicly.

Ask for, or assume and state:
- **Regulated obligations**: data protection, financial, health or safety rules that set notification deadlines. Default: flag for legal; never set legal deadlines yourself.
- **Scenarios** most likely for this business. Default list in step 2.
- **Languages and regions** where statements must go out.

## Data and tools

- **In Slate:** Brand Kit gives voice, products and audiences. Web research searches the news and reads articles to see how far a story has spread. Live AI search shows what ChatGPT, Perplexity, Gemini and Google's AI answers say about the incident when people ask; AI Tracker sentiment shows whether the incident has entered how AI engines describe the brand over the following weeks. Slack (app only) reads the incident channel and can post the approved internal update after approval. Artifacts keep the plan and every version of every statement.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` and the brand plus incident terms to gauge spread, `action: "scrape"` to read a specific article, and `action: "llm_search"` with a `query` such as "is <brand> down" or "<brand> data breach" to see current AI answers; `query_sentiment` with `view: "themes"` and `dateRange: 30` after the incident; `create_artifact` for the plan and statement log. Slack is in the app only.
- **Without Slate:** paste the incident facts and any coverage; use the agent's web search to check spread. AI-answer checks need each engine's interface.

## Procedure

1. **Set the severity ladder.** Level 1, watch: limited, internal or a few customers, no public attention; support handles it with a macro. Level 2, respond: noticeable customer impact or growing public attention (complaints spreading, one outlet asking); comms lead runs it, holding statement on owned channels. Level 3, full response: broad outage, security or personal-data incident, safety issue, legal or regulatory action, executive conduct, layoffs, or national press; executive owner, legal in the room, all stakeholders. Write a trigger for each level that anyone can apply, and a rule: when unsure between two levels, take the higher one.
2. **Pick the scenarios.** Choose the 5 to 8 most likely for this business: service outage, security or data incident, product defect or safety issue, billing error, executive or employee misconduct, layoffs or restructuring, legal or regulatory action, a viral complaint or public dispute, misinformation about the company, a partner's or supplier's failure. For each: likely level, owner, first facts to confirm, who must be told first.
3. **Name the roles.** Incident owner (decides), comms lead (drafts and sequences), spokesperson (the only public voice) and backup, legal reviewer, support lead (macros, inbox), technical lead (facts and timeline), scribe (timestamped log). One person can hold two roles in a small team; the spokesperson and incident owner each need a named backup.
4. **Write the first-hour checklist.** (a) Confirm what is known, unknown and being checked, in writing. (b) Pause scheduled social posts, promotional emails and ads; a cheerful promotion running next to bad news makes it worse. (c) Name the spokesperson; everyone else refers questions to them. (d) Publish the holding statement on the channel where affected people look first, with a time for the next update. (e) Brief employees and support with what to say and where to send questions. (f) Legal decides on regulatory and contractual notices and their deadlines. (g) Start the log.
5. **Draft the holding statements.** One per scenario, using the patterns in `references/holding-statements.md`: what happened in plain words, who is affected as far as you know, what you're doing, what people should do now, and when the next update comes. Get them approved in planning mode, with blanks only for facts.
6. **Set the order and channels.** Affected customers and employees hear it before, or at the same moment as, the press; never from the press first. Typical order: incident team, employees and support, affected customers, partners, regulators (on legal's timetable), public channels and press. Match the channel to where people look: status page for outages, direct email for data incidents, all-hands plus written note for layoffs, the same platform as a viral complaint for the reply.
7. **Write the approval rule.** Level 2: comms lead drafts, incident owner approves, 30 minutes maximum. Level 3: add legal; approvals in under an hour or the holding statement goes out as approved in planning. Nothing goes out without the incident owner's yes.
8. **Write the rules on what never to say.** No speculation about cause or scale; no blame on customers, a vendor or an employee before facts are confirmed; no "no comment" (say what you can't confirm yet and when you will); no minimising words ("only a small number") without numbers; no promises you can't keep ("this will never happen again"); no personal data about anyone involved; no deleting critical posts or reviews.
9. **Plan updates and close-out.** Updates at the promised times, even if nothing changed ("still investigating, next update at 4 p.m."). Close with a resolution message: what happened, the impact, what was fixed, what changes, and a contact. For level 3, publish a post-incident summary once facts are final.
10. **Review and rehearse.** After every level 2 or 3 incident: a timeline, what worked, statement timing against promises, and changes to the plan. Rehearse one scenario twice a year with the named people, using a timed tabletop exercise.

In live mode, run steps 1, 4, 5, 6 and 9 against the facts given; mark every unconfirmed fact as unconfirmed in the draft, and give the next three updates with times.

## Output

Planning mode, a plan of 4 to 8 pages:

```markdown
# Crisis communications plan: <company>, v<n>, <date>
1. Severity ladder: | Level | Triggers | Owner | First action | Update cadence |
2. Roles: | Role | Name | Backup | Phone |
3. First-hour checklist
4. Scenarios: | Scenario | Likely level | First facts to confirm | First audience | Statement ref |
5. Holding statements (approved): one per scenario
6. Audience order and channels: | Audience | Channel | Who sends | When |
7. Approval rules and time limits
8. Never say
9. Close-out template and review template
10. Rehearsal dates
```

Live mode: severity and why; confirmed, unconfirmed, unknown; the holding statement per channel; the internal note; support macro; the next three update times; open decisions for the incident owner.

## Quality checks

- Every level has a trigger anyone can apply, an owner and an update cadence.
- Every role has a named person and a backup.
- Every statement says what people should do now and when the next update comes.
- No statement speculates, blames or states an unconfirmed fact as fact.
- Affected people hear before the press in every sequence.
- Statements about breaches, injuries, lawsuits or regulators are marked for legal review.
- Paused promotions are listed with who restarts them and when.

## Common mistakes

- **Waiting for all the facts.** Silence fills with other people's version. Say what you know, what you don't, and when you'll say more.
- **Several voices.** Two executives posting different versions is a second crisis. One spokesperson.
- **Missing the promised update.** A missed "next update at 3 p.m." does more damage than the incident. Post on time, even with no news.
- **Legalese or minimising.** "A limited subset of users may have experienced degraded service" reads as hiding. Use plain numbers.
- **Promotions running on autopilot.** Pause scheduled posts, emails and ads in the first hour.
- **Forgetting employees.** Staff who learn from the news repeat rumours to customers.

## Related skills

- `pr-monitoring`: daily coverage that triggers level checks.
- `internal-comms`: the employee note and the post-incident write-up.
- `review-reply-writer`: replying to reviews that follow an incident.
- `press-release`: the formal statement or post-incident release when one is needed.
- `ai-brand-narrative-audit`: whether the incident is still in AI answers weeks later.
- `social-listening-digest`: what people say on Reddit and the open web during and after.
