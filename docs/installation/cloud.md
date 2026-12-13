# Cloud workspace: GitHub Codespaces

This is the closest equivalent to the skeleton → cloud instance → VS Code workflow. Compute may have separate charges; review your GitHub quota and spending controls.

1. Create a website repo from a published template or export a workspace and push it to GitHub. See [skeleton setup](template.md).
2. In the website repository, choose Code → Codespaces → Create codespace. The `.devcontainer` configuration builds a Linux environment with Node.js, Git, Python and Chromium. Review the build log and trust prompts.
3. In its terminal run `python3 scripts/army.py doctor`, then `python3 scripts/army.py setup codex`. Run the printed installation command, authenticate, and start with `python3 scripts/army.py start codex`. Replace the engine as desired. Use the installed engine or supported VS Code extension; no automatic sign-in.
4. Describe the site and ask for its preview URL. Forward the server port privately; use `0.0.0.0` only inside the container when needed. Stop the Codespace when finished.

Use a subscription or approved API credentials according to [AI access](ai-access.md). Do not expose a local Ollama server to the public internet to connect from a Codespace; use local execution or an approved private model endpoint. The development environment is not production hosting.

[GitHub Codespaces quick start](https://docs.github.com/en/codespaces/quickstart) · [Dev Containers](https://containers.dev/)
