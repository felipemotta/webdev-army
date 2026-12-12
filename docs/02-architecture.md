# Architecture

Think of the orchestrator as the lead of a digital studio. You provide the goal; it brings in relevant specialists, coordinates their work and returns evidence for your approval.

## How the team works

```mermaid
flowchart TD
    Owner["Business owner<br/>Intent · Brand · Budget · Approvals"]
    O["ORCHESTRATOR<br/>Context · Delegation · Decisions · Evidence"]
    Owner --> O
    O --> P["Product & Strategy<br/>Product manager · Brand manager · Growth / SEO"]
    O --> X["Experience & Design<br/>Creative Director · Motion Designer · UX/UI · Content / Localization · Accessibility"]
    O --> E["Engineering<br/>Architect · Developer · Creative Developer · Embedded tester"]
    O --> S["Security & Operations<br/>Cybersecurity · Network / DevOps · Performance"]
    O --> L["Legal & Compliance<br/>Swiss auditor · EU auditor"]
    O --> A["Independent Assurance<br/>Clean code reviewer · Release auditor"]
    P --> R["Website repository<br/>Code · Context · Tests · Decisions · Evidence"]
    X --> R
    E --> R
    S --> R
    L --> R
    A --> R
    R --> Q["Verified release candidate"]
    Q --> H{"Owner approval?"}
    H -->|Approved| D["Authorized deployment"]
    H -->|Changes needed| O
```

## How work is coordinated

The root session is the orchestrator. It selects the smallest appropriate set of specialists, rather than starting all 19 for every task. The kit targets four concurrent workers (Codex configuration; Claude orchestration policy); actual native subagent support depends on the host runtime. Reviewers should have read-only access; developer, creative developer and tester writes must be scoped to disjoint paths or serialized. Role instructions do not replace real permission controls.

See [platform-independent architecture](17-platform-independence.md).

---

[Main README](../README.md) · [All chapters](README.md)

Creative direction, motion design and creative development are selectively routed by the root; see [creative studio](23-creative-studio.md).
