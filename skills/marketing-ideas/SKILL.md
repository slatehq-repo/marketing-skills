---
name: marketing-ideas
description: "Generates marketing ideas that fit the business instead of a generic list: profiles its stage, budget, team time, price point and the assets it already has (an audience, product data, customers, a founder's voice, partners, search demand, shareable product output), filters a library of tactics by those limits, scores what's left on fit, effort, time to first signal and whether it keeps paying, and returns ten specific ideas, three to start this week, each with its first step, cost and the signal that says continue or stop. Use when someone asks for marketing ideas, growth ideas, what else we could try, how to get customers on a small budget, creative or unconventional tactics, or ideas for a channel."
license: MIT
compatibility: "Any AI agent. Web search helps check what competitors already do and where the audience gathers; it is optional."
metadata:
  title: "Marketing ideas"
  category: "Marketing strategy and planning"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, mind_grep, keyword_research, web_research (Slate MCP); Brand Kit, Brain, Semrush, Web research, Calls and Research in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/marketing-ideas"
  author: "Slate"
  version: "1.0.0"
---

# Marketing ideas

Finds the marketing ideas this business can actually run and win with. It starts from what the company already has that others don't (an audience, data, happy customers, a founder people listen to, partners, search demand, a product whose output people share), removes every idea the budget, team time or price point can't support, and scores the rest on fit, effort, time to first signal and whether the result keeps paying after the work stops. Each idea comes out specific (the angle, the channel, the audience and the asset it uses) with a first step for this week and a rule for stopping. Generic lists offer a hundred tactics; this offers ten, and says why each one suits this company. In [Slate](https://slatehq.com) it also reads your Brand Kit, so you don't have to paste your positioning.

## When to use

- "Give me marketing ideas", "growth ideas for our product", "what else could we try", "we have no budget: how do we get customers", "creative marketing ideas", "ideas for LinkedIn / events / partnerships", "we've stalled after the obvious channels".
- Early companies looking for their first repeatable channel; established teams filling the experimental part of a plan.
- Not for choosing between ideas with a full plan and budget: use `marketing-plan`.
- Not for a prioritised backlog of growth experiments with designs: use `growth-experiment-backlog`.
- Not for content topics: use `content-strategy` or `content-ideas-from-customers`.

## What you need

Required:
- **What the product is, who buys it and the price point** (deal size or order value). Price decides which channels can pay for themselves.
- **Stage**: pre-launch, early (first customers), growing (a working channel), scaling.

Ask for, or assume and state:
- **Monthly budget for trying things** and **team hours a week**. Default: small budget, a few hours a week, and say so.
- **Assets**: list or follower counts, customer count and well-known customers, product data that could become research, the founder's or experts' public presence, partners and integrations, communities the team is part of, content already made, search demand for the problem.
- **What has been tried**: what worked, what didn't, what was never tried.
- **Constraints**: regulated claims, brand rules, regions.

## Data and tools

- **In Slate:** Brand Kit gives audience, products, competitors and voice. Brain holds what was tried before and how it went. Semrush gives the search demand behind a content or tool idea. Web research shows what competitors already do. Calls gives customers' own words about why they bought; Research finds Reddit threads and YouTube videos where the audience talks about the problem.
- **With the Slate MCP server:** `get_brand_context` for the brand. `mind_grep` with a term like "experiment" or a channel name for past attempts. `keyword_research` with `view: "overview"` to check demand behind an idea (a free tool, a comparison page). `web_research` with `action: "google_search"` to see whether competitors already run the idea and where the audience gathers. Calls and Research aren't available through MCP; use the Slate app.
- **Without Slate:** ask the user for the profile and past results; use web search for competitor checks and audience hangouts; a keyword tool for demand checks, or skip demand and label it "not checked".

## Procedure

1. **Profile the business** in one short table: stage, price point, budget, hours, audience and where it gathers, assets, what's been tried. Ask for missing items in one message; assume and label the rest.
2. **List the assets that give an edge.** For each asset, one line on why it beats what a competitor could do: "4,000 customers' usage data nobody else has", "founder with 15,000 engaged followers among buyers", "integration with a tool the audience already uses". Ideas that use an edge rank higher.
3. **Generate 30–40 candidates.** From `references/idea-library.md`, which groups ideas by the asset they draw on, plus 5–10 built only for this company from its edges, its customers' words and its competitors' gaps.
4. **Apply the hard filters.** Drop any idea that needs an asset the company doesn't have; costs more than the budget; needs more hours than the team has; can't pay back at the price point (paid acquisition for a low-price product with low repeat purchase, outbound for small deal sizes); or takes longer to show a signal than the user can wait.
5. **Score the rest**, 1–5 on each:
   - **Edge**: uses something competitors can't copy quickly.
   - **Reach**: the buyers are demonstrably there (name where).
   - **Effort**: 5 = a few hours; 1 = a quarter of a person's time.
   - **Time to signal**: 5 = within two weeks; 1 = six months or more.
   - **Keeps paying**: 5 = an asset that keeps working (a tool, a page, a list); 1 = a one-off spike.
   - **Evidence**: worked for this company before or for similar ones (name the case).
   Weights by stage: early companies double time to signal and effort; growing and scaling companies double keeps paying and reach.
6. **Make every idea specific.** Not "start a podcast" but "six interviews with heads of revenue operations at current customers, each cut into five short clips for LinkedIn, aimed at the same job title". Name the angle, channel, audience and asset.
7. **Pick ten.** At most three in the same channel; a mix of quick tests and ideas that keep paying; three marked "start this week" with low effort and a signal within two to four weeks.
8. **Add the operating detail** to each of the ten: first step doable this week, cost, hours a week, when the first signal should appear, the success threshold, and the stop rule ("fewer than 20 sign-ups from the first 500 visitors: stop").
9. **List the strongest rejects** (five at most) with the reason, so they aren't suggested again next month.

## Output

```markdown
## Marketing ideas: <company>, <date>
Profile: <stage, price point, budget, hours>. Edges: <the 2–4 assets that give an edge>.

### Start this week
| Idea (specific) | Edge it uses | First step | Cost | Hours/week | Signal by | Success threshold | Stop rule |

### Next seven
| Idea (specific) | Edge | Score | Cost | Hours/week | Signal by | Success threshold | Stop rule |

### Scoring
| Idea | Edge | Reach | Effort | Time to signal | Keeps paying | Evidence | Weighted total |

### Considered and dropped
- <idea>: <reason>
```

## Quality checks

- Every idea names the channel, the audience, the angle and the asset it uses; none could be pasted into another company's list unchanged.
- No idea breaks the budget, the hours or the price-point filter.
- Every "reach" score names where the buyers are.
- Every idea has a first step, a success threshold and a stop rule.
- Ideas already tried and failed are excluded or come with what is different this time.
- No more than three ideas share a channel.

## Common mistakes

- **The long list.** A hundred tactics with no ranking leaves the user where they started.
- **Ideas the price point can't carry.** Paid ads for a low-price product with no repeat purchase burn money; check the economics first.
- **Copying what big brands do.** Brand campaigns and conferences need reach and budget an early company doesn't have.
- **Ignoring the edge.** The best idea usually uses something only this company has; generic tactics compete with everyone.
- **No stop rule.** Ideas without a threshold never end; they just fade.
- **Too many at once.** Three started properly beat ten started badly.

## Related skills

- `growth-experiment-backlog`: turn the chosen ideas into designed experiments.
- `marketing-plan`: fit the winners into the year's plan and budget.
- `free-tool-strategy`: when the best idea is a free tool.
- `linkable-asset-ideas`: ideas aimed at earning links and citations.
- `content-ideas-from-customers`: content angles from customers' own words.
- `channel-mix-planner`: budget once ideas become channels.
