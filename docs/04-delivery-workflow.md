# Delivery workflow

Start with the outcome, agree on the approach, build in small steps and verify the result before asking the owner to approve publication. Simple tasks use a smaller workflow; complex tasks get more specialist attention.

## Delivery at a glance

```mermaid
flowchart TD
    I["01 · Intake<br/>Inspect context and classify risk"] --> D["02 · Discovery<br/>Business, brand and applicable obligations"]
    D --> S["03 · Design<br/>Sections, architecture, requirements and tests"]
    S --> B["04 · Build<br/>Small tested vertical slices"]
    B --> V["05 · Verify<br/>Independent evidence review"]
    V --> G{"Applicable gates pass?"}
    G -->|No| F["Fix root cause or reassess"]
    F --> B
    G -->|Yes| H["06 · Handoff<br/>Release candidate and remaining risks"]
    H --> O{"Owner authorizes release?"}
    O -->|Yes| P["Deploy and verify production"]
    O -->|No| W["Stop at release candidate"]
```

## Choose the right level of effort

| Request | Typical routing |
| --- | --- |
| Small copy or layout improvement | Product or UX as needed, developer, tester, scoped reviewer |
| New site or major redesign | Strategy, design, engineering and applicable security, legal, performance and assurance roles |
| Tracking, forms, checkout, new market or vendor | Product, architect, security, relevant legal and infrastructure roles, developer, tester and reviewer |
| Bug or incident | Tester reproduces, developer fixes root cause, specialist and independent review as applicable |

The orchestrator records a task ID, baseline, acceptance criteria, risk, file ownership, test plan and budget. Two unsuccessful repair attempts sharing the same premise trigger reassessment, not endless retries. See [orchestration workflow](../web-army/workflow.md).

## Embedded testing and clean code

```mermaid
flowchart LR
    A["RED<br/>Write failing behavior test"] --> B["GREEN<br/>Implement smallest passing change"]
    B --> C["REFACTOR<br/>Improve structure"]
    C --> D["VERIFY<br/>Regression and review"]
    D -->|Next slice| A
```

Testing is part of development, not a phase postponed until the end. Where a failing test is impractical, document why and use an honest alternative verification method. Tests assert behavior rather than implementation details.

All code changes follow Robert C. Martin's [ub-mode](https://github.com/unclebob/ub-mode), included unchanged under its upstream MIT license and pinned to commit [`3da62bf`](https://github.com/unclebob/ub-mode/tree/3da62bf3fcfd2034de41f30d920d2739e566171f). Authorization rules in this kit take precedence over upstream instructions to push or commit.

### Technical checks

| Tool | Purpose | Quality target |
| --- | --- | --- |
| [ub-mode](../.agents/skills/ub-mode/SKILL.md) | Engineering discipline | First make it work, then make it right, then follow practice |
| [Crapper](https://github.com/unclebob/crapper) | Complexity + coverage | CRAP score below 10 per function |
| [Dryer](https://github.com/unclebob/dryer) | Structural duplication | Eliminate duplication at similarity 0.8 or above |
| [Mutator](https://github.com/unclebob/mutator) | Test effectiveness | Cover uncovered code; resolve non-equivalent survivors; remove dead code |
| [UML Viewer](https://github.com/unclebob/uml-viewer) | Architecture visualization | Optional diagnostic evidence |

These companion tools are references, not bundled executables. Validate stack/platform compatibility and implement deterministic CI checks. Missing evidence is **BLOCKED**, not PASS; any alternative must be documented and approved where permissible.

---

[Main README](../README.md) · [All chapters](README.md)

For material visual work, [creative studio workflow](../web-army/creative-workflow.md) adds concept exploration, prototype, rendered critique and G12.
