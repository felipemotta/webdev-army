# Compare Codex and Claude Code

To find out which AI tool works better for your website, give both the same challenge and compare actual results. Do not compare a polished solution from one engine with an unfinished or differently scoped solution from another.

Use the same website baseline and requirements in two branches, with the same shared army. Do not let one run see the other's solution.

## Fair comparison

```mermaid
flowchart LR
    B[Same baseline commit] --> C[experiment/codex]
    B --> A[experiment/claude]
    C --> E[Identical acceptance rubric]
    A --> E
    E --> O[Owner selects based on evidence]
```

## Set up isolated experiments

For a clean website repository, create two worktrees from the same baseline (choose unused paths):

```powershell
$baseline = git rev-parse HEAD
git worktree add -b experiment/codex ../website-codex $baseline
git worktree add -b experiment/claude ../website-claude $baseline
```

## Run and assess

Open each in the relevant tool and use the same [start prompt](../project/start-prompt.md). Record actual engine, model, version, costs, timing, scope, test and review evidence. Keep both changes isolated and only merge a reviewed winner. Worktrees share Git metadata; use separate clones instead if strict filesystem isolation is required.

The [shared evaluation protocol](../web-army/engine-comparison.md) includes the full weighted scorecard and evidence rules.

[Main README](../README.md) · [All chapters](README.md)
