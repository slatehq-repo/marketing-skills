---
name: launch-plan
description: "Builds a launch plan sized to the launch: a tier decision (flagship, targeted or changelog-level) with the reasons, goals set against your own baselines, one asset list with an owner, approver and due date per asset, a dated timeline worked back from launch day, a go/no-go gate, a risk register and the launch-day run of show. Use when someone asks for a launch plan, a launch checklist or timeline, how big a launch should be, who does what for a release, or says they are launching a product, feature, pricing change, integration, partnership or rebrand."
license: MIT
compatibility: "Any AI agent. Works from the team's own facts; web search helps to check event calendars and competitors' launch dates. A task tool makes the asset list executable."
metadata:
  title: "Launch plan"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, query_tasks, save_task, query_pages, create_artifact (Slate MCP); Brand Kit, Tasks, Pages and site analytics and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/launch-plan"
  author: "Slate"
  version: "1.0.0"
---

# Launch plan

Turns "we ship this on the 14th" into a plan a team can run: how big the launch should be and why, what success means against your own numbers, every asset with one owner and a due date, a timeline worked back from launch day, the gate that decides go or delay, and the 30 days after. Generic launch checklists treat every release as a flagship and list forty tasks nobody owns. This skill sizes the effort first, so a minor feature doesn't wear out the audience and a major one doesn't ship with one blog post. In [Slate](https://slatehq.com) it also reads your Brand Kit and turns the asset list into owned, dated tasks.

## When to use

- "Plan the launch of …", "launch plan", "launch checklist", "launch timeline", "how big should this launch be", "who does what for the release", "we're launching on <date>".
- A new product, major feature, new plan or pricing, integration or partnership, rebrand or relaunch, or availability in a new market.
- Not for choosing the segment, market or sales motion: use `gtm-plan` first, then this.
- Not for Product Hunt day itself: use `product-hunt-launch`; this plan links to it.
- Not for writing each channel's copy for one feature: use `feature-announcement-kit`.
- Not for measuring a launch that already happened: use `launch-retrospective`.

## What you need

Required:
- **What is launching**, in two sentences: what it does and who it's for.
- **The date or window**, and whether it is fixed (event, contract, partner) or movable.
- **The team**: names or roles available (PMM, content, design, product, engineering, sales, support, founder).

Ask for, or assume and state:
- **Positioning and proof**: a `product-marketing-context` file, the Brand Kit, the PRD, beta feedback. Without them the plan starts with a messaging step.
- **Audience size**: customers, email list, followers, community members. It sizes the reach goals.
- **Baselines**: the last 90 days of signups or demo requests per week, traffic to the pages the launch will drive to, results of the last launch. Without them, targets read "set after the baseline pull".
- **Budget** for paid, events or PR. Default: none.
- **Constraints**: feature flags, staged rollout, regions, legal review, embargoes, a partner's approval.

## Data and tools

- **In Slate:** Brand Kit gives positioning, audience, differentiators and the main CTA. Pages and site analytics give baseline traffic and key events for the launch pages. Tasks holds the asset list with owners, due dates and states; Artifacts keeps the plan and shares it for comments.
- **With the Slate MCP server:** `get_brand_context` for the brand. `query_pages` with `view: "list"` and `search` (the page path) and a `date_range` of 90 days for the baseline. `query_tasks` with `view: "list"` and `dueWithinDays` to see what the team already has due in the launch window, and `view: "projects"` to find the project to file under. `save_task` per asset with `title`, `brief` (acceptance criteria and approver), `dueAt`, `priority`, `projectId` and `assignee` (`user:<id>` only when you know the member's id, for example from an existing task; otherwise `unassigned` with the owner named in the brief). `create_artifact` with `title` and `content_text` to save the plan. Task writes can be switched off for a workspace; if `save_task` is refused, deliver the asset table for import instead.
- **Without Slate:** the PRD and positioning documents, analytics for baselines, and the team's project tool (import the asset table as CSV). Nothing here needs outside data.

## Procedure

1. **Write the launch brief in six lines:** what ships, for whom, why now, the date (fixed or movable), the one action you want people to take, the launch owner. Confirm anything you inferred before planning further.
2. **Score the tier.** Rate each 0–2:
   - *Reach:* a few accounts (0), one segment (1), most customers or the target market (2).
   - *Novelty:* fix or polish (0), a better version of an existing workflow (1), a new capability or product (2).
   - *Revenue link:* none (0), indirect through activation or retention (1), direct through a new plan, upsell or segment (2).
   - *Market significance:* parity (0), closes a gap competitors use against you (1), something competitors can't claim (2).
   - *Proof ready:* none (0), beta quotes or internal data (1), named customer results (2).

   8–10 is **Tier 1** (flagship, all channels), 4–7 **Tier 2** (targeted at the affected segment, mostly owned channels), 0–3 **Tier 3** (changelog, in-app, docs). Drop one tier when proof is 0 or the feature won't reach every account the message reaches on launch day. Keep at most one Tier 1 per 6–8 weeks for the same audience. When the scores and the team's ambition disagree, recommend the lower tier and say why.
3. **Set goals before assets.** One primary goal and at most two secondary, each with metric, baseline, target, window and source. Tier 1: signups or demo requests from launch sources within 14 days. Tier 2: share of active accounts in the segment using the feature within 30 days. Tier 3: fewer support tickets about the old workaround. Targets are relative to your own baseline; never borrow an industry number. Agree the UTM scheme and the key events now.
4. **Lock the message.** A one-line claim, the before and after for the user, three proof points with sources, the CTA and its destination. Mark any claim without proof; it doesn't go in an asset until it has one. Every asset copies from this block.
5. **Build the asset list** from the tier matrix under Decision rules. One row per asset: asset, channel, audience, owner (one person), approver (not the owner), due date, depends on, status.
6. **Date it backwards from launch day (T-0)** with the week-by-week timeline in `references/timeline-by-tier.md`. Fixed checkpoints: message lock, copy freeze, asset freeze, go/no-go at T-1, launch, readout at T+7, retrospective at T+30. Check the window against holidays, big industry events and competitors' known dates; move a movable date before you cut review time.
7. **Write the go/no-go gate** the launch owner reads at T-1. The feature is live for every account the message reaches (or the copy says "rolling out"); docs and help articles are published; pricing and billing work end to end; support has the FAQ and an escalation path; sales has the one-pager and talk track (Tier 1–2); tracking fires on the launch page and the signup; claims review is done when copy compares or quotes numbers. A "no" on any of the first three means delay or downgrade the message.
8. **Build the risk register:** 3–6 risks, each with likelihood (low, medium, high), impact, owner, mitigation and the trigger that sets the mitigation off. Common ones: rollout slips, a severe bug on day one, a competitor launch the same week, an embargo break, the site failing under load, a critical thread on a community site.
9. **Write the launch-day run of show:** time, action, owner, channel, in order. Internal heads-up, flag on, page live, email sends, social posts, community posts, monitoring checks, end-of-day summary. Tier 3 gets one line.
10. **Plan the 30 days after:** the follow-ups that keep attention (a customer story, a live demo, updated comparison and product pages, a sales follow-up list, a mention in the next roundup email), the T+7 readout and the T+30 retrospective.
11. **Hand over.** Save the plan. With the user's go-ahead, create one task per asset: title = the asset, due = its date, brief = acceptance criteria, approver and a link to the plan.

## Decision rules

| | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Owned | Launch page or major page update, blog post, email to customers and list, in-app modal, changelog, docs, live demo or webinar | Blog post or page section, email to the segment, in-app banner, changelog, docs | Changelog, docs, in-app tooltip |
| Rented | Company, founder and team posts across a week, demo video, community posts | 1–2 company posts, one founder post | One post, optional |
| Borrowed | Press or analyst briefings, partner co-announcement, Product Hunt, podcasts and newsletters | A partner or customer quote, one newsletter mention | None |
| Sales and support | One-pager, talk track, FAQ, demo script update, internal briefing | FAQ, short internal note | Internal note |
| Lead time | 6–8 weeks | 3–4 weeks | 1 week |

Product Hunt fits Tier 1 launches with a self-serve product; skip it for sales-led or enterprise-only products.

## Output

One plan document, plus the asset table as CSV or tasks when asked.

```markdown
## Launch plan: <what>, T-0 = <date> (<fixed / movable>)
Owner: <name>. Tier: <1/2/3> (score <n>/10: reach <n>, novelty <n>, revenue <n>, market <n>, proof <n>). Why: <one line>.

### Goals
| Goal | Metric | Baseline | Target | Window | Source |

### Message
Claim: <one line>. Before/after: <…>. Proof: 1) <…> (source) 2) <…> 3) <…>. CTA: <action> → <URL>.

### Assets
| Asset | Channel | Audience | Owner | Approver | Due | Depends on | Status |

### Timeline
| Week | Milestone | Owner |

### Go/no-go (T-1)
- [ ] <criterion> — <owner>

### Risks
| Risk | Likelihood | Impact | Owner | Mitigation | Trigger |

### Launch day run of show
| Time (timezone) | Action | Owner | Channel |

### After launch
<follow-ups, T+7 readout, T+30 retrospective date>
```

## Quality checks

- The tier has a score, a one-line reason and any override stated.
- Every asset has exactly one owner, an approver who isn't the owner, and a date that falls before the freeze it depends on.
- Every goal has a baseline or is marked "baseline needed", a window and a source; none is an industry benchmark.
- Every claim in the message block has a source, or is marked as needing one.
- The go/no-go gate names who decides and what happens on a "no".
- No date lands on a public holiday in the main market or after the launch it supports.

## Common mistakes

- **Every launch is Tier 1.** The audience learns to ignore you. Size by the score and save the full push for launches that earn it.
- **Owners as teams.** "Marketing" owns nothing. Name one person per asset.
- **Goals written after launch.** Post-hoc targets always look met. Set them, with baselines, before the first asset.
- **Announcing what isn't live.** A staged rollout with an all-customer email creates support tickets. Match the message to availability.
- **Compressing review instead of moving the date.** When the date is movable, move it.
- **Stopping at launch day.** Most of the result comes from the follow-ups in the next 30 days. Plan them now.

## Related skills

- `gtm-plan`: the segment, motion and channels for a new market or product, before the launch.
- `feature-announcement-kit`: the blog, email, social and in-app copy for one feature.
- `product-hunt-launch`: preparation and run of show for a Product Hunt day.
- `release-notes-writer`: the changelog entry and release notes.
- `launch-retrospective`: measure the launch against these goals at T+30.
- `utm-governance`: the UTM scheme the goals depend on.
- `sales-one-pager`: the one-pager in the Tier 1 and 2 sales kit.
