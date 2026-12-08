# Continuous improvement

```mermaid
flowchart LR
    A["Versioned agent kit"] --> B["Build websites"]
    B --> C["Capture verified lessons"]
    C --> D["Generalize and review"]
    D --> E["Approve and tag new release"]
    E --> A
```

When a website yields a reusable lesson, propose it as a reviewed change to the central kit. Keep business context and customer data out. For upgrades, check out the approved kit release and rerun the installer; resolve conflicts manually and commit the reviewed result. Keep `web-army/VERSION` accurate. Do not silently update all websites from a moving main branch.

---

[Main README](../README.md) · [All chapters](README.md)
