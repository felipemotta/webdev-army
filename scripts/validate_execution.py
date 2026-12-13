"""Validate static execution integration, not live agent execution."""
from pathlib import Path
import json
import re


def validate_execution(root):
    root = Path(root)
    registry = json.loads((root / 'web-army/registry.json').read_text(encoding='utf-8'))
    roles = set(registry['roles'])
    adapters = root / '.opencode/agents'
    assert {p.stem for p in adapters.glob('*.md')} == roles | {'army'}, 'OpenCode role mapping'
    for name in roles:
        content = (adapters / f'{name}.md').read_text(encoding='utf-8')
        assert 'mode: subagent' in content and f'agents/{name}.md' in content
        assert '"action": "subagent", "resource": "*", "effect": "deny"' in content
        if name not in {'developer', 'creative_developer', 'embedded_tester'}:
            assert '"action": "edit", "resource": "*", "effect": "deny"' in content
            assert '"action": "shell", "resource": "*", "effect": "deny"' in content
    primary = (adapters / 'army.md').read_text(encoding='utf-8')
    assert 'mode: primary' in primary and 'agents/orchestrator.md' in primary
    for name in roles:
        assert f'"resource": "{name}", "effect": "allow"' in primary
    config = json.loads((root / 'opencode.json').read_text(encoding='utf-8'))
    assert config['default_agent'] == 'army'
    assert {'action':'external_directory','resource':'*','effect':'deny'} in config['permissions']
    dev = json.loads((root / '.devcontainer/devcontainer.json').read_text(encoding='utf-8'))
    assert dev['remoteUser'] != 'root' and (root / '.devcontainer' / dev['build']['dockerfile']).is_file()
    assert '127.0.0.1:4173:4173' in (root / 'compose.yaml').read_text(encoding='utf-8')
    assert (root / 'web-army/VERSION').read_text().strip() == registry['version']
    for path in registry['required_paths']:
        assert (root / path).is_file(), path
    print(f'PASS: {len(roles)} OpenCode specialists, primary agent, runtime config and version (static only)')


if __name__ == '__main__':
    validate_execution(Path(__file__).resolve().parents[1])
