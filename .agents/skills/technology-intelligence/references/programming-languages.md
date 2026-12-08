# Language and runtime selection

Treat browser and server choices separately. HTML is markup, CSS is styling; JavaScript and WebAssembly are browser execution targets. TypeScript is compiled to JavaScript; it improves static checking, not inherent browser speed. Keep browser code minimal regardless of source language.

| Candidate | Consider when | Trade-offs / evidence |
|---|---|---|
| HTML/CSS + JavaScript | Small content site, modest interaction | Smallest dependency footprint; verify browser support and behavior |
| TypeScript | Complex interactions or shared domain contracts | Static types, build step; validate external input at runtime |
| Python | AI/data workflows, backend APIs | Ecosystem productivity; benchmark latency, concurrency and resource usage |
| Go | Concurrent APIs, compact services | Evaluate throughput, memory and team expertise; no automatic speed advantage for simple sites |
| Rust | Demonstrated CPU/memory/safety-critical bottlenecks | Complexity and build/tooling cost; benchmark end-to-end |
| WebAssembly | Intensive browser computation (media, geometry) | JS boundary and download/startup overhead; progressive fallback |
| C#/.NET or Java/Kotlin | Enterprise integration and established ecosystem | Hosting/runtime overhead and integration advantages depend on project |
| PHP | Existing CMS, PHP hosting and ecosystem | Review supported versions, caching, plugin risks and maintainability |

Start with platform standards and existing competencies. Compare user-visible latency, transfer, memory, server p95, throughput, developer effort, deployability and operating costs as relevant. Official starting points (verify current): https://developer.mozilla.org/ ; https://www.typescriptlang.org/docs/ ; https://docs.python.org/3/ ; https://go.dev/doc/ ; https://doc.rust-lang.org/ ; https://webassembly.org/ ; https://learn.microsoft.com/dotnet/ ; https://www.php.net/docs.php .
