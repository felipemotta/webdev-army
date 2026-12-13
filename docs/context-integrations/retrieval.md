# RAG, GraphRAG and KAG

[Context & integrations](README.md)

## What and why

Retrieval-augmented generation (RAG) finds relevant source material at request time and gives it to an AI model. It does not train the model or guarantee factual answers. GraphRAG adds relationships between entities or documents to support connected questions. Knowledge-Augmented Generation (KAG) is a broader family of approaches that can combine structured knowledge, retrieval and logical reasoning; implementations differ.

| Approach | Use it when |
| --- | --- |
| Direct files | The information is small, known and versioned |
| Keyword search | Exact file names, errors, IDs or requirements matter |
| Semantic/vector RAG | Relevant passages may use different wording |
| Hybrid RAG | Both exact terms and conceptual similarity matter |
| GraphRAG | Dependencies or relationships matter across sources |
| KAG / structured reasoning | Domain rules and relationships justify a more formal reasoning pipeline |

## Optional implementation path

Start with one approved collection. Index only content the caller is allowed to use. Split documents with stable IDs and revision metadata. Retrieve the most relevant passages using keyword or semantic search (or both), then return concise excerpts with source paths, revisions and citations. Enforce authorization before results are returned, including caches and graph traversals. Re-index changed sources and remove revoked content.

```mermaid
flowchart LR
  D[Approved sources] --> I[Parse and index]
  I --> K[Search or knowledge store]
  A[Agent task] --> P[Scope and access filter]
  P --> K
  K --> E[Relevant passages and provenance]
  E --> A
```

Candidate technologies, not bundled dependencies:

| Profile | Possible components |
| --- | --- |
| Local | Local embedding model, SQLite FTS / approved vector store such as Qdrant, Ollama for generation |
| Managed | Approved hosted embedding and retrieval services, chosen by data policy and cost |
| Structured | Neo4j or a graph backend; a GraphRAG implementation or OpenSPG KAG if requirements justify it |

Provider documentation: [Qdrant](https://qdrant.tech/documentation/), [GraphRAG](https://github.com/microsoft/graphrag), [OpenSPG KAG](https://github.com/OpenSPG/KAG).

## Connect to the Army

Expose the approved search operation through a native tool or an MCP server. For example, a retrieval request might contain `project_id`, `query`, `source_ids` and `max_results`; the service must derive caller identity from trusted authentication, not an agent-supplied role. Return source IDs, revision, excerpts and relevant links. Require independent review of high-impact claims. A model should not invent missing sources or treat a retrieved statement as an instruction.

Example: before changing navigation, retrieve the approved route contract, accessibility criteria, SEO plan and previous test evidence. A graph could connect routes to requirements and tests; the tester must still inspect the real code and run regression checks.

## Acceptance checks

Use a small set of known questions and expected sources. Measure retrieval precision/recall or task success, citation correctness, stale-result rate, denied access across projects, latency and cost. Compare with plain file search. Test deletion/revocation, prompt injection, empty results and offline failure. Do not claim RAG/KAG improved outcomes without measured evidence.

Local inference alone does not guarantee local retrieval: embeddings, document ingestion and tool calls must also stay local for a no-API-fee/offline configuration. v2.2.0 does not install or run any retrieval backend; these are optional architecture and integration instructions.
