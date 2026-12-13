# Repository map

Use this page to find the right place to change something. The central kit contains reusable intelligence; your website repository contains its own business context and implementation.

## Main folders

| Location | What it contains |
| --- | --- |
| `AGENTS.md`, `CLAUDE.md` | Shared entry instructions and Claude import |
| `agents/` | Orchestrator and 19 shared specialist roles |
| `.agents/skills/` | 22 reusable skills, including pinned ub-mode |
| `.codex/agents/`, `.claude/agents/` | Native adapters for the same specialist roles |
| `.claude/skills/` | Discovery wrappers for shared skills |
| `web-army/` | Workflow, gates, version, registry, references and comparison policy |
| `project/` | Website-specific context templates |
| `creative-library/` | Reusable creative primitives, contracts, demo and tests |
| `evaluation/` | Creative rubric and controlled benchmark briefs |
| `references/` | Creative reference starting points |
| `examples/` | Flagship sites, legacy mechanics examples and SEO templates |
| `scripts/` | Optional installer and structural validator |
| `docs/` | Human-readable guides, diagrams and actual preview images |

## Where should I start?

- New website: [quick start](12-quick-start.md), then [business brief](../project/brief.md) and [brand](../project/brand.md).
- New skill or role: [agent mapping](../agents/README.md), shared skill folder and registry.
- Creative work: [creative studio](23-creative-studio.md), [creative library](../creative-library/README.md) and [examples](19-website-examples.md).
- Quality or policy: [workflow](../web-army/workflow.md) and [gates](../web-army/gates.md).
- Documentation: [documentation index](README.md) and [writing guide](15-documentation-maintenance.md).

## Project context

The `project/` folder contains brief, brand, data inventory, technical and experience requirements, creative direction, references, asset manifest, site map, SEO plan, motion spec, architecture decision and evidence templates, and a start prompt. Keep actual website facts in the website repository. Do not put credentials or customer records in the kit.

The internal folder name `web-army/` remains unchanged for compatibility.

[Main README](../README.md) · [All documentation](README.md)

## Universal execution (2.2)
`.opencode/agents/` and `opencode.json` integrate OpenCode V2. `.devcontainer/` and `compose.yaml` define optional development environments. `scripts/create_skeleton.py` exports the checked-out core to a standalone workspace; `skeleton/` contains its README and ignore template. `scripts/army.py` provides setup hints, diagnostics, launch and static preview; `scripts/validate_execution.py` checks static integration. See [execution options](installation/README.md).

## Context and integrations
`web-army/context-integrations.md` is the portable contract copied into website projects; `docs/context-integrations/` contains the core's detailed guides. No mandatory database or MCP server is added.
