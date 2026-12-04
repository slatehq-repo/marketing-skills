---
name: win-loss-analysis
description: "Finds why deals are won and lost from CRM deal records and recorded sales calls: the decided deals in a period with win rates by segment, source, size and competitor, the stage where losses die, the loss reasons reps recorded set against what buyers said on calls, every deal coded with primary and secondary decision drivers, a competitor-by-competitor breakdown, what won deals have in common, and actions routed to product, marketing and sales, plus a buyer interview plan for what the records can't explain. Use when someone asks why we lose deals, for a win-loss analysis or review, why we keep losing to a competitor, our real loss reasons, what's working in deals we win, or an analysis of closed-won and closed-lost opportunities. Requires Slate (slatehq.com): CRM deals from HubSpot and recorded sales calls."
license: MIT
compatibility: "Requires Slate's HubSpot sync (deals, stage history, companies, contacts) and Calls (recorded sales and customer calls) in the Slate app; neither is available through the Slate MCP server yet. Without Slate, the same method runs on a CRM export plus call transcripts or notes pasted by the user."
metadata:
  title: "Win-loss analysis"
  category: "Competitive and market intelligence"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "HubSpot sync, Calls, Brand Kit, Knowledge Base and Artifacts in the Slate app; get_brand_context, create_artifact (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/win-loss-analysis"
  author: "Slate"
  version: "1.0.0"
---

# Win-loss analysis

Explains why deals close and why they die, using two kinds of evidence side by side: the CRM record of every decided deal (stages, amounts, dates, competitors, the loss reason a rep picked) and what buyers actually said on recorded calls. Every deal gets a primary and a secondary decision driver with its evidence, so the report can show where the "price" in the CRM was really a missing integration or a champion who left. Win rates come with their sample sizes, wins are studied as closely as losses, and each finding ends with an owner and an action.

> **Requires Slate.** This skill runs on CRM deal data from HubSpot and recorded sales calls from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (CRM data and Calls aren't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Why are we losing deals?", "run a win-loss analysis", "why do we keep losing to <competitor>?", "what are our real loss reasons?", "what do our wins have in common?", "analyse last quarter's closed deals".
- Quarterly, after a bad quarter, before a pricing or positioning change, or when a new competitor starts showing up in deals.
- Not for patterns across all calls regardless of outcome: use `call-insights`.
- Not for answers to specific objections: use `objection-handling-guide`.
- Not for why existing customers cancel: use `churn-reasons-analysis`.

## What you need

Required:
- **Period**: default the last two full quarters. Extend until there are at least 20 decided deals.
- **Deal scope**: default new-business deals only; renewals and expansions are a different decision.

Ask for, or assume and state:
- **Qualifying stage**: the stage from which a deal counts as a real evaluation (for example, after discovery). Deals lost before it are reported apart, as qualification losses. Default: the second stage in the pipeline.
- **Segments to cut by**: company size, industry, region, lead source. Default: size band and lead source.
- **Competitors to break out**: default Brand Kit's list plus any named on calls.
- **Audience**: leadership readout or the full report for sales, product and marketing. Default: full report with a one-screen summary.

## Data and tools

- **In Slate:** HubSpot sync gives deals with their stage, amount, dates and stage history, each deal's company and contacts, and the activity timeline. Fields such as loss reason, competitor and lead source are only as complete as your team keeps them in HubSpot; when there are many deals, a closed-deals export from HubSpot with those columns is the quickest way to get the full list. Calls finds quotes in recorded sales calls by topic and date range (pain points, questions, objections and the buyer's own phrases), each with the company, the date and a link to the moment it was said; names in quotes are redacted, and the full transcript opens from the call. Brand Kit gives competitors and positioning. Knowledge Base holds buyer interview notes if you run interviews. Artifacts keep the report and the deal coding sheet.
- **With the Slate MCP server:** CRM data and Calls aren't available through MCP yet; use the Slate app. `get_brand_context` gives the competitor list and `create_artifact` saves the report from any client.
- **Without Slate:** a CRM export of closed deals with the fields above, and call transcripts, recordings' summaries or rep notes pasted per deal. The method is the same; matching calls to deals by hand is the slow part.

## Procedure

