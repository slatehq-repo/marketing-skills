---
name: knowledge-base-curator
description: "Keeps one current register of what the brand can say and prove: company and product facts with an owner and a last-checked date, approved claims in their exact wording with the evidence and scope behind them, proof (customer results, quotes, numbers, awards, certifications) with permission status, and retired claims nobody should use, each tied to its source file in the Knowledge Base. Finds conflicting versions of the same fact, reviews what is due, retires what expired, and lists every page still using a changed fact. Use when someone asks for a brand facts library, a claims register, a proof library, approved stats and messaging, what can we say about X, where is the source for this number, or to clean up the knowledge base. Requires Slate (slatehq.com): Knowledge Base and Brain."
license: MIT
compatibility: "Requires Slate's Knowledge Base (company files searchable by meaning), which is in the Slate app only; Brain, Brand Kit, Sheets, Artifacts and Tasks also work through the Slate MCP server. Without Slate, the same register works in a spreadsheet next to a shared folder of source files."
metadata:
  title: "Knowledge base curator"
  category: "Marketing operations and automation"
  requires: "slate"
  data-needed: "Slate"
  slate-tools: "Knowledge Base, Brain, Brand Kit, Sheets, Artifacts, Tasks and Web research in the Slate app; get_brand_context, mind_read, mind_grep, create_sheet, edit_sheet_rows, create_artifact, update_artifact, save_task, web_research (Slate MCP)"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/knowledge-base-curator"
  author: "Slate"
  version: "1.0.0"
---

# Knowledge base curator

Builds and maintains the register every writer, agent and salesperson checks before saying something about the company: the facts, the claims that are approved word for word, the proof behind them, and the claims that are retired. Each entry points to its source file, has an owner and a review date, and says where it is used, so a price change or an expired statistic can be fixed everywhere at once. Without it, the same number appears in four versions across the site, decks and AI answers, and nobody can say which one is true or where it came from.

