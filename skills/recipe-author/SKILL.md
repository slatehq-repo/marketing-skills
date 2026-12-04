---
name: recipe-author
description: "Turns a task the team repeats into a Slate Recipe: a saved playbook with a short input form, a few lean steps that each say what to read, what to do and what to write, the tools each step may use, review gates before anything leaves Slate, and named deliverables. Builds it from a real past example, validates it, test-runs the draft only when asked and publishes on a yes; also edits and runs existing recipes. Use when someone asks to save this as a recipe or playbook, make a process the team can rerun, standardise how we do a teardown, brief or audit, turn what we just did into something reusable, or change or run a recipe. Requires Slate (slatehq.com): Recipes."
license: MIT
compatibility: "Needs Slate Recipes, in the Slate app or through the Slate MCP server (read, save, validate, publish and run). Without Slate, the same structure works as a written playbook: inputs, steps with objective, actions and output, review points and deliverable templates."
metadata:
  title: "Recipe author"
  category: "Marketing operations and automation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "query_recipes, save_recipe, validate_recipe, publish_recipe, run_recipe (Slate MCP); Recipes and Brand Kit in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/recipe-author"
  author: "Slate"
  version: "1.0.0"
---

# Recipe author

Captures how the team does a recurring job (a competitor teardown, a content brief, a monthly page audit) as a Slate Recipe anyone can run from a form and get the same quality every time. It starts from a real past example rather than a blank template, so the steps carry the judgement calls and corrections that made the original good. Each step states its objective, its instructions and the document it writes; review gates pause the run before anything is published or sent. The recipe is validated before saving, tested on the draft when the user asks, and published only on a yes.

