---
name: linkedin-ads-plan
description: "Plans LinkedIn Ads a B2B team can build in Campaign Manager: the conversion and qualified-lead measure, audiences from job function and seniority, job titles or company lists, each sized against the budget, exclusions, campaign groups by funnel stage, the objective and format per campaign (Thought Leader, document, video, single image, lead gen form and conversation ads), budget split and bidding, and ad copy within LinkedIn's limits. Use when someone asks for a LinkedIn ads plan, LinkedIn campaign structure, who to target on LinkedIn, ABM ads on LinkedIn, LinkedIn ad copy, how much budget LinkedIn needs, or why LinkedIn leads are poor."
license: MIT
compatibility: "Any AI agent. Audience sizes and forecasts come from LinkedIn Campaign Manager, which the user reads while building; a CRM export of won deals sharpens the targeting. Web fetch helps to read landing pages."
metadata:
  title: "LinkedIn ads plan"
  category: "Paid media"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, import_csv_to_sheet (Slate MCP); Brand Kit, HubSpot sync, Calls, Web research and Sheets in the Slate app"
  homepage: "https://slatehq.com/skills/linkedin-ads-plan"
  author: "Slate"
  version: "1.0.0"
---

# LinkedIn ads plan

Plans LinkedIn Ads a B2B team can set up in Campaign Manager this week: what counts as a qualified result and how it is tracked, audiences built from evidence about who buys, each sized against the budget, campaign groups by funnel stage, the objective and format per campaign, the budget split and bid approach, and the copy for every ad inside LinkedIn's limits. LinkedIn costs more per click than most channels, so the plan does the arithmetic first: how many members the budget can reach, how often, and what a qualified lead may cost. A generic plan lists every format; this one picks the few that fit the budget and the buying cycle. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your ideal customer and offers.

## When to use

- "Plan our LinkedIn ads", "LinkedIn campaign structure", "who should we target on LinkedIn", "LinkedIn ABM campaign", "LinkedIn ad copy", "how much should we spend on LinkedIn", "our LinkedIn leads are junk".
- Launching LinkedIn ads, rebuilding an account that spends without pipeline, or adding an account-based layer.
- Not for organic posts from the company or founders: use `linkedin-post-writer`.
- Not for direct messages and connection outreach: use `linkedin-outreach-campaign`.
- Not for building the account list itself: use `abm-target-list`.
- Not for choosing between LinkedIn and other channels: use `channel-mix-planner`.

## What you need

Required:
- **Ideal customer**: company size, industries, regions, and the buyer roles (who signs, who uses, who can block).
- **Offers by stage**: something useful for strangers (a guide, benchmark or event), something for the engaged (a demo video, case study or assessment) and the conversion offer (demo, trial, consultation).
- **Monthly budget**, the **conversion that counts**, and what makes a lead qualified (for example, a meeting held or a sales-accepted lead in the CRM).

Ask for, or assume and state:
- **Won deals** from the last 12 months: company, industry, size, contact titles. Default: the ideal customer as stated, marked unverified.
- **An account list** for ABM. Default: none.
- **Past results**: a Campaign Manager export by campaign (spend, impressions, clicks, CTR, CPC, leads, conversions, cost per lead, period) and the demographics report. Default: a new account.
- **Tracking status**: Insight Tag installed, conversions defined, lead gen forms synced to the CRM.
- **Faces for Thought Leader Ads**: founders, experts, or customers whose posts you may sponsor with their permission.
- **Markets and languages.**

## Data and tools

- **In Slate:** Brand Kit gives the ideal customer, personas, products, competitors and CTAs. HubSpot sync (app only) gives won deals with company size, industry and contact titles, to check the ideal customer and export a company list for matching. Calls (app only) give the words buyers use for the problem. Web research reads each landing page. Sheets hold the audience and copy matrix. LinkedIn Campaign Manager isn't connected to Slate: audience sizes, forecasts and results come from Campaign Manager itself.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "scrape"` for landing pages; `import_csv_to_sheet` for the plan and copy matrix. HubSpot data and Calls aren't available through MCP yet; use the Slate app or a CRM export.
- **Without Slate:** a CRM export of won deals; the ideal customer pasted by the user; Campaign Manager's audience size and forecast panel while building each audience.

## Procedure

