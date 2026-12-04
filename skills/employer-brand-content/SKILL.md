---
name: employer-brand-content
description: "Writes the content that makes the right people want to work somewhere, grounded in what employees actually say: an employer value proposition with proof and honest trade-offs, a careers page, job-ad openings that sell the work, a month of culture and team posts, and replies to Glassdoor and Indeed reviews, all checked against the real employee experience and against what rival employers claim. Use when someone asks for a careers page, employer branding, an EVP, why work here, recruiting or culture content, better job descriptions, LinkedIn posts about the team, or how to reply to Glassdoor reviews."
license: MIT
compatibility: "Any AI agent. Employee reviews from Glassdoor or Indeed help; those sites block automated reading, so the user pastes them. Web fetch helps to read the current careers page and other employers' careers pages."
metadata:
  title: "Employer brand content"
  category: "Brand and positioning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research (Slate MCP); Brand Kit, Web research and Knowledge Base in the Slate app. Glassdoor data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/employer-brand-content"
  author: "Slate"
  version: "1.0.0"
---

# Employer brand content

Candidates read a careers page, a job ad and a handful of employee reviews, and decide whether to apply. Most of that content says the same things: "great culture", "fast-paced", "we're a family", "competitive salary". This skill starts from what employees actually say about the place, finds what's both true and different from the employers candidates also consider, states the trade-offs honestly so the wrong people self-select out, and writes the careers page, job-ad openings, culture posts and review replies from that one source. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Write our careers page", "employer branding", "what's our EVP", "why work here", "rewrite our job descriptions", "culture posts for LinkedIn", "how do we reply to this Glassdoor review", "we can't hire senior engineers", "candidates don't know who we are".
- Before a hiring push, after a funding round, a reorganisation or layoffs, or when offer acceptance or application quality drops.
- Not for customer-facing messaging: use `messaging-framework`.
- Not for a kit of posts employees share about the product: use `employee-advocacy-kit`.
- Not for internal announcements to staff: use `internal-comms`.
- Not for the founder's personal brand: use `founder-brand-strategy`.
- Not for replies to customer reviews: use `review-reply-writer`.

## What you need

Required:
- **Employee evidence**, at least one of: engagement or eNPS survey comments, exit-interview themes, five to eight short employee interviews, Glassdoor or Indeed reviews (pasted). Without it, the EVP is a hypothesis and is labelled so.
- **Who you're hiring**: the roles for the next 6–12 months and the people you want (level, skills, location).

Ask for, or assume and state:
- **Facts**: pay policy (do postings show ranges; some places require it by law, so check local rules), benefits, remote or office policy, team sizes, growth, the interview process and its length.
- **Rival employers**: three to five companies your candidates also consider.
- **Mission and values**, and the brand voice.
- **Consent**: which employees agree to be quoted, named or photographed.

## Data and tools

- **In Slate:** Brand Kit gives the mission, positioning and voice. Web research reads your careers page and rival employers' careers pages. Knowledge Base holds the handbook, culture documents and survey results. Glassdoor, Indeed and LinkedIn data aren't in Slate yet: paste the reviews.
- **With the Slate MCP server:** `get_brand_context` for mission, positioning and writing style; `web_research` with `action: "scrape"` for your careers page and three to five rivals' careers and job pages, and `action: "google_search"` for "<company> careers" or "<role> jobs <city>" to see what candidates find.
- **Without Slate:** reviews and survey comments pasted, careers pages read with web fetch.

## Procedure

