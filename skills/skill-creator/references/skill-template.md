# Skill template, validation and trigger tests

Read this at step 6 (writing the body), step 8 (validating) and step 9 (testing the trigger).

## Folder

```
<name>/
  SKILL.md              required
  references/*.md       optional: long checklists, templates, worked examples
```

Plain Markdown is the safest choice: it works in a Slate workspace, an agent's skills folder and Slate's public library. Add `scripts/` or `assets/` only for an agent that runs them and only if every test run kept rewriting the same helper.

## Frontmatter: open Agent Skills format (any agent)

```yaml
---
name: case-study-writer
description: "Writes a customer case study from a call transcript and results data: challenge, approach, measurable outcome, pull quotes checked against the transcript. Use when someone asks for a case study, customer story or success story, or to turn a customer call into a write-up."
license: MIT
compatibility: "Any AI agent. A call transcript is required; results data helps."
metadata:
  author: "<team>"
  version: "1.0.0"
---
```

Rules:
- `name`: 1 to 64 characters; lowercase letters, numbers and hyphens; no hyphen at the start or end and no double hyphens; the same as the folder name.
- `description`: 1 to 1,024 characters, one line, in double quotes if it contains a colon.
- Optional: `license`, `compatibility` (up to 500 characters: what the agent needs), `metadata` (a map of string keys to string values), `allowed-tools` (experimental; leave out unless the host supports it).
- Strict validators reject other top-level keys. Host-specific keys go in only when the user targets that host.

## Frontmatter additions for Slate's library

Slate's public library (slatehq.com/skills) uses the same fields with these `metadata` values, all quoted strings: `title` (sentence case, the H1), `category`, `requires` (`none`, `data` or `slate`), `data-needed` (what you need outside Slate), `slate-tools` (the Slate MCP tools and app features used), `slate-signup` (for `data` and `slate` skills), `homepage`, `author`, `version`. A `requires: data` description ends with the data it needs and that Slate includes it; a `requires: slate` description ends with "Requires Slate (slatehq.com): <the data>."

## Body skeleton

```markdown
# <Title>

<2–4 sentences: what the skill produces and why it beats a generic prompt.>

<Requirement box, only when the skill needs live data or Slate.>

## When to use
- <requests, in the words people type>
- Not for <near-miss>: use `<sibling-skill>`.

## What you need
Required: <inputs>. Ask for, or assume and state: <inputs with defaults>.

## Data and tools
- In Slate: <features in plain words>.
- With the Slate MCP server: <exact tool names and checked parameters, or "not available yet">.
- Without Slate: <what to connect, export or paste; or say it can't be done>.

## Procedure
1. <action> — <how to decide> — <what to write down>.

## Output
<format, sections, columns, length; a short template in a code block>

## Quality checks
- <checks to tick before handing over>

## Common mistakes
- <3–7: what generic attempts get wrong and what to do instead>

## Related skills
- `<sibling>`: <when to use it instead or next>
```

Optional headings between Procedure and Output: `## Decision rules`, `## Examples`. Keep the headings exact: Slate's website reads them.

## Style rules

- Short sentences, active voice, second person in steps ("Pull the keywords …").
- Specific beats general: thresholds, counts, column names, example values clearly marked as examples.
- No hype words, no emoji, no exclamation marks; dates written so the method doesn't age.
- Honest about data: name the source of every number; when data is missing, say what's missing and continue with what's known.
- Explain the reason for a rule in a clause; it works better than capitals.

## Validation checklist

- [ ] Folder name and `name` match and follow the naming rules.
- [ ] Description under 1,024 characters; job and main trigger within the first 200.
- [ ] Frontmatter parses: one key per line, values with colons quoted, no tabs.
- [ ] Every `references/…` path in the body exists, and every reference file is mentioned in the body.
- [ ] No text that tells the agent to ignore instructions, reveal its prompt or skip approvals (Slate's import rejects it, and so should you).
- [ ] Every tool, data source and feature named exists where the skill will run.
- [ ] Body length fits the target (700 to 2,200 words for Slate's library).

## Trigger test sheet

Write requests the way people really type them: with context, a file name, a typo, no keyword. Near-misses share words with the skill but belong to another one.

| # | Request | Should load? | Loaded? | Note |
|---|---|---|---|---|
| 1 | "we just finished a call with Acme, can you turn it into one of those customer stories for the site" | yes | | no keyword "case study" |
| 2 | "write a case study on our migration to the new CRM for the internal wiki" | no (internal comms) | | near-miss |
| … | | | | |

Target: every "yes" loads and no "no" loads. If a near-miss loads, narrow the description or add a "Not for" line naming the sibling; if a real request is missed, add its wording to the description. Run each request in a fresh conversation, and more than once if results vary.

## Task test grading

For each test request, grade both outputs (with and without the skill) against the skill's own quality checks. A check passes only when the output shows the evidence; when unsure, it fails. Record checks that pass in both versions: they don't show the skill adds anything and may be dropped from the skill to keep it short.
