---
name: jtbd-interview-guide
description: "Plans a jobs-to-be-done interview round: the decision it must inform, who to talk to (recent switchers, plus lost deals and churned customers for contrast), how many, a recruiting plan with sources, screener and outreach messages, consent and recording wording, and a timeline script that rebuilds a real purchase from the first thought to the first weeks of use, with probes for the push, pull, anxiety and habit behind the switch, plus a note sheet ready for synthesis. Use when someone asks for a jobs-to-be-done (JTBD) interview guide, customer interview questions, a switch interview script, how to recruit customers for interviews, why customers really buy, or a plan to talk to churned customers."
license: MIT
compatibility: "Any AI agent. A customer list or CRM export helps choose recent buyers to recruit; in Slate, the Brand Kit and synced CRM deals shape the screener and the recruiting list."
metadata:
  title: "Jobs-to-be-done interview guide"
  category: "Customer research and voice of customer"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context (Slate MCP); Brand Kit, HubSpot sync and Calls in the Slate app"
  homepage: "https://slatehq.com/skills/jtbd-interview-guide"
  author: "Slate"
  version: "1.0.0"
---

# Jobs-to-be-done interview guide

Writes the plan and the script for a round of jobs-to-be-done interviews: who to talk to, how to reach them, what to say to get consent, and a script that rebuilds the story of one real purchase from the first thought to the first weeks of use. Generic interview guides ask people what they want; this one asks what they did, when and why, which people remember far more reliably than their opinions. Every section of the script maps to a question the research must answer, and the note sheet is built so the interviews can be synthesised without re-listening to every recording. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your ICP, audiences and competitors.

## When to use

- "Write a jobs-to-be-done interview guide", "customer interview questions", "a switch interview script", "how do I recruit customers for interviews?", "why do people really buy from us?", "plan interviews with churned customers".
- Before positioning, messaging, pricing or ICP decisions; when reviews and win-loss data show what happened but not why; when entering a new segment.
- Not for making sense of interviews already done: use `interview-synthesis`.
- Not for a questionnaire sent to many people: use `survey-designer`.
- Not for an interview that becomes a customer story: use `case-study-writer`.
- Not for checking which message lands: use `message-testing-panel`.

## What you need

Required:
- **The decision** the research informs (positioning, ICP, pricing, a launch, churn), with 3–5 research questions under it. If the user has none, propose them and confirm.
- **The moment to study**: usually a recent purchase. For contrast, add lost deals (chose something else), churned customers, or people who stayed with the old way.

Ask for, or assume and state:
- **How many**: default 8–12 interviews per segment; 6–8 when the segment is tight. Stop early when the last two or three add no new forces.
- **Length and format**: 45-minute video call, recorded with consent, one interviewer and one note-taker.
- **Incentive**: budget and any company policy on gifts.
- **Interviewer**: someone who is not the account owner or the rep on the deal.
- **Region**: data protection rules differ; for the EU and UK, say how recordings are stored and for how long.

## Data and tools

- **In Slate:** Brand Kit gives the ICP, audiences and competitors, which set the screener and the alternatives to probe. HubSpot sync (app only) lists recently closed-won and lost deals with company size and contacts, and churned customers if your team records churn there, which becomes the recruiting list. Calls (app only) shows how these buyers described the problem on sales calls, so the script uses their words rather than yours. Drafting the outreach is part of this skill; sending it stays with the user.
- **With the Slate MCP server:** `get_brand_context` for the ICP, audiences and competitors. CRM and call data aren't available through MCP; paste the customer list.
- **Without Slate:** a CRM export of deals closed in the last 90 days, plus churned and lost lists; for self-serve products, recent sign-ups who paid. The user's notes on the ICP and competitors.

## Procedure

