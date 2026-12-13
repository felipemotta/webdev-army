# Context & integrations

[Documentation](../README.md) · [Quick start](../12-quick-start.md)

A website agent needs the right information, the right tools and safe access to both. This section explains how to connect them without making every project depend on extra infrastructure.

| I want to… | Start here |
| --- | --- |
| Protect API keys and access credentials | [Secrets and security](secrets.md) |
| Connect design, browser, repository or documentation tools | [MCP and external tools](mcp.md) |
| Organize business, brand and technical knowledge | [Knowledge architecture](knowledge.md) |
| Retrieve knowledge from a large collection of documents | [RAG, GraphRAG and KAG](retrieval.md) |
| Give each agent only the context it needs | [Context engineering](context-engineering.md) |
| Keep knowledge current and reuse proven lessons | [Knowledge governance](governance.md) |

## Start small

1. Keep the Army's instructions versioned and your project brief in the website repository.
2. Sign in to your chosen AI engine securely; add no credentials to Git.
3. Connect only an approved tool when the project actually needs it.
4. Add document search or a retrieval service only when direct file access becomes inadequate.

## What v2.2.0 provides

- Existing file-based context, skills and quality policies, plus a portable [context and integration contract](../../web-army/context-integrations.md) copied into each new skeleton.
- Native-engine setup guidance for optional MCP connections; the host controls access.
- Architecture, example configuration records and acceptance criteria for optional secrets services and knowledge retrieval.

The release does **not** include a vault, central MCP configuration generator, vector database, embedding pipeline, GraphRAG/KAG engine, automatic learning service or per-tool security enforcement. These may be added independently using the guides. Nothing is enabled or provisioned automatically.
