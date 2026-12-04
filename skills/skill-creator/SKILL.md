---
name: skill-creator
description: "Writes a new agent skill from a description of a job: pins the job in one sentence, gathers a real example and the ways generic attempts fail, writes a description that makes the skill load on the right requests, a lean procedure with decision rules, an output template and quality checks, moves long material into reference files, and tests that it triggers on the right requests and not on near-misses. Produces a SKILL.md in the open Agent Skills format that also follows Slate's skill library conventions. Use when someone asks to create, write or save a skill, turn a prompt or process into a skill, teach Slate or Cowork a repeatable way of working, write a SKILL.md, or fix a skill that doesn't trigger or gives uneven results. Requires Slate (slatehq.com): Skills, to install it as a workspace skill; the SKILL.md itself works in any agent that reads skills."
license: MIT
compatibility: "Installing a workspace skill needs Slate Skills, in the Slate app (not through the MCP server yet). The SKILL.md it writes follows the open Agent Skills format, so it also works in Claude Code and other agents that load skills from a folder."
metadata:
  title: "Skill creator"
  category: "Marketing operations and automation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Skills (built-in skills, the skill editor, zip import, or ask Cowork) in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/skill-creator"
  author: "Slate"
  version: "1.0.0"
---

# Skill creator

Turns "every time we do X, do it this way" into a skill an agent loads by itself when the request comes up. It starts from one real example and the mistakes generic attempts make, writes the description first because that's what decides whether the skill loads at all, keeps the main file a short procedure card, and tests both the trigger (does it load on the right requests and stay out of the wrong ones) and the work (is the output better than without it). The result is a SKILL.md in the open Agent Skills format that also follows the conventions of Slate's public skill library, so it can be installed in a Slate workspace, dropped into any agent's skills folder, or proposed for the library.