1. **Build the deal set.** All deals closed won or closed lost in the period and scope. Remove duplicates and test records. Split lost deals into qualification losses (lost before the qualifying stage) and decided losses. If loss reasons mark "no decision", "went dark" or "chose to do nothing", keep those as a third outcome: losing to nothing is not losing to a competitor.
2. **Check the sample.** 20 or more decided deals: report patterns. 10–19: report as a case review with counts, no percentages. Under 10: write deal-by-deal notes and say why patterns aren't possible. In any cut, show a win rate only when the cut has 10 or more deals.
3. **Quantify.** Win rate overall and by size band, lead source, industry, region and competitor present; the stage where losses died (from stage history); median cycle length and median amount, won versus lost. Report by team, not by named rep, unless the reader is the sales leader asking for coaching cuts.
4. **Tally the recorded reasons.** Count the CRM loss reasons as recorded, including blanks and "other". This is the "what reps said" column.
5. **Gather call evidence.** For each decided deal with recorded calls, search Calls by topic within the deal's dates: each competitor's name, price, budget, timing, integration, security, implementation. Match quotes to deals by company. For the ten largest wins and ten largest losses, collect every quote from their calls and find the moment the deal turned: the call where new objections appear or the buyer's questions change. Where the quotes don't explain it, open the call for the full transcript, or ask the rep for their notes.
6. **Code every deal** with a primary and a secondary driver from `references/driver-taxonomy.md`, each marked with its evidence level: **buyer said** (a quote), **rep recorded** (CRM field or notes) or **inferred** (pattern in the record, such as stalling after the security review stage). Code wins as carefully as losses.
7. **Compare said and shown.** For each recorded loss reason, what the calls show for the same deals. The gap between the two, by reason, is a finding in itself.
8. **Break out competitors.** For each competitor seen in 5 or more decided deals: win rate against them, the stage where those deals turn, the driver that decides them, and what the wins against them did differently.
9. **Find what wins share.** Count how often wins had a named champion, several contacts engaged, a specific use case, a trial or proof of concept, or a reference call, against losses. Report "present in N of M wins and N of M losses".
10. **Route actions.** Each finding becomes one action with an owner: product (capability gaps, with the revenue of deals they decided), marketing (messaging, proof, content for a stage), sales (qualification, process, multithreading), enablement (battlecards, objection answers). Add data fixes: fields to start filling so next quarter's analysis is better.
11. **Plan buyer interviews** for what the records can't explain: five to eight recent decisions, both outcomes, run by someone other than the rep, two to six weeks after the decision. Questions are in the reference.

## Output

```markdown
## Win-loss analysis: <scope>, <period>
Decided deals: <n> (won <n>, lost <n>, no decision <n>); qualification losses: <n>. Data: HubSpot pulled <date>; calls matched to <n> deals.

### Headline
3 sentences: the pattern that matters most, the evidence, the first action.

### Win rates (cuts with 10+ deals only)
| Cut | Deals | Won | Win rate | vs overall |

### Where losses die
| Stage | Losses | Share | Median days in stage |

### Decision drivers
| Driver | Losses (primary) | Losses (present) | Revenue lost | Wins (present) | Evidence strength | Representative quote (company, date, link) |

### What reps recorded vs what buyers said
| Recorded reason | Deals | What the calls show for those deals |

### Competitors
| Competitor | Decided deals | Win rate | Where it turns | Deciding driver | What worked in wins |

### What wins share
| Pattern | Wins (n of m) | Losses (n of m) |

### Actions
| Finding | Action | Owner | Evidence | Measure next quarter |

### Data gaps and interview plan
```

## Quality checks

- Every percentage has its n beside it; no win rate on a cut under 10 deals.
- Every driver count traces to coded deals; every quote is exact, dated, linked to the call moment, and attributed to a company or role, never to a named person.
- Qualification losses and no-decision outcomes are reported apart from competitive losses.
- Wins were coded with the same rigour as losses.
- Each deal has a primary driver with an evidence level; inferred drivers are labelled.
- CRM numbers carry the pull date; deals without calls are counted and named as a limit.

## Common mistakes

- **Trusting the loss-reason field.** It's picked by the person with the most reason to blame price or timing, in a hurry, from a list. Treat it as one input.
- **Studying losses only.** Your real strengths show up in why you win, and they often differ from the ones on your slides.
- **One cause per deal.** Deals turn on two or three things. Code a primary and a secondary, or the analysis rebuilds the dropdown.
- **Percentages on tiny samples.** "67% of losses to X" from three deals is noise. Show counts.
- **Mixing "no decision" with competitive losses.** Losing to doing nothing needs urgency and proof, not a better battlecard.
- **A rep leaderboard in the readout.** It turns a learning exercise into a defence. Keep rep cuts for private coaching.

## Related skills

- `call-insights`: themes and quotes across all recorded calls, not only decided deals.
- `objection-handling-guide`: answers to the objections this analysis surfaces.
- `battlecard-builder`: turn the competitor breakdown into sales cards.
- `competitive-positioning`: rethink where to compete when a pattern is structural.
- `interview-synthesis`: synthesise the buyer interviews this report recommends.
- `churn-reasons-analysis`: the same question for customers who leave.
