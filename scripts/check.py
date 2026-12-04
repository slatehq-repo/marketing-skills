"""Check skills against AUTHORING.md.

Usage: python3 -I skill-library/scripts/check.py [slug ...]   (no slugs = every skill)
Exit code 1 when any skill has an error. Warnings don't fail.
Optional private inputs, used only when present next to this repo: a plan file and lists of names and
patterns that must not appear in public skills.
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, 'skills')
REPO = os.path.dirname(ROOT)
PLAN = os.path.join(REPO, 'reports', 'slate-skills-catalog.tsv')
INTERNAL = os.path.join(REPO, 'reports', 'skills-research', 'internal-names.txt')
PATTERNS = os.path.join(REPO, 'reports', 'skills-research', 'internal-patterns.txt')

HEADINGS = ['When to use', 'What you need', 'Data and tools', 'Procedure', 'Output', 'Quality checks', 'Common mistakes', 'Related skills']
OPTIONAL = {'Decision rules', 'Examples'}
META_KEYS = ['title', 'category', 'requires', 'data-needed', 'slate-tools', 'homepage', 'author', 'version']
BANNED = ['leverage', 'robust', 'seamless', 'unlock', 'delve', 'elevate', 'game-changer', 'game changer', 'supercharge', 'in today\'s']
MODE = {'Any': 'none', 'Any+data': 'data', 'Slate': 'slate'}
REGISTER = 'https://app.slatehq.ai/register'
LOGIN = 'https://app.slatehq.ai/login'
MCP_URL = 'https://api.slatehq.ai/slate-mcp-server/mcp'

plan = {}
if os.path.exists(PLAN):
    for r in csv.DictReader(open(PLAN), delimiter='\t'):
        plan[r['slug']] = r
internal = []
if os.path.exists(INTERNAL):
    internal = [l.strip() for l in open(INTERNAL) if l.strip()]
patterns = []
if os.path.exists(PATTERNS):
    patterns = [l.rstrip('\n') for l in open(PATTERNS) if l.strip()]


def parse(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        return None, text
    fm, meta, cur = {}, {}, None
    for line in m.group(1).split('\n'):
        if not line.strip():
            continue
        if line.startswith('metadata:'):
            cur = meta
            continue
        mm = re.match(r'^(\s*)([a-z][a-z0-9-]*):\s*(.*)$', line)
        if not mm:
            fm.setdefault('_bad', []).append(line)
            continue
        indent, key, val = mm.groups()
        if val.startswith('"') and val.endswith('"') and len(val) >= 2:
            val = val[1:-1]
        elif val and not indent:
            fm.setdefault('_unquoted', []).append(key)
        (cur if indent and cur is not None else fm)[key] = val
        if not indent:
            cur = None if key != 'metadata' else meta
    fm['metadata'] = meta
    return fm, text[m.end():]


def check(slug):
    errs, warns = [], []
    path = os.path.join(SKILLS, slug, 'SKILL.md')
    if not os.path.exists(path):
        return [f'missing {path}'], []
    text = open(path).read()
    fm, body = parse(text)
    if fm is None:
        return ['no frontmatter'], []
    meta = fm['metadata']
    if fm.get('_bad'):
        errs.append(f'unparsed frontmatter lines: {fm["_bad"]}')
    if fm.get('name') != slug:
        errs.append(f'name {fm.get("name")!r} != folder {slug!r}')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug) or len(slug) > 64:
        errs.append('bad slug')
    d = fm.get('description', '')
    if not d or len(d) > 1024:
        errs.append(f'description length {len(d)} (1-1024)')
    if 'description' in fm.get('_unquoted', []):
        errs.append('description must be in double quotes')
    c = fm.get('compatibility', '')
    if not c or len(c) > 500:
        errs.append(f'compatibility length {len(c)} (1-500)')
    if fm.get('license') != 'MIT':
        errs.append('license must be MIT')
    for k in META_KEYS:
        if not meta.get(k):
            errs.append(f'metadata.{k} missing')
    req = meta.get('requires')
    if req not in ('none', 'data', 'slate'):
        errs.append(f'metadata.requires {req!r}')
    if req == 'slate' and meta.get('data-needed') != 'Slate':
        errs.append('metadata.data-needed must be "Slate" for requires: slate')
    if req == 'none' and meta.get('data-needed') != 'None':
        errs.append('metadata.data-needed must be "None" for requires: none')
    if meta.get('homepage') != f'https://slatehq.com/skills/{slug}':
        errs.append('metadata.homepage wrong')
    if meta.get('author') != 'Slate':
        errs.append('metadata.author must be Slate')
    roadmap = meta.get('slate-roadmap') == 'webdata'
    p = plan.get(slug)
    if plan and not p:
        warns.append('not in the plan')
    if p:
        if meta.get('category') != p['category']:
            errs.append(f'category {meta.get("category")!r} != plan {p["category"]!r}')
        if req != MODE[p['mode']]:
            errs.append(f'requires {req!r} != plan {MODE[p["mode"]]!r}')
        if (p['status'] == 'Upcoming') != roadmap:
            errs.append('slate-roadmap: "webdata" must be set exactly for Upcoming skills')
    if req in ('data', 'slate') and meta.get('slate-signup') != REGISTER and not (roadmap and req == 'data'):
        errs.append('metadata.slate-signup missing or wrong')

    # body structure (headings inside fenced code blocks don't count)
    prose = re.sub(r'```.*?```', '', body, flags=re.S)
    h1 = re.findall(r'^# (.+)$', prose, re.M)
    if len(h1) != 1:
        errs.append(f'{len(h1)} H1 headings')
    elif h1[0].strip() != meta.get('title'):
        errs.append(f'H1 {h1[0]!r} != title {meta.get("title")!r}')
    h2 = [h.strip() for h in re.findall(r'^## (.+)$', prose, re.M)]
    core = [h for h in h2 if h in HEADINGS]
    if core != HEADINGS:
        errs.append(f'headings {core} != {HEADINGS}')
    extra = [h for h in h2 if h not in HEADINGS and h not in OPTIONAL]
    if extra:
        errs.append(f'unexpected headings {extra}')
    intro = body.split('## ', 1)[0]
    if req == 'slate':
        if '> **Requires Slate.**' not in intro:
            errs.append('missing "> **Requires Slate.**" box before the first heading')
        if REGISTER not in intro or LOGIN not in intro:
            errs.append('requirement box needs the register and login links')
        if 'Requires Slate' not in d:
            errs.append('description must say "Requires Slate"')
    elif req == 'data':
        if '> **Needs live data.**' not in intro:
            errs.append('missing "> **Needs live data.**" box before the first heading')
        if not roadmap and (REGISTER not in intro or LOGIN not in intro or MCP_URL not in intro):
            errs.append('data box needs the register, login and MCP links')
        if not roadmap and 'Slate' not in d:
            errs.append('description must mention that Slate includes the data')
    else:
        if 'Requires Slate' in intro or 'Needs live data' in intro:
            errs.append('requires: none must not have a requirement box')
    words = len(re.findall(r"\b[\w'-]+\b", body))
    if words < 700 or words > 2200:
        (errs if words < 500 or words > 2600 else warns).append(f'{words} words (700-2200)')
    low = text.lower()
    for b in BANNED:
        if re.search(r'\b' + re.escape(b) + r'\b', low):
            warns.append(f'banned word: {b}')
    for n in internal:
        if re.search(r'(?<![\w/])' + re.escape(n) + r'(?![\w])', text):
            errs.append(f'internal name: {n}')
    if 'lorem' in text.lower():
        errs.append('forbidden text: lorem')
    for pat in patterns:
        if re.search(pat, text):
            errs.append(f'private pattern: {pat!r}')
    for m in re.finditer(r'\b[a-z_]+\.py\b', text):
        errs.append(f'source file name: {m.group(0)!r}')
    for bad in ['TODO', 'TBD', 'FIXME']:
        if re.search(r'\b' + bad + r'\b', text):
            errs.append(f'forbidden text: {bad!r}')
    if '🙂' in text or re.search('[\U0001F300-\U0001FAFF]', text):
        errs.append('emoji')
    # links to references and sibling skills
    for ref in re.findall(r'references/[\w.-]+\.md', text):
        if not os.path.exists(os.path.join(SKILLS, slug, ref)):
            errs.append(f'missing {ref}')
    rel = body.split('## Related skills', 1)[-1]
    for s in re.findall(r'`([a-z0-9]+(?:-[a-z0-9]+)+)`', rel):
        if plan and s not in plan:
            warns.append(f'related skill not in plan: {s}')
    return errs, warns


def main():
    slugs = sys.argv[1:] or sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
    bad = 0
    for s in slugs:
        e, w = check(s)
        if e or w:
            print(f'{s}: ' + ('ERRORS ' + '; '.join(e) if e else 'ok') + (('  |  warnings: ' + '; '.join(w)) if w else ''))
        bad += bool(e)
    print(f'{len(slugs)} checked, {bad} with errors')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
