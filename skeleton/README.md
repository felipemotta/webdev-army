# Your website · WebDev Army

This is your website workspace, created from a versioned WebDev Army template. The team, skills and policies are already here. No website framework is preselected.

## 1. Open your environment

- **Cloud:** on GitHub, select Code → Codespaces → Create codespace. The development container prepares Git, Node.js, Python and Chromium. Cloud compute may incur charges.
- **Local container:** open this folder in VS Code with Docker and Dev Containers installed, then choose Reopen in Container.
- **Native:** clone the project and open the folder in your preferred IDE. Install Git, Python 3.11+, and the development tools your website requires.

Run `python scripts/army.py doctor` (`python3` if needed). It reports tools without spending AI tokens.

## 2. Choose AI access

| Mode | Start here |
| --- | --- |
| Local, no API fees | Install OpenCode V2 and Ollama, pull a compatible local model, select it explicitly in `/models` |
| Existing subscription | Install Codex or Claude Code, then sign in with an eligible subscription account |
| API usage | Install your preferred coding agent and configure your approved provider using its secure auth flow |
| Direct AI chat | Share this repo and the core Army link with a tool-enabled assistant; actual execution depends on tools |

For the terminal installation command run `python scripts/army.py setup codex` (or `claude` or `opencode`), review the output and run that command. Then run `python scripts/army.py start codex` (or your chosen engine). Alternatively use the engine's IDE extension at this workspace root. No credentials belong in Git. Local model hardware and cloud workspace costs can still apply.

## Optional: connect tools and knowledge

Start with the local project files. For external tools, secrets or knowledge retrieval, read the portable context and integration contract in `web-army/context-integrations.md`. Use approved host integrations and secure sign-in; do not put keys into Git or prompts. MCP and retrieval services are optional, not automatically connected.

## 3. Describe what you want

Paste the following into the coding agent:

> Act as my WebDev Army orchestrator. Read AGENTS.md and the project start prompt. Report your execution capabilities. Create a cinematic, maintainable website for [describe your brand, audience and goal]. Propose a creative direction, select the simplest suitable technology, build and test it. Show a running preview if possible. Do not publish or use paid services without approval.

The team works in this repository. Ask it to identify the project's actual preview command and URL. For static output under a public directory, `python scripts/army.py preview dist` is available; in a container add `--bind 0.0.0.0` and use a private forwarded port 4173.

## 4. Review, refine and release

Approve the direction, inspect the actual website, ask for test evidence, and approve any publication explicitly. Keep website-specific information in `project/`. See the core [documentation](https://github.com/felipemotta/webdev-army/tree/v2.2.0/docs) after that release is published. The installed version is in `web-army/VERSION`.
