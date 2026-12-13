# Continuous improvement

Every project can teach the army something new. Improve the shared kit only when a lesson has been verified and can be reused without exposing a business’s private context.

## Learning loop

```mermaid
flowchart LR
    A["Versioned agent kit"] --> B["Build websites"]
    B --> C["Capture verified lessons"]
    C --> D["Generalize and review"]
    D --> E["Approve and tag new release"]
    E --> A
```

## Share a verified improvement

When a website yields a reusable lesson, propose it as a reviewed change to the central kit. Keep business context and customer data out. For upgrades, check out the approved kit release and rerun the installer; resolve conflicts manually and commit the reviewed result. Keep `web-army/VERSION` accurate. Do not silently update all websites from a moving main branch.

---

[Main README](../README.md) · [All chapters](README.md)

## Updating the skeleton
Export a fresh skeleton from the reviewed core version, inspect and publish its changes separately. Existing website repositories stay pinned until the owner reviews an upgrade. Do not overwrite their business context or existing engine/container configurations.
