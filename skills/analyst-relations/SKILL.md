---
name: analyst-relations
description: "Plans and prepares analyst relations: maps the analysts who cover your category at Gartner, Forrester, IDC and boutique firms and the reports that matter (Magic Quadrant, Forrester Wave, IDC MarketScape, market guides, hype cycles, G2 Grid), then prepares vendor briefings (a 30-minute deck outline, demo plan, customer evidence and the questions to ask), inquiry questions for firms you subscribe to, report questionnaire and reference prep, a yearly calendar keyed to report cycles, and the rules for quoting research in marketing. Use when someone asks for analyst relations, an analyst briefing, a Gartner or Forrester briefing deck, how to get into a Magic Quadrant or Wave, questions for an analyst inquiry, G2 Grid strategy or an AR plan."
license: MIT
compatibility: "Any AI agent. Web search helps to find analysts' coverage areas and research firms' published inclusion criteria and briefing processes. Reading the research itself usually needs the firm's subscription."
metadata:
  title: "Analyst relations"
  category: "PR, communications and reputation"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact (Slate MCP); Brand Kit, Knowledge Base, Calls, Web research and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/analyst-relations"
  author: "Slate"
  version: "1.0.0"
---

# Analyst relations

Prepares a company to be understood by the analysts its enterprise buyers consult. It starts with the map: which analysts at which firms cover your category, which reports buyers actually put in front of procurement, and when those reports are researched. Then it prepares each conversation for what it is. A briefing is you informing the analyst: 30 minutes, a sharp deck, evidence and two or three questions. An inquiry is you asking the analyst, which needs a subscription and good questions. A report cycle is a questionnaire, a demo and reference customers, months before publication. Generic attempts treat all three as a sales pitch; analysts discount those. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Set up analyst relations", "brief Gartner on our launch", "Forrester briefing deck", "how do we get into the Magic Quadrant?", "prepare for the Wave questionnaire", "questions for our analyst inquiry", "which analysts cover us?", "improve our G2 Grid position".
- Before a major launch, a market entry, a funding round, or a report's research window; twice a year as a routine.
- Not for journalists: use `media-list-builder` and `journalist-pitch`.
- Not for collecting reviews for G2 and similar grids: use `review-generation-program`.
- Not for awards and conference talks: use `awards-and-speaking`.

## What you need

Required:
- **Category and positioning**: the category name buyers and analysts use (which may differ from yours), what you sell, to whom, and how you differ.
- **Company facts you can share**: founding, headcount, customers, revenue band or growth if shareable, regions, funding. Mark what is under NDA only.
- **Customer evidence**: two to five customers with outcomes, and which ones will speak to an analyst.

Ask for, or assume and state:
- **Subscriptions**: whether the company is a client of any firm (this decides whether inquiries are possible). Default: none.
- **Goal**: be known by the right analysts (default), be included in a specific report, shape a market definition, or brief on a launch.
- **Upcoming news** to brief under embargo.
- **Spokespeople**: usually the CEO or a product leader; analysts want people who can answer roadmap and market questions.

## Data and tools

