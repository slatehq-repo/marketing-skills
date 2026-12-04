---
name: customer-advocacy-program
description: "Builds a customer advocacy program: what sales and marketing need from customers, who qualifies as an advocate (health, results and relationship, not only a high NPS), a ladder of asks from small to large (review, quote, logo, case study, reference call, speaking, advisory board), what each advocate gets back, a roster with consent scope and usage limits so no customer is overasked, a reference request process for sales, and measurement of advocacy's influence on deals. Use when someone asks for a customer advocacy program, customer references, a reference program, a champions program, a customer advisory board, how to get more case studies or testimonials, or who can take a reference call."
license: MIT
compatibility: "Any AI agent. A CRM export (accounts, owners, health, renewal dates) and call or account notes make candidate selection real; without them the skill builds the program, roster and process for the team to fill."
metadata:
  title: "Customer advocacy program"
  category: "Growth and pricing"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_sheet, edit_sheet_rows, get_sheet_rows, save_task, create_artifact (Slate MCP); HubSpot sync, Calls, Brand Kit, Sheets, Tasks and Artifacts in the Slate app"
  homepage: "https://slatehq.com/skills/customer-advocacy-program"
  author: "Slate"
  version: "1.0.0"
---

# Customer advocacy program

Turns a handful of happy customers who get asked for everything into a program: a clear picture of the proof sales and marketing need, a pool of advocates chosen on evidence, a ladder of asks that starts small, something real in return for each, and a roster that records consent and stops anyone being overused. It ends with a reference process sales can use without begging in a group chat, and measures what advocacy does for deals without claiming more than it can show. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your products and audiences.

## When to use

- "Build a customer advocacy program", "set up a reference program", "who can take a reference call", "champions program", "customer advisory board", "we need more case studies", "testimonials for the website", "the same three customers do every reference".
- When sales keeps asking for references, a new segment has no proof, case studies are stale, or advocates are tired of being asked.
- Not for writing a case study from an interview: use `case-study-writer`.
- Not for asking for G2, Capterra or Google reviews at the right moment: use `review-generation-program`.
- Not for finding praise customers have already posted: use `testimonial-finder`.
- Not for referral rewards: use `referral-program`. Not for employees sharing posts: use `employee-advocacy-kit`.

## What you need

Required:
- **What the business needs from customers**: references by segment, industry or use case; case studies; quotes and logos for the site; reviews; speakers; product feedback.
- **The customer list** with owner, segment, start and renewal dates, and health (usage, support, satisfaction).

Ask for, or assume and state:
- **Known results** customers got, with their source (a business review, a call, a survey).
- **Past advocacy**: who did what and when, and any customer who said no.
- **Contract terms** on publicity and logo use, and the approval process on both sides.
- **Budget and rules** for thank-you gifts, and any industry limits on gifts.
- **The program owner**, usually customer marketing or customer success.

## Data and tools

- **In Slate:** HubSpot sync (app only) gives accounts, owners, deal stages and renewal dates, and, if the team records it there, which deals used a reference. Calls (app only) find customers describing results in their own words and prospects asking to speak to a customer. Brand Kit gives products and audiences for the segment map; it holds no case studies, testimonials or logos. Sheets holds the roster; Tasks tracks each ask; Artifacts keeps the program document.
- **With the Slate MCP server:** `get_brand_context` for products and audiences; `create_sheet`, `edit_sheet_rows` and `get_sheet_rows` for the roster; `save_task` for each ask and reference request; `create_artifact` for the program document. CRM records and calls aren't available through MCP: use the Slate app or paste exports.
- **Without Slate:** a CRM export, call or account notes, a spreadsheet for the roster and the team's project tool.

## Procedure