1. **Gather the employee truth.** Code reviews, survey comments and interviews into themes: why people joined, why they stay, why they leave, what surprised them, and what this place isn't. Count each theme. Keep short quotes, anonymised unless the person agreed to be named. Ask for missing facts, rival employers and consents in one message before drafting.
2. **Map rival employers.** Read three to five rivals' careers pages and a few of their job ads. List what they all claim. Those claims can't lead your content, because they don't help a candidate choose.
3. **Write the EVP.** Three or four pillars where three things overlap: what employees value, what's true and different from rivals, and what the target candidates want. Each pillar gets a claim, proof (a fact, a story or a quote) and the honest trade-off ("not for you if you want…"). Then one line that sums it up.
4. **Write the careers page.** In order: a hero with the EVP line and who you're hiring; the work itself (the problems, the customers, the impact); how you work (the pillars with proof); two or three team stories; benefits with specifics, not "great benefits"; the hiring process step by step with timings; values described as behaviours; open roles; FAQ (remote, relocation and visas, pay ranges, career growth); and "this isn't for you if".
5. **Write job-ad openings.** The first four lines decide whether a candidate reads on: the problem this hire will own, what success looks like in the first 6–12 months, who they'll work with, one specific proof point. Then must-haves (keep them few; long lists put off qualified people) and nice-to-haves, the pay range where policy or law allows, and the process. Remove gendered and exclusionary wording and internal jargon.
6. **Plan the culture posts.** A month of four to eight posts for LinkedIn and other channels: a decision and why it was made, a mistake and what changed, a team ritual, an employee's path, a hiring manager on what they look for, the work behind a launch. Each names the pillar it supports and the proof it uses. Decide which go on the company page and which employees post themselves, with consent.
7. **Draft the review replies.** Triage first: fair and specific criticism, vague negativity, factual error, or a post that breaks the platform's rules (report it instead of replying). Then reply: thank them, acknowledge the specific point, say what has changed or is being done (only if true), correct facts calmly, invite a follow-up through a general address, and never identify the reviewer or share confidential details. Positive reviews get a short, specific thank-you. Write each reply individually; templates show the pattern, not the text.
8. **Check against reality.** Every claim must be true today for the roles you're hiring; HR or legal confirms pay, benefits and policy wording; quoted employees have agreed; the voice matches the brand. Never write reviews for employees, and never offer anything in return for reviews.

## Output

```markdown
## Employer brand: <company>, <date>
Evidence: <n> reviews (<platforms>, <window>), <n> survey comments, <n> interviews. Rivals read: <list>.

### EVP
| Pillar | Claim | Proof | Trade-off ("not for you if") |
One line: …

### Careers page
<section by section, ready to paste>

### Job-ad opening (per role)
Problem you'll own: … First year: … You'll work with: … Proof: …

### Culture posts (month 1)
| Week | Format | Pillar | Proof used | Channel | Who posts | Consent |

### Review replies
| Review (summary, date) | Type | Reply |

### To confirm before publishing
- <claim or fact>: <owner>
```

## Quality checks

- Every EVP pillar has proof from employee evidence and a stated trade-off.
- No lead claim appears on most rivals' careers pages.
- Pay, benefits and policy facts were confirmed by HR or legal and are current.
- Quoted or pictured employees gave consent; reviewers are never identified.
- Job ads have short must-have lists and no gendered or exclusionary wording.
- Review replies are specific, calm and promise only what's true.

## Common mistakes

- **"We're a family."** Candidates read it as long hours and blurred boundaries. Describe how people actually work together.
- **Claims employees would laugh at.** If reviews say the pace is relentless, "great work-life balance" destroys trust. Name the trade-off instead.
- **Perks instead of the work.** Snacks and ping-pong don't decide a senior hire; the problem, the team and the growth do.
- **Hiding pay.** Ranges filter for fit early and are required in some places.
- **Defensive replies.** Arguing with a former employee in public loses every reader who sees it.
- **One-off effort.** A careers page refresh without the posts and replies that follow fades within a quarter.

## Related skills

- `brand-voice`: keep employer content in the brand's voice.
- `employee-advocacy-kit`: posts and guidance for employees to share.
- `linkedin-post-writer`: write the culture posts one by one.
- `linkedin-content-calendar`: fit the culture posts into the wider calendar.
- `internal-comms`: tell employees before the outside world.
- `founder-brand-strategy`: the founder's posts that attract senior hires.
