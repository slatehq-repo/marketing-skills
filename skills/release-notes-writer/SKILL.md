---
name: release-notes-writer
description: "Writes release notes and changelog entries from tickets, pull requests or commit logs: drops internal work, merges related changes, labels each one (New, Improved, Fixed, Changed, Deprecated, Breaking, Security), rewrites it in the user's words with what they can do now and any action required, and delivers the public changelog entry, a short in-app or email version and an internal note for support and sales. Use when someone asks for release notes, a changelog entry, what shipped this sprint written for customers, to turn Jira, Linear or GitHub items into notes, or to document a breaking change or deprecation."
license: MIT
compatibility: "Any AI agent. Reads pasted tickets, exports or a git log; repository or issue-tracker access (for example the GitHub CLI) helps to pull merged work directly."
metadata:
  title: "Release notes writer"
  category: "Product marketing and launches"
  requires: "none"
  data-needed: "None"
  slate-tools: "get_brand_context, query_tasks, create_artifact (Slate MCP); Brand Kit, Tasks and Artifacts in the Slate app"
  slate-signup: "https://app.slatehq.ai/register"
  homepage: "https://slatehq.com/skills/release-notes-writer"
  author: "Slate"
  version: "1.0.0"
---

# Release notes writer

Engineering records what changed in the code; customers want to know what changed for them. This skill takes the raw list (tickets, merged pull requests, commit messages) and returns notes a customer reads in thirty seconds: internal work removed, related tickets merged into one entry, every entry labelled, rewritten around what the user can do now, with breaking changes and required actions first. It produces three versions from one source of truth: the public changelog entry, a short version for in-app and email, and an internal note so support and sales aren't surprised. In [Slate](https://slatehq.com) it also reads your Brand Kit for product names and voice.

## When to use

- "Write the release notes", "changelog entry for this release", "what shipped this sprint, for customers", "turn these Linear tickets into release notes", "notes for v2.4", "announce this deprecation".
- After every release or sprint, for SaaS products, apps, APIs and SDKs.
- Not for the weekly pipeline from shipped work to changelog page, posts and emails: use `changelog-to-marketing`.
- Not for a full multi-channel announcement of one feature: use `feature-announcement-kit`.
- Not for interface text inside the product: use `ux-microcopy`.

## What you need

Required:
- **The raw material**: tickets, pull requests, commit messages or an export for the release, with titles and descriptions. Links to the source are enough when the agent can read them.
- **The release**: a version number or a date range.

Ask for, or assume and state:
- **Audience and channels**: public changelog, in-app "What's new", customer email, API or developer changelog. Default: public changelog plus a short version.
- **Rollout state**: what is live for everyone, what is behind a flag, in beta or rolling out. Default: ask; never assume a change is live for all.
- **Voice and names**: the product's terms for features (exactly as the interface labels them) and the voice guide.
- **Docs links** for each new capability.
- **Versioning rule** for developer products: semantic versioning (major for breaking, minor for new, patch for fixes) or date-based.

## Data and tools

- **In Slate:** Brand Kit gives product names, voice and the main CTA. Tasks holds shipped work when the team tracks it there; Artifacts keeps drafts and shares them for review.
- **With the Slate MCP server:** `get_brand_context` for names and voice. `query_tasks` with `view: "list"`, `state: ["done"]` and the product team's `projectId` or `tagId` to list finished work, then `view: "detail"` with a `taskUid` for a task's brief and comments. `create_artifact` with `title` and `content_text` to save the notes. Engineering trackers and repositories aren't connected to Slate; paste their export.
- **Without Slate:** the export from the issue tracker, or the repository: `git log <last-tag>..<new-tag> --oneline`, or merged pull requests since a date with the GitHub CLI (`gh pr list --state merged --search "merged:>=<YYYY-MM-DD>"`). Nothing here needs outside data.

## Procedure

