---
name: ai-prompt-set-builder
description: "Designs the prompts to track in AI search by persona, buying stage and question type, checks coverage against the prompts already tracked, and loads the approved set into Slate's AI Tracker under topics people can read. Use when someone asks which prompts to track, to build or expand an AI visibility prompt set, to set up AI Tracker, to add prompts for ChatGPT or Perplexity tracking, or to fix a prompt set that only asks branded questions. Requires Slate (slatehq.com): AI Tracker and Prompt Analysis."
license: MIT
compatibility: "Requires Slate's AI Tracker and Prompt Analysis (app or MCP server) to read the current set and load prompts. The design steps work in any agent, but without Slate the prompts end as a CSV with nowhere to be tracked."
metadata:
  title: "AI prompt set builder"
  category: "AI visibility (AEO/GEO)"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "list_topics_prompts, query_prompt_analysis, manage_topics, bulk_prompts, manage_prompts, get_brand_context, keyword_research, web_research (Slate MCP); AI Tracker, Prompt Analysis and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/ai-prompt-set-builder"
  author: "Slate"
  version: "1.0.0"
---

# AI prompt set builder

The tracked prompt set is the measuring instrument for AI visibility. Built from the brand's own vocabulary, or mostly from branded questions, it makes every later report flattering and wrong. This skill builds the set from buyer evidence, spreads it across personas, buying stages and question types, keeps unbranded prompts free of the brand's name, and loads it into AI Tracker under topics named the way buyers talk, only after the user approves every row.

