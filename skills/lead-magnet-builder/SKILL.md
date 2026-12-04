---
name: lead-magnet-builder
description: "Plans and builds a lead magnet that attracts buyers rather than just email addresses: finds a narrow, frequent problem from customer evidence, scores five to eight concepts on specificity, speed to value, bridge to the product, uniqueness, distribution and effort, picks the format by the job (checklist, template, calculator, swipe file, benchmark from your own data, quiz, email course), writes the asset itself or the calculator with its formulas, decides the gate and the form fields, and drafts the capture page, delivery and follow-up. Use when someone asks for a lead magnet, gated content, a content upgrade, a checklist, template or calculator to capture emails, what to offer in exchange for an email, or why their ebook gets no downloads."
license: MIT
compatibility: "Any AI agent. Web search helps check what already exists on the topic; keyword data and customer call notes make the choice of problem stronger but are optional."
metadata:
  title: "Lead magnet builder"
  category: "CRO and experimentation"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, web_research, keyword_research, create_artifact, share_artifact (Slate MCP); Brand Kit, Web research, Semrush, Calls, Artifacts and Images in the Slate app"
  homepage: "https://slatehq.com/skills/lead-magnet-builder"
  author: "Slate"
  version: "1.0.0"
---

# Lead magnet builder

Builds a free resource that the right people want enough to trade an email for, and that leads naturally to the product. Most lead magnets fail in one of two ways: a broad ebook nobody finishes, or a popular download that attracts people who will never buy. This skill picks a narrow, frequent problem from evidence, scores several concepts before building one, writes the actual asset rather than an outline, and decides the gate, fields, delivery and follow-up by the goal: list growth, sales pipeline or product sign-ups. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your audience and products.

## When to use

- "Create a lead magnet", "gated content idea", "content upgrade for this post", "a checklist / template / calculator to capture emails", "what should we give away for an email", "our ebook gets no downloads", "a lead magnet for this campaign".
- B2B and consumer, for newsletters, demand generation, paid social lead campaigns and blog content upgrades.
- Not for a full interactive free tool that needs engineering: use `free-tool-strategy`. Not for a buyer-facing ROI business case: use `roi-calculator`.
- Not for an original research report: use `original-research-report`. Not for the nurture emails in depth: use `email-sequence`.
- Not for building and publishing the capture page on Slate CMS: use `landing-page-builder`.

## What you need

Required:
- **What you sell and to whom**: product, ideal customer, the problem it solves.
- **The goal**: list growth, sales pipeline, or product sign-ups. It changes the gate, the fields and the measure.

Ask for, or assume and state:
- **Evidence of the problem**: frequent questions from sales calls, support and communities; the blog posts that get the most traffic; searches for "<topic> template", "checklist" or "calculator".
- **Assets you already have**: internal checklists, templates the team uses, playbooks, your own data. These are often the best magnets.
- **Where it will be promoted**: blog posts, paid social, newsletter, partners, sales outreach.
- **Build limits**: design help, spreadsheet only or a web developer, deadline.
- **Existing lead magnets** and how they performed.

## Data and tools

- **In Slate:** Brand Kit gives the audience, products and voice. Web research shows what the top results and competitors already offer on the topic. Semrush, built in, shows search demand for "template", "checklist" and "calculator" searches. Calls holds recorded sales and customer calls: ask Cowork for the questions prospects ask most often. Artifacts keep the draft to share with the team. Images makes a cover or preview image.
- **With the Slate MCP server:** `get_brand_context`; `web_research` with `action: "google_search"` for the topic plus "template", "checklist" or "calculator", and `action: "scrape"` to read the best existing ones; `keyword_research` with `view: "overview"` for demand and `view: "related"` with `keyword_type: "questions"` for the questions people ask; `create_artifact` (`title`, `content_text`) for the draft and `share_artifact` to share it. Call recordings and image generation aren't available through MCP.
- **Without Slate:** the user describes the audience and products; the agent's web search for what exists; a keyword tool if available; deliver the asset as a document or spreadsheet.

## Procedure

