# Platform-independent architecture

You can use the same agent team in Codex or Claude Code. Small platform-specific adapters help each tool discover the shared roles; the actual instructions and quality standards stay in one place.

One source of intelligence, multiple execution engines. The root session is the orchestrator; there are 19 delegated specialist roles. Both adapters read the same canonical instructions and skills, with no duplicated role intelligence or build step.

## How the platforms share instructions

```mermaid
flowchart TD
    U[Business owner] --> C[Codex root session]
    U --> A[Claude Code root session]
    C --> CA[Codex TOML adapters]
    A --> AA[Claude Markdown adapters]
    CA --> R[Shared agents/]
    AA --> R
    R --> S[Shared skills and quality policies]
    S --> W[Website project context and code]
```

## Technical file mapping

| Location | Responsibility |
| --- | --- |
| [AGENTS.md](../AGENTS.md) | Shared root entry and safety policy |
| [CLAUDE.md](../CLAUDE.md) | Native import of shared entry point |
| [agents/](../agents/README.md) | Canonical orchestrator and 19 roles |
| `.agents/skills/` | Canonical skills, including exact upstream ub-mode |
| `.codex/agents/` | Native Codex TOML adapters |
| `.claude/agents/` | Native Claude Code Markdown adapters |
| `.claude/skills/` | Claude skill discovery wrappers |
| [web-army/](../web-army/workflow.md) | Common workflow, gates, sources and evaluation |

## Permissions and native discovery

Role IDs are underscores in Codex and hyphens in Claude. See [mapping](../agents/README.md). The wrappers instruct the host to read shared files; they are not automatic native imports. `CLAUDE.md` uses Claude's documented `@AGENTS.md` import. Four concurrent workers is the shared orchestration target and Codex configuration; Claude scheduling is a prompt policy, not a hard limit. No model is pinned. Review tool permissions in each host; Claude read-only roles deliberately omit shell/edit tools, and the root can supply test evidence. Codex roles rely on the parent sandbox and scoped task policy. Neither prompt restrictions nor tool lists alone certify isolation.

## Smoke test in each host

Open the installed website root, review trust/permission prompts, and start a new session. Ask the root to invoke the native software architect and embedded tester (no edits), have them report the canonical file paths, required skills and one concrete rule from each, and identify their actual native IDs. Verify both workers actually launched and returned results. In Claude, check `/agents` and invoke `/technology-intelligence` to verify the wrapper reads the shared file. In Codex check the native subagent activity and skill discovery. If either fails, record BLOCKED or simulated, do not claim native parity. Then run an isolated small implementation with independent review. Live execution is not validated by static kit checks.

See [engine comparison](18-engine-comparison.md) and [quick start](12-quick-start.md).

[Main README](../README.md) · [All chapters](README.md)

For 2.0 additionally smoke-test creative-director and creative-developer with scoped read-only tasks in both hosts.

## OpenCode V2 and other environments
The `.opencode/agents/` files map 19 native specialist IDs to canonical underscore names; `army` is the primary agent. `opencode.json` uses the V2 permissions schema. Native, container and cloud workspaces share the same kit. Choose an explicitly local or approved cloud model; do not assume all models support tools or visual critique. Direct chat uses the [capability protocol](../web-army/execution-protocol.md), not assumed independent delegation. See [setup options](installation/README.md) and [verification](installation/verification.md). No native integration has been certified by static validation alone.
