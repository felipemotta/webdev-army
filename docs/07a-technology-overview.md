# Technology & framework intelligence

A technology stack is the set of languages, frameworks and tools used to build a website. The army chooses it based on the desired experience, maintenance needs and actual constraints, not popularity.

**Choose the stack for the experience, not the experience for the stack.** The army is not tied to a particular language, UI framework or animation library. The [technology-intelligence skill](../.agents/skills/technology-intelligence/SKILL.md) is shared by the relevant specialists and activated for new sites, significant redesigns, migrations and material dependency/interaction changes. Small changes retain the approved stack.

## How the decision is made

```mermaid
flowchart TD
    O["Business owner<br/>Goals · visual references · constraints"] --> P["Product manager<br/>Functional and technical needs"]
    O --> U["UX/UI designer<br/>Sections · motion · fallbacks"]
    P --> A["Architect<br/>Baseline and candidate stacks"]
    U --> A
    A --> S{"Mandatory constraints met?"}
    S -->|No or unknown| R["Reject or resolve missing evidence"]
    R --> A
    S -->|Yes| B["Performance · Security · Network · Accessibility<br/>Compare evidence and benchmark where needed"]
    B --> D["Orchestrator<br/>Technology decision record and owner approval when needed"]
    D --> T["Developer + embedded tester<br/>Implement · profile · verify"]
    T --> V{"Budgets and acceptance met?"}
    V -->|Yes| F["Independent release review"]
    V -->|No| A
```

## Technology chapters

- [Programming languages and rendering](07b-technology-languages-rendering.md)
- [Frontend and UI frameworks](07c-technology-frontend-ui.md)
- [Animation intelligence](07d-technology-animation.md)
- [Example: four websites, four different needs](07e-technology-website-examples.md)
- [Decision criteria and benchmarks](07f-technology-decision-benchmarks.md)

---

[Main README](../README.md) · [All chapters](README.md)