> **Requires Slate.** This skill runs on Skills from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (Skills aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Create a skill for our case study format", "turn this prompt into a skill", "save how we write briefs so Cowork always does it this way", "write a SKILL.md for this process".
- "My skill never loads", "the skill loads for the wrong requests", "make this skill shorter and sharper".
- Editing an existing skill: the change goes into the same skill, not a copy.
- Not for a form-driven playbook the team runs on demand: use `recipe-author`.
- Not for fixed automation that runs per row or on a schedule: use `workflow-builder` or `scheduled-routines`.
- Not for the marketing job itself: run the skill for that job.

| The user wants | Build |
|---|---|
| "Whenever I ask for X in chat, do it this way" | Skill (this one) |
| A form someone fills in, an agent does the work, documents come out | Recipe |
| The same steps every time, often across many rows | Workflow |
| A one-off | Nothing: do the work |

## What you need

Required:
- **The job in one sentence**: what the skill produces, for whom, and which requests should load it.
- **One real example**: a past request and the output that was judged good. Best of all, a bad attempt with notes on what was wrong.

Ask for, or assume and state:
- **Where it will live**: a Slate workspace, an agent's skills folder (Claude Code or another agent), or Slate's public library. Default: a Slate workspace, written so it also works elsewhere.
- **Data and tools** the job needs, and which the agent will actually have. Default: only what's confirmed available.
- **Inputs** the skill should ask for, and what to assume when they're missing.
- **Output**: format, sections, length.
- **Neighbours**: other skills it could be confused with, so the boundaries are written down.

## Data and tools

- **In Slate:** Skills holds built-in skills you can turn on and custom skills you add three ways: write one in the skill editor, import a zip of a skill folder (SKILL.md plus a `references/` folder), or ask Cowork to create one from a description. Custom skills are instructions only: they can't bring their own tools, so they tell the agent which Slate capabilities to use, in plain words (Brand Kit, Semrush data, Sheets, AI Tracker). The skill index shows roughly the first 200 characters of each description, so the job and its trigger words go first. Names use lowercase letters, numbers and single hyphens, up to 64 characters, and can't reuse a built-in skill's name. Import rejects text that tells the agent to ignore its instructions or skip approvals. New and edited skills apply to new conversations.
- **With the Slate MCP server:** not available through MCP yet; use the Slate app. A skill you write can still tell an agent to use Slate MCP tools; name only tools you've confirmed exist.
- **Without Slate:** write the folder `<name>/SKILL.md` (plus `references/` if needed) and put it where your agent loads skills, for example `.claude/skills/<name>/` in a Claude Code project; check your agent's documentation for its location. The method below is the same.

## Procedure

1. **Decide it's a skill** with the table above. For a one-off, do the work and say why no skill is needed.
2. **Pin the job.** One sentence: "Produces <deliverable> for <who> when someone asks <request>." If you can't write it, ask the single missing question, not a questionnaire.
3. **Check what exists.** In Slate, look at the workspace's built-in and custom skills; elsewhere, the skills folder and Slate's library at slatehq.com/skills. If one covers most of the job, propose editing or tailoring it instead of adding a near-duplicate.
4. **Collect the method.** From the example, write down: what a good output contains, the decision rules and thresholds an expert uses, the data sources and what to do when each is missing, and three to five mistakes a generic attempt makes. Learn from other people's skills; never copy their text.
5. **Write the description first.** Third person. What it does, then "Use when …" with the words people actually type, including requests that don't use the obvious keyword. Put the job and the main trigger in the first 200 characters. Keep it under 1,024 characters. Agents tend to under-load skills, so be specific and a little generous with triggers; put near-misses in the body's "Not for" lines. Write three versions and keep the one that a stranger would match to the right requests.
6. **Write the body** in the structure in `references/skill-template.md`: the fixed headings, then numbered steps where each says what to do, how to decide and what to write down. Use numbers and thresholds, an output template in a code block, and quality checks someone can tick. Explain why a rule exists instead of writing MUST in capitals. Say what to do when data is missing; never let the skill invent data.
7. **Move long material out.** Rubrics, full templates, worked examples and long checklists go in `references/`, one level deep, each pointed to from the body with when to read it. The main file stays a procedure card: 700 to 2,200 words for Slate's library, 900 to 1,600 ideal.
8. **Validate** with the checklist in the reference: name matches the folder, description length, frontmatter parses, every reference path exists, no text telling the agent to ignore rules or skip approvals.
9. **Test the trigger.** Write about 20 realistic requests: 8 to 10 that should load the skill and 8 to 10 near-misses that share words but belong elsewhere. In Slate, try them in new conversations; elsewhere, run them in the agent. Fix the description until the right ones load and the near-misses don't.
10. **Test the work.** Run two or three realistic tasks with the skill and without it (or with the old version). Grade each output against the quality checks; a check passes only on evidence in the output. Look for steps the agent skipped or repeated, and tighten those steps.
11. **Install.** In Slate: create it in the skill editor, import the zipped folder, or ask Cowork to create it from the finished text; confirm it appears and give one example request that loads it. Elsewhere: place the folder and start a new session.
12. **Report** in the output format below.

## Decision rules

- **One skill, one job.** If the procedure has more than about 12 steps across different jobs, split it and link the parts under related skills.
- **Edits keep identity.** Update the existing skill in place; create a variant only when the user asks for one.
- **Portable by default.** Use only the standard frontmatter fields; add a host-specific field only when the user targets that host and accepts that strict validators may reject it.
- **No invented capabilities.** A skill that names a tool, data source or app feature must name one that exists where it will run; otherwise it gives the manual path.

## Output

```markdown
## Skill: <name>
Job: <one sentence>. Target: <Slate workspace | agent skills folder | Slate library>.
Files: SKILL.md (<n> words); references/<file>.md (<what it holds>)

### Description (<n> characters; first 200 shown in the index)
<text>

### Trigger test
Should load: <n> of <n>. Near-misses ignored: <n> of <n>. Changed after testing: <what>

### Task test
| Request | Without the skill | With the skill | Gap left |

Installed: <where, how>. Example request: "<…>"
```

## Quality checks

- The description says what the skill does and when to use it within its first 200 characters.
- Every step has an action and a decision rule; the output has a template.
- Every data source named exists where the skill will run, with a fallback when it's missing.
- References are linked from the body, one level deep, with when to read each.
- Name, folder and frontmatter pass the validation checklist.
- Both tests ran, and the report gives counts, not impressions.

## Common mistakes

- **A vague description.** "Helps with content" never loads. Name the deliverable and the requests.
- **Putting "when to use" only in the body.** The body loads after the skill is chosen; the description does the choosing.
- **A textbook instead of a procedure.** Background theory crowds out the steps. Keep the decisions, cut the essay.
- **Overfitting to the test prompts.** Rules that only fit the three examples break on the fourth request. Generalise.
- **Copying another skill's text.** It drags in tools and assumptions that don't exist in your setup.
- **Skipping the near-miss test.** A skill that loads for every content question is worse than none.

## Related skills

- `recipe-author`: a playbook run from a form, when a skill isn't the right container.
- `workflow-builder`: fixed automation instead of instructions.
- `product-marketing-context`: the shared context file many marketing skills read first.
- `brand-voice`: house voice rules a writing skill can point to.
- `brand-kit-setup`: fill the Brand Kit so workspace skills don't have to ask for basics.
