---
name: competitor-hiring-signals
description: "Reads competitors' open roles for what they reveal about plans: new markets and languages, a move upmarket or into self-serve, new product lines, new channels and partners, marketing motions, the tools they run on, and slowdowns. Captures every role from careers pages and job boards, classifies it by function, seniority, location and segment, compares it with the last snapshot, quotes the telling lines, and states each conclusion as a hypothesis with its evidence, confidence, likely timing and what it means for you. Use when someone asks what a competitor is hiring for, what their job posts say about strategy, whether a competitor is moving upmarket or into a new region, competitor hiring trends, or for early warning of a competitor launch. Needs job-board data: connect a scraper or the boards' APIs, or paste an export; competitors' own careers pages can be read directly."
license: MIT
compatibility: "Needs competitors' open roles: their careers pages and public job boards (Greenhouse, Lever and Ashby boards can be read as data with a web fetch), plus LinkedIn Jobs, Indeed or Glassdoor through a scraper or pasted listings. Slate's web research reads careers pages and Sheets classifies roles in bulk; job-board data is not in Slate yet."
metadata:
  title: "Competitor hiring signals"
  category: "Competitive and market intelligence"
  requires: "data"
  data-needed: "Job board data (scraper)"
  slate-tools: "web_research, get_brand_context, import_csv_to_sheet, execute_sheet, create_artifact, query_artifacts (Slate MCP); Web research, Brand Kit, Sheets, Artifacts and Schedules in the Slate app. Job-board data is not in Slate yet."
  slate-signup: "https://app.slatehq.ai/register"
  slate-roadmap: "webdata"
  homepage: "https://slatehq.com/skills/competitor-hiring-signals"
  author: "Slate"
  version: "1.0.0"
---

# Competitor hiring signals

Job posts are the most honest documents a competitor publishes: to hire, they have to say what they're building, where, for whom, and with which tools, often months before a launch. This skill captures every open role at each competitor, classifies it, compares it with the last snapshot, reads the roles that matter line by line, and turns the pattern into hypotheses with evidence and a confidence level. The output says, for example, "likely entering Germany within two quarters (medium confidence: three German-speaking sales roles in Munich, one 'build our DACH business' line)", not "they are growing fast".

> **Needs live data.** Job-board data (LinkedIn Jobs, Indeed, Glassdoor and similar) doesn't come with your AI agent and blocks plain web fetches. Connect a scraper or the platform's API, or paste an export. Most competitors' own careers pages can be read directly, and they cover most of what this skill needs.

## When to use

- "What is <competitor> hiring for?", "what do their job posts say about their plans?", "are they moving upmarket?", "are they expanding to Europe?", "early warning on competitor launches", "competitor hiring trends".
- Quarterly for main competitors, monthly in a fast market, and right after a competitor raises money or hires a new executive.
- Not for hiring signals at target accounts (buying intent): use `buying-signals-monitor`.
- Not for a full read of a competitor's site, pricing and messaging: use `competitor-teardown`.
- Not for your own careers page and employer brand: use `employer-brand-content`.

## What you need

Required:
- **Competitors**: one to five, with their website domains. Default to Brand Kit's competitors.

Ask for, or assume and state:
- **Questions that matter most**: market entry, segment shift, product expansion, partnerships, or general. Default: general, with anything touching your core segment first.
- **Previous snapshot**, if one exists. Without it, this run is the baseline and change claims wait for the next run.
- **Competitor size**, roughly. Five open roles mean a lot at a 40-person company and little at a 2,000-person one.

## Data and tools

- **In Slate:** job-board data isn't in Slate yet. Web research reads a competitor's careers page and the public job board behind it, which is where most roles are listed first. Brand Kit gives the competitor list; Sheets holds the roles and can classify each one (function, seniority, segment, signal) with an AI column; Artifacts keep each snapshot for the next comparison; Schedules (app only) can rerun the capture monthly.
- **With the Slate MCP server:** `get_brand_context` for competitors; `web_research` with `action: "google_search"` and a query like `<competitor> careers` or `site:jobs.lever.co <competitor>` to find the job board; `web_research` with `action: "scrape"`, `extract_mode: "json"` and a `prompt` such as "list every job: title, team, location, remote, posted date, URL" for the listing page, then `extract_mode: "markdown"` on each role worth reading in full; `import_csv_to_sheet` and `execute_sheet` to classify; `create_artifact` to save the snapshot and `query_artifacts` to find the last one. Schedules are in the app only.
- **Without Slate:** the agent's web fetch on the same pages. Greenhouse, Lever and Ashby job boards publish public JSON that lists every role with its description (addresses in `references/role-signal-decoder.md`). For LinkedIn Jobs, Indeed or Glassdoor, use a job-board scraper or paste the listings. For history, the Internet Archive's Wayback Machine often has dated snapshots of careers pages.