> **Requires Slate.** This skill runs on Recipes from [Slate](https://slatehq.com), the AI marketing platform. Use it inside Slate, or connect the Slate MCP server to Claude, ChatGPT, Cursor or any MCP client.
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.
> - MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp` (sign in with your Slate account). Setup: https://slatehq.com/slate-mcp

## When to use

- "Save this as a recipe", "make this a playbook the team can run", "standardise our competitor teardown", "turn what we just did into something reusable", "every new writer should produce briefs like this".
- "Change the content brief recipe so it also checks AI answers", "run the monthly audit recipe for the pricing page".
- Not for a fixed chain of steps that runs per sheet row: use `workflow-builder`.
- Not for teaching the agent a way of working whenever a topic comes up in chat: use `skill-creator`.
- Not for running something on a cadence: use `scheduled-routines` (it can run a recipe's job on a schedule).

| The team wants | Build |
|---|---|
| A form someone fills in; an agent does research and judgement across tools; documents come out | Recipe (this skill) |
| The same steps every time, often across many rows | Workflow |
| "Whenever I ask for X in chat, do it this way" | Skill |
| A one-off | Nothing: just do the work |

## What you need

Required:
- **The job and its deliverable**: what the recipe produces and for whom.
- **One real past example**: the conversation, the finished output, or the notes from the last time it was done well. This is the best source of steps and rules.

Ask for, or assume and state:
- **Who runs it and how often.** Default: any team member, on demand.
- **What changes each run** (these become inputs) and what stays fixed (these go in the steps).
- **Deliverable format**: Markdown document by default; CSV or XLSX for tables people download; PDF, DOCX, PPTX or HTML when it's sent outside.
- **Review points**: where a person must approve before the run continues. Default: before anything is published, sent or changed outside Slate.
- **House rules**: voice, sources to trust or avoid, length limits.

## Data and tools

- **In Slate:** Recipes holds the playbook: an input form, ordered steps (each with an objective, instructions and the document it writes), the tools each step may use, intermediate and final documents, and optional review gates that pause a run for approval. Every run already has the workspace Brand Kit (brand, domains, competitors, voice), so the recipe never asks for them. Recipes have a draft and published versions; runs use the published version unless you test the draft. Ask Cowork to build or edit one, or build it yourself in Recipes.
- **With the Slate MCP server:** `query_recipes` with `view: "list"` (`search`) to find recipes, `view: "detail"` (`recipe_uid`) to read one's full document, `view: "catalog"` for the tools this workspace can use, and `view: "run"` or `view: "run_artifacts"` (`run_id`) for a run's status and outputs. `save_recipe` without `recipe_uid` creates a recipe (`name`, `description`, `draft_doc_json`); with `recipe_uid` it updates the draft. `validate_recipe` and `publish_recipe` take the `recipe_uid`. `run_recipe` takes `recipe_uid`, `input` (keys match the declared inputs), `draft: true` to test the draft, and `user_confirmation` quoting the user's own request to run. Read an existing recipe with `view: "detail"` and copy its document structure before writing a new one. Step template and a worked example: `references/recipe-template.md`.
- **Without Slate:** write the same parts as a playbook document (inputs, steps with objective, actions and output, review points, deliverable templates) and run it by hand or with any agent.

## Procedure

1. **Confirm it's a recipe** with the table above. If it's a one-off, do the work instead and say why.
2. **Mine the example.** List what was asked, which data came from where, the judgement calls made, what was produced, and every correction the user made along the way. Corrections become explicit rules in the steps; they are what a generic prompt misses.
3. **Split variable from fixed.** Things that change per run become inputs: usually two to five required ones (target keyword, competitor, page URL, country), each with a clear label and help text. Optional inputs get sensible defaults. The brand's own site, competitors and voice come from the Brand Kit, never from an input.
4. **Name the deliverables.** Final documents are what the user sees; intermediate documents exist only if a later step reads them. Produce each deliverable directly in its final format; don't write a document and then add a step to convert it.
5. **Draft the steps**, the fewest that keep the work clear (three to six is typical; every step adds time and cost). Each step has: Objective (one or two lines naming the inputs and documents it reads), What to do (sub-steps, decision rules, thresholds, and the tools it uses named where they're used), and Output (the one document it writes). Merge steps that belong together, such as finding pages and reading them.
6. **Give each step only the tools it needs**, chosen from this workspace's tool list. For any step that depends on first-party data (Search Console, AI Tracker), add: "If this data is empty, note the gap and continue with what's available." A run should never stall waiting for data that won't arrive.
7. **Add review gates** before any step that publishes, sends or changes tracked data, and after expensive research if the user wants a checkpoint. The gate says what the reviewer should check.
8. **Save the draft and validate.** Fix every error and rerun validation. Structural rules: each document has exactly one step that writes it; a step only reads documents an earlier step wrote; at most 50 inputs, 50 documents and 25 steps, and up to 20,000 characters of instructions per step.
9. **Test only when asked.** A run can use credits. Run the draft with the inputs from the real example and compare the result with the past deliverable: missing sections, generic text, wrong or missing data. Fix the steps, validate, and test once more if the user wants.
10. **Publish on an explicit yes.** Explain that runs use the published version, edits need a new publish, and runs already started stay on the version they began with.
11. **Hand over** the recipe card in the output format below.

## Decision rules

- **Edits change the same recipe.** Read its current document, change only what was asked, save it as the same recipe, and validate. Never create a copy unless the user asks for one.
- **Runs need their inputs.** Find the recipe; if several names match, ask which one. Ask for all missing required inputs in one message, show the defaults for optional ones, start the run, and report its inputs. Don't describe the output until the run has finished.
- **Write rules, not adjectives.** "Use only sources from the last 12 months; flag anything older" beats "use up-to-date sources".

## Output

```markdown
## Recipe: <name> (<draft | published v<n>>)
Link: <recipe link>. Owner: <name>. Run it when: <trigger in the team's words>.

### Inputs
| Input | Type | Required | Default | Help text |

### Steps
| # | Step | Reads | Tools | Writes | Review gate |

### Deliverables
- <name> (<format>): <what it contains>

Validation: <ok | issues>. Test run: <date, inputs, verdict> | not run.
Rules taken from the example: <the 2 to 4 corrections turned into rules>
```

## Quality checks

- Every input is used by at least one step, and none asks for something the Brand Kit already holds.
- Every document has one writer and is read by a later step or is a final deliverable.
- Every step has an objective, instructions with at least one concrete rule, and one output.
- Steps that use first-party data say what to do when it's empty.
- A review gate sits before anything that publishes, sends or changes data outside the recipe.
- Validation passed; publish and any run happened only on the user's explicit request.
- The card states draft or published, and tested or untested.

## Common mistakes

- **Starting from a blank template.** The value is in the corrections from real runs. Ask for the last good example.
- **Too many steps.** One action per step makes runs slow and expensive. Combine coherent work.
- **A domain or brand input.** The Brand Kit already knows the site and competitors; an input invites typos and stale values.
- **Vague instructions.** "Analyse the competitors" produces generic text. Name the data, the threshold and the output table.
- **Build, then convert.** Writing a Markdown report and then converting it to XLSX in a second step doubles the work. Write the requested format directly.
- **Testing the published version after an edit.** The change isn't there until it's republished; test the draft.

## Related skills

- `workflow-builder`: a fixed chain of steps for automation or per-row runs.
- `skill-creator`: teach the agent a way of working in chat instead of a form-driven run.
- `scheduled-routines`: run the recipe's job on a cadence and report only on change.
- `content-brief`: a common first recipe; its method can become the steps.
- `competitor-teardown`: another common recipe; the same split of inputs and steps applies.
