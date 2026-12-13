"""Validate kit configuration and upstream skill integrity, not website behavior."""
import hashlib
import json
from pathlib import Path
import tomllib
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
roles = list((root / '.codex/agents').glob('*.toml'))
registry = json.loads((root / "web-army/registry.json").read_text(encoding="utf-8"))
assert {p.stem for p in roles} == set(registry["roles"])
assert {p.stem for p in (root / "agents").glob("*.md")} - {"README", "orchestrator"} == set(registry["roles"])
names = set()
for path in roles:
    role = tomllib.loads(path.read_text(encoding='utf-8'))
    assert role['name'] == path.stem and role['name'] not in names
    assert role['description'] and role['developer_instructions']
    names.add(role['name'])
    canonical = root / 'agents' / (path.stem + '.md')
    assert canonical.is_file() and f'agents/{path.stem}.md' in role['developer_instructions']
    claude_name = path.stem.replace('_', '-')
    claude = (root / '.claude/agents' / (claude_name + '.md')).read_text(encoding='utf-8')
    assert claude.startswith(f'---\nname: {claude_name}\n')
    assert f'agents/{path.stem}.md' in claude and 'model: inherit' in claude
    refs = re.findall(r'\.agents/skills/[\w-]+/SKILL\.md', canonical.read_text(encoding='utf-8'))
    assert refs, path
    for ref in refs:
        assert (root / ref).is_file(), (path, ref)
tomllib.loads((root / '.codex/config.toml').read_text())
for path in (root / '.agents/skills').glob('*/SKILL.md'):
    assert path.read_text().startswith('---\nname: ' + path.parent.name + '\n')
for file, expected in [('SKILL.md','9ac940b23b61d77e8e5192721d7b6066357f892c'), ('LICENSE','28dd8b5d6311ca1aaa71276043c0e975dc9e9766')]:
    data = (root / '.agents/skills/ub-mode' / file).read_bytes()
    actual = hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()
    assert actual == expected, (file, actual, expected)
skills = list((root / '.agents/skills').glob('*/SKILL.md'))
assert {p.parent.name for p in skills} == set(registry["skills"])
assert {p.stem for p in (root / ".claude/agents").glob("*.md")} == {r.replace("_", "-") for r in registry["roles"]}
assert (root / 'CLAUDE.md').read_text().strip() == '@AGENTS.md'
assert (root / 'agents/orchestrator.md').is_file()
for skill in skills:
    name = skill.parent.name
    wrapper = (root / '.claude/skills' / name / 'SKILL.md').read_text(encoding='utf-8')
    assert wrapper.startswith(f'---\nname: {name}\n') and f'.agents/skills/{name}/SKILL.md' in wrapper
assert {p.parent.name for p in (root / ".claude/skills").glob("*/SKILL.md")} == set(registry["skills"])
technology = root / '.agents/skills/technology-intelligence'
assert {p.name for p in (technology / "references").glob("*.md")} == set(registry["technology_references"])
for name in ('technical-requirements.md', 'experience-requirements.md', 'technology-decision-template.md', 'site-map.md', 'seo-plan.md', 'motion-spec.md'):
    assert (root / 'project' / name).is_file()
for path in (root / 'docs').glob('*.svg'):
    ET.parse(path)
for path in [root / 'README.md', technology / 'SKILL.md', *(root / 'docs').glob('*.md'), root / 'agents/README.md']:
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        if target.startswith(('https://', 'http://', '#')):
            continue
        assert (path.parent / target.split('#')[0]).exists(), (path, target)
assert (root / 'docs/motion-preview.gif').read_bytes().startswith(b'GIF89a')
assert (root / 'web-army/VERSION').read_text().strip() == registry['version']
for p in registry['required_paths']:
    assert (root / p).is_file(), p
for primitive in json.loads((root / 'creative-library/registry.json').read_text(encoding='utf-8'))['primitives']:
    for field in ('module', 'contract', 'test'):
        assert (root / 'creative-library' / primitive[field]).is_file(), primitive[field]
print(f'PASS: {len(roles)} shared roles, {len(skills)} skills, both adapter sets, configuration, upstream hashes, technology references, README links and illustration files')

from validate_execution import validate_execution
validate_execution(root)
