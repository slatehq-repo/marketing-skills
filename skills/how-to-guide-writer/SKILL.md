---
name: how-to-guide-writer
description: "Writes step-by-step how-to guides and tutorials a reader can follow on the first try: a stated end result and prerequisites, one action per step with the exact interface labels, what the reader should see after each step, planned screenshots with captions and alt text, a final check that proves it worked, and troubleshooting for the steps that usually fail. Every step is marked as tested, taken from official documentation or unverified, and no button name or menu path is invented. Use when someone asks for a tutorial, how-to guide, step-by-step walkthrough, help-centre article, setup or integration guide, or getting-started guide for a product, tool or process."
license: MIT
compatibility: "Any AI agent. Best with a browser or terminal to run the steps and capture screens, or with screenshots and test access supplied by the user; web search finds the official documentation."
metadata:
  title: "How-to guide writer"
  category: "Content production"
  requires: "none"
  data-needed: "None"
  slate-tools: "screenshot_page, web_research, get_brand_context, create_artifact (Slate MCP); Screenshot, Web research, Research, Brand Kit and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/how-to-guide-writer"
  author: "Slate"
  version: "1.0.0"
---

# How-to guide writer

Writes the tutorial a reader can follow on the first try: what they'll have at the end, what they need before starting, one action per step with the interface labels exactly as they appear, what they should see after each step, a final check that proves it worked, and fixes for the places people get stuck. Each step is marked as tested, taken from official documentation or unverified, and screenshots are planned per step with captions and alt text, so nothing in the guide is a guess about a button that may not exist. In [Slate](https://slatehq.com) it also captures screenshots of public pages and reads the product's documentation, so the labels in the guide match what the reader will see.

## When to use

- "Write a tutorial on …", "a how-to guide for setting up X", "step-by-step walkthrough", "help-centre article", "getting-started guide", "how to connect X to Y", "turn our docs into a guide customers can follow".
- Feature-adoption and integration guides for product marketing; "how to" searches where the results page shows step-by-step guides.
- Not for a how-to article that explains a method without walking through screens: use `seo-article-writer`.
- Not for release notes: use `release-notes-writer`.
- Not for a video tutorial script: use `youtube-video-script`.
- Not for briefing a writer on the topic: use `content-brief`.

## What you need

Required:
- **The task and the end state**: what the reader will have working at the end.
- **The product or tool**, with the version, plan or edition the guide covers.
- **The reader's starting point**: skill level and what they already have set up.

Strongly recommended:
- **A way to run the steps**: a test account, sandbox or CLI the agent can use, or screenshots and a screen recording from someone who just did it.
- **The official documentation** URL.

Optional:
- **House style** for interface labels, typed values and screenshots (cropped, annotated, light or dark mode).
- **Where it will be published** (blog, help centre, docs) and a target query if it's for search.
- **Variations to cover**: operating systems, plans, roles.

Ask in one message. If there's no way to run the steps and no recent screenshots, say the guide will rest on documentation alone and mark every step accordingly.

## Data and tools

- **In Slate:** Screenshot captures any public page, full page or the first screen (a sign-up page, a settings page in public docs, a pricing page). Web research reads the official docs, help centre and changelog to confirm labels and versions. Research (app only) finds YouTube walkthroughs and pulls their transcripts to cross-check the flow. Brand Kit gives product names and voice. Artifacts holds the guide. Screens behind a login need a browser session or the user's own captures.
- **With the Slate MCP server:** `screenshot_page` with `url`, `screenshot_type: "fullPage"` or `"aboveTheFold"`, and `wait_time` for slow pages; `web_research` with `action: "scrape"` (`url`) for documentation and `action: "google_search"` (`query`) to find the official page; `get_brand_context`; `create_artifact` for the guide. YouTube transcripts are not available through MCP yet: use the Slate app.
- **Without Slate:** a browser tool the agent can drive, or the user's screenshots and recordings; the agent's web fetch for documentation; a terminal for command-line and code steps.

## Procedure

