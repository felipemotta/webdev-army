# Native setup and existing websites

Use your computer's terminal or VS Code without Docker. Install Git, Python 3.11+, and your preferred coding agent. Node/npm are required only for npm installation or a website stack that uses them. The Army does not select a website framework in advance.

## New project

Follow [skeleton setup](template.md), then open the new website folder. Run `python scripts/army.py doctor`, `python scripts/army.py setup codex`, review and execute the printed installation command, and `python scripts/army.py start codex`. Substitute `claude` or `opencode` if desired. Authenticate inside the engine. Alternatively use its IDE extension from the website root. Windows users may use `py -3` and a provider-supported WSL/native setup.

## Add the Army to an existing repository

Back up or commit the existing website first. From the core kit root:

```bash
python scripts/install.py ../existing-website
```

The installer copies shared roles, skills, policies, templates, engine configuration, runtime helpers and container files. It skips identical files and preserves existing project context. If any kit file conflicts, it reports the conflict before copying anything. Review and merge overlapping `AGENTS.md`, engine settings, or container configuration manually; never replace existing project rules blindly.

Open the existing website root, run the diagnostics and start your chosen coding agent. Ask the Army to inspect the existing stack and preserve unrelated changes. No deployment or Git push is automatic.