- **In Slate:** Brand Kit gives the description, products with differentiators and pricing, audiences and competitors for the deck. Knowledge Base (app only) holds product docs, metrics, roadmaps and customer decks to build from. Calls (app only) shows which customers describe strong outcomes in their own words, so you know whom to ask to be a reference. Web research reads analysts' public bios and coverage areas, research firms' vendor briefing and inclusion-criteria pages, and public summaries of past reports. Artifacts keep the AR plan, decks and briefing notes.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` and queries such as `<firm> analyst <category>` or `"<category>" "Magic Quadrant" OR "Wave" vendors`, then `action: "scrape"` on analyst bio pages and firms' vendor briefing pages; `create_artifact` for the plan and each briefing pack. Knowledge Base and Calls are in the app only.
- **Without Slate:** the user's positioning, metrics and customer list; the agent's web search for public analyst information.

## Procedure

1. **Map the analysts.** For each relevant firm, find the analysts whose published research titles or bios cover your category, its adjacent categories, and the buyer's function. Tier them: Tier 1, the 2 to 5 analysts who write the reports your buyers use in shortlists; Tier 2, boutique and specialist firms whose analysts are quoted in your category; Tier 3, independent analysts and practitioners with research followings. Record name, firm, coverage, reports they lead, and last interaction.
2. **Map the reports.** List the reports that matter for the category: evaluations (Magic Quadrant, Wave, MarketScape), market guides and landscapes, hype cycles, and review-based grids such as G2's. For each: who leads it, whether you're in it, published inclusion criteria (revenue, customers, product capabilities, regions), and the usual publication month. Research usually starts several months before publication; record the window and confirm it with the analyst, not from memory.
3. **Check inclusion honestly.** Compare your facts against each report's criteria. Write "meets", "doesn't meet" or "unknown" per criterion. If you don't meet them, the goal for that report is awareness and a market guide or landscape mention, not inclusion this cycle.
4. **Plan the year.** Tier 1: a briefing every 6 months, plus a pre-briefing 1 to 2 weeks before major launches under embargo. Report windows: prepare the questionnaire answers and references 8 weeks before the expected request. Tier 2 and 3: one briefing a year and news updates. Put each in a calendar with an owner.
5. **Prepare each briefing.** A 30-minute slot is about 20 minutes of content and 10 of questions. Use the deck outline in `references/briefings-and-inquiries.md`: market view, who buys and why, what you do differently, a short demo, customer evidence with numbers, go-to-market, roadmap (under NDA if needed), and your questions. Lead with the market, not the company history. Send the deck 24 hours ahead if the analyst asks; send it with answers to open questions within 48 hours after.
6. **Prepare inquiries (subscribers only).** Use an inquiry to learn, not to pitch: how the analyst defines the market, what buyers ask them, which criteria decide shortlists, how they see you against named competitors, pricing norms. Pick 5 to 7 questions from the bank in the reference file; write down the answers word for word in your notes.
7. **Prepare for a report cycle.** Answer the questionnaire with evidence for every capability claim (screens, docs, customer proof); never claim a capability that isn't generally available unless the questionnaire asks about roadmap. Prepare reference customers: brief them on the process, never script their answers. Rehearse the demo against the scripted scenarios if the firm sends them. Review the fact-check draft for factual errors only.
8. **Look after review-based grids.** Where a grid is built from user reviews (G2 and similar), position depends on review volume, recency and satisfaction. Run `review-generation-program`; don't try to brief your way up.
9. **Use research correctly.** Firms such as Gartner and Forrester have citation policies: quoting their research, naming your placement or using their graphics in marketing usually needs the firm's approval and exact wording, and reprints are licensed. Never say an analyst or firm "recommends" or "endorses" you. Keep a log of what was said in each briefing and what changed afterwards.

## Output

```markdown
## Analyst relations plan: <company>, <year>, v<n>
Goal: <…>. Subscriptions: <firms or none>.

### Analysts
| Tier | Analyst | Firm | Coverage | Reports led | Last contact | Next step | Owner |

### Reports
| Report | Firm | Lead analyst | Usual publication | Research window | Inclusion criteria met (y/n/unknown) | Goal this cycle |

### Calendar
| Month | Activity (briefing / pre-brief / inquiry / questionnaire / references) | Analyst or report | Owner |

### Briefing pack: <analyst, date>
Deck outline with speaker per section · demo plan (5 min) · customer evidence (approved) · questions to ask (3) · follow-up email draft
```

## Quality checks

- Every analyst on the map has public evidence they cover the category (research titles, bio), with a source.
- Report windows and inclusion criteria come from the firm's pages or the analyst, not memory, and are dated.
- Every capability claim in a deck or questionnaire is generally available or labelled roadmap.
- Customer evidence has numbers, a source and approval; references agreed before they're named.
- Briefings lead with the market view and end with questions; no slide is a sales pitch.
- Marketing use of any research is flagged for the firm's citation approval.

## Common mistakes

- **Pitching instead of briefing.** Analysts hear hundreds of vendor pitches. They remember a clear market view, evidence and honest limits.
- **Only calling at report time.** Analysts who first hear of you during a questionnaire have nothing to compare against. Brief twice a year.
- **Inflated capabilities.** Analysts check with references and demos; a claim that fails damages every later conversation.
- **Wasting inquiries on talking.** An inquiry is your chance to learn how buyers decide. Ask, listen, take notes.
- **Unprepared references.** A reference who doesn't know the process or returns a survey late hurts more than no reference.
- **Misusing placement.** Quoting a report or showing its graphic without the firm's approval breaks its policy and can cost access.

## Related skills

- `review-generation-program`: the reviews that drive review-based grids.
- `competitive-positioning`: the differentiation the briefing rests on.
- `category-narrative`: the market view analysts respond to.
- `case-study-writer`: customer evidence for decks and questionnaires.
- `presentation-designer`: turn the deck outline into slides.
- `media-list-builder`: the press side of the same launch.
