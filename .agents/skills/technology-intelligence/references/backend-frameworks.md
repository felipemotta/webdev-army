# Backend and service selection

First ask whether any backend is necessary. Static hosting with external links may satisfy a catalogue. Forms, payments, private data, accounts, personalization, webhooks and inventory may require server-side or managed services. Never put private credentials or privileged operations into browser code.

| Candidate | Typical fit | Check |
|---|---|---|
| No backend | Public static content | Build-time content, hosting, no secrets client-side |
| Managed/serverless functions | Bounded forms or events, low operations overhead | Cold starts, quotas, region, data terms, rate limits |
| Node.js + Fastify / Express | JS/TS API ecosystem and shared contracts | Validation, dependency surface, worker model |
| Python + FastAPI / Django | AI/data APIs or integrated admin/domain workflows | Deployment, async/sync boundaries, security, latency |
| Go net/http or established router | Lean concurrent services | Maintainability and instrumentation |
| ASP.NET Core / Spring Boot | Enterprise integration, existing teams | Hosting, runtime lifecycle, resource footprint |
| Rust + Axum or equivalent | Proven specialized bottleneck | Toolchain, expertise, benchmarks |

Select data store by actual consistency, access patterns, durability, recovery and data residency requirements; avoid introducing databases without need. Test authentication/authorization, validation, abuse, error handling and failure recovery. Compare representative p50/p95 latency, throughput, error rate, memory, cold starts and projected cost; do not optimize a nonexistent workload.

Official starting points: https://nodejs.org/en/learn ; https://fastify.dev/docs/latest/ ; https://expressjs.com/ ; https://fastapi.tiangolo.com/ ; https://docs.djangoproject.com/ ; https://pkg.go.dev/net/http ; https://learn.microsoft.com/aspnet/core/ ; https://spring.io/projects/spring-boot ; https://docs.rs/axum/ . Recheck runtime support and security advisories.
