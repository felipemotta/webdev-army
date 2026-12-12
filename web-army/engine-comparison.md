# Cross-engine evaluation protocol

Use two separate branches or worktrees from the same committed website baseline, with identical kit version, owner brief, acceptance tests, assets and budget. Avoid sharing generated outputs or agent memory between runs. Record provider, model/version, effort, tool permissions, CLI/IDE version, elapsed time, cost or token usage (if available), and native/simulated roles. Keep the same acceptance criteria; do not compare runs with different scope as if equivalent.

## Scorecard

| Criterion | Weight | Evidence |
| --- | ---: | --- |
| Functional correctness | 20 | Same acceptance tests, browser flows |
| UX/UI quality | 20 | Same viewports, visual rubric, owner review |
| Code quality | 15 | Independent diff review, applicable ub-mode gates |
| Performance | 15 | Same device/network and benchmark protocol |
| Test quality | 10 | Behavior, regression and mutation checks where supported |
| Security and compliance | 10 | Same threat/legal checks and evidence |
| Execution cost | 5 | Comparable actual reported cost or tokens |
| Delivery time | 5 | Comparable wall-clock measurement |

Score each dimension 1–5 using evidence; weighted total = sum(weight × score / 5). Mark missing evidence UNKNOWN; do not fabricate a total or winner. Mandatory security, legal and functional gates cannot be compensated by a higher score. Use identical scoring anchors (1 poor, 3 adequate, 5 excellent), ideally with blind review. Save results in the website project evidence directory; repeat on representative tasks before generalizing. Do not automatically promote generated changes.

## Creative comparison extension
For material visual benchmarks apply G12 separately, using the same approved visual anchors, assets and motion states. Report score evidence, time to first acceptable direction, repair count, total cost/tokens when available, and maintenance-task results. Use `evaluation/benchmark-briefs/` as repeatable inputs. Do not change the original scorecard weights silently.
