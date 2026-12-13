<div align="center">

![Blue wave](docs/army-wave.svg)

# WEBDEV ARMY

### Agentic Creative Studio

**Engineering precision. Artistic freedom. Intelligent execution.**

19 specialists · 22 skills · 12 quality gates · v2.2.0

[What it is](#what-it-is--examples) · [How to use it](#how-to-use-it) · [How to contribute](#how-to-contribute) · [Documentation](#documentation)

</div>

## What it is & examples

**Your own AI-powered digital creative studio.** WebDev Army brings together specialist AI agents to design, build, test and maintain websites. Describe your vision; a lead agent coordinates the relevant experts, from business strategy and art direction to development, testing and security.

| Creative excellence | Engineering excellence |
| --- | --- |
| Distinctive identities, cinematic motion and elegant layouts | Maintainable code, reusable components and incremental testing |
| **Intelligent collaboration** | **Quality by design** |
| Select the right specialists for each task | Accessibility, security, performance, SEO and independent review |

### What can you create?

Four original, runnable reference websites demonstrate different creative directions. The previews are actual browser screenshots.

| MONOLITH. — Architecture | phase® — Product |
| --- | --- |
| [![MONOLITH desktop](docs/flagship/monolith.webp)](examples/flagship/monolith/index.html) | [![phase desktop](docs/flagship/phase.webp)](examples/flagship/phase/index.html) |
| Editorial typography, masked reveals and interactive project studies. | Cinematic scroll storytelling and interactive frequency visualization. |
| [Mobile](docs/flagship/monolith-mobile.webp) · [Brief](examples/flagship/monolith/PROMPT.md) | [Mobile](docs/flagship/phase-mobile.webp) · [Brief](examples/flagship/phase/PROMPT.md) |
| **AFTERLIGHT — Artist** | **signal/ — Technology** |
| [![AFTERLIGHT desktop](docs/flagship/afterlight.webp)](examples/flagship/afterlight/index.html) | [![signal desktop](docs/flagship/signal.webp)](examples/flagship/signal/index.html) |
| Atmospheric landscapes, kinetic typography and narrative chapters. | Generative artwork and an interactive canvas with optical controls. |
| [Mobile](docs/flagship/afterlight-mobile.webp) · [Brief](examples/flagship/afterlight/PROMPT.md) | [Mobile](docs/flagship/signal-mobile.webp) · [Brief](examples/flagship/signal/PROMPT.md) |

Clone or download this repository, then open `examples/flagship/index.html` in your browser to see the interactions. No build or package installation is needed for these examples. GitHub links show source files, not live websites.

[Explore all examples](docs/19-website-examples.md) · [What has been tested](docs/flagship/VERIFICATION.md)

These fictional references illustrate the intended creative standard; they are not award winners, production-ready sites or independent native-agent results.


### How it works

```mermaid
flowchart TD
    V[Your vision] --> O[Orchestrator]
    O --> C[Creative: brand, design and motion]
    O --> E[Engineering: architecture, code and tests]
    O --> Q[Assurance: quality, security and performance]
    C --> W[Website and preview]
    E --> W
    Q --> W
    W --> R[Review and refine]
    R -->|Approved| H[Release candidate]
```

The Army adapts to your project rather than imposing a particular framework or brand. You approve significant decisions, costs and publication.

## How to use it

Create your project, choose an environment, choose AI access, then describe the website. The Army is a versioned kit; the coding agent is what actually executes it.

### 1. Create your project

**Fastest today:** clone the core kit, then create a self-contained website workspace. You need Git and Python 3.11+ on the machine exporting the template. The website itself has no fixed runtime or framework.

```bash
git clone --branch v2.2.0 https://github.com/felipemotta/webdev-army.git
cd webdev-army
python scripts/create_skeleton.py ../my-website
cd ../my-website
```

Use `python3` or `py -3` if that is your Python command. The workspace already contains the pinned Army, project context and environment configuration. Initialize Git if needed (`git init`).

**Prefer a GitHub template?** A maintainer can export the same skeleton to a separate repository, publish it and enable **Template repository** in its settings. Users then click **Use this template** and create their own website repo — no local copy of the core kit required. See [template setup](docs/installation/template.md). A separate hosted template is not included automatically by installing this release.

Already have a website? Use [attach to an existing project](docs/installation/native.md) instead.

### 2. Choose where to work

| Environment | Getting started |
| --- | --- |
| **Cloud — GitHub Codespaces** | Push your website repo to GitHub. Code → Codespaces → Create codespace. [Guide](docs/installation/cloud.md) |
| **Container — Docker + VS Code** | Open the workspace, install Dev Containers, select Reopen in Container. [Guide](docs/installation/docker.md) |
| **Native — Your computer** | Open the workspace directly in VS Code or a terminal. [Guide](docs/installation/native.md) |

The container definition includes Git, Node.js, Python and Chromium. It does not automatically install paid AI tools or sign in. Cloud infrastructure can cost money separately from AI usage.

**Need external tools or business knowledge?** Connect approved MCP tools through your AI engine, use secure credential storage, and start with project files before adding optional RAG or graph-based retrieval. See [Context & integrations](docs/context-integrations/README.md). Advanced retrieval services and a central secrets broker are not bundled.

### 3. Choose how to access AI

| AI access | Recommended configuration |
| --- | --- |
| **Local AI — no per-token API fees** | OpenCode V2 + Ollama on your hardware. [Local AI guide](docs/installation/local-ai.md) |
| **Existing subscription** | Codex or Claude Code with an eligible account and included usage. [Authentication guide](docs/installation/ai-access.md) |
| **Pay per usage** | Codex, Claude Code or OpenCode with approved API credentials. [Authentication guide](docs/installation/ai-access.md) |

Local models still require hardware and electricity; tool calling and visual reasoning vary. Subscriptions have usage limits. API and infrastructure charges are independent. Never commit credentials.

### 4. Start building

Open your website workspace. Install your chosen coding agent using its official instructions, or print the relevant npm command:

```bash
python scripts/army.py doctor
python scripts/army.py setup codex
# Review and execute the printed installation command, then:
python scripts/army.py start codex
```

Replace `codex` with `claude` or `opencode` as desired. Sign in or choose a model in the engine. You can also use the corresponding IDE extension with the website folder open. For OpenCode select the `army` primary agent and an explicitly chosen model. No AI calls occur during `doctor` or `setup`.

Then tell the Army what you want:

```text
Act as my WebDev Army orchestrator. Read AGENTS.md and the project start prompt.
Create a cinematic, elegant website for a premium architectural studio.
Propose the creative direction, choose a maintainable stack and implement it.
Show me a working preview and actual test evidence. Do not publish or use
paid services without my approval.
```

The Army uses available tools and specialists to build in the workspace. If native delegation or browser tools are missing, it reports the limitation rather than pretending to have verified the result.

### 5. Preview and refine

Ask the agent to run the website's appropriate development server and tell you the preview URL. In Codespaces or a container, use a private forwarded port. For static files in a public `dist` directory, `python scripts/army.py preview dist` serves a local preview (add `--bind 0.0.0.0` inside a container). Never expose the whole repository or credentials.

Continue through natural language: improve the hero, refine the animation, fix mobile layout, optimize performance. You remain in control of the final release.

### Alternative: use an AI chat directly

No local installation is needed if your assistant can access the repository. Provide the [Army repository](https://github.com/felipemotta/webdev-army), your project and objective. Ask it to read the orchestrator, load relevant roles and skills, and execute only what its tools support. A tool-enabled assistant may create files and test them; ordinary chat may only advise or generate code. Independent execution is not guaranteed. [Direct AI guide and prompt](docs/installation/advisory.md).

[All setup options](docs/installation/README.md) · [Current verification scope](docs/installation/verification.md)

## How to contribute

Help make agentic web development more creative, reliable and accessible. Improve a specialist, share a reusable motion primitive, add model support, build a reference experience, strengthen tests or clarify documentation.

Open an [issue](https://github.com/felipemotta/webdev-army/issues), fork the repository, make a focused change and submit a pull request with actual verification evidence. Keep private project information and third-party assets out of contributions. Read the [contribution guide](CONTRIBUTING.md).

## Documentation

| I want to… | Read |
| --- | --- |
| Get started | [Quick start](docs/12-quick-start.md) · [Environment and AI setup](docs/installation/README.md) |
| Understand the Army | [Mission](docs/01-mission.md) · [Architecture](docs/02-architecture.md) · [Specialists](docs/03-agents.md) · [Platform integration](docs/17-platform-independence.md) |
| Create distinctive websites | [Creative studio](docs/23-creative-studio.md) · [Website design](docs/06-website-design.md) · [Motion](docs/20-premium-experience.md) · [Creative library](creative-library/README.md) |
| Choose technology | [Technology guide](docs/07a-technology-overview.md) · [Reference stacks](web-army/reference-stacks.md) |
| Connect tools and knowledge | [Context & integrations](docs/context-integrations/README.md) · [Secrets](docs/context-integrations/secrets.md) · [MCP](docs/context-integrations/mcp.md) · [RAG / KAG](docs/context-integrations/retrieval.md) |
| Deliver reliable software | [Delivery workflow](docs/04-delivery-workflow.md) · [Quality gates](docs/10-definition-of-done.md) · [Security](docs/08-security-networking.md) · [Legal](docs/09-legal-compliance.md) · [SEO](docs/21-site-architecture-seo.md) |
| Improve and compare | [Repository map](docs/11-repository-map.md) · [Engine comparison](docs/18-engine-comparison.md) · [Continuous improvement](docs/13-continuous-improvement.md) |

[Complete documentation](docs/README.md) · [Changelog](CHANGELOG.md) · [Operating boundaries](docs/14-operating-boundaries.md)

---

<div align="center">

### One Army. Endless possibilities.

Any compatible model. Any supported development environment. Any brand.

**Build experiences worth remembering.**

</div>
