# Local Docker and VS Code Dev Containers

Use Docker when you want a reproducible workspace without installing every development dependency on your host. Docker is optional and is not a complete security boundary.

## VS Code

Install Docker and the VS Code Dev Containers extension. Open your exported website folder, review `.devcontainer/devcontainer.json` and its Dockerfile, then use the command palette **Dev Containers: Reopen in Container**. The build needs network access to download its base image and packages. The container runs as the non-root `node` user. Do not mount your home, Docker socket or unrelated private data.

## Terminal-only alternative

From the website root:

```bash
docker compose up -d --build
docker compose exec workspace bash
python3 scripts/army.py doctor
python3 scripts/army.py setup codex
# Review and run the printed install command, then authenticate and start.
python3 scripts/army.py start codex
```

The website folder is bind-mounted at `/workspace`. Ports 4173, 5173 and 3000 are bound to host loopback. Your project files persist; credentials or tools installed only in a container may be lost on recreation. Do not save secrets in project files. On Linux, check ownership/UID for bind mounts (the Dev Containers path can adjust the remote UID). Stop with `docker compose down` after saving your work.

## Preview and tests

Run the project's own development server; use the appropriate bind address inside the container and open the mapped local port. Chromium is included for browser testing; install a reviewed Playwright version in the website project if needed and configure its browser or install the matching Playwright browser. No browser checks have passed merely because Chromium is available. The base image tag and Debian packages can change; pin digest and package/tool versions for strict reproducibility.

For a local model, prefer running OpenCode and Ollama on the same host. If using a container, see [local AI](local-ai.md) for safe connection considerations.