1. **Fix the scope:** the version or date range, the audiences and the channels. Keep a working table: source ID, raw title, decision, label, entry. Source IDs stay in the table, never in published notes.
2. **Drop internal work.** Remove refactors, tests, CI and build changes, internal tools, dependency updates and docs typos, unless the user feels the effect (a page that's noticeably faster, a security fix). When a ticket's user impact is unclear, list it as a question rather than guessing.
3. **Check availability.** Remove anything not live for the audience reading the notes, or label it "Beta", "Early access" or "Rolling out over <period>". Confirm with the PM or engineer when the source doesn't say.
4. **Merge and split.** One entry per change a user would notice. Five tickets for one feature become one entry; one pull request with two visible changes becomes two.
5. **Label each entry:**
   - *New*: a capability that didn't exist.
   - *Improved*: an existing capability is faster, easier or does more.
   - *Fixed*: something didn't work as described and now does.
   - *Changed*: behaviour differs; no action needed.
   - *Deprecated*: still works, will be removed on a stated date.
   - *Removed*, *Breaking* (the user must act), *Security*.

   For developer products, group by Added, Changed, Deprecated, Removed, Fixed, Security, and set the version bump from the labels: any breaking change is a major version.
6. **Order:** breaking changes and required actions first, then New by how many users it reaches, then Improved, then Fixed. Pick 1–3 highlights.
7. **Write each entry:**
   - *Title:* the capability in the user's words, 3–8 words, matching the interface label. No ticket IDs or code names.
   - *Summary:* 1–3 sentences. What you can do now, why it helps, where to find it. Present tense, second person: "You can now …".
   - *Action:* for Breaking and Deprecated, exactly what to change, by which date, with the migration link.
   - *Availability:* plans, platforms, regions or rollout, when not everyone gets it.
   - *Fixes* describe the symptom the user saw ("Exports over 10,000 rows no longer time out"), not the cause.
8. **Verify.** Read each entry against its source. A number ("40% faster") stays only if someone measured it; otherwise say what improved without the number. Names match the interface; links open.
9. **Make the versions.** The public entry; a short version (one line per highlight, 25 words at most, for in-app and email); and an internal note: what changed, which customers asked for it, known issues, how to answer the likely questions, which workaround is now retired.
10. **Hand over.** Flag the highlights that deserve more than a changelog line for `feature-announcement-kit`.

## Examples

| Raw item | Release note |
|---|---|
| "Add Redis cache to dashboard API endpoints" | **Improved** Faster dashboards: dashboards with many widgets now load noticeably faster. |
| "Fix race condition in concurrent checkout" | **Fixed** Orders placed at busy times no longer fail at payment. |
| "feat(export): CSV export for reports" | **New** Export reports to CSV: download any report from the Export menu and open it in Excel or Google Sheets. |
| "Remove v1 webhooks after 2-month notice" | **Breaking** v1 webhooks stop on <date>. Move to v2 webhooks before then: <migration guide link>. |
| "Bump eslint to 9.x" | Not published (internal). |

## Output

```markdown
## <Product> <version or date>

### Action required
- **<Title>** (<Breaking / Deprecated>): <what changes>. <What to do> by <date>. <Link>

### New
- **<Title>**: <1–3 sentences>. <Availability, if limited.> [<Docs label>](<link>)

### Improved
- **<Title>**: <…>

### Fixed
- <Symptom that no longer happens>.

---
Short version (in-app / email):
- <Highlight, 25 words max>

Internal note (support and sales):
- What changed: <…>  Requested by: <accounts>  Known issues: <…>  How to answer: <…>
```

## Quality checks

- No ticket IDs, branch names, code names or engineers' shorthand in the public notes.
- Every entry is live for its readers, or labelled Beta, Early access or Rolling out.
- Breaking changes and deprecations come first and state the action, the date and the link.
- Every number is measured, with its source in the working table.
- Feature names match the interface exactly.
- Nothing was invented to fill a gap: unclear items went to the question list.

## Common mistakes

- **Copying commit messages.** "Refactor auth middleware" means nothing to a customer. Translate to what changed for them, or drop it.
- **"Bug fixes and performance improvements."** It tells the reader nothing. Name the fixes people noticed.
- **Hiding breaking changes in the middle.** Put them first, with a date and a migration path.
- **Announcing flagged features.** Customers who can't find the feature open tickets. Label the rollout.
- **Inventing speed-ups.** "3x faster" without a measurement gets quoted back at you. Describe the improvement instead.
- **One version for everyone.** Customers, developers and the support team need different detail; produce all three from one table.

## Related skills

- `changelog-to-marketing`: run this every week and turn the highlights into posts, emails and the changelog page.
- `feature-announcement-kit`: a full announcement for a highlight that deserves more than a line.
- `launch-plan`: when a release is big enough to need owners, dates and a launch day.
- `brand-voice`: the voice the notes follow.
- `ux-microcopy`: the in-product text around a new feature.
