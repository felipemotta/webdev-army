# Quick start

Create your own website workspace and start an AI coding session. The core repository contains shared intelligence; your website has its own code and context.

## 1. Create or attach

```bash
git clone --branch v2.2.0 https://github.com/felipemotta/webdev-army.git
cd webdev-army
python scripts/create_skeleton.py ../my-website
cd ../my-website
```

Requires Git and Python 3.11+. Use `python3` or `py -3` where appropriate. The exporter copies the reviewed kit into a new, separate directory; no provider or website framework is selected. To use a published GitHub template, follow [template setup](installation/template.md). For an existing website use [native/attach instructions](installation/native.md).

## 2. Open an environment

Choose [cloud Codespaces](installation/cloud.md), [local Docker or VS Code Dev Containers](installation/docker.md), or [native development](installation/native.md). Open the website directory, not the core kit.

## 3. Choose AI access and start

```bash
python scripts/army.py doctor
python scripts/army.py setup codex
# Run the reviewed command printed above, authenticate, then:
python scripts/army.py start codex
```

You can choose `claude` or `opencode` instead. Follow [AI authentication](installation/ai-access.md) or [local AI](installation/local-ai.md). A capable AI chat can also follow the [direct AI protocol](installation/advisory.md).

## 4. Describe the website

Use [the start prompt](../project/start-prompt.md), then explain the audience, brand, desired experience and goal. Complete the project brief, brand and experience requirements with the Army as needed. It should establish capabilities, propose a creative direction, build in tested slices and request approval before publication.

## 5. Preview and review

Ask the agent to run the actual development server and identify the preview URL. A container can forward its port privately. Ask for test evidence, outstanding risks and actual independent reviews. Missing tools are not a pass. See [quality gates](10-definition-of-done.md).

[All installation options](installation/README.md) · [Main README](../README.md)

## Optional: connect tools and knowledge

Use the [Context & Integrations guides](context-integrations/README.md) for safe credentials, MCP, knowledge sources, RAG/KAG and context engineering. The default file-based workflow needs no extra service.
