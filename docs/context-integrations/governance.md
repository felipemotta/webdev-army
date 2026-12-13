# Knowledge governance and learning

[Context & integrations](README.md)

## What and why

A knowledge base is only valuable when its information is trustworthy, authorized and current. Learning should improve future work without leaking private project information or automatically turning an AI's suggestion into policy.

## Lifecycle

```mermaid
flowchart LR
  A[Propose source or lesson] --> B[Review owner rights and evidence]
  B --> C[Approve and version]
  C --> D[Use with provenance]
  D --> E[Review freshness or revoke]
  E --> B
```

| Stage | Required record |
| --- | --- |
| Intake | Owner, source, license, sensitivity and approved use |
| Approval | Review date, version, audience and applicable permissions |
| Retrieval | Source ID, revision, relevant excerpt and access decision |
| Maintenance | Refresh trigger, superseded sources and deletion requests |
| Learning | Observed result, evidence, limitations, review decision |

Keep project knowledge private by default. If an owner approves a reusable lesson, generalize it to remove client identity, personal data, confidential details and credentials. Check intellectual property rights, verify the lesson with actual evidence and submit a reviewed core contribution. Never automatically synchronize project indexes, conversations or unverified agent conclusions into shared intelligence.

When information expires, is corrected or access is revoked, update or remove the source and its derived embeddings, indexes, graph relationships and caches according to the applicable retention policy. Maintain access control and provenance throughout. Mandatory policies take precedence over retrieved content; when sources disagree, disclose the conflict and seek the appropriate decision rather than silently merging claims.

## Measure usefulness

Track retrieval quality, factual errors, task completion, rework, context size, latency and cost. Review permissions and stale entries periodically. Keep the previous approved version available for rollback where retention rules permit. This is a reviewed learning process; v2.2.0 does not contain an automatic learning or synchronization service.

See [continuous improvement](../13-continuous-improvement.md) and [contributing](../../CONTRIBUTING.md).