1. **Write the decision and the research questions.** Every section of the script must serve one of them; cut anything that doesn't.
2. **Pick the people.** Recent switchers first: bought or switched within the last 90 days, at most six months ago, while they still remember the steps. Talk to the person who drove the decision, not only a daily user; in B2B, add a second person from the same buying group when you can. Add contrast groups if the decision needs them (lost deals, churned, stayed put).
3. **Plan recruiting.** List the sources and how many contacts each gives. Expect most invitations to go unanswered: invite three to five people for every interview you need. Write a short screener (3–5 questions) that confirms the person made the decision and the timing fits. Write the invitation from a named person, honest that it is research and not a sales call, with the incentive and the time needed. Templates are in `references/switch-interview-script.md`.
4. **Write the consent wording.** Before the call: what the interview is for, that it will be recorded if they agree, that quotes are anonymised unless they agree otherwise, who sees the recording and when it is deleted, and that they can skip any question or stop. At the start of the recording, ask again and get a clear yes. Never recruit anyone who asked not to be contacted.
5. **Build the script** from the timeline in the reference: warm-up, first thought, passive looking, active looking, deciding, first use, today. Under each, the forces to listen for: the push of the old situation, the pull of the new one, the anxiety about switching and the habit of the present. Time-box each section.
6. **Adapt it.** Put in the category's words and the real alternatives (from the Brand Kit, calls or the user). Remove your product's name from the questions in the first half so you don't lead; let the interviewee name it. For churn or lost-deal interviews, use the variants in the reference.
7. **Make the note sheet** (in the reference): participant code, segment, outcome, timeline events with approximate dates, the four forces, alternatives considered, a draft job statement and the best quotes with timestamps. It feeds `interview-synthesis` directly.
8. **Pilot.** Run the script once with a colleague, then treat the first real interview as a pilot and fix questions that confused or led.
9. **Set the rhythm.** A 15-minute debrief after each interview; a short check after every three: new forces still appearing? If not, stop.

## Output

```markdown
## Jobs-to-be-done interview plan: <product>, <segment>, <date>
Decision: <one line>. Research questions: 1. … 2. … 3. …

### Who and how many
| Group | Criteria | Interviews | Why this group |

### Recruiting
| Source | Contacts available | Invites to send | Owner |
Screener: <3–5 questions>. Invitation: <text>. Incentive: <what, when paid>.

### Consent
Before the call: <text>. On the recording: <text>. Storage and deletion: <rule>.

### Script (45 minutes)
| Section | Minutes | Questions | Probes | Research question |

### Note sheet
<fields>

### Timeline
Recruit by <date>; interviews <dates>; debrief after each; synthesis <date>.
```

## Quality checks

- Every script section maps to a research question.
- The core sections contain no hypothetical questions ("would you…", "how likely…") and no product pitch.
- The recruits made or drove the decision, and recently.
- Consent wording covers recording, use of quotes, storage, deletion and the right to stop.
- The incentive is disclosed in the invitation and allowed by the participant's side where known.
- The interviewer isn't the person who sold or manages the account.

## Common mistakes

- **Asking about the future.** "Would you pay for X?" gets polite guesses. Ask what they did the last time.
- **Interviewing long-time fans.** They no longer remember the switch. Recent switchers do.
- **Sending the account manager.** Customers soften the story for someone they work with.
- **Demoing or correcting.** The moment you explain the product, the interview becomes a sales call.
- **Accepting the first answer.** "It was easier" is a summary. Ask what happened just before, and what "easier" meant that day.
- **Twenty questions.** It is a conversation along a timeline, not a questionnaire read aloud.

## Related skills

- `interview-synthesis`: turn the notes and transcripts into jobs, forces and themes.
- `survey-designer`: measure how common the jobs are once interviews have found them.
- `icp-and-personas`: update the ICP and personas from what the interviews show.
- `value-proposition`: build the value proposition from the jobs and forces.
- `churn-reasons-analysis`: pick churned customers to interview and compare with the records.
- `win-loss-analysis`: choose lost deals worth interviewing.
