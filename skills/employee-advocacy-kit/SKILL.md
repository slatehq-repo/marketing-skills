---
name: employee-advocacy-kit
description: "Builds a ready-to-use kit that helps employees share company news and their own expertise on LinkedIn and other networks: a one-page voluntary guide (what to share, what never to share, how to say they work here), 8–12 draft posts written as starting points for different roles, reshare and comment prompts, a one-business-day approval rule that checks facts and confidential information but never personal voice, a rollout plan and a light way to measure it. Use when someone asks for an employee advocacy program, posts for the team to share, a launch kit for employees, LinkedIn posts for staff, an employee social media guide, or how to get the team posting."
license: MIT
compatibility: "Any AI agent. The news or moment to share, brand guidelines and the product's approved claims make the kit specific; the user can paste them."
metadata:
  title: "Employee advocacy kit"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, create_artifact, share_artifact (Slate MCP); Brand Kit, Artifacts, Images and Slack in the Slate app"
  homepage: "https://slatehq.com/skills/employee-advocacy-kit"
  author: "Slate"
  version: "1.0.0"
---

# Employee advocacy kit

Gives the team what it needs to post about the company in their own words: a one-page guide they will actually read, draft posts by role that each person rewrites, reshare and comment prompts, and an approval rule fast enough not to kill the moment. The kit is voluntary, every post sounds like the person who wrote it, and everyone says plainly that they work here. A generic kit hands forty people the same paragraph to paste, which reads as coordinated and embarrasses the people who post it. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your voice, products and approved claims.

## When to use

- "Employee advocacy program", "posts for the team to share", "launch kit for employees", "get the team posting on LinkedIn", "social media guidelines for staff", "help our people share the event".
- Before a launch, event, report, funding announcement or hiring push; or once, as an evergreen guide with monthly prompts.
- Not for one person's own posting plan: use `founder-brand-strategy` or `linkedin-content-calendar`.
- Not for posts from the company page: use `linkedin-post-writer`.
- Not for careers pages and recruiting content: use `employer-brand-content`.

## What you need

Required:
- **The moment**: what's being shared (launch, event, report, news) with its date, link and any embargo, or "evergreen" for an ongoing programme.
- **Who will be invited**: role groups (sales, customer success, engineering, product, leadership, recruiting) and roughly how many people.

Ask for, or assume and state:
- **Goal**: reach among peers, event sign-ups, applications, launch awareness, credibility. Default: reach among peers.
- **Approved facts and claims**, and what must not be said (pricing, roadmap dates, customer names without permission).
- **Networks**: default LinkedIn; add X, Instagram or TikTok if the team already uses them.
- **Regulated industry** (finance, health, legal, public company): compliance must review the guide.

## Data and tools

- **In Slate:** Brand Kit gives the voice, products, approved claims and calls to action. Artifacts keep the kit and share it with the team by link. Images (app only) make on-brand visuals for the posts. Slack (app only) can post the kit to a connected channel once you approve the message.
- **With the Slate MCP server:** `get_brand_context` for voice and claims; `create_artifact` to save the kit; `share_artifact` with `action: "create"` for a link to send. Images and Slack are in the app only.
- **Without Slate:** paste the brand guidelines and the announcement; share the kit as a document and send it through the team's usual chat or email.

## Procedure

Five rules shape every part of the kit:
- **Voluntary.** Never a quota and never part of performance reviews. Personal accounts belong to the person.
- **Their own words.** Drafts are starting points. Identical posts look coordinated and make colleagues look like a bot network.
- **Disclosure.** When an employee recommends the company's product, the post must make the connection clear. In the US, the FTC's Endorsement Guides cover employees, and its rule on reviews bans undisclosed reviews by company insiders: never ask staff to review the product or the employer on review sites as if they were independent.
- **Nothing confidential.** Financials, unreleased features and dates, customer names without permission, security details, internal screenshots, legal matters. Public companies: nothing that isn't already public.
- **Local law.** Have HR or legal read the guide. In the US, a social media policy must not stop employees from discussing pay or working conditions.