1. **Count the demand.** List what sales asked for in the last two quarters (references by segment, industry, size, use case, competitor replaced) and what marketing needs (case studies per segment, site quotes, speakers). Mark the gaps: segments with no proof at all come first.
2. **Find candidates on evidence.** An advocate candidate has healthy or growing usage, a result you can describe, a relationship owner who knows them, a contact with standing, and a willingness signal: praise on a call, a promoter score, a renewal or expansion, community activity, a survey reply. Exclude accounts with open escalations, renewal risk, a recent incident, or a contract that forbids publicity. Check that the contact still works there.
3. **Build the ladder of asks.** From small to large: rate or review, quote approval, logo use, short video or written testimonial, case study, reference call, webinar or event talk, advisory board, community leader. For each rung write the time it takes the customer, the approvals they need, and what they get back: recognition, early access, influence on the roadmap, content that promotes their own team, a thank-you gift within policy. Start new advocates on low rungs; move up only after a good experience.
4. **Stay within the rules.** Follow each review site's own rules on incentives, and make sure public endorsements disclose any material connection such as a gift or discount (in the US, the FTC's Endorsement Guides). Never script what a customer says in a review. Get written approval for every quote, logo and case study, with its scope.
5. **Ask well.** The relationship owner asks, after a success moment (a goal reached, a strong business review, a renewal, a support problem solved well), with one specific request, the time it takes, what's in it for them, and an easy way to say no. Record the answer.
6. **Keep the roster.** One row per advocate: account, contact, role, segment, industry, use case, results with their source, rungs agreed, consent scope (what, where, until when), last asked, last used, times used this quarter, owner and notes. Set a usage cap per advocate (for example one reference call a month) and a rest period after big asks, and rotate.
7. **Run reference requests.** Sales submits a request with the deal, stage, size and what the prospect wants to hear. Accept requests only for late-stage deals. Match on segment, use case and size; the advocate's owner asks; brief both sides (the prospect's questions for the advocate, the context for the prospect); log the call; thank the advocate and tell them how the deal ended.
8. **Give back.** Thank advocates after every use, share how their help mattered, invite them to the advisory board or events, feature their team publicly, and pass their product feedback to the product team with a reply on what happened to it.
9. **Measure.** Active advocates per segment, share of reference requests filled and how fast, case studies, quotes and reviews produced, declines and opt-outs (fatigue), and deals with a reference compared with similar deals without one. Report that comparison as influence, not proof: references usually go to deals that are already going well.
10. **Review quarterly.** Recruit for empty segments, renew or retire expiring consent, refresh case study numbers, and drop advocates who have moved on.

## Output

```markdown
## Advocacy program: <company>, <date>
Owner: <…>. Demand counted from: <requests, dates>.

### Needs and gaps
| Need | Segment / industry / use case | Requests last 2 quarters | Advocates available | Gap |

### Ladder of asks
| Rung | Customer time | Approvals | What they get | Who asks |

### Roster (columns)
Account, contact, role, segment, industry, use case, results (source), rungs agreed, consent scope and expiry, last asked, last used, uses this quarter, owner, notes.

### Reference request form
Deal, stage, size, segment, what the prospect wants to hear, deadline, requester.

### Ask template
### Metrics and quarterly review
```

## Quality checks

- Every advocate's results cite a source; no result is written from memory.
- Every quote, logo and case study has recorded approval and scope.
- No at-risk account appears in the roster as active.
- Usage caps and rest periods are written and visible in the roster.
- Incentives follow each review site's rules and disclosure requirements.
- Deal influence is reported as a comparison with its limits, not as caused revenue.

## Common mistakes

- **The same three customers.** Overused advocates stop answering; widen the pool and cap use.
- **Big logos over happy customers.** A famous but unhappy customer makes a risky reference.
- **No consent record.** A logo used without permission damages the relationship it was meant to show.
- **Paying for reviews in ways the site forbids.** It can get reviews removed and the listing penalised.
- **References too early in the deal.** They tire advocates out on prospects who aren't close to buying.
- **Never closing the loop.** Advocates who never hear how a deal ended stop helping.

## Related skills

- `case-study-writer`: write the story once a customer agrees.
- `review-generation-program`: reviews on G2, Capterra and Google.
- `testimonial-finder`: praise already in reviews, posts and calls.
- `referral-program`: rewards for customers who bring new customers.
- `expansion-revenue-plays`: successful, growing accounts are the best candidates.
- `call-insights`: find customers describing results in their own words.