> **Requires Slate.** This skill runs on your Knowledge Base (company files) and Brain (workspace memory) from [Slate](https://slatehq.com), the AI marketing platform. It runs inside the Slate app (the Knowledge Base isn't available through the MCP server yet).
> - New to Slate? Start a free trial at https://app.slatehq.ai/register. Already a user? Log in at https://app.slatehq.ai/login.

## When to use

- "Set up a claims register", "build a proof library", "one place for our stats and customer results", "what can we say about our security", "where does the 40% number come from", "which case studies can we name", "clean up the knowledge base", "our pricing changed: what needs updating".
- Before a website rewrite, a launch, an AI-visibility push or a sales deck refresh; monthly as upkeep.
- Not for writing the public facts page itself: use `brand-facts-page`.
- Not for checking one draft's claims against live sources: use `fact-checker`.
- Not for checking ads against platform policy: use `ad-claims-compliance-check`.
- Not for filling the Brand Kit (profile, products, audiences, competitors, voice): use `brand-kit-setup`.
- Not for collecting stories to reuse in content: use `story-bank`.

## What you need

Required:
- **Owners**: who approves claims (usually the marketing lead; plus legal or compliance in regulated industries) and who owns each fact area (product, pricing, security and compliance, customers, company).
- **Sources**: the files that hold proof (case studies, survey results, research reports, analyst notes, award letters, certifications, customer approvals), uploaded to the Knowledge Base or in a synced Drive folder.

Ask for, or assume and state:
- **Scope**: the whole brand (default), one product, or one market.
- **Where claims are used**: website, sales deck, ads, one-pagers, AI tracker prompts. Default: the website and the main sales deck.
- **Review periods**: defaults in `references/register-template.md`.
- **Regulated topics**: health, finance, environmental and security claims need the owner's named sign-off; this skill organises evidence, it doesn't give legal advice.

## Data and tools

- **In Slate:** Knowledge Base holds the source files (decks, PDFs, spreadsheets, transcripts, synced Drive) and searches them by meaning; cite a hit by file name and page. Brand Kit holds the profile, products (features, differentiators, pricing), audiences, competitors and voice, but no proof points, testimonials, case studies or logos: those live in the register. Brain keeps decisions and standing rules the team has given Slate ("never call us the only platform"), which later work follows. Sheets holds the register, one row per entry; Artifacts publish the approved view writers read; Tasks send reviews to owners; Schedules (app only) run the monthly review. Web research reads the site's pages to find where a fact or claim is used.
- **With the Slate MCP server:** the Knowledge Base isn't available through MCP (`query_artifacts` reads Slate artifacts, not Knowledge Base files); use the Slate app for source search. From an MCP client: `get_brand_context` to compare the Brand Kit's facts with the register (change it with `update_brand_context` only on the owner's yes); `mind_read` and `mind_grep` to read past decisions and rules (Brain changes are made in the app); `create_sheet` and `edit_sheet_rows` for the register; `create_artifact` and `update_artifact` for the approved view; `save_task` for owner reviews; `web_research` with `action: "sitemap"` to list pages and `action: "scrape"` to search their text for a fact.
- **Without Slate:** a shared folder of source files with stable names, a spreadsheet register with the columns in `references/register-template.md`, and the site's own search or a crawl to find where facts are used.

## Procedure

1. **Agree owners and rules** in one message: approver(s), fact-area owners, review periods, statuses. Record them in the register's header and as a Brain rule ("Use only register entries marked approved").
2. **Inventory sources.** Search the Knowledge Base by meaning for each proof type: "customer results", "case study", "survey", "benchmark", "award", "certification", "security", "pricing", "customer count". List each file with its date and owner. Old versions of the same document are a finding: mark which one is current.
3. **Collect claims in use.** Read the homepage, pricing, product and about pages, the main sales deck and current ads. Every sentence that states a number, a comparison, a superlative, a customer name or a capability is a claim to register.
4. **Split into atomic entries.** One fact or claim per row, by type: fact, claim, proof, boundary (what the product doesn't do, what we never say). Fields and statuses: `references/register-template.md`.
5. **Match each claim to evidence.** For each: source file and page, date of the evidence, scope (who, when, how measured, sample size). Then test the wording against the scope:
   - The number in the copy matches the source exactly, including the unit and period.
   - The wording is no broader than the evidence (for example, "customers cut reporting time by 40%" backed by one customer's result becomes "<customer> cut reporting time by 40%").
   - Superlatives and firsts ("the only", "the fastest", "#1") have independent, current proof, or get rewritten.
   - Comparisons with named competitors have dated evidence that is still true.
   - Customer names, logos and quotes have written permission on file, with any limits (no logo, case study only).
   No evidence: status "needs source"; the claim is not usable until it has one. Never mark an unsourced claim approved because it is widely repeated.
6. **Resolve conflicts.** The same fact in different versions (for example, a deck saying 2,000 customers while the site says 1,500) is listed with every version and where it appears. The fact owner picks the true value; record the decision in Brain with the date.
7. **Get approval** from the approver for each new or changed claim, showing the exact wording, the evidence and the scope. Record who approved and when.
8. **Publish the approved view**: an artifact listing approved facts and claims by topic, with their exact wording and the limits on use, shared with writers and sales. Retired claims are listed separately as "do not use", with the replacement.
9. **Route changes.** When a fact changes or a claim expires, find every place it appears (site pages through Web research, decks through Knowledge Base search, Brand Kit) and create one task per owner with the old text, the new text and the location.
10. **Review on schedule.** Monthly: entries past their review date go to their owners; expired entries without a fresh source become "expired"; permissions that ended become "retired". Report what changed.

## Output

The register (a sheet), the approved view (an artifact) and a short review note.

```markdown
## Claims and facts register: review <date>
Entries: <n> (approved <n>, needs source <n>, expired <n>, retired <n>). Conflicts open: <n>.

### Changed this review
| Entry | Change | Owner | Approved |
| <id> <short> | <old> → <new> | <name> | <date> |

### Needs source (not usable)
- <id>: "<claim>" used on <where>; ask <owner> for <evidence type>.

### Conflicts
- <fact>: "<version A>" (<where>) vs "<version B>" (<where>); owner <name> to decide.

### Update tasks created
- <location>: replace "<old>" with "<new>" (<task link>)
```

## Quality checks

- Every approved claim has a source file and page, an evidence date, a scope, an approver and a review date.
- Wording in the register is no broader than its evidence.
- Every named customer, logo or quote has a permission record with its limits.
- No fact exists in two live versions without an open conflict entry.
- Retired claims name their replacement and are excluded from the approved view.
- The Brand Kit's facts match the register.
- Regulated claims carry the named sign-off; nothing is described as legally cleared by this skill.

## Common mistakes

- **One big document of "messaging".** Paragraphs can't be approved, dated or retired. One entry per claim.
- **Storing the claim without its scope.** "Saves 10 hours a week" means nothing without who, measured how, and when.
- **Approving what's repeated.** A number used for two years may never have had a source.
- **Forgetting where it is used.** Updating the register without fixing the pages, decks and prompts leaves the old number live.
- **Keeping expired proof.** Survey results and customer counts age; set review dates when you add them.
- **Treating customer names as free to use.** Permission and its limits are part of the entry.

## Related skills

- `brand-facts-page`: publish the approved facts as a page AI engines can quote.
- `fact-checker`: check a draft's claims against the register and live sources.
- `ad-claims-compliance-check`: check ad copy against platform policy.
- `brand-kit-setup`: fill the Brand Kit that sits beside the register.
- `story-bank`: collect stories; approved results from them enter the register.
- `case-study-writer`: turn a customer result into a case study, the register's strongest proof.
