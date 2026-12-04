"""Build catalog.json and the skill table in README.md from skills/*/SKILL.md.

Usage: python3 -I skill-library/scripts/build_catalog.py
catalog.json is what slatehq.com/skills and agents read: one entry per skill with its frontmatter, the intro
("what it is"), and the "What you need" and "Output" sections. README.md gets the table between the
<!-- skills:start --> and <!-- skills:end --> markers.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check import ROOT, SKILLS, parse  # noqa: E402

CATEGORY_ORDER = [
    'AI visibility (AEO/GEO)', 'SEO: keywords and strategy', 'SEO: technical', 'SEO: on-page and content optimisation',
    'SEO: links and authority', 'SEO: local, ecommerce and programmatic', 'Marketing strategy and planning', 'Content strategy',
    'Content production', 'Copywriting and messaging', 'Brand and positioning', 'Competitive and market intelligence',
    'Customer research and voice of customer', 'Product marketing and launches', 'Email and lifecycle',
    'Social media and community', 'Paid media', 'CRO and experimentation', 'Analytics and reporting',
    'Sales enablement, ABM and outbound', 'PR, communications and reputation', 'Video, podcast and creative',
    'Events, partnerships and affiliates', 'Growth and pricing', 'Marketing operations and automation', 'Agency operations',
]
REQUIRES_LABEL = {'none': 'Any agent', 'data': 'Needs live data (in Slate)', 'slate': 'Requires Slate'}


def section(body, name):
    prose = re.sub(r'```.*?```', lambda m: m.group(0).replace('\n## ', '\n##​ '), body, flags=re.S)
    m = re.search(r'^## ' + re.escape(name) + r'\s*\n(.*?)(?=^## |\Z)', prose, re.M | re.S)
    return m.group(1).replace('##​ ', '## ').strip() if m else ''


def entry(slug):
    text = open(os.path.join(SKILLS, slug, 'SKILL.md')).read()
    fm, body = parse(text)
    meta = fm['metadata']
    head = body.split('\n## ', 1)[0]
    paras = [p.strip() for p in re.split(r'\n\s*\n', head) if p.strip() and not p.strip().startswith('#')]
    summary = next((p for p in paras if not p.startswith('>')), '')
    refs = sorted(f'skills/{slug}/references/{f}' for f in os.listdir(os.path.join(SKILLS, slug, 'references'))) \
        if os.path.isdir(os.path.join(SKILLS, slug, 'references')) else []
    return {
        'slug': slug,
        'title': meta.get('title'),
        'description': fm.get('description'),
        'category': meta.get('category'),
        'requires': meta.get('requires'),
        'dataNeeded': meta.get('data-needed'),
        'compatibility': fm.get('compatibility'),
        'slateTools': meta.get('slate-tools'),
        'slateRoadmap': meta.get('slate-roadmap') or None,
        'homepage': meta.get('homepage'),
        'version': meta.get('version'),
        'license': fm.get('license'),
        'path': f'skills/{slug}/SKILL.md',
        'references': refs,
        'summary': summary,
        'inputs': section(body, 'What you need'),
        'output': section(body, 'Output'),
    }


def main():
    slugs = sorted(d for d in os.listdir(SKILLS) if os.path.isfile(os.path.join(SKILLS, d, 'SKILL.md')))
    items = [entry(s) for s in slugs]
    order = {c: i for i, c in enumerate(CATEGORY_ORDER)}
    items.sort(key=lambda e: (order.get(e['category'], 99), e['slug']))
    json.dump({'count': len(items), 'skills': items}, open(os.path.join(ROOT, 'catalog.json'), 'w'), indent=2, ensure_ascii=False)

    lines = []
    for cat in CATEGORY_ORDER:
        group = [e for e in items if e['category'] == cat]
        if not group:
            continue
        lines += [f'### {cat}', '', '| Skill | What it does | Runs in |', '|---|---|---|']
        for e in group:
            what = e['description'].split('. Use when')[0].rstrip('.')
            lines.append(f"| [{e['title']}](skills/{e['slug']}/SKILL.md) | {what}. | {REQUIRES_LABEL.get(e['requires'], '')} |")
        lines.append('')
    readme = os.path.join(ROOT, 'README.md')
    text = open(readme).read()
    table = '<!-- skills:start -->\n' + '\n'.join(lines) + '<!-- skills:end -->'
    text = re.sub(r'<!-- skills:start -->.*?<!-- skills:end -->', lambda _: table, text, flags=re.S)
    text = re.sub(r'<!-- count -->\d*<!-- /count -->', f'<!-- count -->{len(items)}<!-- /count -->', text)
    open(readme, 'w').write(text)
    print(f'catalog.json and README.md: {len(items)} skills')


if __name__ == '__main__':
    main()
