# Knowledge architecture

[Context & integrations](README.md)

## What and why

The Army's roles explain how to work. A knowledge base supplies the information needed to make the right decision. A small portfolio may need only a brief and a few references; a large site may need a searchable library of specifications, design decisions and previous defects.

| Knowledge layer | Examples | Location / ownership |
| --- | --- | --- |
| Core intelligence | Agent instructions, skills, quality gates | Central Army, versioned in Git |
| Project knowledge | Brand, brief, site map, requirements, architecture decisions | Website's own `project/` directory or approved private sources |
| External knowledge | Current technical docs, licensed reference material, approved enterprise knowledge | Verified sources or authorized retrieval tools |
| Validated experience | Test evidence, solved defects, reusable patterns | Project records; only reviewed, anonymized lessons return to the core |

## Use it today

Complete the project's brief and brand documents. Add approved source references, architecture decisions and relevant test evidence as work progresses. Keep sensitive customer information, raw secrets and unlicensed content out of the repository. Use ordinary file search or the host's repository search before introducing a database.

Example source record (documentation convention, not an active connector):

```json
{
  "id": "brand-guidelines",
  "location": "project/brand.md",
  "scope": "this website only",
  "classification": "internal",
  "owner": "brand owner",
  "revision": "reviewed Git commit",
  "approved_for_retrieval": true,
  "allowed_roles": ["brand_manager", "creative_director"]
}
```

An owner should record source permissions and review dates. If the source is private, check that the chosen model, embedding service and retrieval backend may process it. The registry is an inventory, not access control. The runtime or retrieval service must enforce access before returning content.

## When to add infrastructure

Use the [retrieval guide](retrieval.md) when the approved corpus is too large or distributed for reliable direct search. Keep projects separated at storage, query and access-control levels. Use the [governance guide](governance.md) to manage source freshness and deletion. The default file-based workflow remains sufficient for most small websites.
