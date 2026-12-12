<div align="center">

# WEBDEV ARMY

### Agentic Creative Studio

**Engineering precision. Artistic freedom. Intelligent execution.**

19 specialists · 22 skills · 12 quality gates · v2.1.1

[What it is](#what-it-is--examples) · [How to use it](#how-to-use-it) · [How to contribute](#how-to-contribute) · [Documentation](#documentation)

</div>

## What it is & examples

WebDev Army is a reusable team of AI specialists that helps you design, build, improve and maintain websites. Instead of asking one AI to do everything, a lead agent coordinates the right experts for the job: from business strategy and art direction to development, testing and security.

Use it with **Codex or Claude Code** on new or existing websites. It is independent of your brand and technology stack; you keep control of important decisions and publication.

| What matters | How the army helps |
| --- | --- |
| Distinctive experiences | Art direction, cinematic motion and responsive design |
| Maintainable websites | Reusable components, clean code and incremental testing |
| Efficient delivery | Select only the relevant specialists; reuse proven patterns |
| Confidence before launch | Evidence-based reviews of usability, performance, security and more |

### See what you can aim for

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

## How to use it

**1. Get the kit.** Install Git, Python 3.11+ (for the optional installer) and either Codex or Claude Code. Clone the repository and validate it:

```bash
git clone https://github.com/felipemotta/webdev-army.git
cd webdev-army
python scripts/validate.py
```

**2. Add it to your website project.** Create or select a separate website folder. From the kit repository, run (replace the example path):

```bash
python scripts/install.py ../my-website
```

The installer adds the shared agent instructions and project templates. It preserves existing project files and reports conflicting kit files for manual review. It does not deploy a website.

**3. Describe your goal.** Open the website folder in Codex or Claude Code. Review the tool permissions and complete the [business brief](project/brief.md) and [brand context](project/brand.md), or ask the orchestrator to help you define them. Then give it a task such as:

```text
Act as my WebDev Army orchestrator. Read AGENTS.md and follow the shared workflow.
Create a cinematic portfolio for an architecture studio.
Prioritize mobile usability, distinctive art direction and maintainable code.
Show the proposed creative direction before building. Report actual test evidence.
Do not publish without my approval.
```

**4. Review and iterate.** The orchestrator selects specialists, proposes a direction, builds in small steps and checks the result. You approve significant decisions and any publication.

```mermaid
flowchart LR
    A[Your goal] --> B[Orchestrator]
    B --> C[Strategy and design]
    C --> D[Prototype and build]
    D --> E[Test and review]
    E -->|Refine| D
    E --> F[Your approval]
```

[Detailed quick start](docs/12-quick-start.md) · [Check native agent discovery](docs/17-platform-independence.md) · [Full start prompt](project/start-prompt.md)

## How to contribute

Help make the army more useful, creative or reliable. Contributions can be documentation fixes, better prompts and skills, reusable motion components, test improvements or new reference experiences.

1. Open an [issue](https://github.com/felipemotta/webdev-army/issues) to explain the problem or opportunity.
2. Fork the repository and create a focused branch.
3. Make the change, run relevant checks and document what you actually verified.
4. Open a pull request with a clear summary, evidence and remaining limitations.

Read the [contribution guide](CONTRIBUTING.md) for file ownership, visual examples, tests and licensing notes. Keep private project data and copied third-party assets out of contributions.

## Documentation

Start with the pages relevant to your goal; technical detail stays in the dedicated chapters.

| I want to… | Read |
| --- | --- |
| Understand the concept | [Mission](docs/01-mission.md) · [Architecture](docs/02-architecture.md) · [Specialist roles](docs/03-agents.md) |
| Set up and run the army | [Quick start](docs/12-quick-start.md) · [Codex and Claude Code](docs/17-platform-independence.md) |
| Create beautiful websites | [Creative studio](docs/23-creative-studio.md) · [Website design](docs/06-website-design.md) · [Motion](docs/20-premium-experience.md) · [Component library](creative-library/README.md) |
| Choose technologies | [Technology guide](docs/07a-technology-overview.md) · [Reference stacks](web-army/reference-stacks.md) |
| Deliver reliable software | [Delivery workflow](docs/04-delivery-workflow.md) · [Quality gates](docs/10-definition-of-done.md) · [Security](docs/08-security-networking.md) · [Legal](docs/09-legal-compliance.md) · [SEO](docs/21-site-architecture-seo.md) |
| Improve the kit | [Repository map](docs/11-repository-map.md) · [Contribution guide](CONTRIBUTING.md) · [Engine comparison](docs/18-engine-comparison.md) |

[Complete documentation index](docs/README.md) · [Changelog](CHANGELOG.md) · [Operating boundaries](docs/14-operating-boundaries.md)

> WebDev Army is a versioned set of instructions, skills, examples and policies, not a hosted service. Actual delegation, tests and permissions depend on the execution environment. AI reviews do not replace qualified legal advice or owner approval.