1. **Define the end state and the path.** Write one sentence: "By the end, you'll have <a specific working result>." The reader's starting point decides what's a prerequisite and what's a step. Cover one path. Branch only where the reader must choose (operating system, plan); otherwise write separate guides.
2. **Gather the truth about the interface.** In order of trust: running the steps yourself now; screenshots or a recording from this month; the official documentation and changelog, with their dates; a recent walkthrough video. Note the version, plan and date. Say which plan a gated feature needs.
3. **Walk the path and log it.** Do the task end to end, or follow the recording, and log every action: where you are, what you clicked or typed (the exact label, its case and where it sits), what appeared, how long it took, and anything unexpected, such as a permission prompt, a confirmation email or a sync that takes minutes. The log is the raw material; the guide is an edited version of it.
4. **Mark the evidence for each step.** Tested (done in this run, dated), Docs (from official documentation, dated, not run), or Unverified (from a secondary source). Unverified steps carry a flag and don't ship unchecked. When you're unsure of a label, describe the action generically ("open the integration settings") and flag it; never borrow a label from a similar product.
5. **Write the steps.** One action per step, starting with the verb. Name the place before the action ("In the left sidebar, select **Integrations**"). Use the exact label, formatted the same way every time: bold for interface elements, code formatting for anything typed. Explain why only where the reader would hesitate. After each step or short group, say what the reader should see. At decision points, write "If you see X, do Y". Step-writing rules and examples: `references/step-writing.md`.
6. **Plan the screenshots.** One where the screen changes in a way the reader needs to recognise, not one per click. For each: what to capture, the crop (the relevant panel, not the whole desktop), a marker on the element, a caption saying what to notice, and alt text describing what it shows. Blur personal data, emails and keys. Capture public pages with a screenshot tool; take in-app screens from the test run or ask the user; otherwise write `[SCREENSHOT: step <n> | what it shows | alt text]`.
7. **Add the safety rails.** Prerequisites: accounts, plan, permissions, what to have ready, time needed. A warning before any step that deletes, overwrites, bills or sends something to customers. Troubleshooting from the failures you hit and from support or community threads, written as symptom, cause, fix. A final check that proves it worked: a test record, a success message, a query that returns the expected result. One or two next steps.
8. **Fit the page.** For search, the title names the task and the tool, and the first two or three sentences say what the reader will achieve and how long it takes. Add "Last tested <date> on <version or plan>". Don't add HowTo structured data for search features: Google stopped showing HowTo rich results in 2023, so Article markup is enough unless another consumer of the page needs HowTo.
9. **Test the guide, not the log.** Follow the written guide from the top as a reader would, ideally in a clean account or by someone who hasn't done the task. Every point where you needed knowledge that isn't in the text is a missing step. Fix it, then record the test date.
10. **Deliver.** The guide, the test log, the screenshot list, open flags and a re-test trigger: the next product release, a UI change, or a fixed interval.

## Output

```markdown
# How to <do the task> in <product>
Last tested <date> on <version or plan> · About <n> minutes · For <reader level>

<2–3 sentences: what you'll have at the end, and who this is for>

**Before you start**
- <account, plan, permission>
- <what to have ready>

## Step 1: <Verb> <object>
In <place>, select **<Label>**.
<why, only if the reader would hesitate>
You should see <what appears>.
[SCREENSHOT: 1 | <what it shows> | <alt text>]

> Warning: <before anything irreversible>

## Check that it worked
## Troubleshooting
| Symptom | Likely cause | Fix |
## Next steps

---
Test log       step | evidence (tested / docs / unverified) | date | notes
Screenshots    step | file or "to capture" | caption | alt text
Open flags     flag | step | owner
Re-test when   <trigger>
```

Short guides (under about eight steps) can use one numbered list instead of a heading per step.

## Quality checks

- Every step has an evidence mark; no unverified step ships without a flag.
- Every label matches the product as tested or as documented on a stated date.
- One action per step, and the reader is told what they should see.
- Prerequisites name the plan and permissions needed.
- A final check proves the task worked.
- Every screenshot has a caption and alt text, and shows no personal data or secrets.
- Someone followed the written guide from scratch, and the date is recorded.
- The guide shows "Last tested" with the version or plan.

## Common mistakes

- **Inventing labels.** A guide that says "click **Connect**" when the button reads "Add integration" strands the reader at the first step.
- **Skipping the obvious step.** Saving, confirming an email, waiting for the first sync: obvious to the writer, invisible to the reader.
- **Two actions in one step.** "Open settings and add your key" hides the second action from skimmers.
- **Docs-only guides.** Documentation lags the product and leaves out permission prompts and wait times.
- **Whole-screen screenshots** with no marker; the reader can't find the element.
- **No final check.** The reader finishes and doesn't know whether it worked.
- **Undated guides.** Without "last tested", a stale guide looks as trustworthy as a fresh one.

## Related skills

- `content-brief`: research the query and the results page before writing a search tutorial.
- `seo-article-writer`: how-to articles that explain a method rather than a product's screens.
- `release-notes-writer`: announce the change a guide depends on.
- `youtube-video-script`: a video version of the same walkthrough.
- `editorial-qa`: the pre-publish review.
- `fact-checker`: verify any figures or claims around the steps.
