---
name: co-marketing-plan
description: "Plans joint marketing with a partner company from first idea to shared results: partner fit scored on audience overlap, reach and what each side gives and gets; the right format (joint webinar, report or guide, integration launch, newsletter swap, bundle, event); a one-page brief; the terms that usually cause fights written down before work starts (who owns which leads, consent and data sharing, follow-up rules, approvals and deadlines, brand use, costs, promotion commitments, metrics); a timeline with owners on both sides; and a results report both teams accept. Use when someone asks for a co-marketing plan, a partner marketing campaign, a joint webinar or ebook with a partner, an integration launch with a partner, a co-branded campaign, how to split leads with a partner, or a co-marketing agreement."
license: MIT
compatibility: "Any AI agent. Web search helps to research the partner. Lead sharing and the terms need sign-off from each company's legal or privacy owner; this skill drafts them, it doesn't give legal advice."
metadata:
  title: "Co-marketing plan"
  category: "Events, partnerships and affiliates"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, create_artifact, share_artifact, save_task, query_pages (Slate MCP); Brand Kit, Web research, Artifacts, Tasks and Pages and site analytics in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/co-marketing-plan"
  author: "Slate"
  version: "1.0.0"
---

# Co-marketing plan

Plans one joint campaign with a partner so both sides get a fair share of a bigger audience and nobody argues afterwards about who owns the leads. It checks the partner is worth it (shared buyers, real reach, a fair exchange), picks a format that suits both products, writes the brief, and puts the contentious points in a short term sheet before any work starts: lead ownership, consent, data sharing, follow-up rules, approvals, brand use, costs and the numbers each side will share. Most co-marketing goes wrong on those terms, not on the content. In [Slate](https://slatehq.com) it also reads your Brand Kit, and web research reads the partner's site, content and past campaigns for you.

## When to use

- "Plan a co-marketing campaign with <partner>", "joint webinar with <partner>", "co-branded ebook", "integration launch with <partner>", "how do we split the leads", "co-marketing agreement", "which partners should we co-market with".
- Technology and integration partners, complementary products with the same buyer, agencies, communities and media partners running a joint asset.
- Not for running the joint webinar itself: agree the terms here, then use `webinar-plan`.
- Not for affiliate or reseller commissions: use `affiliate-program-design`.
- Not for a marketplace listing on the partner's platform: use `marketplace-listings`.

## What you need

Required:
- **The partner** (or a shortlist) and the relationship today: integration, shared customers, none.
- **Your goal**: new leads, pipeline from shared accounts, integration adoption, brand reach, content. One primary goal.

Ask for, or assume and state:
- **Each side's reach**: email list size and how many open, social and community reach, site traffic. Ask the partner for theirs; don't estimate it.
- **Assets each side brings**: data, customers willing to speak, speakers, design, budget.
- **Account overlap**, if both use an account-mapping tool or can compare customer and target lists under an NDA.
- **Constraints**: privacy rules, regions (EU and UK registrants change the consent design), approval chains, dates either side can't use.

## Data and tools

- **In Slate:** Brand Kit gives your positioning, audience, differentiators and voice. Web research reads the partner's site, blog, newsletter archive, events and past co-marketing, and finds who else they've partnered with. Artifacts holds the brief and term sheet, and a share link lets the partner comment. Tasks holds both teams' timeline. Pages and site analytics shows visits and conversions on the campaign page by source.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` (`query`, for example `"<partner>" webinar` or `"<partner>" partnership`) and `action: "scrape"` (`url`) for their pages; `create_artifact` (`title`, `content_text`) for the brief and term sheet; `share_artifact` with `action: "create"` for a comment link (the link is shown once, so save it); `save_task` for each timeline item; `query_pages` with `view: "list"` and a `date_range` for the campaign page afterwards.
- **Without Slate:** the partner's media kit and analytics, your own CRM and analytics, a shared document for the brief and terms. Account overlap comes from an account-mapping tool or a list comparison both sides agree to.

## Procedure

1. **Score the fit** before pitching, 1–5 on each: same buyer (role and company type) solving a different problem; complementary, not competing for the same budget; real reach and engagement (opens and replies, not follower counts); brand fit (would you put your logo next to theirs); ability to deliver (a marketing team, past co-marketing that shipped); product link (an integration or a workflow that uses both). Under 18 of 30: pick another partner or a lighter format.
2. **Check the exchange is fair.** List what each side gives (audience, content, speakers, data, design, budget) and gets. If one audience is much bigger, the smaller side brings more work, data or a customer. Write down the balance; it's what makes the partner say yes.
3. **Pick the format** for the goal: joint webinar (leads, product education), joint report from both companies' data (authority, press, leads), guide or template (evergreen leads), integration launch (adoption), newsletter or content swap (reach, each keeps its own leads), bundle or offer (conversion), joint dinner or side event (pipeline from shared accounts). Prefer a format where both products naturally appear.
4. **Write the one-page brief**: goal and success measure for each side, audience, the idea in one sentence, the asset list, who makes what, dates, promotion each side commits to, the next step each side offers.
5. **Agree the terms before work starts**, using `references/agreement-terms.md`. Decide lead ownership with one of three models: (a) each side promotes its own registration link and keeps its own registrants; (b) one shared form where sharing with the partner is a separate, unticked opt-in that names the partner, and only those who opt in are shared; (c) the host keeps all registrants and the partner gets aggregate results only. Never make sharing a condition of access, and never share people who didn't opt in. Then agree how data moves, follow-up rules, approvals, brand use, costs, promotion commitments and the metrics each side reports.
6. **Set the approval process**: one owner per side, at most two review rounds, a turnaround time per round (for example three working days), and a rule that each side approves every claim about its own product, its logo use and any quote from its customers.
7. **Build the timeline** backwards from launch with owners from both companies: kickoff and signed term sheet, outline, drafts, approvals, page live, promotion window, event or launch, follow-up, results. A joint asset typically needs six to eight weeks.
8. **Run promotion as agreed**: each side's sends, posts and dates on one calendar, each with its own tracked link so results by source are clear (`utm-governance`).
9. **Follow up by ownership**: each side contacts only the leads it owns or that opted in to it. Agree rules of engagement for shared accounts: open opportunities stay with their current owner; customers of either side go to that side's account owner; no two sales teams contact the same person in the same week.
10. **Report results** at T+30 in the agreed format: registrations or downloads by source link, attendance, opt-in rate, and each side's sourced pipeline in aggregate. Debrief and decide whether to repeat.

## Output

```markdown
## Co-marketing plan: <you> × <partner>, <campaign>
Goal (you): <…>. Goal (partner): <…>. Format: <…>. Launch: <date>.

### Fit score
| Criterion | Score 1–5 | Evidence |

### Exchange
| | We give | We get |
| You | | |
| Partner | | |

### Brief
<one page>

### Term sheet
Lead model: <a/b/c>. Consent text: <…>. Data transfer: <fields, method, timing, deletion>.
Follow-up rules, approvals, brand use, costs, promotion commitments, metrics, exit.

### Timeline
| Week | Task | Owner (company, name) | Done |

### Results (T+30)
| Metric | You | Partner | Total |
```

## Quality checks

- The fit score has evidence for each criterion, not impressions.
- Lead ownership is one of the three models and the consent text names the partner, with no pre-ticked box.
- Only opted-in people are shared, and the term sheet says how the data moves, who can use it for what, and when it's deleted.
- Each side approves claims about its own product; the approval process has owners, rounds and turnaround times.
- Promotion commitments are numbers and dates, not "will promote".
- Every timeline line has an owner from a named company.
- Results are reported by source link and agreed before launch.

## Common mistakes

- **Starting the content before the terms.** The lead argument comes up at launch and stalls everything. Sign the term sheet at kickoff.
- **Sharing all registrants with the partner.** People who didn't opt in can't be shared. Use a separate opt-in or separate links.
- **"We'll both promote it."** Without numbers and dates one side always does more. Write the sends down.
- **A partner who sells to your buyer's competitor team.** Overlap of company names isn't overlap of buyers; check the role.
- **Endless review rounds.** Two rounds and a deadline, or the launch date slips.
- **No shared report.** Without agreed numbers both sides remember the campaign differently and the second one never happens.

## Related skills

- `webinar-plan`: run a joint webinar once the terms are agreed.
- `original-research-report`: a joint report from both companies' data.
- `integration-pages-at-scale`: the integration page that goes with a launch.
- `marketplace-listings`: list the integration in the partner's marketplace.
- `affiliate-program-design`: when the partner should earn a commission instead.
- `utm-governance`: one tracked link per side and channel.