1. **Fix the goal and the reader.** Write the goal, the reader (role, company type, buying stage) and what they should do after using the magnet. A list-growth magnet can be broad in audience; a pipeline magnet must be narrow enough that most people who download it could buy.
2. **Find the problem from evidence.** List three to five problems that come up often, hurt, and are solved better with the product. Note the source of each (calls, support, search demand, top posts). A problem with no evidence is a guess; mark it so.
3. **Generate five to eight concepts**, each in one line: "<format> that helps <reader> <do the job> in <time>". Example: "A month-end close checklist that helps finance leads at 50–200-person companies close in five days."
4. **Score the concepts** 1–5 on six tests: **Specific** (one job, one reader); **Fast value** (useful within 15 minutes); **Bridge** (using it shows why the product helps); **Unique** (built on your process, data or expertise, not a rewrite of the top results); **Distribution** (traffic or a channel exists for the topic); **Effort** (5 = least work). Total out of 30. Pick the top one; on a tie, take the lower effort.
5. **Check what already exists.** Read the three best free resources on the topic. Yours must be more specific, easier to use, or based on something they don't have. If an excellent free equivalent already ranks first, choose another concept.
6. **Match the format to the job.** A process where mistakes are costly: checklist. A document people make again and again: template. A decision that needs numbers: calculator. A need for ideas: swipe file of real examples. A wish to compare with peers: benchmark from your own data only, with the sample stated. A wish for a diagnosis: scored quiz or assessment. Learning over days: email course. Avoid long ebooks unless the content is original research.
7. **Build the asset itself** to the spec for its format in `references/formats.md`. Write the full content, not an outline. For a calculator, write the inputs, formulas, assumptions, default values and a worked example; build it as a spreadsheet first. Never invent statistics, benchmarks or quotes: use the user's data or cite sources.
8. **Decide the gate and fields.** Ungated, with an optional email for the editable copy: for search traffic, links and top-of-funnel reach. Partial (preview free, full version for an email): a balance. Full gate: high-value, bottom-of-funnel assets with sales follow-up. Fields: email only for list growth; add company or work email only when sales will follow up. Say what the person will receive by email. Use `form-cro` for anything longer.
9. **Write the capture copy.** Headline with the outcome; who it's for; a preview image; three to five bullets of what's inside; the form; a button that names the asset ("Send me the checklist"); a privacy line. For content upgrades, a short inline box in each related post.
10. **Plan delivery, follow-up and measurement.** Instant access on the thank-you page plus an email copy; one next step on the thank-you page tied to the product. Three to five follow-up emails over about two weeks that help the reader use the asset and then bridge to the product. Tag the lead source in the CRM. Measure capture rate by source, use of the asset, and leads that reach a meeting, sign-up or purchase; review after 30 and 90 days and retire magnets that capture but never convert.

## Output

```markdown
## Lead magnet: <working title>
Goal: <list growth / pipeline / sign-ups>. Reader: <role, company, stage>. Evidence: <sources>.

### Concepts
| Concept | Specific | Fast value | Bridge | Unique | Distribution | Effort | Total |

### Chosen: <concept>
Why: <two sentences, including how it beats what already exists>.

### The asset
<full content of the checklist / template / calculator spec with formulas / quiz>

### Capture
Gate: <ungated / partial / full>. Fields: <list>. Headline · bullets · button · privacy line.

### Delivery and follow-up
Thank-you page next step: <…>. Emails: <day, purpose, link to product>.

### Measurement
<capture rate by source, usage, leads to meeting or sign-up; review dates>
```

## Quality checks

- The problem is backed by at least one named source, or marked as a guess.
- The asset is complete and usable today, not an outline or a promise.
- Every number in the asset is the user's data or cited; nothing is invented.
- The bridge to the product is visible in the asset or the thank-you step, without turning the asset into an advert.
- Gate and fields match the goal.
- The follow-up plan exists before launch, not after leads arrive.

## Common mistakes

- **A broad ebook.** "The ultimate guide to marketing" is long, generic and rarely finished. Solve one job.
- **A magnet unrelated to the product.** A popular giveaway that attracts people who can't buy fills the list with the wrong readers.
- **Outlines instead of assets.** The value is in the finished checklist or the working calculator.
- **Invented benchmarks.** A "report" with made-up numbers is a liability. Use your own data or none.
- **Too many fields.** Ask only for what the next step needs.
- **No follow-up.** The download is the start; without useful follow-up the lead goes cold within days.

## Related skills

- `landing-page-builder`: build and publish the capture page on Slate CMS.
- `form-cro`: the capture form's fields and errors.
- `email-sequence`: the follow-up emails in full.
- `free-tool-strategy`: when the idea needs a real interactive tool.
- `roi-calculator`: a buyer-facing business case calculator.
- `newsletter-growth-plan`: use the magnet as part of list growth.