1. **Define the moment and goal.** One kit per moment, plus the evergreen guide once. Write the goal and the one action you hope readers take.
2. **Gather the facts**: the news in three plain facts, the link, the visual, the embargo time, approved claims, things not to say, and the official company post to reshare.
3. **Map role groups to angles.** For each group, what they can say from their own work: sales on the customer problem they hear most, customer success on a result they saw, engineering on how something was built, product on why it exists, leadership on what it means for the market, recruiting on what it's like to work on. Templates: `references/kit-templates.md`.
4. **Write the one-page guide** with the template: why it's voluntary, what's in it for them, the five rules in plain words, how to disclose, how to handle comments and press questions, and who to ask.
5. **Draft 8–12 posts**, at least one per role group, mixing formats: a personal story, how it works, behind the scenes, a lesson learned, a reshare with a take, an invitation, a job post. Each has a hook line, three to six short lines, a bracketed "make it yours" prompt where the person adds their own detail, an optional link, zero to three hashtags, and disclosure where the post recommends the product. No two drafts share a sentence.
6. **Write reshare and comment prompts**: five one- or two-sentence takes to add when resharing the company post, and comment starters that add something (an example, a question), never "Great news".
7. **Set the approval rule.** Marketing checks factual claims, confidential information and regulated claims, within one business day, and never edits voice, opinion or style. Posts that make no product or company claims need no review.
8. **Plan the rollout.** Send the kit two days before the moment with a 20-minute walkthrough or a short recorded explanation; give a posting window rather than a minute; name who answers questions on the day.
9. **Measure lightly**: participation (people who posted ÷ people invited), posts, public reactions and comments on them, clicks through one campaign link tag per moment, and the goal's outcome (sign-ups, applications, demo requests that mention a colleague's post). No leaderboard unless people opt in; never track personal accounts beyond what people choose to share.
10. **Review after the moment**: which drafts people used, what they changed, what to cut next time.

## Output

```markdown
## Employee advocacy kit: <moment>, <date>
Goal: <…>. Invited: <role groups, n people>. Post window: <dates>.

### The news in three facts
1. … 2. … 3. …  Link: <url>  Official post to reshare: <url>

### The guide (one page)
<from the template>

### Draft posts
#### <Role group>: <format>
<hook line>
<3–6 short lines with [make it yours: …] prompts>
<link> <hashtags> <disclosure if needed>

### Reshare takes and comment starters
- …

### Approval rule
<what is checked, by whom, within what time>

### Rollout
| Date | Step | Owner |

### Measures
| Measure | How it's counted | Result |
```

## Quality checks

- The guide fits on one page and says, in its first lines, that taking part is optional.
- Every draft has a "make it yours" prompt, and no two drafts share a sentence.
- Every draft that recommends the product makes the employee's connection clear.
- No draft contains confidential information, unapproved claims or customer names without permission.
- The approval rule names what is checked and what is not, with a time limit.
- Measures count participation and outcomes, not individuals' private data.

## Common mistakes

- **One paragraph for everyone.** Forty identical posts look like a bot network. Give each role a different starting point.
- **Mandatory posting.** Forced posts read forced, and people resent them. Invite, don't assign.
- **Slow approvals.** A two-day review kills a launch-day post. Check facts only, fast.
- **Bare reshares.** A reshare with no comment adds little. Give people a one-line take.
- **Corporate voice.** Marketing phrasing on a personal profile costs the person credibility. Write like a colleague talking.
- **Forgetting disclosure** on networks where the employer isn't visible next to the post.

## Related skills

- `linkedin-post-writer`: posts for the company page that employees reshare.
- `founder-brand-strategy`: a longer-term plan for the founder's own channels.
- `feature-announcement-kit`: the blog, email and social copy for the launch itself.
- `employer-brand-content`: careers pages and culture content for recruiting.
- `community-engagement-plan`: the same people taking part in outside communities.
- `brand-voice`: the voice the drafts are based on.
