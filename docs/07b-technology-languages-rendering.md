# Programming languages and rendering

A simple public website often needs very little code. More complex sites may need a server, database or interactive application. Rendering means how the content becomes visible in the visitor’s browser.

## Language choices

| Technology | Typical use | Selection consideration |
| --- | --- | --- |
| HTML / CSS / JavaScript | Lightweight public websites | Native browser capabilities, minimal JS |
| TypeScript | Complex interactions and shared contracts | Type checking and maintenance; not inherently faster than JS |
| Python | AI, data processing and backend services | Ecosystem, measured API latency and concurrency |
| Go | Concurrent lightweight services | Throughput, memory and operational complexity |
| Rust / WebAssembly | Proven compute-intensive bottlenecks | End-to-end benchmark, startup and integration cost |
| C# / .NET, Java or PHP | Existing enterprise or CMS ecosystems | Compatibility, maintenance and lifecycle |

## Rendering choices

Rendering is selected per route: static generation, interactive islands, server rendering, client rendering, regeneration or hybrid. A public catalogue might need no backend; accounts or private data typically require a secure server-side boundary. See [languages](../.agents/skills/technology-intelligence/references/programming-languages.md), [rendering](../.agents/skills/technology-intelligence/references/rendering-strategies.md) and [backend frameworks](../.agents/skills/technology-intelligence/references/backend-frameworks.md).

---

[Main README](../README.md) · [All chapters](README.md) · [Technology overview](07a-technology-overview.md)