## Procedure

1. **Find each careers source.** Follow the website's careers link to the job board behind it and note the board type and URL. If there's no public board, use LinkedIn Jobs (by hand or a scraper). Note the capture date.
2. **Capture every open role**: title, team, locations, remote option, seniority, posted or updated date, URL, salary range where shown, and the description text. Merge one role posted in several cities into one row with its locations. Drop general applications, talent pools and internships unless they say something specific.
3. **Classify each role**: function (sales, marketing, product, engineering, data and AI, customer success and support, partnerships, security and compliance, finance, legal and people), seniority (individual contributor, manager, director, VP or C-level), country, segment named (small business, mid-market, enterprise, public sector), industry named, product area named, partner or platform named, and tools named.
4. **Build the mix**: roles by function, country and seniority, as counts and shares. With a previous snapshot, add new roles, closed roles, and roles open more than 60 days (hard to fill, or always open).
5. **Read the telling roles in full**: every director-level and above role, every role in a country new to them, every first-of-its-kind role ("founding", "first", "build the team", "0 to 1"), and every role naming a segment, industry, product area or partner. Copy the lines that state intent, such as "launch our EMEA business", "build our enterprise motion", "own our partnership with <platform>".
6. **Decode into hypotheses** with the table in `references/role-signal-decoder.md`. Each hypothesis has: the likely plan, the evidence (role links and quoted lines), confidence, likely timing, and what would confirm or refute it.
   - **High**: three or more roles point the same way, or a senior role states it outright and another public signal agrees (news, a new site section, a pricing change).
   - **Medium**: two roles, or one senior role that states it.
   - **Low**: one role, or a reading of titles alone.
7. **Cross-check** each medium or high hypothesis against other public signals: new pages or regional sites, the pricing page, the changelog, press releases, announced customers or partners. Raise or lower confidence and say why.
8. **Write what it means for you.** For each hypothesis: what to prepare (defend accounts in that region, sharpen enterprise proof, reach the shared partner first, update battlecards), who owns it, and what to watch for next.
9. **Save the snapshot** with its date so the next run can compare.

## Output

```markdown
## Competitor hiring signals: <competitors>, captured <date>
Sources: <careers pages, boards, job sites>. Previous snapshot: <date or "none: baseline">.

### Headline
2–3 sentences: the one or two moves that matter most for us.

### Hiring mix
| Competitor | Open roles | Sales | Marketing | Product & eng | CS & support | Partnerships | Other | New since last | Closed since last | Top new location |

### Hypotheses
| Competitor | Likely plan | Evidence (roles, quoted lines, links) | Other signals | Confidence | Likely timing | What it means for us | Watch for |

### Notable roles
| Competitor | Role | Location | Seniority | Telling line (quoted) | Link |

### Tools they run on
| Competitor | Tools named in posts |

### Limits
Roles not captured, boards that blocked, small samples.
```

## Quality checks

- Every role has a URL and the snapshot has a capture date.
- Roles are counted once, however many cities they're posted in.
- Every hypothesis cites specific roles and quotes, carries a confidence level using the rules above, and has a "watch for".
- Change claims ("new", "closed", "more than last quarter") rest on a saved earlier snapshot, never on memory.
- Headcount, revenue or funding figures appear only with a public source and date.
- Salary ranges are quoted as posted, with the location they apply to.

## Common mistakes

- **One post read as strategy.** A single "Partner Manager" role is a hint. Wait for a second signal or a senior role that says it.
- **Counting postings, not roles.** The same role in eight cities isn't eight hires.
- **Reading titles only.** "Account Executive" says little; "Account Executive, Enterprise, DACH, German required" says a lot. Read the description.
- **Ignoring roles that disappear.** A closed role can mean a hire or a cancelled plan. Several roles in one team closing at once, plus a news signal, is worth a note.
- **Treating evergreen posts as new.** Some roles are always open. Check the posted date and earlier snapshots.
- **Calling a slowdown from one quiet month.** Hiring pauses around budget cycles and holidays. Look for two quarters, or a public announcement.

## Related skills

- `competitor-weekly-digest`: fold the monthly hiring snapshot into the weekly competitor note.
- `competitor-teardown`: their site, pricing and messaging, to test a hypothesis.
- `competitive-positioning`: decide how to respond to a likely move.
- `battlecard-builder`: update sales cards when a competitor shifts segment.
- `market-map`: place the competitor's likely new direction on the landscape.
- `buying-signals-monitor`: hiring signals at your target accounts instead.