> **Requires Slate.** This skill runs on AI Tracker (tracked topics and prompts) and Prompt Analysis (each prompt's buying stage, question type and brand in prompt) from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Which prompts should we track", "set up AI Tracker", "build our prompt set", "add prompts for ChatGPT tracking", "our prompts are all branded", "track a new product, persona or segment".
- After an `ai-visibility-snapshot`, to grow its ten prompts into a full set.
- When reports look too good, or too noisy, to trust.
- Not for a one-off live check: use `ai-visibility-snapshot`.
- Not for researching what buyers ask as a content exercise: use `ai-question-research`.
- Not for other countries and languages: use `multilingual-ai-visibility`.

## What you need

Required:
- **Brand, products and competitors**: from Brand Kit; ask only for what's missing.
- **Personas**: 2 to 4 buyer types (role, company type, the job they hire the product for). Brand Kit audiences, or ask.

Ask for, or assume and state:
- **The measurement question**: what decision the set informs ("are we on the shortlist when mid-market finance teams compare tools?").
- **Evidence of buyer language**: question keywords, People Also Ask, sales and support questions, review phrases. If none is given, gather it in step 3.
- **Platforms and countries**: default the engines the buyers use and the main market.
- **Schedule**: default weekly. Budget: answers per month the workspace can spend.

## Data and tools

- **In Slate:** Brand Kit holds personas, products and competitors. AI Tracker holds topics, prompts, platforms, countries and schedules. Prompt Analysis labels every prompt by buying stage (Discovery, Consideration, Purchase, Support), question type (Recommend, Compare, Alternatives, Reviews, Check the price, Buy / sign up, How-to, Learn, Troubleshoot, Other) and brand in prompt (Unbranded, Competitor, Your brand, Both), and counts prompts per label. Semrush question keywords, Search Console queries and recorded sales calls give buyer wording.
- **With the Slate MCP server:** `get_brand_context`; `list_topics_prompts` with `view: "topics"`, then `view: "prompts"` (`isActive: true`; filters `buyingStage`, `questionType`, `brandInPrompt`) for the current set and its labels; `query_prompt_analysis` with `view: "breakdown"` and `groupBy` each label for coverage counts, and `view: "brands_named"` for brands buyers name; `keyword_research` with `view: "related"` and `keyword_type: "questions"`; `web_research` with `action: "google_search"` for People Also Ask. To load: `manage_topics` (`action: "create"`), `bulk_prompts` (`action: "upload"` with CSV text of prompt and topic, `platforms`, `countries`, `cronExpr`), then `action: "upload_status"`; `manage_prompts` (`action: "create"`) for one or two prompts and `action: "set_labels"` to correct a label. Search Console queries and recorded calls are in the app only.
- **Without Slate:** run the design steps and deliver a CSV. There is no tracker to load it into.

## Procedure

1. **Write the measurement question** in one sentence. Every prompt must help answer it.
2. **Read the current set.** Topics, active prompts, and label counts by stage, question type and brand in prompt. Note the skew ("70% branded", "no Purchase prompts", "no Compare prompts"), duplicates and prompts that are really keywords ("crm software").
3. **Gather buyer language.** Question keywords, People Also Ask, sales and support questions, review phrasing, competitor names buyers use, and any snapshot prompts. Every new prompt carries its source.
4. **Fill the grid.** Personas × stages × question types, only in cells the evidence supports. Use the patterns in `references/prompt-patterns.md`. Rule-of-thumb mix: Discovery 25–35%, Consideration 35–45%, Purchase 15–25%, Support 5–10%; Unbranded 60–75%, Competitor 15–25%, Your brand 10–15%.
5. **Write each prompt as a buyer would type it.** One job per prompt, 6 to 25 words, conversational, with persona context when it changes the answer ("for a 20-person agency"). Unbranded prompts never contain the brand, its products or its domain; comparison prompts name competitors only. No leading wording ("why is <brand> the best").
6. **Group into topics.** 3 to 8 topics named as buyers say them ("Invoice approval software"), 5 to 20 prompts each. Don't make topics out of stages or question types; those are labels already.
7. **Size it.** Answers per run = prompts × platforms × countries. State answers per month at the chosen schedule. Cut exploratory prompts before core ones if the budget is tight.
8. **Remove overlap.** Drop prompts already tracked word for word and near-duplicates that measure the same question twice. Mark each new prompt core (kept for trend) or exploratory (reviewed each quarter).
9. **Show the rows and wait.** Count, every prompt in full, its topic, persona, expected stage, question type, brand in prompt and source. Nothing is written before an explicit yes.
10. **Load.** Create missing topics, upload the rows with platforms, countries and schedule; leave the first live run off unless the user asked for it (it spends credits). Check the upload job and report prompts created against rows sent, and any skipped as duplicates. A started job is not created prompts.
11. **Check the labels** a few minutes later: new prompts show as pending until labelled. Compare the labels with your intended stage and type; report differences, and correct a label only when the user agrees.
12. **Record the version**: date, prompt count, what changed and why.

## Decision rules

- Editing a tracked prompt's text starts a new measurement. Add the new wording as a new prompt and pause the old one; never rewrite in place.
- Report visibility on unbranded prompts. Branded prompts are for accuracy and comparison checks; they inflate mention rates.
- A persona or country variant is a separate prompt only when the answer would differ.
- After 8 weeks, pause prompts where no tracked brand has appeared in any answer: they measure the category, not the competition.

## Output

```markdown
## Prompt set v<n>: <brand>, <date>
Measurement question: <one sentence>. Platforms: <list>. Countries: <list>. Schedule: <weekly>.
Answers per month: <prompts × platforms × countries × runs>.

### Coverage before → after
| Label | Before (prompts) | After (prompts) |

### Prompts to add
| # | Prompt | Topic | Persona | Stage | Question type | Brand in prompt | Core/explore | Source |

### Prompts to pause (and why)
### Load receipt (after approval)
Topics created: <list>. Rows sent: <n>. Prompts created: <n>. Skipped: <n> (<reason>).
```

## Quality checks

- Every prompt has a source in buyer evidence; none is invented from the brand's own copy.
- No unbranded prompt contains the brand, product names or domain.
- Each prompt asks one thing; no compound or leading prompts.
- Coverage shows every stage the business sells into, and at least Compare, Alternatives and Recommend question types.
- The user approved the exact rows before anything was loaded, and the load is reported from the job's status, not assumed.

## Common mistakes

- **Keywords pasted as prompts.** "project management software" is a search, not a question someone asks an assistant.
- **Branded-heavy sets.** They report high visibility that buyers never see.
- **Paraphrase clutter.** Five wordings of one question count it five times.
- **Rewriting prompts in place.** It silently breaks the trend.
- **Topics by funnel stage.** Stage is a label; topics should read like what buyers want.
- **Loading without approval.** A polluted set is hard to clean and costs credits every week.

## Related skills

- `ai-visibility-snapshot`: ten probed prompts to start from.
- `ai-question-research`: mine buyer questions before writing prompts.
- `ai-visibility-report`: read what the set measures each month.
- `multilingual-ai-visibility`: prompt sets per country and language.
- `icp-and-personas`: define the personas the grid uses.
