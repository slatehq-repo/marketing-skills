# Contributing a skill

Built a marketing skill that works? Share it here. Approved skills are published in this library and on slatehq.com/skills, credited to you.

## Two ways to submit

1. **On slatehq.com** (no GitHub account needed): [slatehq.com/skills/submit](https://slatehq.com/skills/submit). Paste the skill's text or give a link to it on GitHub. Submissions are reviewed privately; nothing is public until it's approved.
2. **A pull request to this repository:** add `skills/<skill-name>/SKILL.md` (and `references/*.md` if it needs them). Pull requests are public from the start.

## What we accept

- **One job per skill**, done well: a real method with steps, decisions and a clear output, not a one-line prompt or a wrapper around a single tool.
- **Your own work, or a permissive licence.** If the skill comes from a repository, its licence must be MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause or CC-BY-4.0.
- **Markdown only.** No scripts, binaries or images.
- **Nothing hidden.** No instructions that send data anywhere, change the agent's safety rules, or push a product the user didn't ask for.
- **Not a duplicate.** If a library skill already does the job, suggest an improvement to it instead.
- **No invented facts.** Numbers, benchmarks and quotes need a source, or must be clearly labelled as examples.

## How review works

1. We check the licence, safety, quality and overlap with existing skills.
2. If it's accepted, we bring it into the library's format ([AUTHORING.md](AUTHORING.md)): fixed sections, honest data requirements, the house writing style. The method stays yours.
3. A pull request: you see the final version in it before it's merged. The form: we email you when it's published.
4. After the merge it appears on slatehq.com/skills once the site rebuilds.

If it isn't accepted, we tell you why (on your pull request, or by email).

## Credit and licence

- Your name (or GitHub handle) goes in the skill's `author` field and on its page; a repository you name is linked.
- You keep the copyright of your original. The library's version is published under MIT, like everything here.
- By submitting, you confirm you wrote the skill or have the right to share it under these terms.

## Before you open a pull request

```
python3 scripts/check.py <skill-name>
python3 scripts/build_catalog.py
```

The first checks your skill against the library's rules; the second refreshes `catalog.json` and the table in `README.md`. Commit both.
