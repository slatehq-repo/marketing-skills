"""Check skills against AUTHORING.md.

Usage: python3 scripts/check.py [skill-name ...]   (no names = every skill)
Exit code 1 when any skill has an error. Warnings don't fail.

Maintainers can add private checks with two optional environment variables:
  SKILLS_PLAN         a TSV plan (category, slug, mode, status columns) the skills must match
  SKILLS_PRIVATE_DIR  a folder with internal-names.txt and internal-patterns.txt (one entry per line):
                      words and regular expressions that must never appear in a public skill
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, 'skills')
PLAN = os.environ.get('SKILLS_PLAN', '')
PRIVATE = os.environ.get('SKILLS_PRIVATE_DIR', '')

CATEGORIES = [
    'AI visibility (AEO/GEO)', 'SEO: keywords and strategy', 'SEO: technical', 'SEO: on-page and content optimisation',
    'SEO: links and authority', 'SEO: local, ecommerce and programmatic', 'Marketing strategy and planning', 'Content strategy',
    'Content production', 'Copywriting and messaging', 'Brand and positioning', 'Competitive and market intelligence',
    'Customer research and voice of customer', 'Product marketing and launches', 'Email and lifecycle',
    'Social media and community', 'Paid media', 'CRO and experimentation', 'Analytics and reporting',
    'Sales enablement, ABM and outbound', 'PR, communications and reputation', 'Video, podcast and creative',
    'Events, partnerships and affiliates', 'Growth and pricing', 'Marketing operations and automation', 'Agency operations',
]
HEADINGS = ['When to use', 'What you need', 'Data and tools', 'Procedure', 'Output', 'Quality checks', 'Common mistakes', 'Related skills']
OPTIONAL = {'Decision rules', 'Examples'}
META_KEYS = ['title', 'category', 'requires', 'data-needed', 'slate-tools', 'homepage', 'author', 'version']
# Licences a community skill's original may carry. Every file in this library is published under MIT.
SOURCE_LICENSES = {'MIT', 'Apache-2.0', 'BSD-2-Clause', 'BSD-3-Clause', 'CC-BY-4.0'}
BANNED = ['leverage', 'robust', 'seamless', 'unlock', 'delve', 'elevate', 'game-changer', 'game changer', 'supercharge', 'in today\'s']
MODE = {'Any': 'none', 'Any+data': 'data', 'Slate': 'slate'}
REGISTER = 'https://app.slatehq.ai/register'
LOGIN = 'https://app.slatehq.ai/login'
MCP_URL = 'https://api.slatehq.ai/slate-mcp-server/mcp'


def lines(path):
    return [l.rstrip('\n') for l in open(path) if l.strip()] if path and os.path.exists(path) else []


# Names the website uses for its own pages under slatehq.com/skills/
RESERVED = {'submit'}

plan = {}
if PLAN and os.path.exists(PLAN):
    for r in csv.DictReader(open(PLAN), delimiter='\t'):
        plan[r['slug']] = r
internal = [l.strip() for l in lines(os.path.join(PRIVATE, 'internal-names.txt'))] if PRIVATE else []
patterns = lines(os.path.join(PRIVATE, 'internal-patterns.txt')) if PRIVATE else []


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
    if slug in RESERVED:
        errs.append(f'{slug!r} is reserved: slatehq.com/skills/{slug} is a page of the website')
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
    if meta.get('category') and meta.get('category') not in CATEGORIES:
        errs.append(f'metadata.category {meta.get("category")!r} is not one of the library categories')
    req = meta.get('requires')
    if req not in ('none', 'data', 'slate'):
        errs.append(f'metadata.requires {req!r}')
    if req == 'slate' and meta.get('data-needed') != 'Slate':
        errs.append('metadata.data-needed must be "Slate" for requires: slate')
    if req == 'none' and meta.get('data-needed') != 'None':
        errs.append('metadata.data-needed must be "None" for requires: none')
    if meta.get('homepage') != f'https://slatehq.com/skills/{slug}':
        errs.append('metadata.homepage wrong')
    # authorship: Slate's own skills, or community skills that credit their author and source licence
    author = meta.get('author', '')
    if author and author != 'Slate':
        if meta.get('source-license') not in SOURCE_LICENSES:
            errs.append(f'community skill: metadata.source-license must be one of {sorted(SOURCE_LICENSES)}')
    src = meta.get('source-repo')
    if src and not re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+(/[\w./-]*)?', src):
        errs.append('metadata.source-repo must be a https://github.com/<owner>/<repo> URL')
    if author == 'Slate' and (src or meta.get('source-license')):
        errs.append('source-repo and source-license are only for community skills')
    roadmap = meta.get('slate-roadmap') == 'webdata'
    p = plan.get(slug)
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
    for pat in patterns:
        if re.search(pat, text):
            errs.append(f'private pattern: {pat!r}')
    if 'lorem' in low:
        errs.append('forbidden text: lorem')
    for m in re.finditer(r'\b[a-z_]+\.py\b', text):
        errs.append(f'source file name: {m.group(0)!r}')
    for bad in ['TODO', 'TBD', 'FIXME']:
        if re.search(r'\b' + bad + r'\b', text):
            errs.append(f'forbidden text: {bad!r}')
    if re.search('[\U0001F300-\U0001FAFF]', text):
        errs.append('emoji')
    # Markdown only: no scripts or other files inside a skill
    for root, _, files in os.walk(os.path.join(SKILLS, slug)):
        for f in files:
            rel = os.path.relpath(os.path.join(root, f), os.path.join(SKILLS, slug))
            if rel != 'SKILL.md' and not re.fullmatch(r'references/[\w.-]+\.md', rel):
                errs.append(f'unexpected file {rel} (only SKILL.md and references/*.md)')
    # links to references and sibling skills
    for ref in re.findall(r'references/[\w.-]+\.md', text):
        if not os.path.exists(os.path.join(SKILLS, slug, ref)):
            errs.append(f'missing {ref}')
    rel_section = body.split('## Related skills', 1)[-1]
    for s in re.findall(r'`([a-z0-9]+(?:-[a-z0-9]+)+)`', rel_section):
        if not os.path.isfile(os.path.join(SKILLS, s, 'SKILL.md')):
            warns.append(f'related skill not in the library: {s}')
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
