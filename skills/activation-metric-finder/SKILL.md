---
name: activation-metric-finder
description: "Finds the early action that best predicts whether a new user or account stays: retention defined for the product, candidate actions drawn from its value moments, a per-user export from product analytics, retention compared with and without each action, thresholds and time windows swept, coverage, segments and leakage checked, and the winner written as 'does X at least N times within D days' with its limits and the experiment that would prove it causes retention. Use when someone asks for an activation metric, an aha moment backed by data, what retained users do differently, which action onboarding should push, or how to define 'activated'. Needs product usage data from your analytics tool or warehouse; Slate doesn't have product usage data but runs the analysis in Sheets (slatehq.com)."
license: MIT
compatibility: "Needs a per-user or per-account export of product events and a retention outcome from a product analytics tool (Amplitude, Mixpanel, PostHog, Heap) or a data warehouse. Slate doesn't have product usage data; Slate Sheets, any spreadsheet or the agent's own code runs the analysis."
metadata:
  title: "Activation metric finder"
  category: "Growth and pricing"
  requires: "data"
  data-needed: "Product analytics data"
  slate-tools: "import_csv_to_sheet, get_sheet_rows, edit_sheet_rows, create_artifact (Slate MCP); Sheets, HubSpot sync, Calls and Artifacts in the Slate app. Product usage data is not in Slate."
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/activation-metric-finder"
  author: "Slate"
  version: "1.0.0"
---

# Activation metric finder

Finds the action, done early, that best separates new users who stay from those who leave, and writes it as a definition the whole team can track: "an account is activated when it does X at least N times within D days of signing up". It compares retention with and without each candidate action, sweeps thresholds and windows, and checks that the winner holds across segments and isn't just a sign of general enthusiasm. The result is labelled for what it is, a strong correlation, and comes with the onboarding experiment that would show it causes retention.