1. **Fix the measure before the targeting.** Name the conversion per stage and the qualified-lead rule. Check tracking: Insight Tag on every page, conversions defined in Campaign Manager, the Conversions API if the team can set it up, lead gen forms synced to the CRM the same day. Create the retargeting audiences now (website visitors, video viewers, lead form openers, document ad readers, company page visitors): they only collect people from the day they exist.
2. **Derive the ideal customer from won deals.** Group wins by company size band, industry and region; map contact titles to LinkedIn job functions and seniorities. Note the gap between who signs and who uses: often that is two audiences.
3. **Build the audiences**, facets combined with AND, one audience per campaign: job function plus seniority (broad, cheaper reach, needs weekly pruning); job titles (precise, smaller, dearer, for a narrow buying role); a company list plus function or seniority (ABM, uploaded from the CRM); the retargeting pools from step 1. Exclude current customers, competitors, your own employees, and entry, training and unpaid seniorities. Turn Audience Expansion off and keep the LinkedIn Audience Network off until results on LinkedIn itself are proven. Facets and formats in detail: `references/formats-and-limits.md`.
4. **Size each audience against the budget.** Read the size and forecast in Campaign Manager. Monthly impressions = campaign budget ÷ CPM × 1,000, with CPM from the account's history or the forecast, never a blog benchmark; average monthly frequency = impressions ÷ audience size. Decision rules for cold audiences: aim for 3–8 impressions per member per month; under 2, narrow the audience or add budget; over 15, widen it or cap the spend. LinkedIn also enforces a minimum audience size (300 members); Campaign Manager flags it.
5. **Structure the account.** Campaign groups by stage (Engage, Consider, Convert) and by market; one objective, one audience and 3–5 ads per campaign. Name campaigns `<stage>_<market>_<audience>_<format>_<objective>`. Default split for a new account: about 60% Engage, 25% Consider, 15% Convert; move budget toward Consider and Convert as the retargeting pools fill.
6. **Pick objective and format per stage** from the reference table. Default: Thought Leader Ads plus video or document ads to engage; document ads gated with a lead gen form, case-study images and events to consider; single image or conversation ads to a short form or demo page to convert. Lead gen forms bring more leads, often with less intent: keep them to 3–5 fields plus one qualifying question, and sync them to the CRM.
7. **Set bids.** Start each campaign on the automated bid for its objective with a daily budget it can spend; add a cost cap once you know your target cost; keep manual bids for small ABM audiences where automated bidding overpays. Review weekly, not daily.
8. **Write the ads.** Intro text with the message in the first ~140 characters (what shows before "see more"; 600 maximum), a headline under about 70 characters, a CTA that matches the offer, and one proof point with a source. Name the role or situation in the first line. Two or three ads per campaign with different angles, not reworded twins. Show character counts.
9. **Plan the first four weeks.** Weekly: read the demographics report (titles, companies and seniorities actually reached) and exclude what doesn't fit; check frequency, CTR, cost per lead and the qualified rate from the CRM. Pause an ad that has spent three times the target cost per qualified lead without producing one.

## Output

A plan document (or a sheet) with these tables:

```markdown
## LinkedIn ads plan: <company>, <markets>, <date>
Budget: <monthly>. Goal: <conversion>; qualified = <rule>. Tracking: <status, gaps>.

### Audiences
| Name | Facets (AND) | Exclusions | Size (Campaign Manager, date) | Stage | Expected monthly frequency |

### Campaigns
| Group | Campaign | Objective | Format | Audience | Daily budget | Bid | Offer and destination |

### Ads
| Campaign | Ad | Angle | Intro text (chars) | Headline (chars) | CTA | Proof and source |

### First four weeks
| Week | Check | Rule | Action |
```

## Quality checks

- Every audience size is read from Campaign Manager with a date, not estimated.
- Each cold audience has a frequency calculation from the account's own CPM or the forecast.
- Exclusions are listed for every cold audience; Audience Expansion is off.
- The qualified-lead rule and its CRM field are named, and lead forms sync to the CRM.
- All copy fits the limits, with character counts shown.
- Every proof point has a source; no invented numbers or customer names.

## Common mistakes

- **Audiences too small for the budget.** Thin audiences push up CPM and frequency; size them first.
- **Title lists that miss the buyer.** Titles vary widely; function plus seniority, pruned weekly, often reaches more of the real buying group.
- **Judging on cost per lead.** Cheap form fills that never become meetings cost more than dear leads that do. Judge on qualified leads.
- **Selling the demo to strangers.** Cold audiences need something useful first; save the demo ask for engaged people.
- **Leaving defaults on.** Audience Expansion and the Audience Network spend money outside the plan.
- **Setting up retargeting late.** The pools only fill from the day they are created.

## Related skills

- `abm-target-list`: build and tier the account list before uploading it.
- `icp-and-personas`: when the ideal customer itself isn't settled.
- `ad-creative-generator`: images for single image and document ads.
- `ad-landing-message-match`: check each ad against its landing page.
- `paid-social-test-plan`: test audiences and creative in clean cells.
- `linkedin-post-writer`: posts that can later run as Thought Leader Ads.