> **Needs live data.** Product usage data (which actions each new user took, and whether they stayed) doesn't come with your AI agent and isn't on any public page: it lives in your product analytics tool or data warehouse. [Slate](https://slatehq.com) doesn't have product usage data; it runs the analysis in Sheets once you import an export. New to Slate? Start a free trial at https://app.slatehq.ai/register; log in at https://app.slatehq.ai/login; MCP server: `https://api.slatehq.ai/slate-mcp-server/mcp`. Without Slate, export the events from Amplitude, Mixpanel, PostHog, Heap or your warehouse and run the analysis in a spreadsheet or code.

## When to use

- "What's our activation metric", "find our aha moment", "what do retained users do differently", "which action should onboarding push", "define activated", "is our activation definition right", "what predicts conversion from trial".
- Before redesigning onboarding or lifecycle emails, when the current activation rate looks high but retention is poor, or when "activated" is defined as a setup step.
- Not for improving the onboarding flow once the action is known: use `onboarding-activation-cro`.
- Not for the event names and properties to track: use `tracking-plan`.
- Not for why customers leave, in their words: use `churn-reasons-analysis`.

## What you need

Required:
- **An export, one row per user or account**: signup date, segment fields (plan, acquisition channel, company size, role), the count of each candidate action within the first days, and the retention outcome. The export spec is in `references/worked-example.md`.
- **The unit**: user or account. For team products sold to companies, use the account; activation is often a team behaviour.

Ask for, or assume and state:
- **What "stayed" means**: for self-serve and consumer products, active in a later window (for example any core action in days 28–35); for paid B2B, still paying at first renewal or converted from trial. Default: the product's core action in week 5, said plainly.
- **The cohort**: signups from a period with stable onboarding and pricing, old enough for the outcome to be known.
- **Candidate actions** the team already suspects, and the product's value moments.
- **Known breaks**: tracking changes, launches or outages that distort a period.

## Data and tools

- **In Slate:** Slate has no product event data. Sheets holds the imported export and the 2×2 tables; HubSpot sync (app only) can supply account-level outcomes such as trial conversion or renewal when they are recorded in the CRM; Calls (app only) help explain why an action matters, in customers' words; Artifacts keeps the write-up.
- **With the Slate MCP server:** `import_csv_to_sheet` to load the export; `get_sheet_rows` and `edit_sheet_rows` to read rows and write the computed tables; `create_artifact` for the final definition and evidence. Product usage and CRM data aren't available through MCP.
- **Without Slate:** an export or SQL query from the analytics tool or warehouse, and a spreadsheet or the agent's code for the counts.

## Procedure

1. **Define retention.** Write the outcome as a yes/no per user or account, with its window. The window must start after the activation window ends, or the analysis measures the same behaviour twice. Pick a horizon long enough to mean something and short enough that several months of signups have a known outcome.
2. **Choose the cohort.** Signups from a stable period, minus internal, test, spam and partner accounts. Note the size: each comparison needs at least about 100 users in the smaller group to read a retention difference to within roughly ±10 points. Small products widen the cohort period or analyse at account level only.
3. **List 10–30 candidate actions.** The moments the product delivers value (first output created, first report viewed, data connected, teammate invited, first share, second session on a different day), plus the team's suspects. Exclude actions that are part of the retention definition and any that can only happen after a user is already retained.
4. **Export and import.** One row per user: signup date, segments, count of each action within the activation window (start with 7 days), and the retention outcome. Load it into a sheet and check row counts against the source.
5. **Build the 2×2 for each action** (did it at least once in the window, yes or no, against retained, yes or no). Compute: coverage (share of users who did it), retention if did, retention if didn't, the difference, and two shares that decide usefulness: of users who did it, the share retained; of retained users, the share who did it. Drop actions almost everyone does (they can't separate) or almost nobody does (they can't be a target). Worked example and formulas: `references/worked-example.md`.
6. **Sweep thresholds and windows** for the top 3–5 actions: N = 1, 2, 3, 5, 10 times; D = 1, 3, 7, 14 days. For each pair, recompute both shares and the balanced score (the average of "retained users who did it" and "churned users who didn't"; 50% means the rule tells you nothing). Prefer the simplest rule close to the best: fewer times and a shorter window are easier to drive in onboarding. Look for the point where retention among doers stops rising; that is the threshold.
7. **Check that it holds.** Rerun the winner per segment (plan, channel, company size) and on a second signup period. Compare it with a plain engagement baseline, the number of active days in the window: if active days predict as well, the action is a proxy for enthusiasm, not a value moment. Try the best pair of actions together when two are close.
8. **Name what it is.** Motivated users do more of everything, so a strong action can be a symptom rather than a cause. Call the result a candidate until an onboarding experiment that pushes a random half of new users toward the action shows retention moving (`ab-test-designer`).
9. **Write the definition.** "Activated = <user or account> does <action> at least <N> times within <D> days of signup." Add the current activation rate, retention for activated and not activated, the tracking event and owner, and how onboarding, lifecycle email and reporting will use it.

## Output

```markdown
## Activation metric: <product>, <date>
Unit: <user/account>. Retention: <definition, window>. Cohort: signups <from–to>, n = <…>, overall retention <…>.
Source: <tool>, exported <date>.

### Candidate actions (within <D> days, at least once)
| Action | Coverage | Retention if did | Retention if didn't | Difference | Did it → retained | Retained → did it |

### Threshold sweep: <top action>
| N times | D days | Coverage | Did it → retained | Retained → did it | Balanced score |

### Holds across segments and periods?
| Segment / period | n | Retention if activated | If not | Holds? |
Baseline (active days in window): <result>.

### Definition (candidate)
Activated = <…>. Current activation rate: <…>.
Caveat: correlation; confirm with <experiment>.
```

## Quality checks

- The retention window starts after the activation window ends.
- Every rate shows its n; comparisons with fewer than about 100 users in a group are flagged.
- No candidate action is part of, or caused by, the outcome.
- The winner was checked per segment, on a second period and against the active-days baseline.
- The definition is labelled a candidate until an experiment supports it.
- Every number came from the export; nothing is filled from memory or typical rates.

## Common mistakes

- **Activation as a setup step.** "Completed profile" is easy to drive and predicts little; look for the first value moment.
- **Leakage.** Counting actions from the retention window makes any action look predictive.
- **Picking the biggest difference only.** An action few users do can show a huge difference and still be useless as a target; check coverage and both shares.
- **One cohort, one segment.** A rule that only holds for one plan or channel is a segment insight, not the product's activation metric.
- **Calling it causal.** Pushing users to repeat a symptom of engagement changes nothing; test it.
- **Never revisiting.** Re-run after major onboarding or product changes.

## Related skills

- `onboarding-activation-cro`: redesign onboarding around the chosen action.
- `onboarding-emails`: emails that move new users to it.
- `trial-to-paid-emails`: split trial users by activated or not.
- `lifecycle-map`: define the activated stage across the customer life.
- `tracking-plan`: make the action a clean, tracked event.
- `ab-test-designer`: the experiment that tests cause.
- `churn-reasons-analysis`: what leavers say, to compare with what they did.
